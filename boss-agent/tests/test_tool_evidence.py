import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from boss_agent.tool_evidence import (
    evidence_for_tool,
    ledger_path,
    load_ledger,
    record_execution,
    verify_evidence,
    verify_ledger,
)


class ToolEvidenceTests(unittest.TestCase):
    def test_record_execution_writes_ledger(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            env = {"FITCHECK_RUN_DIR": str(root)}
            ev = record_execution(
                stage_id="F_voiceover",
                task_id="generate_vo",
                agent_id="scriptwriter",
                tool_name="generate_voiceover",
                provider="local",
                model_or_version="edge-tts",
                status="success",
                success=True,
                output_path=str(root / "voiceover.mp3"),
                artifact_type="audio",
                validation_result="ok",
                env=env,
            )
            # create the output file so hash matches
            (root / "voiceover.mp3").write_bytes(b"fake mp3")
            self.assertTrue(ev.execution_id)
            self.assertEqual(ev.tool_name, "generate_voiceover")
            # re-read ledger
            records = load_ledger(env)
            self.assertEqual(len(records), 1)
            self.assertEqual(records[0]["tool_name"], "generate_voiceover")
            self.assertEqual(records[0]["agent_id"], "scriptwriter")

    def test_verify_evidence_rejects_hash_mismatch(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            env = {"FITCHECK_RUN_DIR": str(root)}
            (root / "voiceover.mp3").write_bytes(b"original")
            ev = record_execution(
                stage_id="F", task_id="t", agent_id="a", tool_name="generate_voiceover",
                provider="local", status="success", success=True,
                output_path=str(root / "voiceover.mp3"), artifact_type="audio",
                validation_result="ok", env=env,
            )
            # tamper the file
            (root / "voiceover.mp3").write_bytes(b"tampered")
            errors = verify_evidence(ev.to_dict())
            self.assertTrue(any("hash mismatch" in e for e in errors))

    def test_verify_evidence_rejects_missing_output(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            env = {"FITCHECK_RUN_DIR": str(root)}
            ev = record_execution(
                stage_id="F", task_id="t", agent_id="a", tool_name="generate_image",
                provider="local", status="success", success=True,
                output_path=str(root / "missing.png"), artifact_type="image",
                validation_result="ok", env=env,
            )
            errors = verify_evidence(ev.to_dict())
            self.assertTrue(any("missing" in e.lower() or "empty" in e.lower() for e in errors))

    def test_fabricated_evidence_without_ledger_entry_is_detected(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            env = {"FITCHECK_RUN_DIR": str(root)}
            # No ledger entry exists
            fake_evidence = {
                "execution_id": "fake-uuid",
                "stage_id": "F",
                "task_id": "t",
                "agent_id": "a",
                "tool_name": "generate_voiceover",
                "provider": "local",
                "model_or_version": "",
                "started_at": "2026-01-01T00:00:00+00:00",
                "completed_at": "2026-01-01T00:00:01+00:00",
                "status": "success",
                "success": True,
                "error": "",
                "output_path": str(root / "voiceover.mp3"),
                "output_hash": "deadbeef",
                "artifact_type": "audio",
                "validation_result": "ok",
                "retry_number": 0,
                "provenance": {},
            }
            (root / "voiceover.mp3").write_bytes(b"fake")
            errors = verify_evidence(fake_evidence)
            self.assertTrue(any("hash mismatch" in e for e in errors))

    def test_success_false_with_success_status_is_rejected(self):
        ev_dict = {
            "execution_id": "x", "agent_id": "a", "tool_name": "t",
            "started_at": "2026-01-01T00:00:00+00:00", "completed_at": "2026-01-01T00:00:01+00:00",
            "status": "success", "success": False, "error": "",
            "output_path": "", "validation_result": "ok",
        }
        errors = verify_evidence(ev_dict)
        self.assertTrue(any("success=False but status claims success" in e for e in errors))

    def test_failure_without_error_is_rejected(self):
        ev_dict = {
            "execution_id": "x", "agent_id": "a", "tool_name": "t",
            "started_at": "2026-01-01T00:00:00+00:00", "completed_at": "2026-01-01T00:00:01+00:00",
            "status": "failure", "success": False, "error": "",
            "output_path": "", "validation_result": "",
        }
        errors = verify_evidence(ev_dict)
        self.assertTrue(any("failure status has no error detail" in e for e in errors))

    def test_verify_ledger_aggregates_errors(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            env = {"FITCHECK_RUN_DIR": str(root)}
            # good record
            (root / "good.mp3").write_bytes(b"good")
            record_execution(
                stage_id="s", task_id="t", agent_id="a", tool_name="gen",
                provider="local", status="success", success=True,
                output_path=str(root / "good.mp3"), artifact_type="audio",
                validation_result="ok", env=env,
            )
            # bad record (missing output)
            record_execution(
                stage_id="s", task_id="t", agent_id="a", tool_name="gen2",
                provider="local", status="success", success=True,
                output_path=str(root / "missing.mp3"), artifact_type="audio",
                validation_result="ok", env=env,
            )
            result = verify_ledger(env)
            self.assertFalse(result["ok"])
            self.assertEqual(result["count"], 2)
            self.assertTrue(any("missing" in e.lower() or "empty" in e.lower() for e in result["errors"]))

    def test_evidence_for_tool_filters(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            env = {"FITCHECK_RUN_DIR": str(root)}
            record_execution(stage_id="s1", task_id="t1", agent_id="a1", tool_name="tool_a",
                            provider="local", status="success", success=True, env=env)
            record_execution(stage_id="s2", task_id="t2", agent_id="a2", tool_name="tool_b",
                            provider="local", status="success", success=True, env=env)
            matches = evidence_for_tool("tool_a", env=env)
            self.assertEqual(len(matches), 1)
            self.assertEqual(matches[0]["tool_name"], "tool_a")

    def test_ledger_path_none_without_env(self):
        # Without env, ledger_path returns None (no FITCHECK_RUN_DIR set)
        import os
        old = os.environ.pop("FITCHECK_TOOL_LEDGER", None)
        old2 = os.environ.pop("FITCHECK_RUN_DIR", None)
        try:
            self.assertIsNone(ledger_path({}))
        finally:
            if old: os.environ["FITCHECK_TOOL_LEDGER"] = old
            if old2: os.environ["FITCHECK_RUN_DIR"] = old2


if __name__ == "__main__":
    unittest.main()
