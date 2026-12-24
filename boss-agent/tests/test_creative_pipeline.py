"""Tests for Stage 2 fashion-first creative validation helpers."""
from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from boss_agent.creative_pipeline import (
    build_srt,
    detect_black_frames,
    format_srt_time,
    parse_blackdetect,
    sha256_file,
    validate_asset_manifest,
    validate_creative_package,
    validate_public_copy,
    validate_timeline,
    validate_video_probe,
)


class CreativePipelineTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def _image(self, name: str, size=(1080, 1920), color="white") -> Path:
        p = self.dir / name
        p.parent.mkdir(parents=True, exist_ok=True)
        Image.new("RGB", size, color).save(p)
        return p

    def _asset(self, p: Path, **overrides):
        row = {
            "asset_id": p.stem,
            "filename": p.name,
            "type": "ai_concept_image",
            "source_or_tool": "owned test asset",
            "rights_status": "owned_original_generated",
            "ai_flag": True,
            "label_required": True,
            "sha256": sha256_file(p),
            "status": "verified_ready",
            "notes": "AI concept; not a real try-on",
        }
        row.update(overrides)
        return row

    def test_srt_formatting(self) -> None:
        self.assertEqual(format_srt_time(0), "00:00:00,000")
        self.assertEqual(format_srt_time(61.234), "00:01:01,234")
        srt = build_srt(
            [
                {"start": "00:00", "end": "00:03.2", "text": "1 white tee. 5 winter moods."},
                {"start": 3.2, "end": 8.0, "text": "College: suede jacket + white tee."},
            ]
        )
        self.assertIn("1\n00:00:00,000 --> 00:00:03,200\n1 white tee. 5 winter moods.", srt)
        self.assertIn("2\n00:00:03,200 --> 00:00:08,000\nCollege", srt)

    def test_srt_rejects_bad_cues(self) -> None:
        with self.assertRaises(ValueError):
            build_srt([{"start": 5, "end": 4, "text": "bad"}])
        with self.assertRaises(ValueError):
            build_srt([{"start": 0, "end": 1, "text": "  "}])

    def test_timeline_accepts_contiguous_shots(self) -> None:
        shots = [
            {"start": 0.0, "end": 3.2},
            {"start": 3.2, "end": 8.0},
            {"start": 8.0, "end": 14.0},
        ]
        self.assertEqual(validate_timeline(shots, total_duration=14.0), [])

    def test_timeline_rejects_gap_overlap_and_wrong_total(self) -> None:
        errors = validate_timeline(
            [{"start": 0, "end": 3}, {"start": 3.5, "end": 7}, {"start": 6.5, "end": 12}, {"start": 12, "end": 25}],
            total_duration=30,
            max_shot_seconds=6,
        )
        text = " | ".join(errors)
        self.assertIn("gap before shot", text)
        self.assertIn("overlaps previous shot", text)
        self.assertIn("exceeds max", text)
        self.assertIn("timeline ends at", text)

    def test_asset_manifest_valid(self) -> None:
        p = self._image("hero.jpg")
        errors = validate_asset_manifest([self._asset(p)], self.dir)
        self.assertEqual(errors, [])

    def test_asset_manifest_rejects_missing_wrong_size_and_bad_hash(self) -> None:
        good = self._image("good.jpg")
        wrong = self._image("wrong.jpg", size=(1080, 1080))
        missing = self.dir / "missing.jpg"
        rows = [
            self._asset(good),
            self._asset(wrong, asset_id="wrong"),
            self._asset(good, asset_id="missing", filename="missing.jpg"),
            self._asset(good, asset_id="hash", sha256="0" * 64),
        ]
        errors = validate_asset_manifest(rows, self.dir)
        text = " | ".join(errors)
        self.assertIn("wrong: image is 1080x1080", text)
        self.assertIn("missing: file missing", text)
        self.assertIn("hash: sha256 mismatch", text)
        # missing file is a path error, not a silent pass
        self.assertIn(missing.name, "missing.jpg")

    def test_asset_manifest_rejects_missing_provenance_and_blocked_status(self) -> None:
        p = self._image("hero.jpg")
        bad = self._asset(p, ai_flag=None, rights_status="", status="missing", type="unknown_type")
        errors = validate_asset_manifest([bad], self.dir)
        text = " | ".join(errors)
        self.assertIn("missing field 'rights_status'", text)
        self.assertIn("ai_flag must be boolean", text)
        self.assertIn("unsupported type", text)
        self.assertIn("status is missing", text)

    def test_public_copy_requires_price_free_disclosure_and_no_delivery_promise(self) -> None:
        good = (
            "Disclosure: Affiliate links may earn a commission.\n"
            "AI concept visuals — not a real photo/try-on.\n"
            "1 white tee. 5 winter moods.\n"
            "Follow and comment — TEE"
        )
        self.assertEqual(validate_public_copy(good), [])
        bad = (
            "Disclosure: Affiliate links may earn a commission.\n"
            "AI concept visuals\n"
            "Only Rs 999 — comment TEE and I'll send the link in DM."
        )
        errors = validate_public_copy(bad)
        text = " | ".join(errors)
        self.assertIn("price/currency", text)
        self.assertIn("delivery promise", text)

    def test_public_copy_rejects_budget_slur_and_repeated_cta(self) -> None:
        bad = (
            "Disclosure: Affiliate links may earn a commission.\n"
            "AI concept visuals\n"
            "cheap tees. Follow and comment — TEE. Follow and comment — TEE."
        )
        errors = validate_public_copy(bad)
        text = " | ".join(errors)
        self.assertIn("budget slur", text)
        self.assertIn("CTA pattern appears more than once", text)

    def test_video_probe_validation(self) -> None:
        good = {
            "format": {"duration": "34.0"},
            "streams": [
                {"codec_name": "h264", "codec_type": "video", "width": 1080, "height": 1920, "r_frame_rate": "30/1"},
                {"codec_name": "aac", "codec_type": "audio"},
            ],
        }
        self.assertEqual(validate_video_probe(good, expected_duration=34.0), [])
        bad = {
            "format": {"duration": "10.0"},
            "streams": [{"codec_name": "vp9", "codec_type": "video", "width": 1080, "height": 1080, "r_frame_rate": "24/1"}],
        }
        errors = validate_video_probe(bad, expected_duration=34.0)
        text = " | ".join(errors)
        self.assertIn("codec is vp9", text)
        self.assertIn("dimensions", text)
        self.assertIn("frame rate", text)
        self.assertIn("no audio stream", text)
        self.assertIn("duration is 10.00s", text)

    def test_parse_blackdetect(self) -> None:
        out = "[blackdetect @ 0x1] black_start:0 black_end:0.0667 black_duration:0.0667\n"
        self.assertEqual(parse_blackdetect(out), [(0.0, 0.0667)])
        self.assertEqual(parse_blackdetect("no black here"), [])

    def test_detect_black_frames_missing_file(self) -> None:
        res = detect_black_frames(self.dir / "nope.mp4")
        self.assertFalse(res["ok"])
        self.assertEqual(res["spans"], [])

    def test_validate_creative_package_combines_checks(self) -> None:
        p = self._image("hero.jpg")
        manifest = {"assets": [self._asset(p, filename=p.name)]}
        package = {
            "assets": manifest,
            "timeline": [{"start": 0, "end": 4}, {"start": 4, "end": 10}],
            "total_duration": 10.0,
            "caption_text": "Disclosure: Affiliate links may earn a commission.\nAI concept visuals\nFollow and comment — TEE",
        }
        result = validate_creative_package(package, self.dir)
        self.assertTrue(result["ok"], result["errors"])
        package["timeline"] = [{"start": 0, "end": 4}, {"start": 5, "end": 10}]
        result = validate_creative_package(package, self.dir)
        self.assertFalse(result["ok"])
        self.assertTrue(any("gap" in e for e in result["errors"]))


if __name__ == "__main__":
    unittest.main()
