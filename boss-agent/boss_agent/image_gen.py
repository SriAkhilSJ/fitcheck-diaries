"""AI lookbook image generation through the OpenCode CLI `generate_image` tool.

Verified live on 2026-12-23:
  * GitHub Copilot CLI (education quota) exposes NO image-generation tool:
    "no image-generation tool is available in this session".
  * OpenCode CLI DOES have a generate_image tool. Asking it for
    model `opencode/gemini-nano-banana-3` starts a job, but fails while the
    OpenCode workspace balance is empty:
      "This model is from OpenCode API, which is billed from your balance, not
       your Go subscription. Your balance is empty ... add balance:
       https://opencode.ai/console/org_..."
  * The OpenRouter image route fails with "User not found." (bad OpenRouter key).

So this module is ready to run the moment OpenCode balance is topped up, or
the owner drops manually generated images (Google AI Pro / Gemini app) into the
run's images/ folder. Only AI CONCEPT visuals are allowed: featureless
blank-faced male model, labelled AI on-screen >= 1/3 runtime + caption + the
platform AI-content flag. Never a fake try-on of a real garment.

CLI:
    python -m boss_agent.image_gen --package runs/lookbook/<stamp>/package.json
    python -m boss_agent.image_gen --package ... --only 1,3 --upload
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from pathlib import Path
from typing import Any

from .env import load_env
from .text_brain import _run_process, find_opencode_cli, strip_ansi

DEFAULT_IMAGE_MODEL = "opencode/gemini-nano-banana-3"
DEFAULT_ASPECT = "9:16"
DEFAULT_TIMEOUT_S = 240
MIN_IMAGE_BYTES = 500
IMAGE_EXTS = (".png", ".jpg", ".jpeg", ".webp")
BALANCE_URL_RE = re.compile(r"https://opencode\.ai/console/[A-Za-z0-9_]+")
FALLBACK_BALANCE_URL = "https://opencode.ai/console"


class ImageGenError(RuntimeError):
    """Image generation failed. Message never contains secrets."""


def candidate_files(out_dir: Path, stem: str) -> list[Path]:
    """The OpenCode image tool may pick the real extension after the stem."""
    out: list[Path] = []
    for ext in ("",) + IMAGE_EXTS:
        path = out_dir / f"{stem}{ext}"
        if path.is_file() and path.stat().st_size >= MIN_IMAGE_BYTES:
            out.append(path)
    return out


def find_existing_image(out_dir: Path, stem: str) -> Path | None:
    found = candidate_files(out_dir, stem)
    if not found:
        return None
    return sorted(found, key=lambda p: p.stat().st_mtime, reverse=True)[0]


def build_opencode_prompt(prompt: str, *, filename: str, model: str, aspect: str) -> str:
    return (
        "Call your generate_image tool exactly once with these options, then wait for the job result:\n"
        f"- model: {model!r}\n"
        f"- prompt: {prompt!r}\n"
        f"- aspect: {aspect!r}\n"
        f"- path: {filename!r}\n\n"
        "Do not change the prompt or the options. If the job succeeds reply exactly RESULT_OK. "
        "If it fails, reply with the exact error text."
    )


def _tail(text: str, limit: int = 400) -> str:
    cleaned = re.sub(r"\s+", " ", strip_ansi(text or "")).strip()
    return cleaned[-limit:]


def generate_one(
    prompt: str,
    out_dir: Path | str,
    *,
    index: int = 1,
    model: str = DEFAULT_IMAGE_MODEL,
    aspect: str = DEFAULT_ASPECT,
    timeout: int = DEFAULT_TIMEOUT_S,
    force: bool = False,
    env: dict[str, str] | None = None,
    cli_path: str = "",
) -> Path:
    """Generate one AI concept image with the OpenCode CLI and return its path."""
    target_dir = Path(out_dir)
    target_dir.mkdir(parents=True, exist_ok=True)
    stem = f"look-{index:02d}"
    existing = find_existing_image(target_dir, stem)
    if existing is not None and not force:
        return existing
    values = env if env is not None else load_env()
    cli = cli_path or find_opencode_cli(values)
    if not cli:
        raise ImageGenError("OpenCode CLI not found (set OPENCODE_CLI_PATH in boss-agent/.env)")
    filename = f"{stem}.png"
    instruction = build_opencode_prompt(prompt, filename=filename, model=model, aspect=aspect)
    cmd = [cli, "run", "--auto", instruction]
    run_env = os.environ.copy()
    started = time.monotonic()
    try:
        returncode, stdout, stderr, timed_out = _run_process(
            cmd, cwd=str(target_dir), timeout=timeout, env=run_env
        )
    except OSError as exc:
        raise ImageGenError(f"could not start OpenCode CLI: {type(exc).__name__}: {exc}") from exc
    elapsed = round(time.monotonic() - started, 1)
    if timed_out:
        raise ImageGenError(f"image generation timed out after {timeout}s")
    output = strip_ansi((stdout or "") + "\n" + (stderr or ""))
    produced = find_existing_image(target_dir, stem)
    if produced is not None:
        return produced
    balance_match = BALANCE_URL_RE.search(output)
    if "balance is empty" in output.lower() or "billed from your balance" in output.lower():
        url = balance_match.group(0) if balance_match else FALLBACK_BALANCE_URL
        raise ImageGenError(
            "OpenCode workspace balance is empty - image models bill from balance (not the Go plan). "
            f"Add a small balance at {url} and retry. [{elapsed}s]"
        )
    detail = _tail(output) or f"exit {returncode}"
    raise ImageGenError(f"image generation failed after {elapsed}s: {detail}")


def _parse_indices(spec: str, total: int) -> list[int]:
    if not spec.strip():
        return list(range(1, total + 1))
    out: list[int] = []
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        try:
            n = int(part)
        except ValueError as exc:
            raise ImageGenError(f"bad --only value: {part!r}") from exc
        if not (1 <= n <= total):
            raise ImageGenError(f"--only index {n} is outside 1..{total}")
        if n not in out:
            out.append(n)
    return out


def generate_from_package(
    package_path: Path | str,
    *,
    only: str = "",
    out_dir: Path | str | None = None,
    model: str = DEFAULT_IMAGE_MODEL,
    aspect: str = DEFAULT_ASPECT,
    timeout: int = DEFAULT_TIMEOUT_S,
    force: bool = False,
    upload: bool = False,
    approval_token: Any = None,
    env: dict[str, str] | None = None,
    generator: Any = None,
) -> list[dict[str, Any]]:
    """Generate look images for a lookbook package.json and optionally upload them."""
    pkg_path = Path(package_path)
    if not pkg_path.is_file():
        raise ImageGenError(f"package not found: {pkg_path}")
    pkg = json.loads(pkg_path.read_text(encoding="utf-8"))
    looks = pkg.get("looks") or []
    if not looks:
        raise ImageGenError("package has no looks")
    indices = _parse_indices(only, len(looks))
    target_dir = Path(out_dir) if out_dir else pkg_path.parent / "images"
    target_dir.mkdir(parents=True, exist_ok=True)
    values = env if env is not None else load_env()
    gen = generator or generate_one
    results: list[dict[str, Any]] = []
    storage = None
    pkg_sha256 = ""
    if upload:
        import hashlib
        from .action_policy import ExternalActionDenied, require_external_action
        from .supabase_storage import SupabaseStorage

        try:
            pkg_sha256 = hashlib.sha256(pkg_path.read_bytes()).hexdigest()
        except OSError as exc:
            raise ImageGenError(f"cannot hash package for upload approval: {exc}") from exc
        upload_target = f"{pkg_path.name}:{pkg_sha256}"
        try:
            require_external_action(
                "media_upload",
                upload_target,
                agent_id="image_gen",
                approval_token=approval_token,
                env=values,
            )
        except ExternalActionDenied as exc:
            raise ImageGenError(f"upload blocked by owner approval policy: {exc}") from exc
        storage = SupabaseStorage.from_env(values)
    for number in indices:
        look = looks[number - 1]
        prompt = str(look.get("ai_image_prompt") or "").strip()
        if not prompt:
            raise ImageGenError(f"look {number} has no ai_image_prompt")
        path = gen(
            prompt,
            target_dir,
            index=number,
            model=model,
            aspect=aspect,
            timeout=timeout,
            force=force,
            env=values,
        )
        entry: dict[str, Any] = {
            "index": number,
            "name": look.get("name", ""),
            "path": str(path),
            "bytes": Path(path).stat().st_size,
        }
        if storage is not None:
            current_sha = hashlib.sha256(pkg_path.read_bytes()).hexdigest()
            if current_sha != pkg_sha256:
                raise ImageGenError(
                    f"package modified after approval (expected {pkg_sha256}, got {current_sha}); upload aborted"
                )
            run_stamp = pkg_path.parent.name
            remote = f"fitcheck/lookbook/{run_stamp}-look-{number:02d}{Path(path).suffix.lower() or '.png'}"
            uploaded = storage.upload(Path(path), remote)
            entry["public_url"] = uploaded["public_url"]
        results.append(entry)
    return results


def _utf8_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def main(argv: list[str] | None = None) -> int:  # pragma: no cover - CLI wrapper
    _utf8_stdio()
    parser = argparse.ArgumentParser(description="Generate AI lookbook images via the OpenCode CLI image tool")
    parser.add_argument("--package", required=True, help="path to lookbook package.json")
    parser.add_argument("--only", default="", help="1-based look numbers, e.g. 1,3 (default all)")
    parser.add_argument("--out", default="", help="output folder (default <package dir>/images)")
    parser.add_argument("--model", default=DEFAULT_IMAGE_MODEL)
    parser.add_argument("--aspect", default=DEFAULT_ASPECT)
    parser.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT_S)
    parser.add_argument("--force", action="store_true", help="regenerate even if a file exists")
    parser.add_argument("--upload", action="store_true", help="upload results to Supabase ig-media and print public URLs")
    args = parser.parse_args(argv)
    try:
        results = generate_from_package(
            args.package,
            only=args.only,
            out_dir=args.out or None,
            model=args.model,
            aspect=args.aspect,
            timeout=args.timeout,
            force=args.force,
            upload=args.upload,
        )
    except ImageGenError as exc:
        print(f"IMAGE GEN FAILED: {exc}")
        return 1
    for row in results:
        line = f"look {row['index']:02d} · {row['name']} -> {row['path']} ({row['bytes']} bytes)"
        if row.get("public_url"):
            line += f" | {row['public_url']}"
        print(line)
    print(json.dumps(results, ensure_ascii=False))
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
