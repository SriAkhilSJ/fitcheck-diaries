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
        self.assertEqual(summary["pattern_count"], 36)
        self.assertIn("UNKNOWN", summary["views_status"])

    def test_all_36_documented_patterns_a_through_f_loaded(self) -> None:
        patterns = creative_intel.load_patterns()
        by_id = {p.pattern_id: p for p in patterns}
        expected = (
            {f"A{i}" for i in range(1, 7)}
            | {f"B{i}" for i in range(1, 7)}
            | {f"C{i}" for i in range(1, 6)}
            | {f"D{i}" for i in range(1, 8)}
            | {f"E{i}" for i in range(1, 8)}
            | {f"F{i}" for i in range(1, 6)}
        )
        self.assertEqual(set(by_id.keys()), expected)
        self.assertEqual(by_id["F3"].label, "SUPPORTED_INFERENCE")
        self.assertEqual(by_id["F5"].label, "UNKNOWN")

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
            self.assertIn("COMPETITOR", brief["competitor_evidence"]["metric_owner"])
            self.assertIn("fitcheck_diaries", brief["fitcheck_learning_loop"]["metric_owner"])
            self.assertEqual(meas["metric_owner"], "fitcheck_diaries")

    def test_production_outcome_and_measurement_guards(self) -> None:
        from boss_agent.tool_evidence import record_execution

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            env = {
                "FITCHECK_RUN_DIR": str(root),
                "FITCHECK_INTEL_STORE": str(root / "loop.jsonl"),
            }
            # PRODUCED without artifact or ledger fails closed
            with self.assertRaises(ValueError):
                creative_intel.record_production_outcome(concept_id="CON-1", status="PRODUCED", env=env)
            art = root / "out.md"
            art.write_text("# deliverable\n" + "x" * 20, encoding="utf-8")
            from boss_agent.tool_evidence import LedgerError
            with self.assertRaises((ValueError, LedgerError)):
                creative_intel.record_production_outcome(
                    concept_id="CON-1", status="PRODUCED", artifact_path=str(art), ledger_execution_id="fake", env=env
                )
            rec = record_execution(
                stage_id="D_final",
                agent_id="scriptwriter",
                tool_name="write_script",
                output_path=str(art),
                artifact_type="data",
                validation_result="verified",
                env=env,
            )
            ok = creative_intel.record_production_outcome(
                concept_id="CON-1", status="PRODUCED", artifact_path=str(art), ledger_execution_id=rec.execution_id, env=env
            )
            self.assertEqual(ok["status"], "PRODUCED")

            # Disallowed measurement source or negative count rejected
            with self.assertRaises(ValueError):
                creative_intel.record_performance_measurement(
                    concept_id="CON-1", window_hours=72, likes=10, source="estimated", env=env
                )
            with self.assertRaises(ValueError):
                creative_intel.record_performance_measurement(
                    concept_id="CON-1", window_hours=72, likes=-5, source="owner_supplied", env=env
                )

    def test_corrupt_loop_lines_detected_and_multiprocess_safe(self) -> None:
        import os
        import subprocess
        import sys

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            store = root / "loop.jsonl"
            env = {"FITCHECK_INTEL_STORE": str(store)}
            env_mp = {
                **os.environ,
                "FITCHECK_INTEL_STORE": str(store),
                "PYTHONPATH": str(Path(__file__).resolve().parents[1]),
            }
            worker = (
                "import sys; from boss_agent import creative_intel; "
                "i = int(sys.argv[1]); "
                "creative_intel.record_hypothesis(pattern_ids=['B2'], hypothesis=f'h{i}', test_variable='hook')"
            )
            procs = [subprocess.Popen([sys.executable, "-c", worker, str(i)], env=env_mp) for i in range(6)]
            for p in procs:
                self.assertEqual(p.wait(timeout=20), 0)
            self.assertEqual(creative_intel.count_corrupt_loop_lines(env), 0)
            self.assertEqual(len(creative_intel.load_loop_events(env, strict=True)), 6)

            # Corrupt line is detected and fails strict load
            with store.open("a", encoding="utf-8") as f:
                f.write("{broken json\n")
            self.assertEqual(creative_intel.count_corrupt_loop_lines(env), 1)
            with self.assertRaises(ValueError):
                creative_intel.load_loop_events(env, strict=True)


class AgentIntelligenceEvalTests(unittest.TestCase):
    def test_deterministic_9_agent_eval_passes_and_catches_bad_outputs(self) -> None:
        from evals import creative_intel_eval

        report = creative_intel_eval.run_deterministic_eval()
        self.assertEqual(report["total"], 9)
        self.assertEqual(report["passed"], 9, report)
        self.assertIn("NOT_RUN", report["live_llm_status"])

        brief = creative_intel.brief_for_agent("hook_writer", limit=20)
        bad = creative_intel_eval.score_agent_response(
            "hook_writer",
            "Exact copy of wearing.diaries hook gets 50000 views!",
            brief,
        )
        self.assertFalse(bad["ok"])
        self.assertTrue(bad["errors"])


if __name__ == "__main__":
    unittest.main()
