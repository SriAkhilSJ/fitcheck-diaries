"""Owner-assisted ChatGPT Images asset ingestion & provenance (Phase 2).

IMPORTANT: OpenAI/ChatGPT Images is NOT invoked via a secret or undocumented API.
This module implements an honest, owner-assisted workflow: the owner generates
fashion concept images in ChatGPT Images, places them in a local folder, and
this module validates, hashes, maps them to storyboard scenes, and writes a
verifiable provenance manifest (`source="chatgpt_images_owner_assisted"`).
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable, Mapping

ALLOWED_IMAGE_MAGIC = (b"\xff\xd8\xff", b"\x89PNG", b"RIFF")
MIN_WIDTH = 540
MIN_HEIGHT = 960


class AssetIngestError(RuntimeError):
    """Raised when an owner-supplied ChatGPT Images asset fails validation."""


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


@dataclass(frozen=True)
class SceneAssetRequest:
    scene_id: str
    image_path: str
    prompt_used: str
    outfit_summary: str
    requires_vertical: bool = True


def _validate_image_file(path: Path, *, requires_vertical: bool = True) -> dict[str, Any]:
    if not path.is_file() or path.stat().st_size == 0:
        raise AssetIngestError(f"image missing or empty: {path}")
    header = path.read_bytes()[:12]
    if header[:3] != b"\xff\xd8\xff" and header[:4] != b"\x89PNG" and not (header[:4] == b"RIFF" and header[8:12] == b"WEBP"):
        raise AssetIngestError(f"invalid image magic bytes (expected PNG/JPEG/WEBP): {path}")
    width, height = 0, 0
    try:
        from PIL import Image

        with Image.open(path) as im:
            width, height = im.size
    except Exception as exc:  # noqa: BLE001
        raise AssetIngestError(f"unreadable image ({type(exc).__name__}): {path}") from exc
    if requires_vertical and height <= width:
        raise AssetIngestError(f"image is not vertical 9:16-compatible ({width}x{height}): {path}")
    if requires_vertical and (width < MIN_WIDTH or height < MIN_HEIGHT):
        raise AssetIngestError(f"image resolution too low ({width}x{height}; min {MIN_WIDTH}x{MIN_HEIGHT}): {path}")
    return {"width": width, "height": height, "bytes": path.stat().st_size, "sha256": _sha256_file(path)}


def build_asset_manifest(
    *,
    concept_id: str,
    requests: Iterable[SceneAssetRequest],
    expected_scene_ids: Iterable[str] | None = None,
    out_manifest: str | Path | None = None,
    source_label: str = "chatgpt_images_owner_assisted",
    is_ai_generated: bool = True,
) -> dict[str, Any]:
    """Validate owner-generated ChatGPT Images assets and emit a provenance manifest."""
    if not (concept_id or "").strip():
        raise AssetIngestError("concept_id must be non-empty")
    assets: list[dict[str, Any]] = []
    seen_scenes: set[str] = set()
    errors: list[str] = []

    for req in requests:
        if not req.scene_id.strip():
            errors.append("asset request missing scene_id")
            continue
        if req.scene_id in seen_scenes:
            errors.append(f"duplicate scene_id: {req.scene_id}")
            continue
        seen_scenes.add(req.scene_id)
        p = Path(req.image_path)
        try:
            meta = _validate_image_file(p, requires_vertical=req.requires_vertical)
        except AssetIngestError as exc:
            errors.append(str(exc))
            continue
        assets.append({
            "scene_id": req.scene_id,
            "path": str(p),
            "prompt_used": req.prompt_used.strip(),
            "outfit_summary": req.outfit_summary.strip(),
            "source": source_label,
            "mode": "OWNER_ASSISTED",
            "is_ai_generated": bool(is_ai_generated),
            "ai_label_policy": "platform_toggle_only",
            **meta,
        })

    missing_scenes: list[str] = []
    if expected_scene_ids is not None:
        missing_scenes = [sid for sid in expected_scene_ids if sid not in seen_scenes]
        for sid in missing_scenes:
            errors.append(f"missing asset for storyboard scene: {sid}")

    manifest = {
        "schema": "fitcheck_chatgpt_asset_manifest_v1",
        "concept_id": concept_id.strip(),
        "mode": "OWNER_ASSISTED",
        "source": source_label,
        "api_integration": "NONE (manual owner generation in ChatGPT Images)",
        "is_ai_generated": bool(is_ai_generated),
        "ai_label_policy": "platform_toggle_only",
        "created_at": _utc_now(),
        "asset_count": len(assets),
        "missing_scenes": missing_scenes,
        "errors": errors,
        "complete": not errors,
        "assets": assets,
    }
    if out_manifest is not None:
        out_path = Path(out_manifest)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return manifest
