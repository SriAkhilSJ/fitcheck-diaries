"""Fashion-first creative package validation, SRT and provenance helpers.

Stage 2 addition. Pure/local helpers only: no network, no publishing, no spending,
no account actions. The module validates a creative package before owner review:

* asset manifest: existence, 9:16 dimensions, SHA-256, rights/source/AI flag,
  label requirement and truth-boundary notes;
* timeline: contiguous shot coverage, positive durations, no overlap/gaps and
  total duration tolerance;
* subtitles: deterministic SRT formatting from timed cues;
* public copy: price-free, no delivery promise, CTA/disclosure checks;
* rendered video: ffprobe metadata (9:16, H.264, 30fps, audio option) and
  black-frame parsing;
* package-level validation combining the above.

It does not judge fashion taste; independent creative evaluation remains a
separate human/agent role (see Stage 2 quality audit).
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import hashlib
import json
import re
import subprocess
from typing import Any, Iterable

try:  # local Pillow is available in the repo runtime, keep import lazy for tests
    from PIL import Image
except Exception:  # pragma: no cover
    Image = None  # type: ignore

from .output_validation import BANNED_TOOL_RE, DELIVERY_PROMISE_RE, PRICE_RE, SLUR_RE

REQUIRED_ASSET_FIELDS = (
    "asset_id",
    "filename",
    "type",
    "source_or_tool",
    "rights_status",
    "ai_flag",
    "label_required",
    "sha256",
    "status",
    "notes",
)

ALLOWED_ASSET_TYPES = {
    "ai_concept_image",
    "programmatic_illustration",
    "derived_detail_crop",
    "owned_photo",
    "owned_preview_video",
    "licensed_music",
    "card",
}

FORBIDDEN_ASSET_STATUSES = {"rejected", "blocked", "missing"}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def normalize_timecode(value: str | float | int) -> float:
    """Parse 'MM:SS' / 'HH:MM:SS.mmm' or a numeric second value."""
    if isinstance(value, (int, float)):
        return float(value)
    text = str(value).strip()
    if not text:
        raise ValueError("empty timecode")
    parts = text.split(":")
    if len(parts) == 1:
        return float(parts[0])
    seconds = 0.0
    for part in parts:
        seconds = seconds * 60 + float(part)
    return seconds


def format_srt_time(seconds: float) -> str:
    """Format seconds as SRT timestamp HH:MM:SS,mmm (clamped at 0)."""
    if seconds < 0:
        raise ValueError("SRT time cannot be negative")
    ms_total = int(round(seconds * 1000))
    hours, rem = divmod(ms_total, 3_600_000)
    minutes, rem = divmod(rem, 60_000)
    secs, ms = divmod(rem, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{ms:03d}"


def build_srt(cues: Iterable[dict[str, Any]]) -> str:
    """Return a valid SRT document from [{start, end, text}] cues."""
    blocks: list[str] = []
    prev_start = -1.0
    for idx, cue in enumerate(cues, 1):
        start = normalize_timecode(cue["start"])
        end = normalize_timecode(cue["end"])
        text = str(cue.get("text", "")).strip()
        if not text:
            raise ValueError(f"cue {idx} has empty text")
        if end <= start:
            raise ValueError(f"cue {idx} end must be after start")
        if start < prev_start:
            raise ValueError(f"cue {idx} overlaps or is out of order")
        prev_start = start
        blocks.append(f"{idx}\n{format_srt_time(start)} --> {format_srt_time(end)}\n{text}")
    if not blocks:
        raise ValueError("no SRT cues supplied")
    return "\n\n".join(blocks) + "\n"


def validate_timeline(shots: Iterable[dict[str, Any]], *, total_duration: float, tolerance: float = 0.05,
                      max_shot_seconds: float = 8.0) -> list[str]:
    """Validate shot coverage/durations. Shots need start,end (seconds or mm:ss)."""
    errors: list[str] = []
    rows = list(shots)
    if not rows:
        return ["timeline has no shots"]
    prev_end = 0.0
    for i, shot in enumerate(rows, 1):
        try:
            start = normalize_timecode(shot["start"])
            end = normalize_timecode(shot["end"])
        except (KeyError, ValueError) as exc:
            errors.append(f"shot {i}: invalid start/end ({exc})")
            continue
        if start < prev_end - 1e-9:
            errors.append(f"shot {i}: overlaps previous shot ({start:.2f} < {prev_end:.2f})")
        if start > prev_end + tolerance:
            errors.append(f"shot {i}: gap before shot ({start:.2f} > {prev_end:.2f})")
        dur = end - start
        if dur <= 0:
            errors.append(f"shot {i}: duration must be positive")
        if dur > max_shot_seconds + 1e-9:
            errors.append(f"shot {i}: duration {dur:.2f}s exceeds max {max_shot_seconds:.2f}s")
        prev_end = max(prev_end, end)
    if abs(prev_end - total_duration) > tolerance:
        errors.append(f"timeline ends at {prev_end:.2f}s, expected {total_duration:.2f}s")
    return errors


def _image_dimensions(path: Path) -> tuple[int, int] | None:
    if Image is not None:
        try:
            with Image.open(path) as im:
                return im.size
        except Exception:
            return None
    return None


def validate_asset_manifest(manifest: dict[str, Any] | list[dict[str, Any]], base_dir: str | Path, *,
                            expected_width: int = 1080, expected_height: int = 1920,
                            check_hashes: bool = True) -> list[str]:
    """Validate creative asset provenance entries against files on disk."""
    base = Path(base_dir)
    rows = manifest.get("assets", []) if isinstance(manifest, dict) else manifest
    if not isinstance(rows, list) or not rows:
        return ["asset manifest has no assets"]
    errors: list[str] = []
    ids: set[str] = set()
    for i, row in enumerate(rows, 1):
        if not isinstance(row, dict):
            errors.append(f"asset {i}: not an object")
            continue
        aid = str(row.get("asset_id") or f"#{i}")
        if aid in ids:
            errors.append(f"asset {aid}: duplicate asset_id")
        ids.add(aid)
        for field in REQUIRED_ASSET_FIELDS:
            if field not in row or row.get(field) in (None, ""):
                errors.append(f"asset {aid}: missing field '{field}'")
        atype = row.get("type")
        if atype is not None and atype not in ALLOWED_ASSET_TYPES:
            errors.append(f"asset {aid}: unsupported type '{atype}'")
        status = str(row.get("status", "")).lower()
        if status in FORBIDDEN_ASSET_STATUSES:
            errors.append(f"asset {aid}: status is {status}")
        if not isinstance(row.get("ai_flag"), bool):
            errors.append(f"asset {aid}: ai_flag must be boolean")
        if not isinstance(row.get("label_required"), bool):
            errors.append(f"asset {aid}: label_required must be boolean")
        rel = row.get("path") or row.get("filename")
        if not rel:
            continue
        path = Path(str(rel))
        if not path.is_absolute():
            path = base / path
        if not path.is_file():
            errors.append(f"asset {aid}: file missing: {rel}")
            continue
        if row.get("sha256") and check_hashes:
            try:
                actual = sha256_file(path)
            except OSError as exc:
                errors.append(f"asset {aid}: cannot read file ({exc})")
            else:
                if actual != str(row["sha256"]):
                    errors.append(f"asset {aid}: sha256 mismatch")
        # Dimension checks only for image/video visuals (not audio/notes)
        if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}:
            dims = _image_dimensions(path)
            if dims is None:
                errors.append(f"asset {aid}: unreadable image")
            elif dims != (expected_width, expected_height):
                errors.append(
                    f"asset {aid}: image is {dims[0]}x{dims[1]}, expected {expected_width}x{expected_height}"
                )
    return errors


def validate_public_copy(text: str, *, require_affiliate_disclosure: bool = True,
                         require_ai_label: bool = True) -> list[str]:
    """Check public creative copy for price-free/truthful-CTA/disclosure rules."""
    errors: list[str] = []
    if not isinstance(text, str) or not text.strip():
        return ["public copy is empty"]
    if PRICE_RE.search(text):
        errors.append("public copy contains a price/currency pattern")
    if SLUR_RE.search(text):
        errors.append("public copy contains a budget slur")
    if DELIVERY_PROMISE_RE.search(text):
        errors.append("public copy contains an unapproved DM/link delivery promise")
    if BANNED_TOOL_RE.search(text):
        errors.append("public copy mentions an excluded editing tool")
    if require_affiliate_disclosure and "Disclosure: Affiliate links may earn a commission." not in text:
        errors.append("missing required affiliate disclosure line")
    if require_ai_label and "AI concept visuals" not in text and "ai concept visuals" not in text.lower():
        errors.append("missing AI concept visual label")
    # Single CTA pattern in caption copy; allow the phrase once.
    cta_hits = len(re.findall(r"Follow and comment\s*[—-]\s*TEE", text, flags=re.I))
    if cta_hits > 1:
        errors.append("CTA pattern appears more than once")
    return errors


def validate_video_probe(probe: dict[str, Any], *, expected_duration: float | None = None,
                         width: int = 1080, height: int = 1920, fps: str = "30/1",
                         require_audio: bool = True, duration_tolerance: float = 0.15) -> list[str]:
    """Validate ffprobe JSON metadata for the final vertical Reel."""
    errors: list[str] = []
    streams = probe.get("streams") or []
    video = next((s for s in streams if s.get("codec_type") == "video"), None)
    audio = next((s for s in streams if s.get("codec_type") == "audio"), None)
    if video is None:
        errors.append("no video stream")
    else:
        if video.get("codec_name") != "h264":
            errors.append(f"video codec is {video.get('codec_name')}, expected h264")
        if (video.get("width"), video.get("height")) != (width, height):
            errors.append(f"video dimensions are {video.get('width')}x{video.get('height')}, expected {width}x{height}")
        if str(video.get("r_frame_rate")) != fps:
            errors.append(f"frame rate is {video.get('r_frame_rate')}, expected {fps}")
    if require_audio and audio is None:
        errors.append("no audio stream")
    if audio is not None and audio.get("codec_name") not in {"aac", "mp3", "opus"}:
        errors.append(f"unexpected audio codec {audio.get('codec_name')}")
    if expected_duration is not None:
        try:
            duration = float((probe.get("format") or {}).get("duration") or 0)
        except (TypeError, ValueError):
            duration = 0.0
        if abs(duration - expected_duration) > duration_tolerance:
            errors.append(f"duration is {duration:.2f}s, expected {expected_duration:.2f}s")
    return errors


def parse_blackdetect(output: str) -> list[tuple[float, float]]:
    """Parse ffmpeg blackdetect stderr lines into (start, end) spans."""
    spans: list[tuple[float, float]] = []
    for line in (output or "").splitlines():
        m = re.search(r"black_start:([0-9.]+)\s+black_end:([0-9.]+)", line)
        if m:
            spans.append((float(m.group(1)), float(m.group(2))))
    return spans


def detect_black_frames(video_path: str | Path, *, min_duration: float = 0.05,
                        pix_th: float = 0.10, timeout: int = 120) -> dict[str, Any]:
    """Run ffmpeg blackdetect and return spans that meet min_duration."""
    path = Path(video_path)
    if not path.is_file():
        return {"ok": False, "error": "video file missing", "spans": []}
    cmd = [
        "ffmpeg", "-hide_banner", "-nostats", "-i", str(path),
        "-vf", f"blackdetect=d={min_duration}:pix_th={pix_th}", "-an", "-f", "null", "-",
    ]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    except (OSError, subprocess.SubprocessError) as exc:
        return {"ok": False, "error": f"{type(exc).__name__}: {exc}", "spans": []}
    spans = parse_blackdetect((proc.stderr or "") + "\n" + (proc.stdout or ""))
    return {"ok": proc.returncode == 0 and not spans, "error": "" if proc.returncode == 0 else "ffmpeg failed", "spans": spans}


def ffprobe_video(video_path: str | Path, *, timeout: int = 60) -> dict[str, Any]:
    """Return parsed ffprobe JSON for a local video; raises on failure."""
    path = Path(video_path)
    if not path.is_file():
        raise FileNotFoundError(f"video not found: {path}")
    cmd = [
        "ffprobe", "-v", "error", "-show_entries",
        "format=duration,size,bit_rate:stream=codec_name,codec_type,width,height,r_frame_rate,nb_frames",
        "-of", "json", str(path),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    if proc.returncode != 0:
        raise RuntimeError(f"ffprobe failed: {(proc.stderr or '')[-300:]}")
    return json.loads(proc.stdout or "{}")


def validate_video_file(video_path: str | Path, *, expected_duration: float, require_audio: bool = True) -> list[str]:
    """Convenience wrapper: ffprobe + blackdetect checks for a final Reel."""
    errors: list[str] = []
    try:
        probe = ffprobe_video(video_path)
    except Exception as exc:  # noqa: BLE001
        return [f"video probe failed: {exc}"]
    errors.extend(validate_video_probe(probe, expected_duration=expected_duration, require_audio=require_audio))
    black = detect_black_frames(video_path)
    if black.get("spans"):
        errors.append(f"black frames detected: {black['spans']}")
    elif not black.get("ok") and black.get("error"):
        errors.append(f"black-frame check failed: {black['error']}")
    return errors


def validate_creative_package(package: dict[str, Any], base_dir: str | Path, *,
                              timeline_key: str = "timeline") -> dict[str, Any]:
    """Combine manifest/timeline/copy/video checks into one report.

    `package` supports: assets (manifest), timeline (shots), total_duration,
    caption_text, video_path (optional), require_audio (optional).
    """
    errors: list[str] = []
    base = Path(base_dir)
    assets = package.get("assets")
    if assets is not None:
        errors.extend(validate_asset_manifest(assets, base))
    shots = package.get(timeline_key)
    if shots is not None:
        if "total_duration" not in package:
            errors.append("package missing total_duration for timeline validation")
        else:
            errors.extend(validate_timeline(shots, total_duration=float(package["total_duration"])))
    if package.get("caption_text") is not None:
        errors.extend(validate_public_copy(str(package["caption_text"])))
    if package.get("video_path"):
        video_path = Path(package["video_path"])
        if not video_path.is_absolute():
            video_path = base / video_path
        errors.extend(
            validate_video_file(
                video_path,
                expected_duration=float(package.get("total_duration") or 0),
                require_audio=bool(package.get("require_audio", True)),
            )
        )
    return {"ok": not errors, "errors": errors}


def evaluate_creative_delivery(
    *,
    root: Path,
    required_files: list[str],
    voiceover_claimed: bool = False,
    voiceover_path: str | None = None,
    video_has_audio: bool | None = None,
    character_manifest: dict[str, Any] | None = None,
    owner_approved_external_actions: bool = False,
) -> dict[str, Any]:
    """Machine-verifiable creative delivery gate (no fake completion)."""
    from .task_contracts import ArtifactSpec, StageContract, evaluate_stage
    from .owner_requirements import validate_voiceover_claim

    specs = []
    for name in required_files:
        kind = "file"
        lower = name.lower()
        if lower.endswith('.json'): kind = 'json'
        elif lower.endswith('.md'): kind = 'markdown'
        elif lower.endswith('.srt'): kind = 'srt'
        elif lower.endswith(('.mp4','.mov','.webm','.mkv')): kind = 'video'
        elif lower.endswith(('.mp3','.wav','.m4a','.aac')): kind = 'audio'
        elif lower.endswith(('.png','.jpg','.jpeg','.webp')): kind = 'image'
        specs.append(ArtifactSpec(name=name, path=name, kind=kind))
    reqs = ["OR-001", "OR-003", "OR-006", "OR-007"]
    if voiceover_claimed:
        reqs.append("OR-004")
    if character_manifest is not None:
        reqs.extend(["OR-002", "OR-008"])
    contract = StageContract(
        id="creative_delivery",
        title="Creative delivery",
        outputs=tuple(specs),
        required_owner_requirements=tuple(dict.fromkeys(reqs)),
        requires_independent_qa=False,
    )
    result = evaluate_stage(
        contract,
        root=root,
        agent_output="",
        context="fashion reel motion transformation no static slideshow mid build bright gen z natural non-oval face owner conflict policy approval voiceover audio real no fake completion original evidence no invented metrics no publish dm spend link activation",
        owner_approved_external_actions=owner_approved_external_actions,
        character_manifest=character_manifest,
        extra_validators=[lambda: validate_voiceover_claim(claims_voiceover=voiceover_claimed, audio_path=voiceover_path, video_has_audio=video_has_audio)],
    )
    return {
        "status": result.status,
        "complete": result.status == "COMPLETE",
        "validation_errors": result.validation_errors,
        "owner_requirement_errors": result.owner_requirement_errors,
        "artifacts": result.artifacts,
    }
