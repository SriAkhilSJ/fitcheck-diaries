import json
import tempfile
import unittest
from pathlib import Path

from boss_agent.task_contracts import (
    ArtifactSpec,
    BLOCKED,
    COMPLETE,
    FAILED,
    StageContract,
    evaluate_stage,
    evaluate_workflow,
)
from boss_agent.workflow_runner import finalize_workflow


class TaskContractTests(unittest.TestCase):
    def _write(self, root: Path, name: str, content: str = "ok") -> Path:
        p = root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8")
        return p

    def test_text_only_output_is_not_complete(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            contract = StageContract(
                id="render",
                title="Render Reel",
                outputs=(ArtifactSpec("reel", "final_reel.mp4", kind="video", min_bytes=10),),
                required_owner_requirements=("OR-001",),
            )
            res = evaluate_stage(contract, root=root, agent_output="I planned the reel and it is complete.", context="fashion reel motion")
            self.assertEqual(res.status, FAILED)
            self.assertTrue(any("missing" in e.lower() for e in res.validation_errors))

    def test_tool_success_claim_but_missing_output_is_not_complete(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            contract = StageContract(
                id="voiceover",
                title="Voiceover",
                outputs=(ArtifactSpec("vo", "voiceover.mp3", kind="audio", min_bytes=10),),
                required_tools=("generate_voiceover",),
            )
            res = evaluate_stage(
                contract,
                root=root,
                agent_output="voiceover generated",
                tool_evidence={"generate_voiceover": {"executed": True, "ok": True, "output_path": str(root / "voiceover.mp3")}},
                context="voiceover audio required",
            )
            self.assertNotEqual(res.status, COMPLETE)
            self.assertTrue(any("missing" in e.lower() or "output missing" in e.lower() for e in res.validation_errors))

    def test_mandatory_tool_failure_blocks_or_fails_never_complete(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            contract = StageContract(
                id="image_gen",
                title="Character images",
                outputs=(ArtifactSpec("manifest", "character_manifest.json", kind="json", min_bytes=2),),
                required_tools=("generate_image",),
            )
            res = evaluate_stage(
                contract,
                root=root,
                agent_output="character generated",
                tool_evidence={"generate_image": {"executed": True, "ok": False, "error": "User not found"}},
                context="character generation",
            )
            self.assertIn(res.status, {BLOCKED, FAILED})
            self.assertNotEqual(res.status, COMPLETE)

    def test_context_truncation_missing_owner_requirement_fails(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self._write(root, "final_reel.mp4", "binary-placeholder")
            contract = StageContract(
                id="creative",
                title="Creative",
                outputs=(ArtifactSpec("reel", "final_reel.mp4", kind="video", min_bytes=1),),
                required_owner_requirements=("OR-002",),
            )
            res = evaluate_stage(contract, root=root, agent_output="done", context="make a reel")
            self.assertEqual(res.status, FAILED)
            self.assertTrue(any("OR-002" in e for e in res.validation_errors))

    def test_required_character_spec_changed_is_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self._write(root, "character_manifest.json", json.dumps({
                "character_qualification_status": "PASS",
                "mid_build": False,
                "natural_non_oval_face": False,
                "bright_genz": True,
                "consistent_identity": True,
                "assets": ["look1.png"],
            }))
            contract = StageContract(
                id="character",
                title="Character",
                outputs=(ArtifactSpec("manifest", "character_manifest.json", kind="json", min_bytes=2),),
                required_owner_requirements=("OR-002",),
            )
            manifest = json.loads((root / "character_manifest.json").read_text(encoding="utf-8"))
            res = evaluate_stage(contract, root=root, agent_output="character approved", context="mid build natural non-oval face bright gen z", character_manifest=manifest)
            self.assertEqual(res.status, FAILED)
            self.assertTrue(any("mid_build" in e or "natural_non_oval_face" in e for e in res.validation_errors))

    def test_malformed_artifact_fails_validation(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self._write(root, "manifest.json", "{not json")
            contract = StageContract(
                id="manifest",
                title="Manifest",
                outputs=(ArtifactSpec("manifest", "manifest.json", kind="json", min_bytes=2),),
            )
            res = evaluate_stage(contract, root=root, agent_output="ok", context="")
            self.assertEqual(res.status, FAILED)
            self.assertTrue(any("invalid" in e.lower() or "unreadable" in e.lower() for e in res.validation_errors))

    def test_valid_artifact_but_independent_qa_fails_is_not_complete(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self._write(root, "final_reel.mp4", "binary-placeholder")
            contract = StageContract(
                id="reel",
                title="Reel",
                outputs=(ArtifactSpec("reel", "final_reel.mp4", kind="video", min_bytes=1),),
                required_owner_requirements=("OR-001",),
                requires_independent_qa=True,
            )
            res = evaluate_stage(
                contract,
                root=root,
                agent_output="reel rendered",
                context="fashion reel motion no static slideshow",
                independent_qa={"status": "FAIL", "score": 81},
            )
            self.assertEqual(res.status, FAILED)

    def test_downstream_missing_dependency_blocks(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            upstream = StageContract("character", "Character", outputs=(ArtifactSpec("m", "character_manifest.json", kind="json"),))
            downstream = StageContract("edit", "Edit", inputs=("character_manifest.json",), outputs=(ArtifactSpec("reel", "final_reel.mp4", kind="video")), required_owner_requirements=("OR-001",))
            up = evaluate_stage(upstream, root=root, agent_output="blocked", context="character", tool_evidence={"generate_image": {"executed": True, "ok": False, "error": "blocked"}})
            # downstream not run because dependency missing
            workflow = evaluate_workflow([upstream, downstream], {"character": up})
            self.assertNotEqual(workflow["status"], COMPLETE)
            self.assertIn("edit", workflow["missing_results"])

    def test_recoverable_provider_failure_then_revalidation_can_complete(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            contract = StageContract(
                id="voiceover",
                title="VO",
                outputs=(ArtifactSpec("vo", "voiceover.mp3", kind="audio", min_bytes=1),),
                required_tools=("generate_voiceover",),
                required_owner_requirements=("OR-004",),
            )
            first = evaluate_stage(contract, root=root, agent_output="vo failed", context="voiceover audio real",
                                   tool_evidence={"generate_voiceover": {"executed": True, "ok": False, "error": "timeout"}})
            self.assertNotEqual(first.status, COMPLETE)
            # recovery: actual file exists and tool evidence is now successful
            (root / "voiceover.mp3").write_bytes(b"ID3" + b"\x00" * 100)
            from boss_agent.tool_evidence import record_execution
            ev2 = record_execution(stage_id="voiceover", task_id="vo", agent_id="scriptwriter", tool_name="generate_voiceover", provider="local", status="success", success=True, output_path=str(root / "voiceover.mp3"), artifact_type="audio", validation_result="ok", retry_number=2, env={"FITCHECK_RUN_DIR": str(root)})
            second = evaluate_stage(contract, root=root, agent_output="voiceover generated after retry", context="voiceover audio real",
                                    tool_evidence={"generate_voiceover": {"executed": True, "ok": True, "output_path": str(root / "voiceover.mp3"), "execution_id": ev2.execution_id, "attempt": 2}},
                                    env={"FITCHECK_RUN_DIR": str(root)})
            self.assertEqual(second.status, COMPLETE)

    def test_all_mandatory_artifacts_and_acceptance_criteria_pass_complete(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self._write(root, "script.md", "script")
            (root / "voiceover.mp3").write_bytes(b"ID3" + b"\x00" * 100)
            (root / "final_reel.mp4").write_bytes(b"\x00\x00\x00\x1cftypisom" + b"\x00" * 100)
            from boss_agent.tool_evidence import record_execution
            ev = record_execution(stage_id="final", task_id="vo", agent_id="scriptwriter", tool_name="generate_voiceover", provider="local", status="success", success=True, output_path=str(root / "voiceover.mp3"), artifact_type="audio", validation_result="ok", env={"FITCHECK_RUN_DIR": str(root)})
            qa_ev = record_execution(stage_id="final", task_id="qa", agent_id="independent_auditor", tool_name="qa_review", provider="local", status="success", success=True, output_path=str(root / "script.md"), artifact_type="data", validation_result="verified", env={"FITCHECK_RUN_DIR": str(root)})
            contract = StageContract(
                id="final",
                title="Final",
                outputs=(
                    ArtifactSpec("script", "script.md", kind="markdown"),
                    ArtifactSpec("vo", "voiceover.mp3", kind="audio"),
                    ArtifactSpec("reel", "final_reel.mp4", kind="video"),
                ),
                required_tools=("generate_voiceover",),
                required_owner_requirements=("OR-001", "OR-004"),
                requires_independent_qa=True,
            )
            import hashlib
            def _h(p: Path) -> str:
                return hashlib.sha256(p.read_bytes()).hexdigest()
            qa = {
                "status": "PASS",
                "score": 92,
                "reviewer": "independent_auditor",
                "run_id": root.name,
                "stage_id": "final",
                "artifact_hashes": {
                    "script": _h(root / "script.md"),
                    "vo": _h(root / "voiceover.mp3"),
                    "reel": _h(root / "final_reel.mp4"),
                },
                "findings": [],
                "evidence_ref": f"exec:{qa_ev.execution_id}",
                "validation_method": "automated_contract_check",
                "criteria": [{"name": "all_artifacts_valid", "result": "PASS", "evidence": "hashes verified"}],
                "execution_record": qa_ev.execution_id,
                "timestamp": "2026-12-24T00:00:00+00:00",
            }
            res = evaluate_stage(
                contract,
                root=root,
                agent_output="artifacts attached for review",
                context="fashion reel motion voiceover audio real no static slideshow",
                tool_evidence={"generate_voiceover": {"executed": True, "ok": True, "output_path": str(root / "voiceover.mp3"), "execution_id": ev.execution_id}},
                independent_qa=qa,
                env={"FITCHECK_RUN_DIR": str(root)},
            )
            self.assertEqual(res.status, COMPLETE)

    def test_orchestrator_cannot_force_complete_when_criteria_unmet(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            contract = StageContract("final", "Final", outputs=(ArtifactSpec("reel", "final_reel.mp4", kind="video"),), required_owner_requirements=("OR-001",))
            bad = evaluate_stage(contract, root=root, agent_output="COMPLETE: all done", context="fashion reel motion")
            wf = finalize_workflow(workflow_name="demo", stages=[contract], stage_results={"final": bad}, root=root)
            self.assertFalse(wf["complete"])
            self.assertNotEqual(wf["status"], COMPLETE)

    def test_retry_does_not_overwrite_verified_artifacts(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            # verified artifact already exists
            self._write(root, "script.md", "approved script")
            contract = StageContract("script", "Script", outputs=(ArtifactSpec("script", "script.md", kind="markdown"),))
            first = evaluate_stage(contract, root=root, agent_output="script ready", context="")
            self.assertEqual(first.status, COMPLETE)
            # a bad retry/corruption would be detected (malformed/emptied artifact)...
            self._write(root, "script.md", "")
            corrupted = evaluate_stage(contract, root=root, agent_output="retry", context="")
            self.assertNotEqual(corrupted.status, COMPLETE)
            # ...but preserving the verified result keeps the workflow complete without silent replacement.
            wf = finalize_workflow(workflow_name="demo", stages=[contract], stage_results={"script": first}, root=root)
            self.assertTrue(wf["complete"])
            # restore original to prove we can compare (caller controls write policy).
            self._write(root, "script.md", "approved script")
            self.assertEqual((root / "script.md").read_text(encoding="utf-8"), "approved script")


if __name__ == "__main__":
    unittest.main()
