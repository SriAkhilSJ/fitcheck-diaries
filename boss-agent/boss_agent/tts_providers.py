"""Pluggable Hinglish voiceover TTS providers (Phase 2).

Supports:
  * `edge` (default, ₹0 local draft/test): uses installed `edge-tts` CLI with
    Indian voice (`en-IN-PrabhatNeural` or `hi-IN-MadhurNeural`).
  * `elevenlabs` (explicit opt-in only): requires `ELEVENLABS_API_KEY` and
    `FITCHECK_USE_ELEVENLABS_TTS=1` so no paid API call happens silently.

Every synthesis verifies real MP3 magic bytes and records execution in the
Phase 1 tool evidence ledger when a ledger path is configured.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Mapping

from .tool_evidence import record_execution

DEFAULT_EDGE_VOICE = "hi-IN-MadhurNeural"
DEFAULT_ELEVENLABS_VOICE_ID = "pNInz6obpgDQGcFmaJgB"  # Adam (overridable via ELEVENLABS_VOICE_ID)
DEFAULT_ELEVENLABS_MODEL = "eleven_multilingual_v2"


class TTSError(RuntimeError):
    """Raised when voiceover synthesis fails or produces invalid audio."""


def _is_valid_mp3(path: Path) -> bool:
    if not path.is_file() or path.stat().st_size < 128:
        return False
    header = path.read_bytes()[:4]
    return header[:2] in (b"\xff\xfb", b"\xff\xf3", b"\xff\xf2") or header[:3] == b"ID3"


def _probe_duration_s(path: Path) -> float | None:
    ffprobe = shutil.which("ffprobe")
    if not ffprobe:
        return None
    try:
        proc = subprocess.run(
            [
                ffprobe,
                "-v",
                "error",
                "-show_entries",
                "format=duration",
                "-of",
                "default=noprint_wrappers=1:nokey=1",
                str(path),
            ],
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
        if proc.returncode == 0 and proc.stdout.strip():
            return round(float(proc.stdout.strip()), 3)
    except (OSError, ValueError, subprocess.SubprocessError):
        pass
    return None


def _synthesize_edge(
    text: str,
    out_mp3: Path,
    *,
    voice: str = DEFAULT_EDGE_VOICE,
    rate: str = "+8%",
    timeout_s: int = 90,
) -> dict[str, Any]:
    exe = shutil.which("edge-tts")
    if not exe:
        raise TTSError("edge-tts CLI not found on PATH")
    out_mp3.parent.mkdir(parents=True, exist_ok=True)
    cmd = [exe, "--voice", voice, f"--rate={rate}", "--text", text, "--write-media", str(out_mp3)]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout_s, check=False)
    if proc.returncode != 0:
        raise TTSError(f"edge-tts failed (rc={proc.returncode}): {(proc.stderr or proc.stdout)[:300]}")
    if not _is_valid_mp3(out_mp3):
        raise TTSError(f"edge-tts produced missing or invalid MP3: {out_mp3}")
    return {"provider": "edge", "voice": voice, "model": "edge-tts"}


def _synthesize_elevenlabs(
    text: str,
    out_mp3: Path,
    *,
    voice_id: str = "",
    model_id: str = DEFAULT_ELEVENLABS_MODEL,
    env: Mapping[str, str] | None = None,
    timeout_s: int = 60,
) -> dict[str, Any]:
    values = env or {}
    opt_in = str(
        values.get("FITCHECK_USE_ELEVENLABS_TTS")
        or os.environ.get("FITCHECK_USE_ELEVENLABS_TTS")
        or ""
    ).strip().lower()
    if opt_in not in {"1", "true", "yes", "on"}:
        raise TTSError("ElevenLabs TTS requires explicit opt-in (FITCHECK_USE_ELEVENLABS_TTS=1)")
    api_key = str(values.get("ELEVENLABS_API_KEY") or os.environ.get("ELEVENLABS_API_KEY") or "").strip()
    if not api_key:
        raise TTSError("ELEVENLABS_API_KEY is not configured")
    vid = (
        voice_id
        or str(values.get("ELEVENLABS_VOICE_ID") or os.environ.get("ELEVENLABS_VOICE_ID") or "").strip()
        or DEFAULT_ELEVENLABS_VOICE_ID
    )
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{vid}"
    payload = json.dumps({
        "text": text,
        "model_id": model_id,
        "voice_settings": {"stability": 0.45, "similarity_boost": 0.78},
    }).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=payload,
        headers={
            "xi-api-key": api_key,
            "Content-Type": "application/json",
            "Accept": "audio/mpeg",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout_s) as resp:
            audio = resp.read()
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, OSError) as exc:
        raise TTSError(f"ElevenLabs TTS request failed: {type(exc).__name__}: {str(exc)[:250]}") from exc
    out_mp3.parent.mkdir(parents=True, exist_ok=True)
    out_mp3.write_bytes(audio)
    if not _is_valid_mp3(out_mp3):
        raise TTSError(f"ElevenLabs returned invalid MP3 audio: {out_mp3}")
    return {"provider": "elevenlabs", "voice": vid, "model": model_id}


def synthesize_voiceover(
    text: str,
    out_mp3: str | Path,
    *,
    provider: str = "auto",
    voice: str = "",
    rate: str = "+8%",
    stage_id: str = "F_voiceover",
    task_id: str = "vo",
    agent_id: str = "scriptwriter",
    env: Mapping[str, str] | None = None,
) -> dict[str, Any]:
    """Synthesize Hinglish voiceover MP3 and record execution in Phase 1 ledger."""
    clean_text = (text or "").strip()
    if not clean_text:
        raise TTSError("voiceover text must be non-empty")
    out_path = Path(out_mp3)
    values = env or {}
    choice = (provider or "auto").strip().lower()
    if choice == "auto":
        opt_in = str(
            values.get("FITCHECK_USE_ELEVENLABS_TTS")
            or os.environ.get("FITCHECK_USE_ELEVENLABS_TTS")
            or ""
        ).strip().lower()
        has_key = bool(str(values.get("ELEVENLABS_API_KEY") or os.environ.get("ELEVENLABS_API_KEY") or "").strip())
        choice = "elevenlabs" if (opt_in in {"1", "true", "yes", "on"} and has_key) else "edge"

    try:
        if choice == "elevenlabs":
            meta = _synthesize_elevenlabs(clean_text, out_path, voice_id=voice, env=values)
        elif choice == "edge":
            meta = _synthesize_edge(clean_text, out_path, voice=voice or DEFAULT_EDGE_VOICE, rate=rate)
        else:
            raise TTSError(f"unknown TTS provider: {choice!r} (expected auto|edge|elevenlabs)")
    except TTSError as exc:
        record_execution(
            stage_id=stage_id,
            task_id=task_id,
            agent_id=agent_id,
            tool_name="generate_voiceover",
            provider=choice,
            status="failure",
            success=False,
            error=str(exc),
            env=values,
            allow_missing_ledger=True,
        )
        raise

    duration_s = _probe_duration_s(out_path)
    rec = record_execution(
        stage_id=stage_id,
        task_id=task_id,
        agent_id=agent_id,
        tool_name="generate_voiceover",
        provider=meta["provider"],
        model_or_version=meta["model"],
        status="success",
        success=True,
        output_path=str(out_path),
        artifact_type="audio",
        validation_result="verified",
        provenance={"voice": meta["voice"], "duration_s": duration_s},
        env=values,
        allow_missing_ledger=True,
    )
    return {
        "ok": True,
        "provider": meta["provider"],
        "voice": meta["voice"],
        "model": meta["model"],
        "output_path": str(out_path),
        "bytes": out_path.stat().st_size,
        "duration_s": duration_s,
        "ledger_execution_id": rec.execution_id,
    }
