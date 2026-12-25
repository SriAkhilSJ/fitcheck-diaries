"""Publish one approved Reel from a local release manifest (video + caption).

Flow (only after the owner approves the `external_publish` gate in Telegram):
  1. validate release: mp4 inside boss-agent, compliance=PASS, price-free caption,
     'AI concept visuals' label in the caption, affiliate disclosure present
  2. upload the mp4 to the public Supabase bucket `ig-media` -> public HTTPS URL
  3. Instagram Graph: create REELS container (is_ai_generated=true) -> poll FINISHED
     -> publish -> fetch media id / permalink

Nothing here runs on a timer or inside the weekly draft cycle. The Telegram bot
`/publish` command requires the `external_publish` gate; CLI use requires --publish
and --approved. Dry-run only validates the release (no network, no secrets).
"""

from __future__ import annotations

import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

from .env import load_env
from .instagram import InstagramClient, InstagramError
from .supabase_storage import StorageError, SupabaseStorage

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MANIFEST = ROOT / "runs" / "preview" / "fitcheck-v0.2" / "release.json"
CAPTION_MAX = 2200
AI_LABEL = "AI concept visuals"
PRICE_RE = re.compile(r"(?:₹|\brs\.?\s*\d|\binr\s*\d|\bmrp\b|\b\d+\s*%\s*off\b|\bprice\b|\bdiscount\b)", re.I)
URL_RE = re.compile(r"https?://", re.I)


class PublishError(RuntimeError):
    """Raised when a release cannot be validated or published."""


def _inside_root(raw: str | Path, root: Path) -> Path:
    root_res = Path(root).resolve()
    path = Path(raw)
    if not path.is_absolute():
        path = root_res / path
    path = path.resolve()
    if path != root_res and root_res not in path.parents:
        raise PublishError("path must stay inside the boss-agent folder")
    return path


def load_release(manifest_path: Path | str | None = None, *, root: Path = ROOT) -> dict[str, Any]:
    """Load a release manifest JSON and resolve its video path."""
    root_res = Path(root).resolve()
    path = Path(manifest_path) if manifest_path else Path(root_res) / DEFAULT_MANIFEST.relative_to(ROOT)
    if not path.is_absolute():
        path = root_res / path
    path = path.resolve()
    if not path.is_file():
        raise PublishError(f"release manifest not found: {path}")
    if root_res not in path.parents and path != root_res:
        raise PublishError("manifest must stay inside the boss-agent folder")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise PublishError(f"release manifest is not valid JSON: {exc}") from exc
    if not isinstance(data, dict):
        raise PublishError("release manifest must be a JSON object")
    video = str(data.get("video") or "").strip()
    if not video:
        raise PublishError("release manifest needs a 'video' path")
    data = dict(data)
    data["video_path"] = str(_inside_root(video, root_res))
    data["manifest_path"] = str(path)
    return data


def validate_release(release: dict[str, Any], *, root: Path = ROOT) -> list[str]:
    """Return a list of blocking problems (empty = ready to publish)."""
    errors: list[str] = []
    if str(release.get("compliance") or "").upper() != "PASS":
        errors.append("compliance must be PASS")
    raw_video = str(release.get("video_path") or release.get("video") or "").strip()
    video: Path | None = None
    if not raw_video:
        errors.append("video path missing")
    else:
        try:
            video = _inside_root(raw_video, root)
        except PublishError as exc:
            errors.append(str(exc))
        else:
            if not video.is_file():
                errors.append(f"video not found: {video.name}")
            elif video.suffix.lower() != ".mp4":
                errors.append("video must be .mp4")
            elif video.stat().st_size < 10_000:
                errors.append("video is too small to be a Reel")
    caption = str(release.get("caption") or "").strip()
    if not caption:
        errors.append("caption missing")
    else:
        if len(caption) > CAPTION_MAX:
            errors.append(f"caption exceeds {CAPTION_MAX} chars")
        if AI_LABEL.lower() not in caption.lower():
            errors.append("caption must carry the 'AI concept visuals' label")
        if "affiliate" not in caption.lower() or "commission" not in caption.lower():
            errors.append("caption must carry the affiliate disclosure")
        if PRICE_RE.search(caption):
            errors.append("caption contains a price/discount term (content must be price-free)")
        if URL_RE.search(caption):
            errors.append("caption must not contain links (links go in DM only)")
    if not isinstance(release.get("ai_generated", True), bool):
        errors.append("ai_generated must be true/false")
    return errors


def _require_valid(release: dict[str, Any], root: Path) -> None:
    errors = validate_release(release, root=root)
    if errors:
        raise PublishError("; ".join(errors))


def publish_release(
    release: dict[str, Any] | None = None,
    *,
    manifest_path: Path | str | None = None,
    dry_run: bool = False,
    env: dict[str, str] | None = None,
    root: Path = ROOT,
    timeout_s: float = 600,
    interval_s: float = 5.0,
    on_status: Callable[[str, str], None] | None = None,
    approval_token: Any = None,
) -> dict[str, Any]:
    """Validate, upload and publish one Reel. Returns a JSON-serialisable result."""
    root_res = Path(root).resolve()
    rel = release if release is not None else load_release(manifest_path, root=root_res)
    if rel.get("video_path") and not Path(str(rel["video_path"])).is_absolute():
        rel = dict(rel)
        rel["video_path"] = str(_inside_root(str(rel["video_path"]), root_res))
    _require_valid(rel, root_res)
    video = Path(str(rel["video_path"]))
    caption = str(rel["caption"]).strip()
    if dry_run:
        return {
            "dry_run": True,
            "video_path": str(video),
            "bytes": video.stat().st_size,
            "caption_chars": len(caption),
            "caption_preview": caption[:160],
            "compliance": rel.get("compliance"),
        }
    values = env if env is not None else load_env()
    # RB-5: Central execution-layer owner approval check immediately before external side effects
    import hashlib
    from .action_policy import ExternalActionDenied, require_external_action

    video_sha256 = hashlib.sha256(video.read_bytes()).hexdigest()
    publish_target = f"{video.name}:{video_sha256}"
    try:
        require_external_action(
            "publish",
            publish_target,
            agent_id="publisher",
            approval_token=approval_token,
            env=values,
        )
    except ExternalActionDenied as exc:
        raise PublishError(f"publish blocked by owner approval policy: {exc}") from exc
    try:
        storage = SupabaseStorage.from_env(values)
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        name = f"fitcheck/reels/{stamp}-{video.stem}.mp4"
        upload = storage.upload(video, name)
        public_url = upload["public_url"]
    except (StorageError, KeyError, OSError) as exc:
        raise PublishError(f"media upload failed: {type(exc).__name__}: {exc}") from exc
    try:
        client = InstagramClient.from_env(values)
        container_id = client.create_reel_container(public_url, caption, is_ai_generated=bool(rel.get("ai_generated", True)))
        media_id = client.wait_and_publish(container_id, timeout_s=timeout_s, interval_s=interval_s, on_status=on_status)
    except InstagramError as exc:
        raise PublishError(f"instagram publish failed: {exc}") from exc
    info: dict[str, Any] = {}
    try:
        info = client.media_info(media_id)
    except InstagramError:
        info = {}
    return {
        "dry_run": False,
        "media_id": media_id,
        "container_id": container_id,
        "public_url": public_url,
        "permalink": info.get("permalink"),
        "posted_at": info.get("timestamp"),
        "caption_chars": len(caption),
        "bytes": video.stat().st_size,
    }


def _utf8_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def main(argv: list[str] | None = None) -> int:  # pragma: no cover - CLI helper
    import argparse

    _utf8_stdio()
    parser = argparse.ArgumentParser(description="Validate / publish the FitCheck Reel release")
    parser.add_argument("--manifest", default=str(DEFAULT_MANIFEST))
    parser.add_argument("--dry-run", action="store_true", help="validate only (no network)")
    parser.add_argument("--publish", action="store_true", help="actually upload + publish")
    parser.add_argument("--approved", action="store_true", help="confirm the owner approved external_publish")
    args = parser.parse_args(argv)
    try:
        if args.publish:
            if not args.approved:
                print("Refusing to publish: pass --approved after the owner approved external_publish.")
                return 2
            res = publish_release(manifest_path=args.manifest, dry_run=False)
        else:
            res = publish_release(manifest_path=args.manifest, dry_run=True)
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return 0
    except PublishError as exc:
        print(f"publish precheck FAILED: {exc}")
        return 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
