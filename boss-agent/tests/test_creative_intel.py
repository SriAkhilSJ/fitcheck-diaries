"""Tests for Phase 2 Creative Intelligence Store, agent access, and learning loop."""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from boss_agent import agent_tools, course_lessons, creative_intel
from boss_agent.tool_evidence import load_ledger


class CreativeIntelDatasetTests(unittest.TestCase):
    def test_loads_18_reels_and_preserves_unknown_views(self) -> None:
        reels = creative_intel.load_reels()
        self.assertEqual(len(reels), 18)
        for r in reels:
            self.assertIn("UNKNOWN", r.views.upper())
        summary = creative_intel.dataset_summary()
        self.assertEqual(summary["reel_count"], 18)
        self.assertGreaterEqual(summary["pattern_count"], 25)
        self.assertIn("UNKNOWN", summary["views_status"])

    def test_stale_music_only_lessons_replaced_with_18_reel_evidence(self) -> None:
        for agent_id in ("storyboarder", "editor_copilot", "scriptwriter"):
            joined = " ".join(course_lessons.COURSE_LESSONS[agent_id]).lower()
            self.assertIn("177", joined)
            self.assertNotIn("the reference reels are music-only — no voiceover", joined)
            self.assertNotIn("the reference reel has no voiceover", joined)
        self.assertIn("competitor_scout", course_lessons.COURSE_LESSONS)
        scout_text = " ".join(course_lessons.COURSE_LESSONS["competitor_scout"]).lower()
        self.assertIn("9 research dimensions", scout_text)


class AgentAccessAndLedgerTests(unittest.TestCase):
    def test_all_9_creative_growth_agents_retrieve_role_scoped_intel_and_log_ledger(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            env = {"FITCHECK_RUN_DIR": td}
            seen_sections: dict[str, list[str]] = {}
            for agent_id in creative_intel.CREATIVE_GROWTH_AGENTS:
                res = agent_tools.run_tool(agent_id, "competitor_intel", {"topic": "jackets", "limit": 5}, env=env)
                self.assertTrue(res["ok"], f"{agent_id} failed: {res}")
                payload = res["result"]
                self.assertEqual(payload["agent_id"], agent_id)
                self.assertEqual(payload["dataset"]["reel_count"], 18)
                self.assertTrue(payload["patterns"], f"{agent_id} got no patterns")
                self.assertIn("anti_copying_rule", payload)
                seen_sections[agent_id] = payload["relevant_sections"]

            # Role scoping must differ across specialists
            self.assertNotEqual(seen_sections["ai_lookbook_producer"], seen_sections["caption_seo"])
            self.assertNotEqual(seen_sections["hook_writer"], seen_sections["editor_copilot"])

            # Every call must be recorded in the Phase 1 tool evidence ledger
            records = load_ledger(env)
            self.assertEqual(len(records), len(creative_intel.CREATIVE_GROWTH_AGENTS))
            self.assertTrue(all(r["tool_name"] == "competitor_intel" and r["success"] is True for r in records))


class LearningLoopTests(unittest.TestCase):
    def test_full_learning_loop_round_trip_and_guards(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            env = {"FITCHECK_INTEL_STORE": str(Path(td) / "loop.jsonl")}
            # Unknown pattern rejected
            with self.assertRaises(ValueError):
                creative_intel.record_hypothesis(
                    pattern_ids=["Z99"],
                    hypothesis="invalid",
                    test_variable="hook",
                    env=env,
                )
            hyp = creative_intel.record_hypothesis(
                pattern_ids=["B2", "E1"],
                hypothesis="Numeral-led hook + non-delivery keyword CTA increases comments per like vs baseline.",
                test_variable="hook_structure",
                created_by="experiment_designer",
                env=env,
            )
            # Originality guard rejects copying language
            with self.assertRaises(ValueError):
                creative_intel.record_concept(
                    hypothesis_id=hyp["hypothesis_id"],
                    title="Exact copy of wearing.diaries jacket reel",
                    format_family="F4",
                    original_angle="none",
                    hook_draft="same hook",
                    env=env,
                )
            concept = creative_intel.record_concept(
                hypothesis_id=hyp["hypothesis_id"],
                title="5 College Layering Mistakes (Indian Winter Edit)",
                format_family="F2_rule_list",
                original_angle="Focus on hostel-friendly repeatable layering with price-free styling logic",
                hook_draft="College winter layering mein yeh 5 galtiyan look ruin kar deti hain!",
                env=env,
            )
            creative_intel.record_production_outcome(
                concept_id=concept["concept_id"],
                status="DRAFT_BRIEF_READY",
                env=env,
            )
            meas = creative_intel.record_performance_measurement(
                concept_id=concept["concept_id"],
                window_hours=72,
                likes=120,
                comments=14,
                views=None,  # must remain UNKNOWN, never fabricated
                source="owner_supplied",
                conclusion="Initial test signal logged; views inaccessible.",
                env=env,
            )
            self.assertEqual(meas["views"], "UNKNOWN")
            self.assertEqual(meas["saves"], "UNKNOWN")

            # Subsequent agent brief surfaces the recorded learnings automatically
            brief = creative_intel.brief_for_agent("experiment_designer", env=env)
            self.assertEqual(brief["loop_learnings"]["hypotheses_count"], 1)
            self.assertEqual(brief["loop_learnings"]["concepts_count"], 1)
            self.assertEqual(brief["loop_learnings"]["measurements_count"], 1)


if __name__ == "__main__":
    unittest.main()
