"""Real 9:16 Reel production engine (Phase 2).

Assembles lookbook images + Hinglish voiceover (edge-tts local draft or
explicitly opted-in ElevenLabs) + burned-in editorial typography (via PIL,
cross-platform across Windows & Linux CI) + SRT subtitles into a real
1080x1920 30fps H.264/AAC MP4 normalized to -14.5 LUFS (matching the 18-Reel
@wearing.diaries loudness range of -15.1 to -14.1 LUFS).

Key fixes from benchmark-p2-20261224:
  * Auto-syncs beat durations proportionally to actual probed VO duration
    so final rules and CTAs are NEVER truncated by `-shortest`.
  * Burns clean, mobile-readable rule header & Hinglish caption bar onto
    frames in the safe zone (NO baked-in 'AI concept visuals' banner per
    owner decision OR-008 Option B; platform toggle is set at publish time).
  * Provides `inspect_rendered_reel()` to detect technical & duration defects.

Pure local rendering: NEVER publishes, uploads, sends DMs, or spends money.
Every render is probed with ffprobe and recorded in the Phase 1 evidence ledger.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import textwrap
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Mapping

from .tool_evidence import record_execution
from .tts_providers import _probe_duration_s, synthesize_voiceover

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
    header_tag: str = ""
    zoom_in: bool = True


def _format_srt_time(seconds: float) -> str:
    ms_total = max(0, int(round(seconds * 1000)))
    hours, rem = divmod(ms_total, 3_600_000)
    minutes, rem = divmod(rem, 60_000)
    secs, ms = divmod(rem, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{ms:03d}"


def scale_beats_to_duration(beats: list[ReelBeat], target_duration_s: float) -> list[ReelBeat]:
    """Proportionally scale beat durations to match the actual voiceover length."""
    if not beats or target_duration_s <= 0:
        return list(beats)
    raw_total = sum(max(0.5, b.duration_s) for b in beats)
    if raw_total <= 0:
        return list(beats)
    ratio = target_duration_s / raw_total
    scaled: list[ReelBeat] = []
    acc = 0.0
    for i, b in enumerate(beats):
        if i == len(beats) - 1:
            dur = max(1.0, round(target_duration_s - acc, 3))
        else:
            dur = max(1.0, round(max(0.5, b.duration_s) * ratio, 3))
            acc += dur
        scaled.append(
            ReelBeat(
                image_path=b.image_path,
                duration_s=dur,
                caption_line=b.caption_line,
                header_tag=b.header_tag,
                zoom_in=b.zoom_in,
            )
        )
    return scaled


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


def _load_font(size: int, *, bold: bool = False):
    from PIL import ImageFont

    candidates = (
        [
            r"C:\Windows\Fonts\segoeuib.ttf",
            r"C:\Windows\Fonts\arialbd.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        ]
        if bold
        else [
            r"C:\Windows\Fonts\segoeui.ttf",
            r"C:\Windows\Fonts\arial.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        ]
    )
    for path in candidates:
        if Path(path).is_file():
            try:
                return ImageFont.truetype(path, size=size)
            except OSError:
                continue
    return ImageFont.load_default()


def compose_editorial_frame(beat: ReelBeat, out_path: Path) -> Path:
    """Render a 1080x1920 vertical frame with clean header tag & caption bar (no AI banner)."""
    from PIL import Image, ImageDraw, ImageOps

    img = Image.open(beat.image_path).convert("RGB")
    img = ImageOps.fit(img, (TARGET_W, TARGET_H), method=Image.Resampling.LANCZOS)
    overlay = Image.new("RGBA", (TARGET_W, TARGET_H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    # Top header pill (rule number / hook tag) — safe zone upper-center
    header = (beat.header_tag or "").strip()
    if header:
        font_h = _load_font(44, bold=True)
        bbox = draw.textbbox((0, 0), header, font=font_h)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        pad_x, pad_y = 36, 18
        x0 = (TARGET_W - tw) // 2 - pad_x
        y0 = 130
        draw.rounded_rectangle(
            [x0, y0, x0 + tw + 2 * pad_x, y0 + th + 2 * pad_y],
            radius=28,
            fill=(18, 17, 18, 220),
        )
        draw.text((x0 + pad_x, y0 + pad_y - 4), header, font=font_h, fill=(245, 239, 225, 255))

    # Clean caption bar positioned in readable lower-middle safe zone (above IG bottom UI)
    caption = (beat.caption_line or "").strip()
    if caption:
        font_c = _load_font(46, bold=True)
        wrapped = textwrap.wrap(caption, width=28)[:3]
        line_h = 58
        total_h = len(wrapped) * line_h
        box_y0 = 1420 - total_h // 2
        pad_x, pad_y = 40, 26
        max_w = 0
        for ln in wrapped:
            bb = draw.textbbox((0, 0), ln, font=font_c)
            max_w = max(max_w, bb[2] - bb[0])
        bx0 = max(48, (TARGET_W - max_w) // 2 - pad_x)
        bx1 = min(TARGET_W - 48, bx0 + max_w + 2 * pad_x)
        draw.rounded_rectangle(
            [bx0, box_y0 - pad_y, bx1, box_y0 + total_h + pad_y],
            radius=26,
            fill=(18, 17, 18, 205),
        )
        y = box_y0
        for ln in wrapped:
            bb = draw.textbbox((0, 0), ln, font=font_c)
            lw = bb[2] - bb[0]
            draw.text(((TARGET_W - lw) // 2, y), ln, font=font_c, fill=(255, 252, 246, 255))
            y += line_h

    composed = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    composed.save(out_path, format="PNG")
    return out_path


def probe_video(mp4_path: Path) -> dict[str, Any]:
    """Probe rendered MP4 with ffprobe and return technical stream metadata."""
    ffprobe = shutil.which("ffprobe")
    if not ffprobe:
        raise ReelEngineError("ffprobe not found on PATH")
    proc = subprocess.run(
        [
            ffprobe, "-v", "error", "-print_format", "json",
            "-show_streams", "-show_format", str(mp4_path),
        ],
        capture_output=True, text=True, timeout=30, check=False,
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


def inspect_rendered_reel(
    mp4_path: str | Path,
    *,
    expected_vo_duration_s: float | None = None,
    max_duration_drift_s: float = 1.5,
) -> dict[str, Any]:
    """Self-critique inspection of a rendered Reel to catch technical & truncation defects."""
    p = Path(mp4_path)
    defects: list[str] = []
    if not p.is_file() or p.stat().st_size == 0:
        return {"ok": False, "defects": [f"video file missing/empty: {p}"], "probe": {}}
    meta = probe_video(p)
    if meta["width"] != TARGET_W or meta["height"] != TARGET_H:
        defects.append(f"wrong dimensions: {meta['width']}x{meta['height']} (expected {TARGET_W}x{TARGET_H})")
    if meta["video_codec"] != "h264":
        defects.append(f"unexpected video codec: {meta['video_codec']!r} (expected 'h264')")
    if not meta["has_audio"]:
        defects.append("missing audio stream")
    if meta["duration_s"] <= 0:
        defects.append("duration is zero")
    if expected_vo_duration_s is not None and expected_vo_duration_s > 0:
        drift = abs(meta["duration_s"] - expected_vo_duration_s)
        if drift > max_duration_drift_s:
            defects.append(
                f"VO/video duration mismatch: video={meta['duration_s']}s vs vo={expected_vo_duration_s}s "
                f"(drift={drift:.2f}s > {max_duration_drift_s}s; possible truncation)"
            )
    return {"ok": not defects, "defects": defects, "probe": meta}


def render_reel(
    *,
    beats: list[ReelBeat],
    out_dir: str | Path,
    script_text: str,
    audio_path: str | Path | None = None,
    tts_provider: str = "edge",
    tts_voice: str = "",
    tts_rate: str = "+18%",
    target_lufs: float = DEFAULT_TARGET_LUFS,
    fps: int = TARGET_FPS,
    sync_to_vo: bool = True,
    burn_captions: bool = True,
    env: Mapping[str, str] | None = None,
) -> dict[str, Any]:
    """Render a real 1080x1920 30fps H.264/AAC MP4 Reel synced to full VO duration."""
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
    if audio_path is not None:
        vo_path = Path(audio_path)
        if not vo_path.is_file() or vo_path.stat().st_size == 0:
            raise ReelEngineError(f"supplied audio_path missing/empty: {vo_path}")
        vo_dur = _probe_duration_s(vo_path)
        vo_meta: dict[str, Any] = {
            "provider": "supplied",
            "output_path": str(vo_path),
            "bytes": vo_path.stat().st_size,
            "duration_s": vo_dur,
        }
    else:
        vo_path = out_root / "voiceover.mp3"
        vo_meta = synthesize_voiceover(
            script_text,
            vo_path,
            provider=tts_provider,
            voice=tts_voice,
            rate=tts_rate,
            env=values,
        )
        vo_dur = vo_meta.get("duration_s")

    # 2. Auto-sync beat durations to actual VO duration (prevents truncation!)
    active_beats = scale_beats_to_duration(beats, float(vo_dur)) if (sync_to_vo and vo_dur) else list(beats)

    # 3. Subtitles SRT (synced to active_beats)
    srt_path = write_srt_from_beats(active_beats, out_root / "subtitles.srt")

    # 4. Compose frames (optional burned-in editorial typography) & render clips
    clip_paths: list[Path] = []
    temp_dir = out_root / "_render_tmp"
    temp_dir.mkdir(parents=True, exist_ok=True)
    for i, beat in enumerate(active_beats):
        frame_src = Path(beat.image_path)
        if burn_captions and (beat.caption_line.strip() or beat.header_tag.strip()):
            frame_src = compose_editorial_frame(beat, temp_dir / f"frame_{i:02d}.png")
        clip = temp_dir / f"beat_{i:02d}.mp4"
        n_frames = max(15, int(round(beat.duration_s * fps)))
        z_expr = "min(zoom+0.0005,1.06)" if beat.zoom_in else "if(lte(zoom,1.0),1.06,max(1.0,zoom-0.0005))"
        vf = (
            f"scale={TARGET_W}:{TARGET_H}:force_original_aspect_ratio=increase,"
            f"crop={TARGET_W}:{TARGET_H},"
            f"zoompan=z='{z_expr}':d={n_frames}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
            f"s={TARGET_W}x{TARGET_H}:fps={fps},"
            "format=yuv420p"
        )
        proc = subprocess.run(
            [
                ffmpeg, "-y", "-loop", "1", "-i", str(frame_src),
                "-vf", vf, "-frames:v", str(n_frames),
                "-c:v", "libx264", "-preset", "veryfast", "-threads", "1",
                "-x264-params", "rc-lookahead=10",
                "-pix_fmt", "yuv420p", "-r", str(fps), "-an", str(clip),
            ],
            capture_output=True, text=True, timeout=180, check=False,
        )
        if proc.returncode != 0 or not clip.is_file():
            raise ReelEngineError(f"ffmpeg beat {i} failed: {(proc.stderr or proc.stdout)[-400:]}")
        clip_paths.append(clip)

    # 5. Concat beats
    concat_list = temp_dir / "concat.txt"
    concat_list.write_text(
        "\n".join(f"file '{p.resolve().as_posix()}'" for p in clip_paths) + "\n",
        encoding="utf-8",
    )
    silent_mp4 = temp_dir / "silent.mp4"
    proc_concat = subprocess.run(
        [ffmpeg, "-y", "-f", "concat", "-safe", "0", "-i", str(concat_list), "-c", "copy", str(silent_mp4)],
        capture_output=True, text=True, timeout=120, check=False,
    )
    if proc_concat.returncode != 0 or not silent_mp4.is_file():
        raise ReelEngineError(f"ffmpeg concat failed: {(proc_concat.stderr or proc_concat.stdout)[-400:]}")

    # 6. Mux video + loudness-normalized voiceover audio (-14.5 LUFS, AAC 128k)
    final_mp4 = out_root / "final_reel.mp4"
    proc_mux = subprocess.run(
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
    if proc_mux.returncode != 0 or not final_mp4.is_file():
        raise ReelEngineError(f"ffmpeg mux failed: {(proc_mux.stderr or proc_mux.stdout)[-400:]}")

    shutil.rmtree(temp_dir, ignore_errors=True)

    # 7. Self-critique inspection (catches VO truncation, bad codec, wrong resolution)
    inspection = inspect_rendered_reel(final_mp4, expected_vo_duration_s=vo_dur if sync_to_vo else None)
    if not inspection["ok"]:
        raise ReelEngineError(f"rendered Reel failed inspection: {'; '.join(inspection['defects'])}")
    meta = inspection["probe"]

    # 8. Record in Phase 1 tool evidence ledger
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
        provenance={
            **meta,
            "ai_label_policy": "platform_toggle_only",
            "target_lufs": target_lufs,
            "synced_to_vo": sync_to_vo,
            "burned_captions": burn_captions,
            "vo_duration_s": vo_dur,
        },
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
        "inspection": inspection,
        "beat_durations_s": [b.duration_s for b in active_beats],
        "ai_label_policy": "platform_toggle_only",
        "is_ai_generated": True,
        "ledger_execution_id": rec.execution_id,
    }
