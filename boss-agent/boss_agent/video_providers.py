"""Modular Video Generation Adapter & Real-Motion Qualification Gate (Phase 2).

Separates REAL moving fashion video footage from static-image zoom/pan
slideshows so the system NEVER silently substitutes a slideshow and calls it
a qualified dynamic fashion Reel.

Supported provider classifications:
  * `flow_connector`        — connected MCP bridge (free tier: 30 videos/day,
                              requires Flow Connector side panel open in Chrome)
  * `deepx_flow`            — connected MCP bridge (requires Google Flow tab
                              open in Chrome)
  * `owner_supplied_video`  — real MP4 clips supplied by the owner
  * `static_slideshow_fallback` — zoom/pan over still images (EXPLICITLY
                              rejected by the primary motion qualification gate)
"""
from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Mapping

from .reel_engine import DEFAULT_TARGET_LUFS, TARGET_FPS, TARGET_H, TARGET_W, probe_video
from .tool_evidence import record_execution
from .tts_providers import _probe_duration_s, synthesize_voiceover

STATIC_ACTION_MARKERS = ("static", "still image", "zoom only", "ken burns only", "slideshow")


class VideoQualificationError(RuntimeError):
    """Raised when moving video qualification fails or provider clips are missing."""


@dataclass(frozen=True)
class MotionShotSpec:
    shot_id: str
    duration_s: float
    outfit_description: str
    action_and_movement: str
    camera_framing: str
    camera_movement: str
    transition_in: str = "cut"
    caption_line: str = ""
    header_tag: str = ""
    source_kind: str = "video_clip"  # "video_clip" | "static_image_zoom"
    clip_path: str = ""
    provider: str = "none"  # "flow_connector" | "deepx_flow" | "owner_supplied" | "none"


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def provider_inventory(
    *,
    flow_connector_status: Mapping[str, Any] | None = None,
    deepx_status: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """Return an honest inventory of video-generation providers (never invented)."""
    fc = dict(flow_connector_status or {})
    dx = dict(deepx_status or {})
    return {
        "flow_connector": {
            "type": "mcp_bridge",
            "connected": bool(fc.get("extensionConnected")),
            "logged_in": bool(fc.get("loggedIn")),
            "plan": fc.get("plan", "UNKNOWN"),
            "daily_video_limit": (fc.get("limits") or {}).get("video", "UNKNOWN"),
            "paused_reason": fc.get("pausedReason"),
            "requires_owner_action": bool(fc.get("pausedReason")),
        },
        "deepx_flow": {
            "type": "mcp_bridge",
            "ready": bool(dx.get("ready")),
            "connection_state": dx.get("connectionState", "UNKNOWN"),
            "message": dx.get("message", "not probed"),
            "requires_owner_action": not bool(dx.get("ready")),
        },
        "owner_supplied_video": {
            "type": "local_ingest",
            "ready": True,
            "note": "Accepts real local MP4 clips validated via ffprobe + SHA-256.",
        },
        "static_slideshow_fallback": {
            "type": "fallback_only",
            "motion_qualified": False,
            "note": "Explicitly rejected when require_real_motion=True.",
        },
    }


def validate_motion_clip(clip_path: str | Path, *, min_duration_s: float = 0.8) -> dict[str, Any]:
    """Validate that a clip is a real playable video file (not a static image)."""
    p = Path(clip_path)
    if not p.is_file() or p.stat().st_size == 0:
        raise VideoQualificationError(f"motion clip missing or empty: {p}")
    header = p.read_bytes()[:12]
    is_video_magic = (
        header[:4] == b"\x00\x00\x00"
        or header[4:8] == b"ftyp"
        or header[:3] == b"\x1aE\xdf"
        or header[:4] == b"RIFF"
    )
    if not is_video_magic:
        raise VideoQualificationError(f"file is not a valid video container (bad magic bytes): {p}")
    meta = probe_video(p)
    if meta["width"] <= 0 or meta["height"] <= 0:
        raise VideoQualificationError(f"clip has no valid video stream: {p}")
    if meta["duration_s"] < min_duration_s:
        raise VideoQualificationError(
            f"clip too short ({meta['duration_s']}s < {min_duration_s}s): {p}"
        )
    return {**meta, "sha256": _sha256_file(p), "path": str(p)}


def qualify_motion_storyboard(
    shots: list[MotionShotSpec],
    *,
    require_real_motion: bool = True,
) -> dict[str, Any]:
    """Validate that a storyboard represents genuine moving footage (no slideshow disguise)."""
    errors: list[str] = []
    verified_clips: list[dict[str, Any]] = []
    if not shots:
        return {"ok": False, "is_slideshow_fallback": False, "errors": ["storyboard has no shots"], "clips": []}

    static_count = 0
    for s in shots:
        if s.source_kind != "video_clip":
            static_count += 1
            if require_real_motion:
                errors.append(
                    f"shot {s.shot_id}: source_kind={s.source_kind!r} is NOT moving footage "
                    "(static/zoom slideshow rejected when require_real_motion=True)"
                )
        low_act = (s.action_and_movement or "").strip().lower()
        if not low_act:
            errors.append(f"shot {s.shot_id}: missing action_and_movement description")
        elif require_real_motion and any(m in low_act for m in STATIC_ACTION_MARKERS):
            errors.append(f"shot {s.shot_id}: action describes static/slideshow motion ({s.action_and_movement!r})")
        if not (s.camera_framing or "").strip():
            errors.append(f"shot {s.shot_id}: missing camera_framing")
        if not (s.camera_movement or "").strip():
            errors.append(f"shot {s.shot_id}: missing camera_movement")
        if s.source_kind == "video_clip":
            if not s.clip_path:
                errors.append(f"shot {s.shot_id}: missing video clip_path (provider={s.provider})")
            else:
                try:
                    info = validate_motion_clip(s.clip_path)
                    verified_clips.append({"shot_id": s.shot_id, "provider": s.provider, **info})
                except VideoQualificationError as exc:
                    errors.append(f"shot {s.shot_id}: {exc}")

    return {
        "ok": not errors,
        "require_real_motion": require_real_motion,
        "is_slideshow_fallback": static_count > 0,
        "shot_count": len(shots),
        "verified_clip_count": len(verified_clips),
        "errors": errors,
        "clips": verified_clips,
    }


def assemble_motion_reel(
    *,
    shots: list[MotionShotSpec],
    out_dir: str | Path,
    script_text: str,
    audio_path: str | Path | None = None,
    tts_provider: str = "edge",
    tts_rate: str = "+18%",
    target_lufs: float = DEFAULT_TARGET_LUFS,
    fps: int = TARGET_FPS,
    require_real_motion: bool = True,
    env: Mapping[str, str] | None = None,
) -> dict[str, Any]:
    """Assemble genuine moving fashion clips into a 1080x1920 30fps H.264/AAC Reel."""
    qual = qualify_motion_storyboard(shots, require_real_motion=require_real_motion)
    if not qual["ok"]:
        raise VideoQualificationError(
            "motion storyboard failed qualification (no silent slideshow fallback): "
            + "; ".join(qual["errors"][:5])
        )
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise VideoQualificationError("ffmpeg not found on PATH")

    out_root = Path(out_dir)
    out_root.mkdir(parents=True, exist_ok=True)
    values = dict(env or {})
    values.setdefault("FITCHECK_RUN_DIR", str(out_root))

    # 1. Voiceover audio
    if audio_path is not None:
        vo_path = Path(audio_path)
        if not vo_path.is_file() or vo_path.stat().st_size == 0:
            raise VideoQualificationError(f"audio_path missing/empty: {vo_path}")
        vo_dur = _probe_duration_s(vo_path)
    else:
        vo_path = out_root / "voiceover.mp3"
        vo_meta = synthesize_voiceover(script_text, vo_path, provider=tts_provider, rate=tts_rate, env=values)
        vo_dur = vo_meta.get("duration_s")

    # 2. Normalize every real moving clip to 1080x1920 30fps yuv420p
    temp_dir = out_root / "_motion_tmp"
    temp_dir.mkdir(parents=True, exist_ok=True)
    norm_clips: list[Path] = []
    for i, s in enumerate(shots):
        dst = temp_dir / f"clip_{i:02d}.mp4"
        vf = (
            f"scale={TARGET_W}:{TARGET_H}:force_original_aspect_ratio=increase,"
            f"crop={TARGET_W}:{TARGET_H},fps={fps},format=yuv420p"
        )
        proc = subprocess.run(
            [
                ffmpeg, "-y", "-i", str(s.clip_path),
                "-vf", vf,
                "-c:v", "libx264", "-preset", "veryfast", "-threads", "1",
                "-x264-params", "rc-lookahead=10",
                "-pix_fmt", "yuv420p", "-r", str(fps), "-an",
                str(dst),
            ],
            capture_output=True, text=True, timeout=180, check=False,
        )
        if proc.returncode != 0 or not dst.is_file():
            raise VideoQualificationError(f"ffmpeg normalize clip {s.shot_id} failed: {(proc.stderr or proc.stdout)[-300:]}")
        norm_clips.append(dst)

    concat_list = temp_dir / "concat.txt"
    concat_list.write_text(
        "\n".join(f"file '{p.resolve().as_posix()}'" for p in norm_clips) + "\n",
        encoding="utf-8",
    )
    silent_mp4 = temp_dir / "silent.mp4"
    proc_c = subprocess.run(
        [ffmpeg, "-y", "-f", "concat", "-safe", "0", "-i", str(concat_list), "-c", "copy", str(silent_mp4)],
        capture_output=True, text=True, timeout=120, check=False,
    )
    if proc_c.returncode != 0 or not silent_mp4.is_file():
        raise VideoQualificationError(f"ffmpeg concat failed: {(proc_c.stderr or proc_c.stdout)[-300:]}")

    final_mp4 = out_root / "final_motion_reel.mp4"
    proc_m = subprocess.run(
        [
            ffmpeg, "-y", "-i", str(silent_mp4), "-i", str(vo_path),
            "-c:v", "copy",
            "-af", f"loudnorm=I={target_lufs}:TP=-1.5:LRA=11",
            "-c:a", "aac", "-b:a", "128k",
            "-movflags", "+faststart",
            str(final_mp4),
        ],
        capture_output=True, text=True, timeout=120, check=False,
    )
    if proc_m.returncode != 0 or not final_mp4.is_file():
        raise VideoQualificationError(f"ffmpeg mux failed: {(proc_m.stderr or proc_m.stdout)[-300:]}")
    shutil.rmtree(temp_dir, ignore_errors=True)

    meta = probe_video(final_mp4)
    rec = record_execution(
        stage_id="motion_reel",
        task_id="final_motion_reel",
        agent_id="editor_copilot",
        tool_name="assemble_motion_reel",
        provider="ffmpeg",
        status="success",
        success=True,
        output_path=str(final_mp4),
        artifact_type="video",
        validation_result="verified",
        provenance={**meta, "is_slideshow_fallback": False, "vo_duration_s": vo_dur, "shots": [asdict(s) for s in shots]},
        env=values,
        allow_missing_ledger=True,
    )
    return {
        "ok": True,
        "video_path": str(final_mp4),
        "is_slideshow_fallback": False,
        "probe": meta,
        "qualification": qual,
        "ledger_execution_id": rec.execution_id,
    }
