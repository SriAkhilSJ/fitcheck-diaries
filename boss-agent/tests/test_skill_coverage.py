"""Tests for the 19-agent skill coverage system and skill runtime hardening."""
from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from boss_agent import agent_tools, output_validation, skills  # noqa: E402
from boss_agent.agent_specs import AGENTS, get_agent  # noqa: E402
from boss_agent.telegram import TelegramBossBot  # noqa: E402


class SkillCoverageTests(unittest.TestCase):
    def test_registry_is_valid_and_all_19_agents_mapped(self) -> None:
        self.assertEqual(skills.validate_registry(), [])
        self.assertEqual(len(skills.all_skills()), 18)
        self.assertEqual(len(AGENTS), 19)
        for spec in AGENTS:
            packs = skills.skill_names(spec.id)
            self.assertTrue(packs, f"{spec.id} has no skills")
            self.assertTrue(all(isinstance(x, str) and x for x in packs))
        self.assertEqual(set(skills.AGENT_SKILLS), {a.id for a in AGENTS})

    def test_many_to_many_mapping_and_cross_pod_reuse(self) -> None:
        usage = {name: [a for a, packs in skills.AGENT_SKILLS.items() if name in packs] for name in skills.all_skills()}
        self.assertTrue(all(usage.values()), "orphan skill exists")
        self.assertTrue(any(len(users) >= 3 for users in usage.values()), "no shared skill")
        self.assertTrue(any(len(packs) >= 3 for packs in skills.AGENT_SKILLS.values()), "no multi-skill agent")
        # cross-pod reuse: evidence/compliance/product skills serve more than one pod
        pods = {a.id: a.pod for a in AGENTS}
        for shared in ("evidence-backed-research", "product-affiliate-verification", "compliance-gate-playbook", "hinglish-copywriting"):
            self.assertGreaterEqual(len({pods[a] for a in usage[shared]}), 2, shared)

    def test_every_skill_has_required_sections(self) -> None:
        for name in skills.all_skills():
            text = skills.load_skill(name)
            for n in range(1, 12):
                self.assertRegex(text, rf"(?m)^## {n}\. ", f"{name} missing section {n}")

    def test_skill_loading_and_unauthorized_skill_rejection_logged(self) -> None:
        out = skills.with_skills("hook_writer", "BASE")
        for name in skills.skill_names("hook_writer"):
            self.assertIn(f"### SKILL: {name}", out)
        self.assertNotIn("### SKILL: evidence-backed-research", out)
        with tempfile.TemporaryDirectory() as tmp:
            log = Path(tmp) / "skill_failures.log"
            with self.assertRaises(skills.SkillError):
                skills.skills_prompt("hook_writer", names=["evidence-backed-research"], env={"FITCHECK_SKILL_LOG": str(log)})
            rows = [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()]
            self.assertTrue(rows and rows[-1]["agent_id"] == "hook_writer")
            self.assertIn("not authorized", rows[-1]["error"])
            self.assertNotIn("content-quality-bar\n", json.dumps(rows))

    def test_unknown_skill_and_path_traversal_rejected(self) -> None:
        for bad in ("does-not-exist", "../skills/hook-formulas", "../../etc/passwd", "", "Hook Formulas", None):
            with self.assertRaises(skills.SkillError):
                skills.load_skill(bad)  # type: ignore[arg-type]

    def test_unknown_agent_rejected_and_logged(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            log = Path(tmp) / "skill_failures.log"
            with self.assertRaises(skills.SkillError):
                skills.with_skills("no_such_agent", "BASE", env={"FITCHECK_SKILL_LOG": str(log)})
            self.assertTrue(log.exists())
            self.assertIn("unknown agent", log.read_text(encoding="utf-8"))

    def test_missing_skill_file_logged_and_fails_closed(self) -> None:
        orig = skills.SKILLS_DIR
        with tempfile.TemporaryDirectory() as tmp:
            skills.SKILLS_DIR = Path(tmp) / "skills"
            self.addCleanup(setattr, skills, "SKILLS_DIR", orig)
            log = Path(tmp) / "skill_failures.log"
            with self.assertRaises(skills.SkillError):
                skills.skills_prompt("competitor_scout", env={"FITCHECK_SKILL_LOG": str(log)})
            rows = [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()]
            self.assertEqual(rows[-1]["agent_id"], "competitor_scout")
            self.assertIn("missing", rows[-1]["error"])

    def test_context_budget_handling_fails_visibly(self) -> None:
        orig_pack, orig_total = skills.MAX_SKILL_PACK_CHARS, skills.MAX_SYSTEM_PROMPT_CHARS
        self.addCleanup(setattr, skills, "MAX_SKILL_PACK_CHARS", orig_pack)
        self.addCleanup(setattr, skills, "MAX_SYSTEM_PROMPT_CHARS", orig_total)
        with tempfile.TemporaryDirectory() as tmp:
            log = Path(tmp) / "fail.log"
            skills.MAX_SKILL_PACK_CHARS = 50
            with self.assertRaises(skills.SkillError):
                skills.skills_prompt("hook_writer", env={"FITCHECK_SKILL_LOG": str(log)})
            self.assertIn("context budget", log.read_text(encoding="utf-8"))
            skills.MAX_SKILL_PACK_CHARS = orig_pack
            skills.MAX_SYSTEM_PROMPT_CHARS = 10
            with self.assertRaises(skills.SkillError):
                skills.with_skills("hook_writer", "BASE", env={"FITCHECK_SKILL_LOG": str(log)})
        # current production prompts fit inside the configured budget
        skills.MAX_SKILL_PACK_CHARS, skills.MAX_SYSTEM_PROMPT_CHARS = orig_pack, orig_total
        for spec in AGENTS:
            self.assertLessEqual(len(skills.with_skills(spec.id, spec.system_prompt())), orig_total, spec.id)

    def test_tool_permissions_preserved_and_orchestrator_can_discover_skills(self) -> None:
        expected = ["reel_discovery", "research_evidence", "video_extract", "inspect_frames", "audio_transcribe", "save_research_report", "web_search_fetch", "competitor_intel"]
        self.assertEqual(agent_tools.TOOL_ALLOWLIST["competitor_scout"], expected)
        self.assertNotIn("verify_price", agent_tools.TOOL_ALLOWLIST["hook_writer"])
        self.assertEqual(len(agent_tools.TOOL_ALLOWLIST), 19)
        # loading skills never changes allowlists
        before = {k: list(v) for k, v in agent_tools.TOOL_ALLOWLIST.items()}
        skills.with_skills("hook_writer", "BASE")
        self.assertEqual(before, agent_tools.TOOL_ALLOWLIST)
        with tempfile.TemporaryDirectory() as tmp:
            env = {"FITCHECK_TOOL_LOG": str(Path(tmp) / "tool_failures.log")}
            denied = agent_tools.run_tool("hook_writer", "verify_price", {"query": "levis"}, env=env)
            self.assertFalse(denied["ok"])
            denied_skill = agent_tools.run_tool("hook_writer", "skills_list", env=env)
            self.assertFalse(denied_skill["ok"])
            ok = agent_tools.run_tool("orchestrator", "skills_list", env=env)
            self.assertTrue(ok["ok"])
            self.assertEqual(ok["result"]["errors"], [])
            self.assertEqual(len(ok["result"]["agents"]), 19)
            self.assertIn("content-quality-bar", ok["result"]["agents"]["hook_writer"])

    def test_telegram_route_goal_loads_orchestrator_skills_and_capabilities(self) -> None:
        fake = mock.MagicMock()
        fake.chat.return_value.content = "PLAN: outfit_planner -> looks"
        with mock.patch("boss_agent.text_brain.TextBrain.for_agent", return_value=fake):
            out = TelegramBossBot._route_goal(object(), "draft week 2")
        self.assertIn("PLAN", out)
        msgs = fake.chat.call_args[0][0]
        self.assertEqual(msgs[0]["role"], "system")
        self.assertIn("SKILL PACKS", msgs[0]["content"])
        self.assertIn("orchestration-routing", msgs[0]["content"])
        self.assertIn("skills=orchestration-routing", msgs[1]["content"])
        self.assertIn("draft week 2", msgs[1]["content"])

    def test_run_agent_dry_run_reports_skills(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(ROOT / "run_agent.py"), "--dry-run", "--agent", "compliance_checker", "--task", "Review draft"],
            cwd=str(ROOT), capture_output=True, text=True, timeout=60,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr[:300])
        self.assertIn("compliance-gate-playbook", proc.stdout)


class OutputValidationTests(unittest.TestCase):
    def test_valid_public_output_passes(self) -> None:
        text = "Hook: White tee fit off? | CTA: Follow and comment — TEE. No price. AI concept visuals."
        self.assertEqual(output_validation.validate_agent_output("hook_writer", text), [])

    def test_public_price_slur_delivery_and_banned_tool_rejected(self) -> None:
        cases = [
            "White tee Rs 499 only.", "This cheap tee is great.", "Comment TEE and I'll send the link in DM.",
            "Link in bio for the drop.", "Use CapCut to edit.", "Add a price: ₹599",
        ]
        for text in cases:
            errs = output_validation.validate_agent_output("caption_seo", text)
            self.assertTrue(errs, text)

    def test_agent_specific_checks(self) -> None:
        self.assertTrue(output_validation.validate_agent_output("compliance_checker", "Looks good, ship it."))
        self.assertEqual(output_validation.validate_agent_output("compliance_checker", "verdict: BLOCK — missing AI label, fix before publish"), [])
        self.assertTrue(output_validation.validate_agent_output("experiment_designer", "Test hook vs CTA and posting time."))
        self.assertEqual(output_validation.validate_agent_output("experiment_designer", "single variable: hook; stop rule: 3 pairs; primary metric: likes"), [])
        self.assertTrue(output_validation.validate_agent_output("analyst", "reach: 10000 this week"))
        self.assertIn("cold", " ".join(output_validation.validate_agent_output("dm_concierge", "cold dm all commenters now")).lower())
        self.assertTrue(output_validation.validate_agent_output("finance_tax", "Book pending commission as received this week."))
        self.assertTrue(output_validation.validate_agent_output("orchestrator", "Assign all work to hook_writer and publish today."))


if __name__ == "__main__":
    unittest.main()
