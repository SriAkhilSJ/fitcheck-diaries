"""Offline tests for local + ElevenLabs audio provider architecture (no real API calls)."""

from __future__ import annotations

import io
import json
import sys
import tempfile
import unittest
import urllib.error
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from boss_agent import audio_providers as ap  # noqa: E402


class FakeResponse:
    def __init__(self, payload: dict, status: int = 200):
        self._raw = json.dumps(payload).encode("utf-8")
        self.status = status

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self, n: int = -1):
        return self._raw if n is None or n < 0 else self._raw[:n]

    def geturl(self):
        return "https://api.elevenlabs.io/v1/speech-to-text"


def _local_report() -> dict:
    return {
        "metadata": {"duration": 12.0},
        "transcript": {
            "source": "local-asr", "model": "base", "language": "hi", "language_probability": 0.95,
            "segments": [
                {"start": 0.0, "end": 2.5, "text": "hello dosto", "text_confidence": 0.9, "suspect": False,
                 "words": [{"text": "hello", "start": 0.0, "end": 0.5, "probability": 0.9}, {"text": "dosto", "start": 0.6, "end": 1.1, "probability": 0.4}]},
                {"start": 3.0, "end": 4.0, "text": "suspect line", "text_confidence": 0.2, "suspect": True, "words": []},
            ],
        },
        "warnings": [],
    }


def _fake_local_runner(cmd, timeout=None, env=None):
    out_dir = Path(cmd[cmd.index("--out") + 1])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "report.json").write_text(json.dumps(_local_report()), encoding="utf-8")
    return SimpleNamespace(returncode=0, stdout="", stderr="")


class AudioConfigTests(unittest.TestCase):
    def test_default_is_local_and_never_paid(self) -> None:
        cfg = ap.audio_config({})
        self.assertEqual(cfg["mode"], "local")
        self.assertFalse(cfg["elevenlabs_enabled"])
        self.assertFalse(cfg["paid_calls_possible"])
        st = ap.provider_status({})
        self.assertFalse(st["default_will_spend"])

    def test_invalid_provider_and_bad_base(self) -> None:
        with self.assertRaises(ap.ProviderConfigurationError):
            ap.audio_config({"AUDIO_PROVIDER": "paid-magic"})
        with self.assertRaises(ap.ProviderConfigurationError):
            ap.audio_config({"ELEVENLABS_API_BASE": "http://insecure.example"})

    def test_status_never_exposes_key(self) -> None:
        st = ap.provider_status({"ELEVENLABS_API_KEY": "sk-secret-value", "ELEVENLABS_STT_ENABLED": "true"})
        self.assertTrue(st["elevenlabs_key_present"])
        self.assertNotIn("sk-secret-value", json.dumps(st))


class LocalProviderTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.audio = self.dir / "clip.mp3"
        self.audio.write_bytes(b"ID3fake" * 50)
        self.addCleanup(self.tmp.cleanup)

    def test_local_transcription_normalizes_and_flags_uncertainty(self) -> None:
        env = {"WATCHREEL_BIN": "watchreel", "LOCAL_WHISPER_MODEL": "base"}
        res = ap.transcribe_audio(self.audio, provider="local", env=env, local_runner=_fake_local_runner)
        self.assertEqual(res["provider"], "local-whisper")
        self.assertEqual(res["model"], "base")
        self.assertEqual(res["language"], "hi")
        self.assertEqual(len(res["segments"]), 2)
        self.assertIn("hello dosto", res["text"])
        self.assertTrue(any(u["reason"] == "low_word_probability" for u in res["uncertain"]))
        self.assertTrue(any(u["reason"] == "watchreel_suspect" for u in res["uncertain"]))
        self.assertFalse(res["billing"]["may_charge"])
        self.assertEqual(res["audio_events"], [])
        self.assertTrue(any("suspect" in w for w in res["warnings"]))

    def test_local_failure_raises_and_never_claims_success(self) -> None:
        def bad_runner(cmd, **kwargs):
            return SimpleNamespace(returncode=3, stdout="", stderr="whisper blown up")
        with self.assertRaises(ap.ProviderRequestError):
            ap.transcribe_audio(self.audio, provider="local", env={"WATCHREEL_BIN": "watchreel"}, local_runner=bad_runner)

    def test_local_missing_binary_unavailable(self) -> None:
        missing = str(self.dir / "no-such-watchreel.exe")
        with self.assertRaises(ap.ProviderUnavailableError):
            ap.transcribe_audio(self.audio, provider="local", env={"WATCHREEL_BIN": missing})

    def test_missing_or_empty_audio_rejected(self) -> None:
        with self.assertRaises(ap.ProviderRequestError):
            ap.validate_media_path(self.dir / "missing.mp3")
        empty = self.dir / "empty.mp3"
        empty.write_bytes(b"")
        with self.assertRaises(ap.ProviderRequestError):
            ap.validate_media_path(empty)
        with self.assertRaises(ap.ProviderConfigurationError):
            ap.validate_media_path(self.audio, root=self.dir / "other")

    def test_extract_audio_success_and_failure(self) -> None:
        out = self.dir / "audio.wav"
        def fake_ffmpeg(cmd, **kwargs):
            self.assertIn("-vn", cmd)
            out.write_bytes(b"RIFFfake")
            return SimpleNamespace(returncode=0, stderr="")
        res = ap.extract_audio(self.audio, out, runner=fake_ffmpeg, root=self.dir)
        self.assertTrue(res["ok"])
        self.assertEqual(res["audio_path"], str(out.resolve()))
        def bad_ffmpeg(cmd, **kwargs):
            return SimpleNamespace(returncode=1, stderr="Invalid data found")
        with self.assertRaises(ap.ProviderRequestError):
            ap.extract_audio(self.audio, out, runner=bad_ffmpeg, root=self.dir)

    def test_save_transcript_json_and_srt_safely(self) -> None:
        env = {"WATCHREEL_BIN": "watchreel"}
        res = ap.transcribe_audio(self.audio, provider="local", env=env, local_runner=_fake_local_runner)
        saved = ap.save_transcript(res, self.dir / "out" / "tx.json", root=self.dir)
        self.assertTrue(Path(saved["json"]).is_file())
        self.assertTrue(Path(saved["srt"]).is_file())
        srt = Path(saved["srt"]).read_text(encoding="utf-8")
        self.assertIn("00:00:00,000 --> 00:00:02,500", srt)
        self.assertIn("hello dosto", srt)
        with self.assertRaises(ap.ProviderConfigurationError):
            ap.save_transcript(res, self.dir.parent / "escape.json", root=self.dir)

    def test_local_provider_available_when_binary_exists(self) -> None:
        self.assertTrue(ap.LocalWhisperProvider(watchreel_bin=str(self.audio)).available({}))


class ElevenLabsProviderTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.audio = self.dir / "clip.mp3"
        self.audio.write_bytes(b"ID3fake" * 50)
        self.addCleanup(self.tmp.cleanup)

    def _env(self, **over):
        e = {"ELEVENLABS_STT_ENABLED": "true", "ELEVENLABS_API_KEY": "xi-secret-key-value", "AUDIO_PROVIDER": "local"}
        e.update(over)
        return e

    def test_missing_opt_in_or_key_fails_without_http_call(self) -> None:
        called = []
        opener = lambda *a, **k: called.append(1) or FakeResponse({})
        with self.assertRaises(ap.ProviderConfigurationError):
            ap.transcribe_audio(self.audio, provider="elevenlabs", env={"ELEVENLABS_API_KEY": "x"}, opener=opener)
        with self.assertRaises(ap.ProviderConfigurationError):
            ap.transcribe_audio(self.audio, provider="elevenlabs", env={"ELEVENLABS_STT_ENABLED": "true"}, opener=opener)
        self.assertEqual(called, [])

    def test_elevenlabs_success_normalization_and_request_shape(self) -> None:
        captured = {}
        def fake_opener(req, timeout=None):
            captured["req"] = req
            captured["timeout"] = timeout
            return FakeResponse({
                "language_code": "hi", "language_probability": 0.93,
                "text": "Hello dosto, aaj kya pehne?",
                "words": [
                    {"text": "Hello", "start": 0.0, "end": 0.4, "type": "word", "logprob": -0.1, "speaker_id": "speaker_0"},
                    {"text": " ", "start": 0.4, "end": 0.45, "type": "spacing"},
                    {"text": "dosto,", "start": 0.45, "end": 0.9, "type": "word", "logprob": -1.9, "speaker_id": "speaker_0"},
                    {"text": "aaj", "start": 1.5, "end": 1.8, "type": "word", "logprob": -0.2, "speaker_id": "speaker_1"},
                    {"text": "(laughter)", "start": 2.0, "end": 2.4, "type": "audio_event"},
                    {"text": "kya", "start": 2.5, "end": 2.8, "type": "word", "logprob": -0.2, "speaker_id": "speaker_1"},
                    {"text": "pehne?", "start": 2.8, "end": 3.1, "type": "word", "logprob": -0.2, "speaker_id": "speaker_1"},
                ],
                "transcription_id": "tr_123", "audio_duration_secs": 4.2,
            })
        env = self._env(ELEVENLABS_SECONDARY_LANGUAGES="en,hi")
        res = ap.transcribe_audio(self.audio, provider="elevenlabs", env=env, opener=fake_opener)
        req = captured["req"]
        self.assertTrue(req.full_url.endswith("/v1/speech-to-text"))
        self.assertEqual(req.full_url, "https://api.elevenlabs.io/v1/speech-to-text")
        self.assertEqual(req.headers.get("Xi-api-key"), "xi-secret-key-value")
        body = req.data
        self.assertIn(b'name="model_id"', body)
        self.assertIn(b"scribe_v2", body)
        self.assertIn(b'name="timestamps_granularity"', body)
        self.assertIn(b"word", body)
        self.assertIn(b'name="diarize"', body)
        self.assertIn(b'name="tag_audio_events"', body)
        self.assertIn(b'name="secondary_language_codes"', body)
        self.assertIn(b"ID3fake", body)
        self.assertNotIn(b"keyterms", body)
        self.assertNotIn(b"transcript_edit", body)
        self.assertEqual(res["provider"], "elevenlabs-scribe")
        self.assertEqual(res["language"], "hi")
        self.assertEqual(len(res["audio_events"]), 1)
        self.assertEqual(res["audio_events"][0]["text"], "(laughter)")
        self.assertEqual(len(res["uncertain"]), 1)
        self.assertEqual(res["uncertain"][0]["reason"], "low_logprob")
        self.assertTrue(any(s["speaker"] == "speaker_0" for s in res["segments"]))
        self.assertTrue(any(s["speaker"] == "speaker_1" for s in res["segments"]))
        self.assertTrue(res["billing"]["may_charge"])
        self.assertNotIn("xi-secret-key-value", json.dumps(res))
        self.assertEqual(res["transcription_id"], "tr_123")

    def test_quota_rate_limit_and_auth_errors(self) -> None:
        def make_http_error(code, body):
            return urllib.error.HTTPError("https://api.elevenlabs.io/v1/speech-to-text", code, "err", {}, io.BytesIO(body.encode()))
        for code, body, exc_type in [
            (429, '{"detail":"rate limit"}', ap.ProviderQuotaError),
            (401, '{"detail":"quota exceeded"}', ap.ProviderQuotaError),
            (402, '{"detail":"payment required"}', ap.ProviderQuotaError),
            (401, '{"detail":"invalid api key"}', ap.ProviderConfigurationError),
            (400, '{"detail":"bad file"}', ap.ProviderRequestError),
        ]:
            def err_opener(req, timeout=None, code=code, body=body):
                raise make_http_error(code, body)
            with self.assertRaises(exc_type) as cm:
                ap.transcribe_audio(self.audio, provider="elevenlabs", env=self._env(), opener=err_opener)
            self.assertNotIn("xi-secret-key-value", str(cm.exception))

    def test_network_error_is_unavailable(self) -> None:
        def boom(req, timeout=None):
            raise urllib.error.URLError("down")
        with self.assertRaises(ap.ProviderUnavailableError):
            ap.transcribe_audio(self.audio, provider="elevenlabs", env=self._env(), opener=boom)


class ProviderSelectionTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.audio = self.dir / "clip.mp3"
        self.audio.write_bytes(b"ID3fake" * 50)
        self.addCleanup(self.tmp.cleanup)

    def _cloud_opener(self, calls):
        def op(req, timeout=None):
            calls.append(req.full_url)
            return FakeResponse({"language_code": "hi", "text": "cloud text", "words": [{"text": "cloud", "start": 0.0, "end": 0.5, "type": "word", "logprob": -0.1}, {"text": "text", "start": 0.6, "end": 1.0, "type": "word", "logprob": -0.1}]})
        return op

    def test_auto_prefers_local_and_never_calls_cloud(self) -> None:
        calls = []
        env = {"AUDIO_PROVIDER": "auto", "ELEVENLABS_STT_ENABLED": "true", "ELEVENLABS_API_KEY": "k", "WATCHREEL_BIN": "watchreel"}
        res = ap.transcribe_audio(self.audio, env=env, local_runner=_fake_local_runner, opener=self._cloud_opener(calls))
        self.assertEqual(res["provider"], "local-whisper")
        self.assertEqual(calls, [])

    def test_auto_fallback_only_when_explicitly_enabled(self) -> None:
        # local fails, elevenlabs disabled -> error, cloud not called
        calls = []
        def fail_local(cmd, **kwargs):
            return SimpleNamespace(returncode=1, stdout="", stderr="fail")
        env_disabled = {"AUDIO_PROVIDER": "auto", "ELEVENLABS_STT_ENABLED": "false", "ELEVENLABS_API_KEY": "k", "WATCHREEL_BIN": "watchreel"}
        with self.assertRaises(ap.ProviderRequestError) as cm:
            ap.transcribe_audio(self.audio, env=env_disabled, local_runner=fail_local, opener=self._cloud_opener(calls))
        self.assertIn("will not use a paid provider", str(cm.exception))
        self.assertEqual(calls, [])
        # explicitly enabled -> cloud used, fallback clearly marked and may_charge true
        env_enabled = {"AUDIO_PROVIDER": "auto", "ELEVENLABS_STT_ENABLED": "true", "ELEVENLABS_API_KEY": "k", "WATCHREEL_BIN": "watchreel"}
        res = ap.transcribe_audio(self.audio, env=env_enabled, local_runner=fail_local, opener=self._cloud_opener(calls))
        self.assertEqual(res["provider"], "elevenlabs-scribe")
        self.assertEqual(res["fallback_from"], "local")
        self.assertTrue(res["billing"]["may_charge"])
        self.assertTrue(any("ElevenLabs" in w for w in res["warnings"]))
        self.assertEqual(len(calls), 1)

    def test_compare_requires_opt_in_and_returns_comparison(self) -> None:
        with self.assertRaises(ap.ProviderConfigurationError):
            ap.transcribe_audio(self.audio, provider="compare", env={"WATCHREEL_BIN": "watchreel", "ELEVENLABS_STT_ENABLED": "false"}, local_runner=_fake_local_runner)
        calls = []
        env = {"WATCHREEL_BIN": "watchreel", "ELEVENLABS_STT_ENABLED": "true", "ELEVENLABS_API_KEY": "k"}
        res = ap.transcribe_audio(self.audio, provider="compare", env=env, local_runner=_fake_local_runner, opener=self._cloud_opener(calls))
        self.assertEqual(res["provider"], "compare")
        self.assertEqual(res["local"]["provider"], "local-whisper")
        self.assertEqual(res["elevenlabs"]["provider"], "elevenlabs-scribe")
        self.assertIn("text_similarity", res["comparison"])
        self.assertTrue(res["billing"]["may_charge"])
        self.assertEqual(len(calls), 1)

    def test_default_local_never_touches_elevenlabs_even_if_key_present(self) -> None:
        calls = []
        env = {"ELEVENLABS_STT_ENABLED": "true", "ELEVENLABS_API_KEY": "k", "WATCHREEL_BIN": "watchreel"}
        res = ap.transcribe_audio(self.audio, env=env, local_runner=_fake_local_runner, opener=self._cloud_opener(calls))
        self.assertEqual(res["provider"], "local-whisper")
        self.assertEqual(calls, [])

    def test_srt_from_compare_uses_local(self) -> None:
        calls = []
        env = {"WATCHREEL_BIN": "watchreel", "ELEVENLABS_STT_ENABLED": "true", "ELEVENLABS_API_KEY": "k"}
        res = ap.transcribe_audio(self.audio, provider="compare", env=env, local_runner=_fake_local_runner, opener=self._cloud_opener(calls))
        srt = ap.result_to_srt(res)
        self.assertIn("hello dosto", srt)


if __name__ == "__main__":
    unittest.main()
