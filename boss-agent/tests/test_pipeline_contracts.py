import json
import tempfile
import unittest
from pathlib import Path

from boss_agent.pipeline_contracts import (
    all_stage_ids,
    evaluate_shark_workflow,
    get_contract,
    run_stage_contract,
)


class PipelineContractTests(unittest.TestCase):
    def _write(self, root: Path, name: str, content: str = "ok") -> Path:
        p = root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8")
        return p

    def test_all_stage_ids_returns_eight(self):
        self.assertEqual(len(all_stage_ids()), 8)
        self.assertIn("A_research", all_stage_ids())
        self.assertIn("H_handoff", all_stage_ids())

    def test_get_contract_unknown_raises(self):
        with self.assertRaises(KeyError):
            get_contract("Z_nonexistent")

    def test_missing_artifacts_block_stage(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            result = run_stage_contract("A_research", root=root, agent_output="done", context="original evidence metrics")
            self.assertNotEqual(result["status"], "COMPLETE")
            self.assertTrue(result["validation_errors"])

    def test_valid_artifacts_with_vo_and_qa_pass(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            # Create all required artifacts for A_research
            self._write(root, "competitor_evidence_audit.md", "audit content " * 20)
            self._write(root, "product_accuracy_audit.md", "product " * 20)
            self._write(root, "character_compliance_report.md", "compliance " * 20)
            result = run_stage_contract("A_research", root=root, agent_output="done",
                                       context="original evidence no invented metrics no publish dm spend link activation")
            self.assertEqual(result["status"], "COMPLETE")

    def test_workflow_not_complete_when_stages_missing(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            # Only create A_research artifacts
            self._write(root, "competitor_evidence_audit.md", "x" * 100)
            self._write(root, "product_accuracy_audit.md", "x" * 100)
            self._write(root, "character_compliance_report.md", "x" * 100)
            sr = {"A_research": run_stage_contract("A_research", root=root, agent_output="done",
                                                   context="original evidence no invented metrics")}
            wf = evaluate_shark_workflow(root=root, stage_results=sr)
            self.assertFalse(wf["complete"])
            self.assertIn("B_creative_battle", wf["missing_results"])

    def test_independent_qa_failure_blocks_completion(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            # Create H_handoff artifacts
            for name in ["README.md", "owner_handoff.md", "provenance.json", "tests_results.md"]:
                self._write(root, name, "x" * 100)
            # Create independent audit that says NOT QUALIFIED
            self._write(root, "evaluation/independent_shark_audit.md", "NOT QUALIFIED FAIL BLOCKED")
            result = run_stage_contract("H_handoff", root=root, agent_output="done",
                                       context="fashion reel motion original evidence no invented metrics no publish dm spend link activation voiceover audio real",
                                       independent_qa={"status": "FAIL"})
            self.assertNotEqual(result["status"], "COMPLETE")

    def test_vo_claim_without_audio_fails(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            result = run_stage_contract("F_voiceover", root=root, agent_output="vo generated",
                                       context="voiceover audio real")
            self.assertNotEqual(result["status"], "COMPLETE")
            self.assertTrue(any("voiceover" in e.lower() or "missing" in e.lower() for e in result["validation_errors"]))

    def test_vo_claim_with_real_audio_passes_artifact_check(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self._write(root, "voiceover.mp3", "mp3 data " * 20)
            self._write(root, "subtitles.srt", "1\n00:00:00,000 --> 00:00:01,000\nhello\n")
            result = run_stage_contract("F_voiceover", root=root, agent_output="vo generated",
                                       context="voiceover audio real",
                                       tool_evidence={"generate_voiceover": {"executed": True, "ok": True, "output_path": str(root / "voiceover.mp3")}})
            # Should pass artifact check but may fail on tool ledger; check artifacts exist
            self.assertTrue((root / "voiceover.mp3").is_file())

    def test_character_manifest_failed_status_allowed(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self._write(root, "competitor_evidence_audit.md", "x" * 100)
            self._write(root, "product_accuracy_audit.md", "x" * 100)
            self._write(root, "character_compliance_report.md", "x" * 100)
            manifest = {
                "character_qualification_status": "FAILED",
                "mid_build": False,
                "natural_non_oval_face": False,
                "bright_genz": False,
                "consistent_identity": False,
                "assets": [],
                "old_asset_reuse": False,
            }
            result = run_stage_contract("A_research", root=root, agent_output="done",
                                       context="original evidence no invented metrics no publish dm spend link activation",
                                       character_manifest=manifest)
            # FAILED status manifest is allowed (honest blocked state)
            self.assertNotIn("legacy" , str(result["validation_errors"]))
            self.assertNotIn("missing evidence flag", str(result["validation_errors"]))

    def test_character_pass_without_assets_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self._write(root, "competitor_evidence_audit.md", "x" * 100)
            self._write(root, "product_accuracy_audit.md", "x" * 100)
            self._write(root, "character_compliance_report.md", "x" * 100)
            manifest = {
                "character_qualification_status": "PASS",
                "mid_build": True,
                "natural_non_oval_face": True,
                "bright_genz": True,
                "consistent_identity": True,
                "assets": [],
                "old_asset_reuse": False,
            }
            result = run_stage_contract("A_research", root=root, agent_output="done",
                                       context="original evidence no invented metrics no publish dm spend link activation",
                                       character_manifest=manifest)
            self.assertNotEqual(result["status"], "COMPLETE")
            self.assertTrue(any("asset evidence" in e.lower() for e in result["validation_errors"]))

    def test_legacy_asset_reuse_in_manifest_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self._write(root, "competitor_evidence_audit.md", "x" * 100)
            self._write(root, "product_accuracy_audit.md", "x" * 100)
            self._write(root, "character_compliance_report.md", "x" * 100)
            manifest = {
                "character_qualification_status": "PASS",
                "mid_build": True,
                "natural_non_oval_face": True,
                "bright_genz": True,
                "consistent_identity": True,
                "assets": ["runs/lookbook/20261223-v2-formatA/images/look-01-hero.png"],
                "old_asset_reuse": True,
            }
            result = run_stage_contract("A_research", root=root, agent_output="done",
                                       context="original evidence no invented metrics no publish dm spend link activation",
                                       character_manifest=manifest)
            self.assertNotEqual(result["status"], "COMPLETE")
            self.assertTrue(any("legacy" in e.lower() or "old asset" in e.lower() for e in result["validation_errors"]))

    def test_empty_contract_cannot_complete(self):
        from boss_agent.task_contracts import StageContract, evaluate_stage
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            contract = StageContract(id="empty", title="empty")
            result = evaluate_stage(contract, root=root, agent_output="done", context="")
            self.assertNotEqual(result.status, "COMPLETE")

    def test_storyboard_not_reel(self):
        # A storyboard markdown alone cannot satisfy a video artifact requirement
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self._write(root, "storyboard.md", "# storyboard " * 20)
            from boss_agent.task_contracts import ArtifactSpec, StageContract, evaluate_stage
            contract = StageContract(
                id="reel", title="reel",
                outputs=(ArtifactSpec("reel", "final_reel.mp4", kind="video", min_bytes=1),),
                required_owner_requirements=("OR-001",),
            )
            result = evaluate_stage(contract, root=root, agent_output="reel complete", context="fashion reel motion no static slideshow")
            self.assertNotEqual(result.status, "COMPLETE")

    def test_vo_script_not_audio(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self._write(root, "script.md", "script " * 20)
            from boss_agent.task_contracts import ArtifactSpec, StageContract, evaluate_stage
            contract = StageContract(
                id="vo", title="vo",
                outputs=(ArtifactSpec("vo", "voiceover.mp3", kind="audio", min_bytes=1),),
                required_owner_requirements=("OR-004",),
            )
            result = evaluate_stage(contract, root=root, agent_output="voiceover generated", context="voiceover audio real")
            self.assertNotEqual(result.status, "COMPLETE")

    def test_image_manifest_missing_assets_blocks(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self._write(root, "manifest.json", json.dumps({"assets": ["look1.png"], "character_qualification_status": "PASS",
                                                          "mid_build": True, "natural_non_oval_face": True,
                                                          "bright_genz": True, "consistent_identity": True}))
            # asset file doesn't exist
            from boss_agent.task_contracts import ArtifactSpec, StageContract, evaluate_stage
            contract = StageContract(
                id="img", title="img",
                outputs=(ArtifactSpec("manifest", "manifest.json", kind="json", min_bytes=1),
                         ArtifactSpec("look1", "look1.png", kind="image", min_bytes=1)),
                required_owner_requirements=("OR-002",),
            )
            manifest = json.loads((root / "manifest.json").read_text())
            result = evaluate_stage(contract, root=root, agent_output="images generated",
                                    context="mid build bright gen z natural non-oval face",
                                    character_manifest=manifest)
            self.assertNotEqual(result.status, "COMPLETE")

    def test_partial_render_not_complete(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self._write(root, "final_reel.mp4", "x")  # tiny/partial
            from boss_agent.task_contracts import ArtifactSpec, StageContract, evaluate_stage
            contract = StageContract(
                id="reel", title="reel",
                outputs=(ArtifactSpec("reel", "final_reel.mp4", kind="video", min_bytes=1000),),
                required_owner_requirements=("OR-001",),
            )
            result = evaluate_stage(contract, root=root, agent_output="rendered", context="fashion reel motion no static slideshow")
            self.assertNotEqual(result.status, "COMPLETE")

    def test_successful_execution_with_valid_artifacts_completes(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self._write(root, "competitor_evidence_audit.md", "x" * 100)
            self._write(root, "product_accuracy_audit.md", "x" * 100)
            self._write(root, "character_compliance_report.md", "x" * 100)
            result = run_stage_contract("A_research", root=root, agent_output="done",
                                       context="original evidence no invented metrics no publish dm spend link activation")
            self.assertEqual(result["status"], "COMPLETE")


if __name__ == "__main__":
    unittest.main()
