"""Tests for Phase 2 multi-agent Intelligence Studio and Reel duration/caption fixes."""
from __future__ import annotations

import shutil
import tempfile
import unittest
from pathlib import Path

from boss_agent.intelligence_studio import run_intelligence_studio
from boss_agent.reel_engine import ReelBeat, inspect_rendered_reel, scale_beats_to_duration
from boss_agent.text_brain import BrainResult, TextBrainError
from boss_agent.tool_evidence import load_ledger


class _FakeBrain:
    def __init__(self, agent_id: str) -> None:
        self.agent_id = agent_id

    def chat(self, messages, max_tokens=1200, temperature=0.4):  # noqa: ANN001
        user_text = messages[-1]["content"]
        if self.agent_id == "analyst":
            return BrainResult(
                content=f"PASS — reviewed upstream ({len(user_text)} chars). No fabricated metrics.",
                model="fake-model",
                provider="fixture",
            )
        return BrainResult(
            content=f"[{self.agent_id}] grounded output (context={len(user_text)} chars)",
            model="fake-model",
            provider="fixture",
        )


class _FailingBrain:
    def chat(self, messages, max_tokens=1200, temperature=0.4):  # noqa: ANN001
        raise TextBrainError("provider quota exhausted")


class IntelligenceStudioTests(unittest.TestCase):
    def test_chaining_provenance_and_ledger_across_all_8_stages(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            res = run_intelligence_studio(
                topic="college winter layering",
                out_dir=root,
                brain_factory=lambda aid, _env: _FakeBrain(aid),
            )
            self.assertTrue(res["complete"])
            self.assertEqual(res["total_stages"], 8)
            self.assertEqual(res["completed_stages"], 8)
            self.assertEqual(res["live_model_stages"], 0)  # honest: fixture != live model
            self.assertEqual(res["critique_verdict"], "PASS")

            # Verify upstream chaining reached downstream analyst
            analyst_turn = next(t for t in res["turns"] if t["agent_id"] == "analyst")
            self.assertIn("script", analyst_turn["inputs_from_agents"])
            self.assertTrue(analyst_turn["intel_patterns_retrieved"])

            # Verify Phase 1 ledger captured all 8 competitor_intel tool calls
            records = load_ledger({"FITCHECK_RUN_DIR": str(root)})
            self.assertEqual(len(records), 8)
            self.assertTrue(all(r["tool_name"] == "competitor_intel" for r in records))

    def test_provider_failure_reported_honestly_never_faked(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            res = run_intelligence_studio(
                topic="winter",
                out_dir=Path(td),
                brain_factory=lambda _aid, _env: _FailingBrain(),
            )
            self.assertFalse(res["complete"])
            self.assertEqual(res["completed_stages"], 0)
            self.assertEqual(len(res["failed_stages"]), 8)


class ReelDurationAndInspectionTests(unittest.TestCase):
    def test_scale_beats_matches_full_vo_duration(self) -> None:
        beats = [
            ReelBeat(image_path="a.png", duration_s=4.5, caption_line="hook"),
            ReelBeat(image_path="b.png", duration_s=5.5, caption_line="rule 1"),
            ReelBeat(image_path="c.png", duration_s=6.0, caption_line="cta"),
        ]
        scaled = scale_beats_to_duration(beats, 57.5)
        self.assertAlmostEqual(sum(b.duration_s for b in scaled), 57.5, places=2)

    @unittest.skipUnless(shutil.which("ffprobe"), "ffprobe not installed")
    def test_inspect_catches_truncated_reel_mismatch(self) -> None:
        mp4 = Path(__file__).resolve().parents[1] / "runs" / "benchmark-p2-20261224" / "reel_a_edge" / "final_reel.mp4"
        if not mp4.is_file():
            self.skipTest("benchmark reel not present")
        # Expecting a 33.5s reel to pass only if VO matches; expecting 58s must catch truncation!
        check = inspect_rendered_reel(mp4, expected_vo_duration_s=58.1)
        if check["probe"]["duration_s"] < 55.0:
            self.assertFalse(check["ok"])
            self.assertTrue(any("mismatch" in d.lower() or "truncat" in d.lower() for d in check["defects"]))


if __name__ == "__main__":
    unittest.main()
