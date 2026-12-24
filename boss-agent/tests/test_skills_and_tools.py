"""Offline tests for content-pod skill packs + live-data agent tools."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from boss_agent import agent_tools, products, skills  # noqa: E402
from boss_agent.agent_tools import verify_price  # noqa: E402


class SkillPackTests(unittest.TestCase):
    def test_every_mapped_skill_file_exists_and_has_content(self) -> None:
        self.assertTrue(skills.AGENT_SKILLS, "registry empty")
        for agent_id, packs in skills.AGENT_SKILLS.items():
            self.assertTrue(packs, f"{agent_id} has no skills")
            for name in packs:
                path = skills.skill_path(name)
                self.assertTrue(path.is_file(), f"missing {path}")
                text = skills.load_skill(name)
                self.assertGreater(len(text), 300, f"{name} too short")
                self.assertIn("##", text, f"{name} lacks sections")

    def test_content_pod_agents_are_mapped(self) -> None:
        for agent_id in (
            "hook_writer",
            "scriptwriter",
            "storyboarder",
            "outfit_planner",
            "editor_copilot",
            "caption_seo",
            "ai_lookbook_producer",
        ):
            self.assertTrue(skills.skill_names(agent_id), f"no skills for {agent_id}")
            self.assertTrue(skills.skills_prompt(agent_id))

    def test_all_agents_have_skills_and_unknown_agent_is_rejected(self) -> None:
        from boss_agent.agent_specs import AGENTS

        for spec in AGENTS:
            self.assertTrue(skills.skill_names(spec.id), f"no skills for {spec.id}")
            self.assertTrue(skills.skills_prompt(spec.id))
        with self.assertRaises(skills.SkillError):
            skills.skill_names("not_an_agent")
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(skills.SkillError):
                skills.with_skills("not_an_agent", "BASE", env={"FITCHECK_SKILL_LOG": str(Path(tmp) / "fail.log")})

    def test_with_skills_appends_pack(self) -> None:
        out = skills.with_skills("hook_writer", "BASE PROMPT")
        self.assertTrue(out.startswith("BASE PROMPT"))
        self.assertIn("SKILL PACKS", out)
        self.assertIn("### SKILL: hook-formulas", out)
        self.assertIn("### SKILL: content-quality-bar", out)

    def test_load_skill_missing_raises(self) -> None:
        with self.assertRaises(skills.SkillError):
            skills.load_skill("does-not-exist")

    def test_skill_contains_no_price_rule(self) -> None:
        bar = skills.load_skill("content-quality-bar")
        low = bar.lower()
        for needle in ("zero prices", "ai concept visuals", "affiliate", "no price"):
            self.assertIn(needle, low)
        for bad in ("Rs 421", "Rs 998", "Rs 599", "Rs 100", "₹421"):
            self.assertNotIn(bad, bar)

    def test_all_skills_lists_files(self) -> None:
        names = skills.all_skills()
        self.assertIn("hook-formulas", names)
        self.assertIn("caption-seo-pack", names)


class AgentToolsTests(unittest.TestCase):
    def setUp(self) -> None:
        self._orig_dir = products.PRODUCTS_DIR
        self.tmp = tempfile.TemporaryDirectory()
        products.PRODUCTS_DIR = Path(self.tmp.name)
        self.addCleanup(self.tmp.cleanup)
        self.addCleanup(setattr, products, "PRODUCTS_DIR", self._orig_dir)

    def test_truth_table_has_all_four_verified_skus(self) -> None:
        text = agent_tools.truth_table()
        for needle in ("Levi's", "421", "Beyoung Black", "998", "Beyoung Classic", "599", "SPECTATOR", "100", "23 Dec 2026"):
            self.assertIn(needle, text)

    def test_verify_price_found(self) -> None:
        res = agent_tools.verify_price("levis white tee")
        self.assertTrue(res["found"])
        self.assertEqual(res["matches"][0]["price"], 421)
        res2 = agent_tools.verify_price("beyoung polo")
        self.assertTrue(res2["found"])
        self.assertEqual(res2["matches"][0]["id"], "beyoung_white_polo")

    def test_verify_price_unknown(self) -> None:
        res = agent_tools.verify_price("brown suede jacket")
        self.assertFalse(res["found"])
        self.assertIn("UNKNOWN", res["note"])
        self.assertEqual(agent_tools.verify_price("")["found"], False)

    def test_asset_inventory_filters_tiny_and_wrong_ext(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "look-01.png").write_bytes(b"x" * 900)
            (d / "tiny.jpg").write_bytes(b"x" * 10)
            (d / "notes.txt").write_text("hi", encoding="utf-8")
            rows = agent_tools.asset_inventory(d)
        self.assertEqual([r["name"] for r in rows], ["look-01.png"])

    def test_asset_inventory_missing_dir_empty(self) -> None:
        self.assertEqual(agent_tools.asset_inventory(Path(tempfile.gettempdir()) / "no-such-folder-xyz"), [])

    def test_tool_brief_for_hook_writer_is_price_free_content_brief(self) -> None:
        brief = agent_tools.tool_brief("hook_writer")
        self.assertIn("SELECTED PRODUCTS", brief)
        self.assertNotIn("VERIFIED TRUTH", brief)
        self.assertNotIn("Rs 421", brief)
        self.assertNotIn("421", brief)

    def test_content_brief_includes_selected_product_images_without_price(self) -> None:
        products.save_selected(["levis_white_tee"])
        folder = products.PRODUCTS_DIR / "levis_white_tee"
        folder.mkdir(parents=True)
        (folder / "front.jpg").write_bytes(b"x" * 900)
        brief = agent_tools.tool_brief("caption_seo")
        self.assertIn("Levi's", brief)
        self.assertIn("soft pure cotton", brief)
        self.assertIn("front.jpg", brief)
        self.assertNotIn("421", brief)
        self.assertNotIn("Rs ", brief)

    def test_private_truth_agents_still_get_verified_truth(self) -> None:
        brief = agent_tools.tool_brief("compliance_checker")
        self.assertIn("VERIFIED TRUTH", brief)
        self.assertIn("Rs 421", brief)
        brief2 = agent_tools.tool_brief("affiliate_ops")
        self.assertIn("VERIFIED TRUTH", brief2)

    def test_tool_brief_for_storyboarder_lists_assets(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            pkg = Path(tmp)
            (pkg / "images").mkdir()
            (pkg / "images" / "look-01.png").write_bytes(b"x" * 900)
            brief = agent_tools.tool_brief("storyboarder", package_dir=pkg)
        self.assertIn("ASSET INVENTORY", brief)
        self.assertIn("look-01.png", brief)

    def test_tool_brief_for_lookbook_producer_mentions_balance_status(self) -> None:
        brief = agent_tools.tool_brief("ai_lookbook_producer")
        self.assertIn("IMAGE TOOL STATUS", brief)
        self.assertIn("balance is empty", brief)
        self.assertIn("SELECTED PRODUCTS", brief)

    def test_inject_tools_noop_for_agent_without_tools(self) -> None:
        self.assertEqual(agent_tools.inject_tools("community_manager", "PROMPT"), "PROMPT")

    def test_inject_tools_appends_block_without_prices(self) -> None:
        out = agent_tools.inject_tools("caption_seo", "PROMPT")
        self.assertTrue(out.startswith("PROMPT"))
        self.assertIn("TOOL RESULTS", out)
        self.assertIn("SELECTED PRODUCTS", out)
        self.assertNotIn("Rs 421", out)


if __name__ == "__main__":
    unittest.main()
