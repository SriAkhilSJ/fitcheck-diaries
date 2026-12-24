"""Pluggable audio transcription providers for Reel research.

Providers
---------
* ``local``      — free/local transcription through the installed WatchReel CLI
                   (faster-whisper). No cloud calls, no billing.
* ``elevenlabs`` — optional ElevenLabs Scribe Speech-to-Text REST API
                   (``POST /v1/speech-to-text``). Requires an explicit opt-in
                   (``ELEVENLABS_STT_ENABLED=true``) AND ``ELEVENLABS_API_KEY``.
* ``compare``    — run local + ElevenLabs (only when explicitly enabled) and
                   return both transcripts + a comparison report.
* ``auto``       — prefer local; use ElevenLabs only if local fails AND it was
                   explicitly enabled with credentials. Never switches to a
                   paid provider silently.

Design rules
------------
* ``AUDIO_PROVIDER`` defaults to ``local``; the default path never spends money.
* No API key is ever logged or placed in an exception message.
* No automatic billing/upgrade; quota/rate-limit errors are surfaced as
  ``ProviderQuotaError`` and never retried automatically.
* Only ``urllib`` + stdlib are used, so offline tests need no extra packages.

Official docs consulted (2026-12-24):
  https://elevenlabs.io/docs/api-reference/speech-to-text/convert
  https://elevenlabs.io/docs/overview/capabilities/speech-to-text
  https://elevenlabs.io/pricing/api
"""

from __future__ import annotations

import difflib
import json
import mimetypes
import os
import re
import shutil
import subprocess
import tempfile
import uuid
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Callable

from .env import load_env

ROOT = Path(__file__).resolve().parents[1]
PROVIDERS = ("local", "elevenlabs", "compare", "auto")
DEFAULT_ELEVENLABS_BASE = "https://api.elevenlabs.io"
DEFAULT_ELEVENLABS_MODEL = "scribe_v2"  # official API examples use scribe_v2; override with ELEVENLABS_STT_MODEL
DEFAULT_LOCAL_MODEL = "base"
MAX_UPLOAD_BYTES = 5_000_000_000  # ElevenLabs documented maximum: 5 GB
LOCAL_UNCERTAIN_PROB = 0.55
ELEVENLABS_UNCERTAIN_LOGPROB = -1.0


class AudioProviderError(RuntimeError):
    """Base class for transcript provider failures."""


class ProviderUnavailableError(AudioProviderError):
    """The provider cannot run here (binary/module missing)."""


class ProviderConfigurationError(AudioProviderError):
    """Explicit provider request without valid opt-in / credentials."""


class ProviderQuotaError(AudioProviderError):
    """Provider quota / rate limit / billing-required error (no retry, no upgrade)."""


class ProviderRequestError(AudioProviderError):
    """Provider returned an error or invalid response."""


# --------------------------------------------------------------------------- helpers
def _env(env: dict[str, str] | None) -> dict[str, str]:
    return dict(env) if env is not None else load_env()


def _truthy(value: Any) -> bool:
    return str(value or "").strip().lower() in {"1", "true", "yes", "on"}


def _redact(text: str, secret: str) -> str:
    s = str(text or "")
    if secret:
        s = s.replace(secret, "[REDACTED]")
    return s[:500]


def audio_config(env: dict[str, str] | None = None) -> dict[str, Any]:
    """Resolve non-secret audio provider configuration for status/diagnostics."""
    values = _env(env)
    mode = str(values.get("AUDIO_PROVIDER") or "local").strip().lower()
    if mode not in PROVIDERS:
        raise ProviderConfigurationError(
            f"unknown AUDIO_PROVIDER '{mode}' — expected one of {', '.join(PROVIDERS)}"
        )
    key = str(values.get("ELEVENLABS_API_KEY") or "").strip()
    enabled = _truthy(values.get("ELEVENLABS_STT_ENABLED", "false"))
    base = str(values.get("ELEVENLABS_API_BASE") or DEFAULT_ELEVENLABS_BASE).strip().rstrip("/")
    if not base.startswith("https://"):
        raise ProviderConfigurationError("ELEVENLABS_API_BASE must be an https:// URL")
    return {
        "mode": mode,
        "elevenlabs_enabled": enabled,
        "elevenlabs_key_present": bool(key),
        "elevenlabs_base": base,
        "elevenlabs_model": str(values.get("ELEVENLABS_STT_MODEL") or DEFAULT_ELEVENLABS_MODEL).strip(),
        "local_model": str(values.get("LOCAL_WHISPER_MODEL") or DEFAULT_LOCAL_MODEL).strip(),
        "paid_calls_possible": bool(enabled and key and mode in {"elevenlabs", "compare", "auto"}),
    }


def validate_media_path(audio_path: str | Path, *, root: str | Path | None = None) -> Path:
    """Validate an audio/video path safely (no traversal, file exists, size limits)."""
    raw = str(audio_path or "").strip()
    if not raw or "\x00" in raw:
        raise ProviderRequestError("audio file path is required")
    p = Path(raw).expanduser()
    if not p.is_absolute():
        p = (Path(root) if root else Path.cwd()) / p
    p = p.resolve()
    if root is not None:
        r = Path(root).resolve()
        if p != r and r not in p.parents:
            raise ProviderConfigurationError("audio path must stay inside the allowed root")
    if not p.is_file():
        raise ProviderRequestError(f"audio file not found: {p.name}")
    size = p.stat().st_size
    if size <= 0:
        raise ProviderRequestError("audio file is empty")
    if size > MAX_UPLOAD_BYTES:
        raise ProviderRequestError(f"audio file exceeds {MAX_UPLOAD_BYTES} byte limit")
    return p


def _default_runner(cmd: list[str], *, timeout: int, env: dict[str, str] | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(
        cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
        timeout=timeout, env=env, shell=False,
    )


def _segments_from_words(words: list[dict[str, Any]], *, gap_s: float = 0.8) -> list[dict[str, Any]]:
    """Group word-level timestamps into timestamped speech segments."""
    segments: list[dict[str, Any]] = []
    cur: list[dict[str, Any]] = []
    for w in sorted(words, key=lambda x: (x.get("start") is None, x.get("start") or 0.0)):
        if w.get("type") not in (None, "word"):
            continue
        text = str(w.get("text") or "")
        if not text.strip():
            continue
        start = w.get("start")
        end = w.get("end")
        if start is None:
            continue
        if cur:
            prev = cur[-1]
            gap = float(start) - float(prev.get("end") if prev.get("end") is not None else prev.get("start") or 0.0)
            speaker_changed = w.get("speaker_id") and prev.get("speaker_id") and w.get("speaker_id") != prev.get("speaker_id")
            if gap > gap_s or speaker_changed:
                segments.append(_close_segment(cur))
                cur = []
        cur.append(w)
        if text.rstrip().endswith((".", "!", "?", "।")):
            segments.append(_close_segment(cur))
            cur = []
    if cur:
        segments.append(_close_segment(cur))
    return [s for s in segments if s["text"]]


def _close_segment(words: list[dict[str, Any]]) -> dict[str, Any]:
    text = "".join(str(w.get("text") or "") for w in words).strip()
    starts = [float(w["start"]) for w in words if w.get("start") is not None]
    ends = [float(w["end"]) for w in words if w.get("end") is not None]
    speaker_ids = [w.get("speaker_id") for w in words if w.get("speaker_id")]
    return {
        "start": min(starts) if starts else 0.0,
        "end": max(ends) if ends else min(starts) if starts else 0.0,
        "text": text,
        "speaker": speaker_ids[0] if speaker_ids else None,
    }


def result_to_srt(result: dict[str, Any]) -> str:
    """Render normalized provider result as SRT subtitles (empty when no speech)."""
    base = result.get("local") if result.get("provider") == "compare" else result
    segments = (base or {}).get("segments") or []

    def ts(sec: float) -> str:
        sec = max(0.0, float(sec))
        h = int(sec // 3600)
        m = int((sec % 3600) // 60)
        s = sec % 60
        ms = int(round((s - int(s)) * 1000))
        return f"{h:02d}:{m:02d}:{int(s):02d},{min(ms, 999):03d}"

    lines: list[str] = []
    n = 0
    for seg in segments:
        text = str(seg.get("text") or "").strip()
        if not text:
            continue
        n += 1
        lines += [str(n), f"{ts(seg.get('start', 0))} --> {ts(seg.get('end', 0))}", text, ""]
    return "\n".join(lines).strip() + ("\n" if lines else "")


def save_transcript(result: dict[str, Any], out_path: str | Path, *, root: str | Path | None = None) -> dict[str, Any]:
    """Persist normalized transcript JSON (+ SRT) safely within ``root`` if given."""
    path = Path(str(out_path))
    if not path.is_absolute():
        path = (Path(root) if root else Path.cwd()) / path
    path = path.resolve()
    if root is not None:
        r = Path(root).resolve()
        if path != r and r not in path.parents:
            raise ProviderConfigurationError("transcript output must stay inside the allowed root")
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "schema": "fitcheck_transcript_v1",
        "saved_at": __import__("datetime").datetime.now(__import__("datetime").timezone.utc).isoformat(timespec="seconds"),
        "result": result,
    }
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    srt_path = path.with_suffix(".srt")
    srt = result_to_srt(result)
    if srt:
        srt_path.write_text(srt, encoding="utf-8")
    return {"json": str(path), "srt": str(srt_path) if srt else None}


def extract_audio(
    video_path: str | Path,
    out_path: str | Path,
    *,
    ffmpeg_bin: str = "ffmpeg",
    timeout: int = 120,
    runner: Callable[..., Any] | None = None,
    root: str | Path | None = None,
) -> dict[str, Any]:
    """Extract mono 16 kHz WAV from a local video/audio file using ffmpeg."""
    src = validate_media_path(video_path, root=root)
    out = Path(str(out_path))
    if not out.is_absolute():
        out = (Path(root) if root else Path.cwd()) / out
    out = out.resolve()
    if root is not None:
        r = Path(root).resolve()
        if out != r and r not in out.parents:
            raise ProviderConfigurationError("extracted audio path must stay inside the allowed root")
    out.parent.mkdir(parents=True, exist_ok=True)
    exe = shutil.which(ffmpeg_bin) or ffmpeg_bin
    cmd = [exe, "-y", "-i", str(src), "-vn", "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le", str(out)]
    run = runner or _default_runner
    try:
        proc = run(cmd, timeout=timeout)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise ProviderUnavailableError(f"ffmpeg could not run: {type(exc).__name__}") from exc
    rc = getattr(proc, "returncode", 1)
    if rc != 0:
        err = (getattr(proc, "stderr", "") or "").strip().splitlines()
        raise ProviderRequestError(f"audio extraction failed (exit {rc}): {(err[-1] if err else '')[:200]}")
    if not out.is_file() or out.stat().st_size <= 0:
        raise ProviderRequestError("audio extraction produced no output file")
    return {"ok": True, "audio_path": str(out), "bytes": out.stat().st_size}


# --------------------------------------------------------------------------- providers
class AudioTranscriptionProvider:
    """Provider interface: return a normalized transcript dict."""

    name = "base"

    def available(self, env: dict[str, str] | None = None) -> bool:  # pragma: no cover - interface
        raise NotImplementedError

    def transcribe(self, audio_path: str | Path, **kwargs: Any) -> dict[str, Any]:  # pragma: no cover
        raise NotImplementedError


class LocalWhisperProvider(AudioTranscriptionProvider):
    """Free local transcription via the installed WatchReel CLI (faster-whisper)."""

    name = "local-whisper"

    def __init__(self, *, runner: Callable[..., Any] | None = None, watchreel_bin: str | None = None) -> None:
        self._runner = runner
        self._watchreel_bin = watchreel_bin

    def _binary(self, env: dict[str, str]) -> str | None:
        if self._watchreel_bin:
            return self._watchreel_bin
        cand = str(env.get("WATCHREEL_BIN") or "").strip()
        if cand:
            return cand
        found = shutil.which("watchreel")
        if found:
            return found
        default = Path.home() / ".local" / "bin" / ("watchreel.exe" if os.name == "nt" else "watchreel")
        return str(default) if default.is_file() else None

    def available(self, env: dict[str, str] | None = None) -> bool:
        values = _env(env)
        b = self._binary(values)
        return bool(b and (Path(b).is_file() or shutil.which(b)))

    def transcribe(
        self,
        audio_path: str | Path,
        *,
        env: dict[str, str] | None = None,
        language: str | None = None,
        model: str | None = None,
        timeout: int = 600,
        root: str | Path | None = None,
        **_ignored: Any,
    ) -> dict[str, Any]:
        values = _env(env)
        path = validate_media_path(audio_path, root=root)
        binary = self._binary(values)
        if not binary:
            raise ProviderUnavailableError(
                "local transcription unavailable: watchreel CLI not found (set WATCHREEL_BIN or install watchreel)"
            )
        mdl = (model or values.get("LOCAL_WHISPER_MODEL") or DEFAULT_LOCAL_MODEL).strip()
        with tempfile.TemporaryDirectory(prefix="fc_audio_") as tmp:
            out_dir = Path(tmp) / "report"
            cmd = [binary, str(path), "--transcript-only", "--format", "json", "--model", mdl, "--out", str(out_dir)]
            run = self._runner or _default_runner
            try:
                proc = run(cmd, timeout=timeout)
            except subprocess.TimeoutExpired as exc:
                raise ProviderUnavailableError("local transcription timed out") from exc
            except OSError as exc:
                raise ProviderUnavailableError(f"local transcription command failed to start: {type(exc).__name__}") from exc
            rc = getattr(proc, "returncode", 1)
            if rc != 0:
                tail = (getattr(proc, "stderr", "") or "").strip().splitlines()
                raise ProviderRequestError(f"watchreel transcription failed (exit {rc}): {(tail[-1] if tail else '')[:200]}")
            report_path = out_dir / "report.json"
            if not report_path.is_file():
                raise ProviderRequestError("watchreel transcription produced no report.json")
            try:
                report = json.loads(report_path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError) as exc:
                raise ProviderRequestError("watchreel report.json is unreadable") from exc
        tr = report.get("transcript") or {}
        segments: list[dict[str, Any]] = []
        all_words: list[dict[str, Any]] = []
        uncertain: list[dict[str, Any]] = []
        for seg in tr.get("segments") or []:
            text = str(seg.get("text") or "").strip()
            words = []
            for w in seg.get("words") or []:
                ww = {
                    "text": w.get("text"),
                    "start": w.get("start"),
                    "end": w.get("end"),
                    "probability": w.get("probability"),
                    "type": "word",
                }
                words.append(ww)
                all_words.append(ww)
                if isinstance(w.get("probability"), (int, float)) and float(w["probability"]) < float(
                    values.get("LOCAL_UNCERTAIN_PROB", LOCAL_UNCERTAIN_PROB)
                ):
                    uncertain.append({"start": w.get("start"), "end": w.get("end"), "text": w.get("text"), "reason": "low_word_probability"})
            if seg.get("suspect"):
                uncertain.append({"start": seg.get("start"), "end": seg.get("end"), "text": text[:120], "reason": "watchreel_suspect"})
            segments.append(
                {
                    "start": float(seg.get("start") or 0.0),
                    "end": float(seg.get("end") or 0.0),
                    "text": text,
                    "speaker": seg.get("speaker"),
                    "suspect": bool(seg.get("suspect")),
                    "confidence": seg.get("text_confidence", seg.get("confidence")),
                    "words": words,
                }
            )
        text = " ".join(s["text"] for s in segments if s["text"]).strip()
        warnings: list[str] = list(report.get("warnings") or [])
        if any(s.get("suspect") for s in segments):
            warnings.append("one or more segments flagged suspect by WatchReel — do not quote as speech")
        duration = (report.get("metadata") or {}).get("duration")
        return {
            "provider": self.name,
            "model": tr.get("model") or mdl,
            "device": tr.get("device"),
            "language": tr.get("language") or (language if language else None),
            "language_probability": tr.get("language_probability"),
            "text": text,
            "has_speech": bool(segments),
            "segments": segments,
            "words": all_words,
            "audio_events": [],
            "uncertain": uncertain,
            "warnings": warnings,
            "duration_s": duration,
            "transcript_source": tr.get("source") or "watchreel_local_asr",
            "billing": {
                "provider": self.name,
                "may_charge": False,
                "note": "Local WatchReel/faster-whisper inference on CPU/GPU — no cloud API, no per-request charge (model download may use network once).",
            },
        }


class ElevenLabsScribeProvider(AudioTranscriptionProvider):
    """Optional ElevenLabs Scribe Speech-to-Text provider (explicit opt-in + API key)."""

    name = "elevenlabs-scribe"

    def __init__(self, *, opener: Callable[..., Any] | None = None) -> None:
        self._opener = opener or urllib.request.urlopen

    def available(self, env: dict[str, str] | None = None) -> bool:
        values = _env(env)
        return _truthy(values.get("ELEVENLABS_STT_ENABLED", "false")) and bool(str(values.get("ELEVENLABS_API_KEY") or "").strip())

    def _require_enabled(self, values: dict[str, str]) -> str:
        if not _truthy(values.get("ELEVENLABS_STT_ENABLED", "false")):
            raise ProviderConfigurationError(
                "ElevenLabs STT is disabled: set ELEVENLABS_STT_ENABLED=true and ELEVENLABS_API_KEY in boss-agent/.env to opt in"
            )
        key = str(values.get("ELEVENLABS_API_KEY") or "").strip()
        if not key:
            raise ProviderConfigurationError("ELEVENLABS_API_KEY is not configured (keep it in boss-agent/.env, never in git)")
        return key

    @staticmethod
    def _multipart(fields: dict[str, str], file_path: Path) -> tuple[bytes, str]:
        boundary = "----FitCheckBoundary" + uuid.uuid4().hex
        chunks: list[bytes] = []
        for k, v in fields.items():
            if v is None or v == "":
                continue
            chunks.append(f"--{boundary}\r\n".encode())
            chunks.append(f'Content-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode("utf-8"))
        safe_name = re.sub(r"[^A-Za-z0-9._-]+", "_", file_path.name) or "audio.bin"
        mime = mimetypes.guess_type(safe_name)[0] or "application/octet-stream"
        chunks.append(f"--{boundary}\r\n".encode())
        chunks.append(f'Content-Disposition: form-data; name="file"; filename="{safe_name}"\r\nContent-Type: {mime}\r\n\r\n'.encode())
        chunks.append(file_path.read_bytes())
        chunks.append(f"\r\n--{boundary}--\r\n".encode())
        return b"".join(chunks), boundary

    def transcribe(
        self,
        audio_path: str | Path,
        *,
        env: dict[str, str] | None = None,
        language: str | None = None,
        diarize: bool = True,
        num_speakers: int | None = None,
        model: str | None = None,
        timeout: int = 300,
        root: str | Path | None = None,
        **_ignored: Any,
    ) -> dict[str, Any]:
        values = _env(env)
        key = self._require_enabled(values)
        path = validate_media_path(audio_path, root=root)
        cfg = audio_config(values)
        base = cfg["elevenlabs_base"]
        mdl = (model or cfg["elevenlabs_model"] or DEFAULT_ELEVENLABS_MODEL).strip()
        fields: dict[str, str] = {
            "model_id": mdl,
            "timestamps_granularity": "word",
            "tag_audio_events": "true",
            "diarize": "true" if diarize else "false",
        }
        if language:
            fields["language_code"] = str(language)
        if num_speakers:
            fields["num_speakers"] = str(max(1, min(32, int(num_speakers))))
        # Optional Scribe v3 secondary language hints (e.g. Hinglish: "en,hi").
        sec = str(values.get("ELEVENLABS_SECONDARY_LANGUAGES") or "").strip()
        if sec:
            fields["secondary_language_codes"] = sec
        body, boundary = self._multipart(fields, path)
        url = f"{base}/v1/speech-to-text"
        req = urllib.request.Request(
            url,
            data=body,
            headers={
                "xi-api-key": key,
                "Content-Type": f"multipart/form-data; boundary={boundary}",
                "Accept": "application/json",
            },
            method="POST",
        )
        try:
            with self._opener(req, timeout=timeout) as resp:
                status = getattr(resp, "status", 200)
                raw = resp.read()
        except urllib.error.HTTPError as exc:
            detail = ""
            try:
                detail = exc.read().decode("utf-8", errors="replace")
            except Exception:  # noqa: BLE001
                pass
            msg = _redact(detail, key)
            low = msg.lower()
            if exc.code == 429 or (exc.code in (401, 402, 403) and any(w in low for w in ("quota", "credit", "billing", "upgrade", "limit"))):
                raise ProviderQuotaError(
                    f"ElevenLabs quota/rate limit error (HTTP {exc.code}); no automatic retry or plan upgrade. Check ElevenLabs plan quota."
                ) from exc
            if exc.code in (401, 403):
                raise ProviderConfigurationError(f"ElevenLabs authentication failed (HTTP {exc.code}); verify ELEVENLABS_API_KEY") from exc
            if exc.code == 402:
                raise ProviderQuotaError("ElevenLabs payment/quota required (HTTP 402); no automatic upgrade") from exc
            raise ProviderRequestError(f"ElevenLabs STT failed (HTTP {exc.code}): {msg[:200]}") from exc
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            raise ProviderUnavailableError(f"ElevenLabs API unreachable: {type(exc).__name__}") from exc
        if status >= 400:
            raise ProviderRequestError(f"ElevenLabs STT returned HTTP {status}")
        try:
            data = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise ProviderRequestError("ElevenLabs returned invalid JSON") from exc
        return self._normalize(data, model=mdl)

    def _normalize(self, data: dict[str, Any], *, model: str) -> dict[str, Any]:
        # Multichannel responses use `transcripts`; we keep the first channel shape if present.
        if isinstance(data.get("transcripts"), list) and data["transcripts"]:
            data = data["transcripts"][0]
        raw_words = data.get("words") or []
        words: list[dict[str, Any]] = []
        audio_events: list[dict[str, Any]] = []
        uncertain: list[dict[str, Any]] = []
        for w in raw_words:
            typ = str(w.get("type") or "word")
            item = {
                "text": w.get("text"),
                "start": w.get("start"),
                "end": w.get("end"),
                "type": typ,
                "logprob": w.get("logprob"),
                "speaker_id": w.get("speaker_id"),
            }
            if typ == "audio_event":
                audio_events.append({"start": w.get("start"), "end": w.get("end"), "text": str(w.get("text") or "").strip()})
                continue
            if typ == "spacing":
                continue
            words.append(item)
            lp = w.get("logprob")
            if isinstance(lp, (int, float)) and float(lp) < ELEVENLABS_UNCERTAIN_LOGPROB:
                uncertain.append({"start": w.get("start"), "end": w.get("end"), "text": w.get("text"), "reason": "low_logprob", "logprob": lp})
        segments = _segments_from_words(words)
        text = str(data.get("text") or "").strip() or " ".join(s["text"] for s in segments).strip()
        warnings: list[str] = []
        if uncertain:
            warnings.append(f"{len(uncertain)} word(s) flagged uncertain (low logprob) — review manually")
        if not text and words:
            warnings.append("ElevenLabs returned words but empty text")
        return {
            "provider": self.name,
            "model": model,
            "language": data.get("language_code"),
            "language_probability": data.get("language_probability"),
            "text": text,
            "has_speech": bool(segments),
            "segments": segments,
            "words": words,
            "audio_events": audio_events,
            "uncertain": uncertain,
            "warnings": warnings,
            "duration_s": data.get("audio_duration_secs"),
            "transcription_id": data.get("transcription_id"),
            "transcript_source": "elevenlabs_scribe_api",
            "billing": {
                "provider": self.name,
                "may_charge": True,
                "note": "ElevenLabs Scribe bills per audio hour (check current plan quota; free tier has limited Scribe batch hours). Explicit opt-in required; no auto-upgrade.",
            },
        }


def compare_results(local: dict[str, Any], cloud: dict[str, Any]) -> dict[str, Any]:
    """Compare local vs cloud transcript output; never treats either as ground truth."""
    a = re.sub(r"\s+", " ", str(local.get("text") or "")).strip().lower()
    b = re.sub(r"\s+", " ", str(cloud.get("text") or "")).strip().lower()
    ratio = round(difflib.SequenceMatcher(None, a, b).ratio(), 4) if (a or b) else 0.0
    return {
        "text_similarity": ratio,
        "local": {
            "provider": local.get("provider"),
            "model": local.get("model"),
            "language": local.get("language"),
            "word_count": len(str(local.get("text") or "").split()),
            "segment_count": len(local.get("segments") or []),
            "uncertain_count": len(local.get("uncertain") or []),
        },
        "elevenlabs": {
            "provider": cloud.get("provider"),
            "model": cloud.get("model"),
            "language": cloud.get("language"),
            "word_count": len(str(cloud.get("text") or "").split()),
            "segment_count": len(cloud.get("segments") or []),
            "uncertain_count": len(cloud.get("uncertain") or []),
        },
        "language_match": local.get("language") == cloud.get("language") if local.get("language") and cloud.get("language") else None,
        "notes": [
            "Similarity is character-level SequenceMatcher after whitespace/case normalization — not WER and not accuracy.",
            "Disagreements/uncertain words need manual review against frames/audio.",
        ],
    }


def transcribe_audio(
    audio_path: str | Path,
    *,
    provider: str | None = None,
    env: dict[str, str] | None = None,
    language: str | None = None,
    diarize: bool = True,
    num_speakers: int | None = None,
    timeout: int = 300,
    root: str | Path | None = None,
    local_runner: Callable[..., Any] | None = None,
    opener: Callable[..., Any] | None = None,
) -> dict[str, Any]:
    """Transcribe one audio/video file with the selected provider.

    ``local`` never touches the network. ``elevenlabs``/``compare`` require the
    explicit opt-in ``ELEVENLABS_STT_ENABLED=true`` plus an API key. ``auto``
    tries local first and only falls back to ElevenLabs when local fails AND
    ElevenLabs is explicitly enabled with a key; the fallback is recorded in
    ``warnings``/``fallback_from`` and marked ``may_charge=True``.
    """
    values = _env(env)
    cfg = audio_config(values)
    mode = str(provider or cfg["mode"]).strip().lower()
    if mode not in PROVIDERS:
        raise ProviderConfigurationError(f"unknown provider '{mode}' — expected one of {', '.join(PROVIDERS)}")
    local = LocalWhisperProvider(runner=local_runner)
    cloud = ElevenLabsScribeProvider(opener=opener)
    common = dict(env=values, language=language, timeout=timeout, root=root)

    if mode == "local":
        return local.transcribe(audio_path, **common)
    if mode == "elevenlabs":
        return cloud.transcribe(audio_path, diarize=diarize, num_speakers=num_speakers, **common)
    if mode == "compare":
        # Validate cloud opt-in first so we do not run local then fail on missing config/spend.
        cloud._require_enabled(values)
        local_res = local.transcribe(audio_path, **common)
        cloud_res = cloud.transcribe(audio_path, diarize=diarize, num_speakers=num_speakers, **common)
        return {
            "provider": "compare",
            "local": local_res,
            "elevenlabs": cloud_res,
            "comparison": compare_results(local_res, cloud_res),
            "billing": {"provider": "compare", "may_charge": True, "note": "Includes explicit ElevenLabs Scribe call; local result is free."},
        }
    # auto
    try:
        return local.transcribe(audio_path, **common)
    except AudioProviderError as exc:
        if not cloud.available(values):
            exc.args = (f"{exc} — auto mode will not use a paid provider unless ELEVENLABS_STT_ENABLED=true and ELEVENLABS_API_KEY are set",)
            raise
        local_err = str(exc)[:200]
        res = cloud.transcribe(audio_path, diarize=diarize, num_speakers=num_speakers, **common)
        res["fallback_from"] = "local"
        res["warnings"] = list(res.get("warnings") or []) + [
            f"local transcription failed ({local_err}); used explicitly enabled ElevenLabs provider (may incur charges)"
        ]
        return res


def provider_status(env: dict[str, str] | None = None) -> dict[str, Any]:
    values = _env(env)
    cfg = audio_config(values)
    watch = LocalWhisperProvider().available(values)
    return {
        **cfg,
        "local_available": watch,
        "elevenlabs_available": ElevenLabsScribeProvider().available(values),
        "default_will_spend": False,
    }


def _utf8_stdio() -> None:
    import sys

    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def main(argv: list[str] | None = None) -> int:  # pragma: no cover - CLI helper
    import argparse

    _utf8_stdio()
    p = argparse.ArgumentParser(description="FitCheck audio transcription providers (local / ElevenLabs / compare / auto)")
    p.add_argument("--status", action="store_true", help="show provider config (no secrets)")
    p.add_argument("--audio", default="", help="audio/video file to transcribe")
    p.add_argument("--provider", default="", help="local|elevenlabs|compare|auto (default: AUDIO_PROVIDER or local)")
    p.add_argument("--language", default="", help="optional language code hint")
    p.add_argument("--output", default="", help="write transcript JSON (+ SRT) to this path")
    p.add_argument("--no-diarize", action="store_true")
    p.add_argument("--timeout", type=int, default=300)
    args = p.parse_args(argv)
    if args.status or not args.audio:
        print(json.dumps(provider_status(), ensure_ascii=False, indent=2))
        return 0
    try:
        res = transcribe_audio(
            args.audio, provider=args.provider or None, language=args.language or None,
            diarize=not args.no_diarize, timeout=args.timeout,
        )
        if args.output:
            print(json.dumps(save_transcript(res, args.output), ensure_ascii=False, indent=2))
        else:
            print(json.dumps(res, ensure_ascii=False, indent=2)[:12000])
        return 0
    except AudioProviderError as exc:
        print(json.dumps({"ok": False, "error": str(exc)[:500]}, ensure_ascii=False))
        return 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
