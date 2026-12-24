"""Offline tests for audio-evidence timelines, evidence validation, Phase 1 validation and pipeline helpers."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from boss_agent import evidence, phase1_pipeline, phase1_validation, reel_timeline  # noqa: E402

P1_ROOT = ROOT.parent / "compititor-research" / "phase1-wearing-diaries"


def _report() -> dict:
    return {
        "metadata": {"id": "ReelTEST123", "url": "https://www.instagram.com/reel/ReelTEST123/", "duration": 10.0, "upload_date": "2026-12-20"},
        "has_speech": True,
        "warnings": [],
        "frames": {"items": [
            {"t": 0.1, "path": "frames/frame_001.jpg", "reason": "start"},
            {"t": 4.0, "path": "frames/frame_002.jpg", "reason": "scene_change"},
            {"t": 9.5, "path": "frames/frame_003.jpg", "reason": "end"},
        ]},
        "ocr": {"items": [
            {"start": 0.1, "end": 2.0, "text": "10 JACKETS", "confidence": 0.99},
            {"start": 7.0, "end": 9.0, "text": "COMMENT JACKET", "confidence": 0.95},
        ]},
        "transcript": {"source": "local", "model": "base", "language": "hi", "segments": [
            {"start": 0.0, "end": 2.5, "text": "hello dosto", "confidence": 0.9, "suspect": False, "speaker": None},
            {"start": 3.0, "end": 4.2, "text": "suspect noise", "confidence": 0.2, "suspect": True, "speaker": None},
            {"start": 7.2, "end": 9.0, "text": "comment karo jacket", "confidence": 0.85, "suspect": False, "speaker": None},
        ]},
        "audio": {"has_audio": True, "ratios": {"speech": 0.7, "music": 0.2, "noise": 0.0, "silence": 0.1}, "timeline": [
            {"start": 0.0, "end": 4.5, "class": "speech", "confidence": 0.7},
            {"start": 4.5, "end": 6.0, "class": "music", "confidence": 0.6},
            {"start": 6.0, "end": 6.5, "class": "silence", "confidence": 0.8},
            {"start": 6.5, "end": 10.0, "class": "speech", "confidence": 0.7},
        ]},
        "reel": {
            "duration": 10.0, "cuts": [4.0], "pauses": {"count": 1, "total": 0.5, "longest": {"start": 2.5, "end": 3.0}},
            "loudness": {"integrated_lufs": -14.2, "true_peak_dbfs": -1.1}, "loops": False,
        },
    }


class TimelineTests(unittest.TestCase):
    def test_parse_time_range(self) -> None:
        self.assertEqual(reel_timeline.parse_time_range("0.0-3.8s"), (0.0, 3.8))
        self.assertEqual(reel_timeline.parse_time_range("19.2s"), (19.2, 19.2))
        self.assertEqual(reel_timeline.parse_time_range("0:02–0:05"), (2.0, 5.0))
        self.assertIsNone(reel_timeline.parse_time_range("Loudness -14 LUFS"))

    def test_audio_evidence_events_and_honest_unavailable_fields(self) -> None:
        ev = reel_timeline.build_audio_evidence(_report())
        kinds = [e["event"] for e in ev["audio_events"]]
        self.assertIn("audio_transition", kinds)
        self.assertIn("music_region", kinds)
        self.assertIn("speech_pause", kinds)
        self.assertIn("speech", kinds)
        self.assertTrue(ev["audio_summary"]["music"]["present_in_classifier"])
        self.assertEqual(ev["audio_summary"]["music"]["beat_changes"], [])
        self.assertIn("NOT_AVAILABLE", ev["audio_summary"]["music"]["beat_detection"])
        self.assertEqual(ev["audio_summary"]["music"]["song_identity"]["status"], "NOT_DETECTED_BY_AUDIO_ANALYSIS")
        self.assertTrue(ev["audio_summary"]["uncertain_speech"])
        self.assertIn("NOT_DETECTED", ev["audio_summary"]["sound_effects"]["status"])

    def test_audio_evidence_with_cloud_provider_events(self) -> None:
        provider = {
            "provider": "compare",
            "local": {"provider": "local-whisper", "model": "base", "language": "hi", "text": "hello", "segments": [], "uncertain": []},
            "elevenlabs": {
                "provider": "elevenlabs-scribe", "model": "scribe_v2", "language": "hi", "text": "hello",
                "audio_events": [{"start": 4.6, "end": 5.0, "text": "(laughs)"}], "uncertain": [{"text": "x"}],
                "billing": {"provider": "elevenlabs-scribe", "may_charge": True},
            },
            "comparison": {"text_similarity": 1.0},
        }
        ev = reel_timeline.build_audio_evidence(_report(), provider_transcript=provider)
        self.assertTrue(any(e["event"] == "sound_effect_tagged" and e["detail"] == "(laughs)" for e in ev["audio_events"]))
        self.assertEqual(ev["provider_transcript"]["uncertain_words"], 1)
        self.assertTrue(ev["provider_transcript"]["billing"]["may_charge"])

    def test_parse_report_timeline_marks_analyst_approximate(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "REPORT.md"
            p.write_text("# R\n\n## Timeline breakdown\n| Timestamp | Visual | Audio | Text | Action | Transition |\n|---|---|---|---|---|---|\n| 0.0-2.2s | model in olive jacket | VO starts | OCR 10 JACKETS | Hook | cut |\n\n## Next\n", encoding="utf-8")
            rows = reel_timeline.parse_report_timeline(p)
        self.assertEqual(len(rows), 1)
        self.assertEqual((rows[0]["start"], rows[0]["end"]), (0.0, 2.2))
        self.assertTrue(rows[0]["outfit_or_look_change"])
        self.assertEqual(rows[0]["status"], "analyst_observation")
        self.assertIn("approximate", rows[0]["confidence"])

    def test_unified_timeline_merges_all_sources_with_status_labels(self) -> None:
        rep = _report()
        ev = reel_timeline.build_audio_evidence(rep)
        ann = [{"start": 0.0, "end": 2.2, "visual": "model in olive jacket", "audio": "VO starts", "text": "OCR 10 JACKETS", "action": "Hook", "transition": "cut", "outfit_or_look_change": True, "source_ref": "REPORT.md#L27", "confidence": "analyst_approximate", "status": "analyst_observation"}]
        tl = reel_timeline.build_unified_timeline(rep, audio_evidence=ev, analyst_annotations=ann)
        types = tl["summary"]["event_type_counts"]
        for expected in ("key_frame", "scene_cut_detected", "on_screen_text", "speech_segment", "audio_transition", "analyst_timeline_row", "cta_mention"):
            self.assertIn(expected, types, expected)
        starts = [r["start"] for r in tl["rows"]]
        self.assertEqual(starts, sorted(starts))
        analyst = next(r for r in tl["rows"] if r["event_type"] == "analyst_timeline_row")
        self.assertTrue(analyst["outfit_or_look_change"])
        self.assertEqual(analyst["status"], "analyst_observation")
        self.assertTrue(any(r["event_type"] == "cta_mention" and r["start"] == 7.0 for r in tl["rows"]))
        md = reel_timeline.render_timeline_markdown(tl)
        self.assertIn("| Timestamp | Visual | Spoken audio | Music/sound | Text overlay | Event | Source | Confidence |", md)
        self.assertNotIn("decibel", md.lower())
        self.assertIn("NOT claimed", md)

    def test_nearest_frame_and_frame_refs(self) -> None:
        rep = _report()
        tl = reel_timeline.build_unified_timeline(rep)
        row = next(r for r in tl["rows"] if r["event_type"] == "on_screen_text" and r["start"] == 0.1)
        self.assertEqual(row["nearest_frame"], "frames/frame_001.jpg")


class EvidenceTests(unittest.TestCase):
    def _fixture(self, root: Path) -> dict:
        (root / "data").mkdir(parents=True)
        (root / "reel_analysis" / "ReelTEST123").mkdir(parents=True)
        (root / "ev").mkdir()
        (root / "ev" / "frame.jpg").write_bytes(b"x")
        (root / "ev" / "tr.md").write_text("hi", encoding="utf-8")
        (root / "reel_inventory.csv").write_text(
            "reel_id,url,publication_date_utc,duration_s,views,likes,comments,content_category,hashtags\n"
            "ReelTEST123,https://www.instagram.com/reel/ReelTEST123/,2026-12-20T10:00:00Z,10,UNKNOWN,5,1,test,#x\n",
            encoding="utf-8",
        )
        return {
            "id": "T1", "text": "Observed end card", "status": "VERIFIED_OBSERVATION", "kind": "observation",
            "confidence": "high", "source_type": "watchreel_frames", "scope": "reel",
            "reel_id": "ReelTEST123", "reel_url": "https://www.instagram.com/reel/ReelTEST123/",
            "timestamp": "7.0", "evidence_file": "ev/frame.jpg", "transcript_ref": "ev/tr.md", "frame_ref": "ev/frame.jpg",
        }

    def test_valid_claim_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            claim = self._fixture(root)
            res = evidence.validate_claims([claim], root=root)
        self.assertTrue(res["ok"], res)
        self.assertEqual(res["count"], 1)

    def test_invalid_claims_flagged(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            base = self._fixture(root)
            bad1 = dict(base, id="T2", evidence_file="")
            bad2 = dict(base, id="T3", evidence_file="../../outside.txt")
            bad3 = dict(base, id="T4", status="HYPOTHESIS", kind="observation")
            bad4 = dict(base, id="T5", reel_id="NOPE12345", reel_url="https://www.instagram.com/reel/NOPE12345/")
            bad5 = dict(base, id="T1")  # duplicate id with base
            res = evidence.validate_claims([base, bad1, bad2, bad3, bad4, bad5], root=root)
        self.assertFalse(res["ok"])
        joined = " | ".join(res["errors"])
        self.assertIn("evidence_file missing", joined)
        self.assertIn("escapes research root", joined)
        self.assertIn("requires kind", joined)
        self.assertIn("not found in reel_inventory", joined)
        self.assertIn("duplicate claim id", joined)

    def test_unknown_gap_allowed_without_evidence_file_as_warning(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            root.mkdir(exist_ok=True)
            claim = {
                "id": "U1", "text": "Views unknown", "status": "UNKNOWN", "kind": "unknown", "confidence": "high",
                "source_type": "instagram_public_page", "scope": "account", "reel_id": None, "reel_url": None,
                "timestamp": "2026-12-24T00:00:00Z", "evidence_file": None, "transcript_ref": None, "frame_ref": None,
            }
            res = evidence.validate_claims([claim], root=root)
        self.assertTrue(res["ok"], res)
        self.assertTrue(any("UNKNOWN data gap" in w for w in res["warnings"]))

    def test_real_phase1_claims_valid(self) -> None:
        claims = evidence.load_claims_file(P1_ROOT / "evidence_claims.json")
        res = evidence.validate_claims(claims, root=P1_ROOT)
        self.assertTrue(res["ok"], res["errors"])
        self.assertGreaterEqual(res["count"], 15)


class Phase1ValidationTests(unittest.TestCase):
    def test_real_phase1_evidence_passes(self) -> None:
        res = phase1_validation.validate_phase1(P1_ROOT)
        self.assertTrue(res["ok"], res["errors"][:10])
        self.assertEqual(res["counts"]["inventory_rows"], 18)
        self.assertEqual(res["counts"]["reports"], 18)
        self.assertEqual(res["counts"]["contact_sheets"], 18)
        self.assertEqual(res["counts"]["frames"], 720)
        self.assertEqual(res["counts"]["claims"], 16)
        self.assertEqual(res["counts"]["coverage_arithmetic"]["older_own_posts"], 126)

    def test_bad_root_and_stale_arithmetic_are_reported(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "phase1"
            root.mkdir(parents=True)
            for f in phase1_validation.REQUIRED_FILES:
                (root / f).write_text("# x\n", encoding="utf-8")
            (root / "README.md").unlink()  # exercise missing-file detection too
            (root / "competitor_profile.md").write_text("Older ~125 posts are hidden", encoding="utf-8")
            (root / "reel_inventory.csv").write_text(",".join(phase1_validation.REQUIRED_INVENTORY_COLS) + "\n", encoding="utf-8")
            res = phase1_validation.validate_phase1(root, expected_reels=0)
        self.assertFalse(res["ok"])
        self.assertTrue(any("stale older-post arithmetic" in e for e in res["errors"]))
        self.assertTrue(any("missing" in e.lower() for e in res["errors"]))

    def test_validator_does_not_modify_files(self) -> None:
        before = (P1_ROOT / "reel_inventory.csv").read_bytes()
        phase1_validation.validate_phase1(P1_ROOT)
        self.assertEqual(before, (P1_ROOT / "reel_inventory.csv").read_bytes())


class PipelineTests(unittest.TestCase):
    def test_contact_sheet_created_only_when_missing(self) -> None:
        try:
            from PIL import Image
        except ImportError:
            self.skipTest("Pillow not installed")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            frames = root / "frames"
            frames.mkdir()
            for i, t in enumerate(("0.100", "2.500", "5.000")):
                Image.new("RGB", (108, 192), (30 * i, 80, 120)).save(frames / f"frame_{i+1:03d}_{t}s.jpg")
            out = root / "sheet.jpg"
            res1 = phase1_pipeline.make_contact_sheet(frames, out)
            self.assertTrue(res1["created"])
            self.assertTrue(out.is_file())
            res2 = phase1_pipeline.make_contact_sheet(frames, out)
            self.assertFalse(res2["created"])
            self.assertIn("preserved", res2["skipped"])
            res3 = phase1_pipeline.make_contact_sheet(frames, out, force=True)
            self.assertTrue(res3["created"])

    def test_generate_timelines_writes_derived_only(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            rid = "ReelTEST123"
            (root / "data").mkdir()
            (root / "reel_analysis" / rid / "watchreel").mkdir(parents=True)
            (root / "reel_inventory.csv").write_text(
                "reel_id,url,publication_date_utc,duration_s,views,likes,comments,content_category,hashtags\n"
                f"{rid},https://www.instagram.com/reel/{rid}/,2026-12-20T10:00:00Z,10,UNKNOWN,5,1,test,#x\n", encoding="utf-8")
            rep = _report()
            raw = root / "reel_analysis" / rid / "watchreel" / "report.json"
            raw.write_text(json.dumps(rep), encoding="utf-8")
            original_before = raw.read_bytes()
            (root / "reel_analysis" / rid / "REPORT.md").write_text("# R\n\n## Timeline breakdown\n| Timestamp | Visual | Audio | Text | Action | Transition |\n|---|---|---|---|---|---|\n| 0.0-2.0s | model | VO | text | Hook | cut |\n", encoding="utf-8")
            res = phase1_pipeline.generate_timelines(root)
            self.assertTrue(res["ok"], res["errors"])
            self.assertEqual(res["count"], 1)
            self.assertTrue((root / "derived" / "timelines" / f"{rid}_timeline.md").is_file())
            self.assertTrue((root / "derived" / "timelines" / f"{rid}_audio_evidence.json").is_file())
            self.assertEqual(original_before, raw.read_bytes())

    def test_analyze_input_reports_errors_honestly(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "research"
            root.mkdir(parents=True)
            (root / "reel_inventory.csv").write_text("reel_id,url\n", encoding="utf-8")
            inp = Path(tmp) / "reels.csv"
            inp.write_text("reel_id,url\nBad ID,not-a-url\nGoodOne1234,https://www.instagram.com/reel/GoodOne1234/\n", encoding="utf-8")
            with mock.patch("boss_agent.research_tools.tool_video_extract", side_effect=RuntimeError("watchreel unavailable in offline test")):
                res = phase1_pipeline.analyze_input(inp, research_root=root, audio_provider="local", env={"WATCHREEL_BIN": "", "YT_DLP_BIN": ""})
            self.assertFalse(res["ok"])
            self.assertEqual(res["count"], 2)
            self.assertFalse(res["results"][0]["ok"])
            self.assertFalse(res["results"][1]["ok"])
            self.assertIn("watchreel unavailable", res["results"][1]["error"])


if __name__ == "__main__":
    unittest.main()
