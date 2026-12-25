"""Tests for Phase 2 modular video provider adapter & real-motion qualification gate."""
from __future__ import annotations

import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from boss_agent.video_providers import (
    MotionShotSpec,
    VideoQualificationError,
    assemble_motion_reel,
    provider_inventory,
    qualify_motion_storyboard,
)


def _make_tiny_clip(path: Path, *, duration_s: float = 1.2, color: str = "0xF5EFE1") -> None:
    subprocess.run(
        [
            shutil.which("ffmpeg"), "-y",
            "-f", "lavfi", "-i", f"color=c={color}:s=540x960:d={duration_s}:r=30",
            "-c:v", "libx264", "-preset", "veryfast", "-threads", "1",
            "-pix_fmt", "yuv420p", "-an", str(path),
        ],
        check=True,
        capture_output=True,
    )


class VideoProviderInventoryTests(unittest.TestCase):
    def test_inventory_reports_honest_mcp_states(self) -> None:
        inv = provider_inventory(
            flow_connector_status={
                "extensionConnected": True,
                "loggedIn": True,
                "plan": "free",
                "limits": {"video": 30},
                "pausedReason": "keep side panel open",
            },
            deepx_status={"ready": False, "connectionState": "tab_not_found", "message": "open tab"},
        )
        self.assertTrue(inv["flow_connector"]["connected"])
        self.assertTrue(inv["flow_connector"]["requires_owner_action"])
        self.assertFalse(inv["deepx_flow"]["ready"])
        self.assertFalse(inv["static_slideshow_fallback"]["motion_qualified"])


class MotionQualificationGateTests(unittest.TestCase):
    def test_rejects_static_image_zoom_slideshow_when_real_motion_required(self) -> None:
        shots = [
            MotionShotSpec(
                shot_id="s1",
                duration_s=3.0,
                outfit_description="white tee + black jeans",
                action_and_movement="Ken Burns only zoom into still image",
                camera_framing="full body",
                camera_movement="slow zoom",
                source_kind="static_image_zoom",
            )
        ]
        qual = qualify_motion_storyboard(shots, require_real_motion=True)
        self.assertFalse(qual["ok"])
        self.assertTrue(qual["is_slideshow_fallback"])
        with self.assertRaises(VideoQualificationError):
            assemble_motion_reel(shots=shots, out_dir=".", script_text="test", require_real_motion=True)

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "ffmpeg/ffprobe not installed")
    def test_assembles_real_moving_clips_into_1080x1920_mp4(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            c1 = root / "walk.mp4"
            c2 = root / "turn.mp4"
            vo = root / "vo.mp3"
            _make_tiny_clip(c1, duration_s=1.2, color="0xF5EFE1")
            _make_tiny_clip(c2, duration_s=1.2, color="0xE8DCC8")
            subprocess.run(
                [shutil.which("ffmpeg"), "-y", "-f", "lavfi", "-i", "sine=frequency=440:duration=2.2", "-c:a", "libmp3lame", "-b:a", "64k", str(vo)],
                check=True,
                capture_output=True,
            )
            shots = [
                MotionShotSpec(
                    shot_id="s1_walk",
                    duration_s=1.2,
                    outfit_description="white tee + black regular-fit jeans",
                    action_and_movement="model walks forward two steps adjusting jacket collar",
                    camera_framing="full body 9:16",
                    camera_movement="gentle dolly-in",
                    clip_path=str(c1),
                    provider="owner_supplied",
                ),
                MotionShotSpec(
                    shot_id="s2_turn",
                    duration_s=1.2,
                    outfit_description="classic white polo + charcoal trousers",
                    action_and_movement="model turns 90 degrees showing drape and fit",
                    camera_framing="three-quarter body",
                    camera_movement="smooth pan",
                    clip_path=str(c2),
                    provider="owner_supplied",
                ),
            ]
            res = assemble_motion_reel(
                shots=shots,
                out_dir=root / "out",
                script_text="Fit check",
                audio_path=vo,
                require_real_motion=True,
                env={"FITCHECK_RUN_DIR": str(root / "out")},
            )
            self.assertTrue(res["ok"])
            self.assertFalse(res["is_slideshow_fallback"])
            self.assertEqual(res["probe"]["width"], 1080)
            self.assertEqual(res["probe"]["height"], 1920)
            self.assertEqual(res["probe"]["video_codec"], "h264")
            self.assertTrue(res["probe"]["has_audio"])


if __name__ == "__main__":
    unittest.main()
