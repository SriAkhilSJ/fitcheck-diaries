"""Tests for ChatGPT Images owner-assisted ingest, bounded revision loop, and Option B policy."""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from PIL import Image

from boss_agent import course_lessons
from boss_agent.chatgpt_asset_ingest import SceneAssetRequest, build_asset_manifest
from boss_agent.intelligence_studio import run_intelligence_studio
from boss_agent.text_brain import BrainResult


class ChatGPTAssetIngestTests(unittest.TestCase):
    def test_valid_vertical_images_and_missing_scene_detection(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            img1 = root / "s1.png"
            img2 = root / "s2_horizontal.png"
            bad = root / "fake.png"
            Image.new("RGB", (1080, 1920), (245, 239, 225)).save(img1)
            Image.new("RGB", (1920, 1080), (245, 239, 225)).save(img2)
            bad.write_text("not an image", encoding="utf-8")

            manifest = build_asset_manifest(
                concept_id="CON-TEST-1",
                requests=[
                    SceneAssetRequest("scene_1", str(img1), "faceless winter layer", "white tee + olive overshirt"),
                    SceneAssetRequest("scene_2", str(img2), "horizontal", "invalid"),
                    SceneAssetRequest("scene_3", str(bad), "fake", "invalid"),
                ],
                expected_scene_ids=["scene_1", "scene_2", "scene_3", "scene_4"],
                out_manifest=root / "chatgpt_manifest.json",
            )
            self.assertEqual(manifest["mode"], "OWNER_ASSISTED")
            self.assertIn("NONE", manifest["api_integration"])
            self.assertEqual(manifest["asset_count"], 1)
            self.assertEqual(manifest["assets"][0]["source"], "chatgpt_images_owner_assisted")
            self.assertEqual(manifest["missing_scenes"], ["scene_4"])
            self.assertFalse(manifest["complete"])
            self.assertTrue((root / "chatgpt_manifest.json").is_file())


class BoundedRevisionCycleTests(unittest.TestCase):
    def test_analyst_revise_triggers_one_bounded_revision_and_stops(self) -> None:
        calls: list[str] = []

        class _ReviseBrain:
            def __init__(self, agent_id: str) -> None:
                self.agent_id = agent_id

            def chat(self, messages, max_tokens=1200, temperature=0.4):  # noqa: ANN001
                calls.append(self.agent_id)
                if self.agent_id == "analyst":
                    return BrainResult(content="REVISE: fix shot alignment", model="fix", provider="fixture")
                return BrainResult(content=f"[{self.agent_id}] draft", model="fix", provider="fixture")

        with tempfile.TemporaryDirectory() as td:
            res = run_intelligence_studio(
                topic="winter layering",
                out_dir=Path(td),
                brain_factory=lambda aid, _env: _ReviseBrain(aid),
                max_revisions=1,
            )
            self.assertEqual(res["initial_critique_verdict"], "REVISE")
            self.assertEqual(res["critique_verdict"], "REVISE")
            self.assertEqual(res["revision_count"], 1)
            self.assertEqual(calls.count("analyst"), 2)  # initial + 1 re-critique, NO endless loop
            stage_names = [t["stage"] for t in res["turns"]]
            self.assertIn("revision_1", stage_names)
            self.assertIn("critique_r1", stage_names)

    def test_analyst_revise_then_pass(self) -> None:
        analyst_seen = {"n": 0}

        class _PassAfterReviseBrain:
            def __init__(self, agent_id: str) -> None:
                self.agent_id = agent_id

            def chat(self, messages, max_tokens=1200, temperature=0.4):  # noqa: ANN001
                if self.agent_id == "analyst":
                    analyst_seen["n"] += 1
                    if analyst_seen["n"] == 1:
                        return BrainResult(content="REVISE: hook mismatch", model="fix", provider="fixture")
                    return BrainResult(content="PASS: all defects resolved", model="fix", provider="fixture")
                return BrainResult(content=f"[{self.agent_id}] ok", model="fix", provider="fixture")

        with tempfile.TemporaryDirectory() as td:
            res = run_intelligence_studio(
                topic="winter",
                out_dir=Path(td),
                brain_factory=lambda aid, _env: _PassAfterReviseBrain(aid),
                max_revisions=1,
            )
            self.assertEqual(res["initial_critique_verdict"], "REVISE")
            self.assertEqual(res["critique_verdict"], "PASS")
            self.assertEqual(res["revision_count"], 1)

    def test_caption_seo_lessons_match_option_b_no_baked_banner(self) -> None:
        text = " ".join(course_lessons.COURSE_LESSONS["caption_seo"]).lower()
        self.assertIn("option b", text)
        self.assertIn("do not bake", text)
        self.assertNotIn("goes in two places", text)


if __name__ == "__main__":
    unittest.main()
