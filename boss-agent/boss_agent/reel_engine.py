"""Real 9:16 Reel production engine (Phase 2).

Assembles lookbook images + Hinglish voiceover (edge-tts local draft or
explicitly opted-in ElevenLabs) + clean SRT subtitles into a real 1080x1920
30fps H.264/AAC MP4 normalized to -14.5 LUFS (matching the 18-Reel
@wearing.diaries loudness range of -15.1 to -14.1 LUFS).

Per owner decision OR-008 (2026-12-24, Option B):
  * Faceless / blank featureless AI character style
  * NO baked-in 'AI concept visuals' banner on the video; Instagram's native
    platform AI content toggle is set at publish time (is_ai_generated=true).

Pure local rendering: NEVER publishes, uploads, sends DMs, or spends money.
Every render is probed with ffprobe and recorded in the Phase 1 evidence ledger.
"""
from __future__ import annotations

import json
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Mapping

from .tool_evidence import record_execution
from .tts_providers import synthesize_voiceover

TARGET_W = 1080
TARGET_H = 1920
TARGET_FPS = 30
DEFAULT_TARGET_LUFS = -14.5


class ReelEngineError(RuntimeError):
    """Raised when rendering or probing a Reel fails."""


@dataclass(frozen=True)
class ReelBeat:
    image_path: str
    duration_s: float
    caption_line: str = ""
    zoom_in: bool = True


def _format_srt_time(seconds: float) -> str:
    ms_total = max(0, int(round(seconds * 1000)))
    hours, rem = divmod(ms_total, 3_600_000)
    minutes, rem = divmod(rem, 60_000)
    secs, ms = divmod(rem, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{ms:03d}"


def write_srt_from_beats(beats: list[ReelBeat], out_srt: Path) -> Path:
    """Write a deterministic SRT file aligned to the beat timings."""
    lines: list[str] = []
    t = 0.0
    idx = 0
    for beat in beats:
        start = t
        end = t + max(0.2, beat.duration_s)
        t = end
        text = (beat.caption_line or "").strip()
        if not text:
            continue
        idx += 1
        lines.append(f"{idx}\n{_format_srt_time(start)} --> {_format_srt_time(end)}\n{text}\n")
    out_srt.parent.mkdir(parents=True, exist_ok=True)
    out_srt.write_text("\n".join(lines).strip() + "\n" if lines else "", encoding="utf-8")
    return out_srt


def probe_video(mp4_path: Path) -> dict[str, Any]:
    """Probe rendered MP4 with ffprobe and return technical stream metadata."""
    ffprobe = shutil.which("ffprobe")
    if not ffprobe:
        raise ReelEngineError("ffprobe not found on PATH")
    proc = subprocess.run(
        [
            ffprobe,
            "-v",
            "error",
            "-print_format",
            "json",
            "-show_streams",
            "-show_format",
            str(mp4_path),
        ],
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )
    if proc.returncode != 0:
        raise ReelEngineError(f"ffprobe failed: {(proc.stderr or proc.stdout)[:300]}")
    data = json.loads(proc.stdout)
    streams = data.get("streams") or []
    vstream = next((s for s in streams if s.get("codec_type") == "video"), None)
    astream = next((s for s in streams if s.get("codec_type") == "audio"), None)
    fmt = data.get("format") or {}
    return {
        "width": int(vstream["width"]) if vstream and "width" in vstream else 0,
        "height": int(vstream["height"]) if vstream and "height" in vstream else 0,
        "video_codec": str(vstream.get("codec_name") or "") if vstream else "",
        "audio_codec": str(astream.get("codec_name") or "") if astream else "",
        "has_audio": astream is not None,
        "duration_s": round(float(fmt.get("duration") or 0.0), 3),
        "bytes": mp4_path.stat().st_size if mp4_path.is_file() else 0,
    }


def render_reel(
    *,
    beats: list[ReelBeat],
    out_dir: str | Path,
    script_text: str,
    audio_path: str | Path | None = None,
    tts_provider: str = "edge",
    tts_voice: str = "",
    target_lufs: float = DEFAULT_TARGET_LUFS,
    fps: int = TARGET_FPS,
    env: Mapping[str, str] | None = None,
) -> dict[str, Any]:
    """Render a real 1080x1920 30fps H.264/AAC MP4 Reel with Ken Burns motion & VO."""
    if not beats:
        raise ReelEngineError("render_reel requires at least one beat")
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise ReelEngineError("ffmpeg not found on PATH")
    for beat in beats:
        p = Path(beat.image_path)
        if not p.is_file() or p.stat().st_size == 0:
            raise ReelEngineError(f"beat image missing/empty: {p}")

    out_root = Path(out_dir)
    out_root.mkdir(parents=True, exist_ok=True)
    values = dict(env or {})
    values.setdefault("FITCHECK_RUN_DIR", str(out_root))

    # 1. Voiceover audio (either supplied or synthesized)
    vo_meta: dict[str, Any]
    if audio_path is not None:
        vo_path = Path(audio_path)
        if not vo_path.is_file() or vo_path.stat().st_size == 0:
            raise ReelEngineError(f"supplied audio_path missing/empty: {vo_path}")
        vo_meta = {"provider": "supplied", "output_path": str(vo_path), "bytes": vo_path.stat().st_size}
    else:
        vo_path = out_root / "voiceover.mp3"
        vo_meta = synthesize_voiceover(
            script_text,
            vo_path,
            provider=tts_provider,
            voice=tts_voice,
            env=values,
        )

    # 2. Subtitles SRT
    srt_path = write_srt_from_beats(beats, out_root / "subtitles.srt")

    # 3. Render each beat to a normalized vertical clip with Ken Burns zoompan
    clip_paths: list[Path] = []
    temp_dir = out_root / "_render_tmp"
    temp_dir.mkdir(parents=True, exist_ok=True)
    for i, beat in enumerate(beats):
        clip = temp_dir / f"beat_{i:02d}.mp4"
        n_frames = max(15, int(round(beat.duration_s * fps)))
        if beat.zoom_in:
            z_expr = "min(zoom+0.0008,1.06)"
        else:
            z_expr = "if(lte(zoom,1.0),1.06,max(1.0,zoom-0.0008))"
        vf = (
            f"scale={TARGET_W}:{TARGET_H}:force_original_aspect_ratio=increase,"
            f"crop={TARGET_W}:{TARGET_H},"
            f"zoompan=z='{z_expr}':d={n_frames}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
            f"s={TARGET_W}x{TARGET_H}:fps={fps},"
            "format=yuv420p"
        )
        cmd = [
            ffmpeg, "-y",
            "-loop", "1",
            "-i", str(beat.image_path),
            "-vf", vf,
            "-frames:v", str(n_frames),
            "-c:v", "libx264",
            "-preset", "veryfast",
            "-pix_fmt", "yuv420p",
            "-r", str(fps),
            "-an",
            str(clip),
        ]
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=180, check=False)
        if proc.returncode != 0 or not clip.is_file():
            raise ReelEngineError(f"ffmpeg beat {i} failed: {(proc.stderr or proc.stdout)[-400:]}")
        clip_paths.append(clip)

    # 4. Concat beats
    concat_list = temp_dir / "concat.txt"
    concat_list.write_text(
        "\n".join(f"file '{p.resolve().as_posix()}'" for p in clip_paths) + "\n",
        encoding="utf-8",
    )
    silent_mp4 = temp_dir / "silent.mp4"
    proc_concat = subprocess.run(
        [
            ffmpeg, "-y",
            "-f", "concat", "-safe", "0",
            "-i", str(concat_list),
            "-c", "copy",
            str(silent_mp4),
        ],
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    if proc_concat.returncode != 0 or not silent_mp4.is_file():
        raise ReelEngineError(f"ffmpeg concat failed: {(proc_concat.stderr or proc_concat.stdout)[-400:]}")

    # 5. Mux video + loudness-normalized voiceover audio (-14.5 LUFS, AAC 128k)
    final_mp4 = out_root / "final_reel.mp4"
    proc_mux = subprocess.run(
        [
            ffmpeg, "-y",
            "-i", str(silent_mp4),
            "-i", str(vo_path),
            "-c:v", "copy",
            "-af", f"loudnorm=I={target_lufs}:TP=-1.5:LRA=11",
            "-c:a", "aac",
            "-b:a", "128k",
            "-shortest",
            "-movflags", "+faststart",
            str(final_mp4),
        ],
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    if proc_mux.returncode != 0 or not final_mp4.is_file():
        raise ReelEngineError(f"ffmpeg mux failed: {(proc_mux.stderr or proc_mux.stdout)[-400:]}")

    # Clean up intermediate clips
    shutil.rmtree(temp_dir, ignore_errors=True)

    # 6. Probe & verify
    meta = probe_video(final_mp4)
    if meta["width"] != TARGET_W or meta["height"] != TARGET_H:
        raise ReelEngineError(f"rendered video wrong dimensions: {meta['width']}x{meta['height']}")
    if not meta["has_audio"]:
        raise ReelEngineError("rendered video missing audio stream")

    # 7. Record in Phase 1 tool evidence ledger
    rec = record_execution(
        stage_id="render_reel",
        task_id="final_reel",
        agent_id="editor_copilot",
        tool_name="render_reel",
        provider="ffmpeg",
        status="success",
        success=True,
        output_path=str(final_mp4),
        artifact_type="video",
        validation_result="verified",
        provenance={**meta, "ai_label_policy": "platform_toggle_only", "target_lufs": target_lufs},
        env=values,
        allow_missing_ledger=True,
    )
    return {
        "ok": True,
        "video_path": str(final_mp4),
        "voiceover_path": str(vo_path),
        "srt_path": str(srt_path),
        "voiceover": vo_meta,
        "probe": meta,
        "ai_label_policy": "platform_toggle_only",
        "is_ai_generated": True,
        "ledger_execution_id": rec.execution_id,
    }
