"""Tests for Phase 2 TTS providers and real 9:16 ffmpeg Reel production engine."""
from __future__ import annotations

import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from boss_agent.reel_engine import ReelBeat, render_reel
from boss_agent.tool_evidence import load_ledger
from boss_agent.tts_providers import TTSError, synthesize_voiceover


class TTSProviderTests(unittest.TestCase):
    def test_elevenlabs_requires_explicit_opt_in(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / "vo.mp3"
            with self.assertRaises(TTSError):
                synthesize_voiceover(
                    "Namaste FitCheck",
                    out,
                    provider="elevenlabs",
                    env={"ELEVENLABS_API_KEY": "sk_test", "FITCHECK_RUN_DIR": td},
                )

    def test_empty_text_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            with self.assertRaises(TTSError):
                synthesize_voiceover("   ", Path(td) / "vo.mp3", provider="edge")


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "ffmpeg/ffprobe not installed")
class ReelEngineTests(unittest.TestCase):
    def test_renders_real_1080x1920_h264_aac_reel_and_logs_ledger(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            img1 = root / "look1.png"
            img2 = root / "look2.png"
            Image.new("RGB", (1080, 1920), (245, 239, 225)).save(img1)
            Image.new("RGB", (1080, 1920), (220, 205, 190)).save(img2)

            # Generate a 2.5s real tone MP3 using ffmpeg (offline, deterministic for CI; works with loudnorm)
            vo = root / "supplied_vo.mp3"
            subprocess.run(
                [
                    shutil.which("ffmpeg"), "-y",
                    "-f", "lavfi", "-i", "sine=frequency=440:duration=2.5",
                    "-c:a", "libmp3lame",
                    "-b:a", "64k",
                    str(vo),
                ],
                check=True,
                capture_output=True,
            )

            beats = [
                ReelBeat(image_path=str(img1), duration_s=1.2, caption_line="Look 1: Clean winter layer", zoom_in=True),
                ReelBeat(image_path=str(img2), duration_s=1.2, caption_line="Look 2: Monochrome street fit", zoom_in=False),
            ]
            res = render_reel(
                beats=beats,
                out_dir=root / "out",
                script_text="Look 1 and Look 2",
                audio_path=vo,
                env={"FITCHECK_RUN_DIR": str(root / "out")},
            )
            self.assertTrue(res["ok"])
            self.assertTrue(Path(res["video_path"]).is_file())
            self.assertTrue(Path(res["srt_path"]).is_file())
            self.assertEqual(res["ai_label_policy"], "platform_toggle_only")
            self.assertTrue(res["is_ai_generated"])

            probe = res["probe"]
            self.assertEqual(probe["width"], 1080)
            self.assertEqual(probe["height"], 1920)
            self.assertEqual(probe["video_codec"], "h264")
            self.assertTrue(probe["has_audio"])
            self.assertGreater(probe["duration_s"], 1.5)

            # Phase 1 evidence ledger recorded with verified status
            records = load_ledger({"FITCHECK_RUN_DIR": str(root / "out")})
            self.assertTrue(any(r["tool_name"] == "render_reel" and r["success"] is True for r in records))


if __name__ == "__main__":
    unittest.main()
