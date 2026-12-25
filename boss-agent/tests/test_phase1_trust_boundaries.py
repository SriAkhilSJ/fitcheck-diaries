"""Adversarial proof tests for Phase 1 trust boundaries (RB-1, RB-2, RB-5, RB-7, legacy)."""
from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

from boss_agent import agent_tools, publisher
from boss_agent.action_policy import (
    ApprovalToken,
    ExternalActionDenied,
    check_external_action,
    issue_owner_approval,
    require_external_action,
)
from boss_agent.legacy_guard import (
    LegacyBypassBlocked,
    assert_legacy_external_action_blocked,
    require_legacy_draft_only,
)
from boss_agent.owner_requirements import validate_structured_qa_result
from boss_agent.task_contracts import (
    ArtifactSpec,
    COMPLETE,
    FAILED,
    StageContract,
    evaluate_stage,
)
from boss_agent.tool_evidence import (
    LedgerError,
    record_execution,
    verify_evidence,
    verify_ledger,
)

FAKE_MP4 = b"\x00\x00\x00\x20ftypisom" + b"\x00" * 12000
FAKE_MP3 = b"ID3\x03\x00\x00\x00\x00\x00\x00" + b"\x00" * 512


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class RB1LedgerTrustBoundaryTests(unittest.TestCase):
    def test_missing_ledger_fails_closed_for_tool_success(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            vo = root / "voiceover.mp3"
            vo.write_bytes(FAKE_MP3)
            contract = StageContract(
                id="F_voiceover",
                title="VO",
                outputs=(ArtifactSpec("vo", "voiceover.mp3", kind="audio", min_bytes=10),),
                required_tools=("generate_voiceover",),
            )
            res = evaluate_stage(
                contract,
                root=root,
                tool_evidence={"generate_voiceover": {"executed": True, "ok": True, "output_path": str(vo)}},
                env={},
            )
            self.assertEqual(res.status, FAILED)
            self.assertTrue(any("no ledger" in e.lower() for e in res.validation_errors))

    def test_disabled_ledger_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            vo = root / "voiceover.mp3"
            vo.write_bytes(FAKE_MP3)
            env = {"FITCHECK_RUN_DIR": str(root), "FITCHECK_TOOL_LEDGER": "none", "FITCHECK_REQUIRE_LEDGER": "1"}
            with self.assertRaises(LedgerError):
                record_execution(
                    stage_id="F_voiceover",
                    agent_id="scriptwriter",
                    tool_name="generate_voiceover",
                    output_path=str(vo),
                    artifact_type="audio",
                    validation_result="ok",
                    env=env,
                )

    def test_corrupted_ledger_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "tool_evidence_ledger.json").write_text("{corrupt json", encoding="utf-8")
            env = {"FITCHECK_RUN_DIR": str(root)}
            with self.assertRaises(LedgerError):
                record_execution(
                    stage_id="s1",
                    agent_id="a1",
                    tool_name="t1",
                    env=env,
                )
            check = verify_ledger(env)
            self.assertFalse(check["ok"])

    def test_forged_hmac_record_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            vo = root / "voiceover.mp3"
            vo.write_bytes(FAKE_MP3)
            env = {"FITCHECK_RUN_DIR": str(root), "FITCHECK_LEDGER_SECRET": "top-secret"}
            rec = record_execution(
                stage_id="F_voiceover",
                agent_id="scriptwriter",
                tool_name="generate_voiceover",
                output_path=str(vo),
                artifact_type="audio",
                validation_result="ok",
                env=env,
            )
            tampered = rec.to_dict()
            tampered["agent_id"] = "attacker"
            errs = verify_evidence(tampered, env=env)
            self.assertTrue(any("integrity_sig" in e for e in errs))

    def test_stale_success_cannot_mask_newer_failure(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            vo = root / "voiceover.mp3"
            vo.write_bytes(FAKE_MP3)
            env = {"FITCHECK_RUN_DIR": str(root), "FITCHECK_RUN_ID": "run-1"}
            record_execution(
                stage_id="F_voiceover",
                agent_id="a",
                tool_name="generate_voiceover",
                status="success",
                success=True,
                output_path=str(vo),
                artifact_type="audio",
                validation_result="ok",
                env=env,
            )
            record_execution(
                stage_id="F_voiceover",
                agent_id="a",
                tool_name="generate_voiceover",
                status="failure",
                success=False,
                error="provider quota exceeded",
                env=env,
            )
            contract = StageContract(
                id="F_voiceover",
                title="VO",
                outputs=(ArtifactSpec("vo", "voiceover.mp3", kind="audio", min_bytes=10),),
                required_tools=("generate_voiceover",),
            )
            res = evaluate_stage(
                contract,
                root=root,
                tool_evidence={"generate_voiceover": {"executed": True, "ok": True, "output_path": str(vo)}},
                env=env,
            )
            self.assertEqual(res.status, FAILED)
            self.assertTrue(any("did not succeed" in e.lower() for e in res.validation_errors))

    def test_contradictory_fake_success_status_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            vo = root / "voiceover.mp3"
            vo.write_bytes(FAKE_MP3)
            env = {"FITCHECK_RUN_DIR": str(root)}
            record_execution(
                stage_id="F_voiceover",
                agent_id="a",
                tool_name="generate_voiceover",
                output_path=str(vo),
                artifact_type="audio",
                validation_result="ok",
                env=env,
            )
            contract = StageContract(
                id="F_voiceover",
                title="VO",
                outputs=(ArtifactSpec("vo", "voiceover.mp3", kind="audio", min_bytes=10),),
                required_tools=("generate_voiceover",),
            )
            res = evaluate_stage(
                contract,
                root=root,
                tool_evidence={
                    "generate_voiceover": {"executed": True, "ok": True, "status": "FAILED", "output_path": str(vo)}
                },
                env=env,
            )
            self.assertEqual(res.status, FAILED)
            self.assertTrue(any("contradictory" in e.lower() for e in res.validation_errors))


class RB2ContractCompletionTests(unittest.TestCase):
    def test_tool_only_contract_cannot_complete(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            f = root / "out.mp3"
            f.write_bytes(FAKE_MP3)
            env = {"FITCHECK_RUN_DIR": str(root)}
            record_execution(
                stage_id="tool_only",
                agent_id="a",
                tool_name="generate_voiceover",
                output_path=str(f),
                artifact_type="audio",
                validation_result="ok",
                env=env,
            )
            contract = StageContract(
                id="tool_only",
                title="Tool only",
                outputs=(),
                required_tools=("generate_voiceover",),
                requires_independent_qa=False,
            )
            res = evaluate_stage(
                contract,
                root=root,
                tool_evidence={"generate_voiceover": {"executed": True, "ok": True, "output_path": str(f)}},
                env=env,
            )
            self.assertEqual(res.status, FAILED)
            self.assertTrue(any("tool-only" in e.lower() for e in res.validation_errors))

    def test_empty_contract_cannot_complete(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            contract = StageContract(id="empty", title="Empty")
            res = evaluate_stage(contract, root=td)
            self.assertEqual(res.status, FAILED)
            self.assertTrue(any("empty" in e.lower() for e in res.validation_errors))

    def test_omitted_ok_status_cannot_bypass_tool_validation(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            vo = root / "voiceover.mp3"
            vo.write_bytes(FAKE_MP3)
            env = {"FITCHECK_RUN_DIR": str(root)}
            record_execution(
                stage_id="F_voiceover",
                agent_id="a",
                tool_name="generate_voiceover",
                output_path=str(vo),
                artifact_type="audio",
                validation_result="ok",
                env=env,
            )
            contract = StageContract(
                id="F_voiceover",
                title="VO",
                outputs=(ArtifactSpec("vo", "voiceover.mp3", kind="audio", min_bytes=10),),
                required_tools=("generate_voiceover",),
            )
            res = evaluate_stage(
                contract,
                root=root,
                tool_evidence={"generate_voiceover": {"executed": True}},
                env=env,
            )
            self.assertEqual(res.status, FAILED)
            self.assertTrue(any("boolean ok" in e.lower() for e in res.validation_errors))

    def test_corrupted_approval_store_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "owner_approvals.json").write_text("{broken", encoding="utf-8")
            env = {"FITCHECK_RUN_DIR": str(root), "FITCHECK_OWNER_APPROVAL_SECRET": "owner-secret-xyz"}
            tok = issue_owner_approval("publish", "reel.mp4:abc", env=env)
            decision = check_external_action("publish", "reel.mp4:abc", approval_token=tok, env=env)
            self.assertFalse(decision["allowed"])
            self.assertTrue(any("corrupted" in e.lower() for e in decision["errors"]))

    def test_publish_target_requires_content_hash_match(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            video = root / "reel.mp4"
            video.write_bytes(FAKE_MP4)
            env = {"FITCHECK_RUN_DIR": str(root), "FITCHECK_OWNER_APPROVAL_SECRET": "owner-secret-xyz"}
            # Token issued for a different file with the same name must be rejected
            tok = issue_owner_approval("publish", "reel.mp4:0000000000000000", env=env)
            rel = {
                "video_path": str(video),
                "caption": "Fit check. AI concept visuals. Affiliate link — I may earn a commission.",
                "compliance": "PASS",
                "ai_generated": True,
            }
            with self.assertRaises(publisher.PublishError):
                publisher.publish_release(rel, dry_run=False, root=root, env=env, approval_token=tok)

    def test_image_gen_upload_blocked_without_approval_token(self) -> None:
        from boss_agent import image_gen

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            pkg = root / "package.json"
            pkg.write_text(json.dumps({"looks": [{"name": "L1", "ai_image_prompt": "test prompt"}]}), encoding="utf-8")
            env = {"FITCHECK_RUN_DIR": str(root), "FITCHECK_OWNER_APPROVAL_SECRET": "owner-secret-xyz"}
            with mock.patch("boss_agent.supabase_storage.SupabaseStorage.from_env", side_effect=AssertionError("must not upload")):
                with self.assertRaises(image_gen.ImageGenError):
                    image_gen.generate_from_package(pkg, upload=True, env=env)

    def test_revocation_and_concurrent_store_updates(self) -> None:
        import threading
        from boss_agent.action_policy import revoke_owner_approval

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            env = {"FITCHECK_RUN_DIR": str(root), "FITCHECK_OWNER_APPROVAL_SECRET": "owner-secret-xyz"}
            tok = issue_owner_approval("publish", "reel.mp4:hash1", env=env, persist=True)
            self.assertTrue(check_external_action("publish", "reel.mp4:hash1", approval_token=tok, env=env)["allowed"])
            revoke_owner_approval(tok.token_id, env=env, reason="compromised")
            denied = check_external_action("publish", "reel.mp4:hash1", approval_token=tok, env=env)
            self.assertFalse(denied["allowed"])
            self.assertTrue(any("revoked" in e.lower() for e in denied["errors"]))

            # Concurrent issue + revoke should keep JSON valid and preserve revocation
            errors: list[Exception] = []

            def _worker(i: int) -> None:
                try:
                    t = issue_owner_approval("media_upload", f"img_{i}.png", env=env, persist=True)
                    if i % 2 == 0:
                        revoke_owner_approval(t.token_id, env=env)
                except Exception as exc:  # noqa: BLE001
                    errors.append(exc)

            threads = [threading.Thread(target=_worker, args=(i,)) for i in range(10)]
            for th in threads:
                th.start()
            for th in threads:
                th.join()
            self.assertEqual(errors, [])
            store_data = json.loads((root / "owner_approvals.json").read_text(encoding="utf-8"))
            self.assertEqual(len(store_data["approvals"]), 11)
            # Original revoked token must remain revoked
            self.assertFalse(check_external_action("publish", "reel.mp4:hash1", approval_token=tok, env=env)["allowed"])


class FinalClosureFindingTests(unittest.TestCase):
    def test_finding_a_standalone_supabase_cli_requires_approval(self) -> None:
        from boss_agent import supabase_storage

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            img = root / "look.png"
            img.write_bytes(b"\x89PNG\r\n\x1a\n" + b"\x00" * 64)
            env = {"FITCHECK_RUN_DIR": str(root), "FITCHECK_OWNER_APPROVAL_SECRET": "owner-secret-cli"}
            with mock.patch("boss_agent.supabase_storage.SupabaseStorage.from_env", side_effect=AssertionError("must not call")):
                rc = supabase_storage.main(["--upload", str(img)], env=env)
            self.assertEqual(rc, 1)

            # Valid hash-bound token succeeds
            digest = _sha256(img)
            tok = issue_owner_approval("media_upload", f"{img.name}:{digest}", env=env)
            tok_file = root / "tok.json"
            tok_file.write_text(json.dumps(tok.to_dict()), encoding="utf-8")
            fake_storage = mock.Mock()
            fake_storage.upload.return_value = {"public_url": "https://cdn/look.png", "key": "k"}
            with mock.patch("boss_agent.supabase_storage.SupabaseStorage.from_env", return_value=fake_storage):
                rc_ok = supabase_storage.main(["--upload", str(img), "--approval-token", str(tok_file)], env=env)
            self.assertEqual(rc_ok, 0)
            fake_storage.upload.assert_called_once()

    def test_finding_a_standalone_cuelinks_cli_requires_approval(self) -> None:
        from boss_agent import cuelinks

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            url = "https://www.beyoung.in/product-1"
            env = {"FITCHECK_RUN_DIR": str(root), "FITCHECK_OWNER_APPROVAL_SECRET": "owner-secret-cli"}
            with mock.patch("boss_agent.cuelinks.CuelinksClient.from_env", side_effect=AssertionError("must not call")):
                rc = cuelinks.main(["--convert", url], env=env)
            self.assertEqual(rc, 1)

            tok = issue_owner_approval("link_activate", url, env=env)
            tok_file = root / "tok.json"
            tok_file.write_text(json.dumps(tok.to_dict()), encoding="utf-8")
            fake_client = mock.Mock()
            fake_client.convert_link.return_value = {"affiliated": True, "campaign": {"name": "Beyoung"}, "tracking_url": "https://t/1"}
            with mock.patch("boss_agent.cuelinks.CuelinksClient.from_env", return_value=fake_client):
                rc_ok = cuelinks.main(["--convert", url, "--approval-token", str(tok_file)], env=env)
            self.assertEqual(rc_ok, 0)
            fake_client.convert_link.assert_called_once()

    def test_finding_b_reviewer_identity_must_match_ledger_agent_id_and_hmac(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            audit = root / "evaluation" / "audit.md"
            audit.parent.mkdir(parents=True, exist_ok=True)
            audit.write_text("# Audit\n" + "ok " * 20, encoding="utf-8")
            env = {"FITCHECK_RUN_DIR": str(root), "FITCHECK_RUN_ID": "run-b", "FITCHECK_LEDGER_SECRET": "ledger-secret-b"}
            # Record created by scriptwriter, NOT owner
            rec = record_execution(
                stage_id="G_audit",
                agent_id="scriptwriter",
                tool_name="qa_review",
                output_path=str(audit),
                artifact_type="data",
                validation_result="verified",
                env=env,
            )
            contract = StageContract(
                id="G_audit",
                title="Audit",
                outputs=(ArtifactSpec("audit", "evaluation/audit.md", kind="markdown", min_bytes=10),),
                requires_independent_qa=True,
            )
            qa = {
                "status": "PASS",
                "reviewer": "owner",
                "run_id": "run-b",
                "stage_id": "G_audit",
                "artifact_hashes": {"audit": _sha256(audit)},
                "findings": [],
                "evidence_ref": f"exec:{rec.execution_id}",
                "validation_method": "inspection",
                "criteria": [{"name": "c1", "result": "PASS", "evidence": "ok"}],
                "execution_record": rec.execution_id,
                "timestamp": "2026-12-24T00:00:00+00:00",
            }
            res = evaluate_stage(
                contract,
                root=root,
                independent_qa=qa,
                producing_agent_id="orchestrator",
                trusted_reviewers={"owner", "independent_auditor"},
                env=env,
            )
            self.assertEqual(res.status, FAILED)
            self.assertTrue(any("reviewer identity mismatch" in e.lower() for e in res.validation_errors))

            # Tampered record (wrong HMAC) rejected even when agent_id matches
            rec_ok = record_execution(
                stage_id="G_audit",
                agent_id="independent_auditor",
                tool_name="qa_review",
                output_path=str(audit),
                artifact_type="data",
                validation_result="verified",
                env=env,
            )
            qa_tampered = {**qa, "reviewer": "independent_auditor", "execution_record": rec_ok.execution_id}
            # Corrupt HMAC in env dict only (not os.environ) to prove env propagation
            bad_env = {**env, "FITCHECK_LEDGER_SECRET": "wrong-secret"}
            res_hmac = evaluate_stage(
                contract,
                root=root,
                independent_qa=qa_tampered,
                producing_agent_id="orchestrator",
                trusted_reviewers={"independent_auditor"},
                env=bad_env,
            )
            self.assertEqual(res_hmac.status, FAILED)
            self.assertTrue(any("integrity_sig" in e.lower() for e in res_hmac.validation_errors))

    def test_finding_c_image_gen_rejects_modified_or_same_name_package(self) -> None:
        from boss_agent import image_gen

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            pkg = root / "package.json"
            pkg.write_text(json.dumps({"looks": [{"name": "L1", "ai_image_prompt": "original prompt"}]}), encoding="utf-8")
            env = {"FITCHECK_RUN_DIR": str(root), "FITCHECK_OWNER_APPROVAL_SECRET": "owner-secret-c"}
            orig_hash = _sha256(pkg)
            tok = issue_owner_approval("media_upload", f"{pkg.name}:{orig_hash}", env=env)
            # Modify package after approval
            pkg.write_text(json.dumps({"looks": [{"name": "L1", "ai_image_prompt": "tampered prompt"}]}), encoding="utf-8")
            with mock.patch("boss_agent.supabase_storage.SupabaseStorage.from_env", side_effect=AssertionError("must not upload")):
                with self.assertRaises(image_gen.ImageGenError):
                    image_gen.generate_from_package(pkg, upload=True, approval_token=tok, env=env)

    def test_finding_d_cross_process_concurrent_issue_and_revoke(self) -> None:
        import os
        import subprocess
        import sys

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            env_map = {
                **os.environ,
                "FITCHECK_RUN_DIR": str(root),
                "FITCHECK_OWNER_APPROVAL_SECRET": "owner-secret-mp",
                "PYTHONPATH": str(Path(__file__).resolve().parents[1]),
            }
            seed_tok = issue_owner_approval("publish", "reel.mp4:seed", env=env_map, persist=True)
            worker_code = (
                "import sys; from boss_agent.action_policy import issue_owner_approval, revoke_owner_approval; "
                "i = int(sys.argv[1]); tid = sys.argv[2]; "
                "t = issue_owner_approval('media_upload', f'p_{i}.png', persist=True); "
                "revoke_owner_approval(tid if i == 0 else t.token_id) if i % 2 == 0 else None"
            )
            procs = [
                subprocess.Popen([sys.executable, "-c", worker_code, str(i), seed_tok.token_id], env=env_map)
                for i in range(6)
            ]
            for p in procs:
                self.assertEqual(p.wait(timeout=20), 0)
            store_data = json.loads((root / "owner_approvals.json").read_text(encoding="utf-8"))
            self.assertEqual(len(store_data["approvals"]), 7)
            # Revoked seed token must remain revoked across all processes
            decision = check_external_action("publish", "reel.mp4:seed", approval_token=seed_tok, env=env_map)
            self.assertFalse(decision["allowed"])
            self.assertTrue(any("revoked" in e.lower() for e in decision["errors"]))


class RB5ActionPolicyTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.env = {
            "FITCHECK_RUN_DIR": str(self.root),
            "FITCHECK_OWNER_APPROVAL_SECRET": "owner-secret-xyz",
        }

    def test_unapproved_direct_publish_blocked(self) -> None:
        video = self.root / "reel.mp4"
        video.write_bytes(FAKE_MP4)
        rel = {
            "video_path": str(video),
            "caption": "Fit check. AI concept visuals. Affiliate link — I may earn a commission.",
            "compliance": "PASS",
            "ai_generated": True,
        }
        with mock.patch.object(publisher.SupabaseStorage, "from_env", side_effect=AssertionError("must not upload")):
            with self.assertRaises(publisher.PublishError):
                publisher.publish_release(rel, dry_run=False, root=self.root, env=self.env)

    def test_bare_bool_or_string_set_cannot_authorize_external_action(self) -> None:
        with self.assertRaises(ExternalActionDenied):
            require_external_action("publish", "reel.mp4", approval_token=True, env=self.env)
        forged = agent_tools.run_tool(
            "ai_lookbook_producer",
            "supabase_upload",
            {"path": "x.jpg"},
            approvals={"media_generation"},
            env=self.env,
        )
        self.assertFalse(forged["ok"])

    def test_wrong_action_or_target_or_expired_or_forged_token_denied(self) -> None:
        tok = issue_owner_approval("publish", "reel_a.mp4", env=self.env)
        # Wrong action
        self.assertFalse(check_external_action("dm_send", "reel_a.mp4", approval_token=tok, env=self.env)["allowed"])
        # Wrong target
        self.assertFalse(check_external_action("publish", "reel_b.mp4", approval_token=tok, env=self.env)["allowed"])
        # Forged signature
        bad = ApprovalToken(**{**tok.to_dict(), "signature": "0" * 64})
        self.assertFalse(check_external_action("publish", "reel_a.mp4", approval_token=bad, env=self.env)["allowed"])
        # Non-owner grantor
        non_owner = ApprovalToken(**{**tok.to_dict(), "granted_by": "orchestrator"})
        self.assertFalse(check_external_action("publish", "reel_a.mp4", approval_token=non_owner, env=self.env)["allowed"])
        # Expired
        past = (datetime.now(timezone.utc) - timedelta(seconds=60)).isoformat(timespec="seconds")
        expired = ApprovalToken(**{**tok.to_dict(), "expires_at": past})
        self.assertFalse(check_external_action("publish", "reel_a.mp4", approval_token=expired, env=self.env)["allowed"])

    def test_nested_delegated_and_retry_actions_blocked_without_token(self) -> None:
        nested = agent_tools.run_tool(
            "ai_lookbook_producer",
            "supabase_upload",
            {"path": "x.jpg"},
            delegated_from="orchestrator",
            env=self.env,
        )
        self.assertFalse(nested["ok"])
        retry = agent_tools.run_tool(
            "ai_lookbook_producer",
            "supabase_upload",
            {"path": "x.jpg"},
            retry_number=2,
            env=self.env,
        )
        self.assertFalse(retry["ok"])


class RB7StructuredQATests(unittest.TestCase):
    def _write_artifact_and_ledger(self, root: Path, run_id: str = "run-123"):
        audit = root / "evaluation" / "audit.md"
        audit.parent.mkdir(parents=True, exist_ok=True)
        audit.write_text("# Audit\nAll verified.\n" + "detail " * 20, encoding="utf-8")
        env = {"FITCHECK_RUN_DIR": str(root), "FITCHECK_RUN_ID": run_id}
        rec = record_execution(
            stage_id="G_audit",
            agent_id="independent_auditor",
            tool_name="qa_review",
            output_path=str(audit),
            artifact_type="data",
            validation_result="verified",
            env=env,
        )
        return audit, env, rec.execution_id, _sha256(audit)

    def test_minimal_pass_rejected_at_evaluate_stage(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            audit, env, _exec_id, _h = self._write_artifact_and_ledger(root)
            contract = StageContract(
                id="G_audit",
                title="Audit",
                outputs=(ArtifactSpec("audit", "evaluation/audit.md", kind="markdown", min_bytes=10),),
                requires_independent_qa=True,
            )
            res = evaluate_stage(contract, root=root, independent_qa={"status": "PASS"}, env=env)
            self.assertEqual(res.status, FAILED)
            self.assertTrue(any("reviewer" in e.lower() for e in res.validation_errors))

    def test_self_review_and_untrusted_reviewer_rejected(self) -> None:
        errs = validate_structured_qa_result(
            {
                "status": "PASS",
                "reviewer": "scriptwriter",
                "findings": [],
                "evidence_ref": "sha256:abc",
                "validation_method": "manual",
                "criteria": [{"name": "c1", "result": "PASS", "evidence": "ok"}],
                "execution_record": "exec-1",
                "timestamp": "2026-12-24T00:00:00+00:00",
            },
            producing_agent_id="scriptwriter",
            trusted_reviewers={"independent_auditor"},
        )
        self.assertTrue(any("self-review" in e.lower() for e in errs))
        self.assertTrue(any("untrusted" in e.lower() for e in errs))

    def test_qa_from_wrong_run_wrong_hash_and_fake_exec_record_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            _audit, env, _exec_id, _h = self._write_artifact_and_ledger(root, run_id="run-new")
            contract = StageContract(
                id="G_audit",
                title="Audit",
                outputs=(ArtifactSpec("audit", "evaluation/audit.md", kind="markdown", min_bytes=10),),
                requires_independent_qa=True,
            )
            qa = {
                "status": "PASS",
                "reviewer": "independent_auditor",
                "run_id": "run-old",
                "stage_id": "G_audit",
                "artifact_hashes": {"audit": "deadbeef"},
                "findings": [],
                "evidence_ref": "ref",
                "validation_method": "automated",
                "criteria": [{"name": "c1", "result": "PASS", "evidence": "ok"}],
                "execution_record": "nonexistent-exec-id",
                "timestamp": "2026-12-24T00:00:00+00:00",
            }
            res = evaluate_stage(contract, root=root, independent_qa=qa, env=env)
            self.assertEqual(res.status, FAILED)
            joined = " ".join(res.validation_errors).lower()
            self.assertIn("run_id mismatch", joined)
            self.assertIn("artifact_hash mismatch", joined)
            self.assertIn("execution_record not found", joined)

    def test_valid_correlated_qa_passes_evaluate_stage(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            _audit, env, exec_id, digest = self._write_artifact_and_ledger(root, run_id="run-ok")
            contract = StageContract(
                id="G_audit",
                title="Audit",
                outputs=(ArtifactSpec("audit", "evaluation/audit.md", kind="markdown", min_bytes=10),),
                requires_independent_qa=True,
            )
            qa = {
                "status": "PASS",
                "reviewer": "independent_auditor",
                "run_id": "run-ok",
                "stage_id": "G_audit",
                "artifact_hashes": {"audit": digest},
                "findings": [],
                "evidence_ref": f"sha256:{digest}",
                "validation_method": "independent_inspection",
                "criteria": [{"name": "or_check", "result": "PASS", "evidence": "verified on disk"}],
                "execution_record": exec_id,
                "timestamp": "2026-12-24T00:00:00+00:00",
            }
            res = evaluate_stage(
                contract,
                root=root,
                independent_qa=qa,
                producing_agent_id="scriptwriter",
                trusted_reviewers={"independent_auditor"},
                mandatory_criteria=("or_check",),
                env=env,
            )
            self.assertEqual(res.status, COMPLETE)


class LegacyBypassTests(unittest.TestCase):
    def test_legacy_runner_blocked_in_production_qualify_mode(self) -> None:
        with self.assertRaises(LegacyBypassBlocked):
            require_legacy_draft_only(
                "shark-mode-20261224/_pipeline/common.py",
                env={"FITCHECK_PRODUCTION_QUALIFY": "1"},
            )

    def test_legacy_external_action_blocked(self) -> None:
        with self.assertRaises(ExternalActionDenied):
            assert_legacy_external_action_blocked(
                "publish",
                "reel.mp4",
                script_name="legacy_adapter",
                env={"FITCHECK_OWNER_APPROVAL_SECRET": "owner-secret"},
            )


if __name__ == "__main__":
    unittest.main()
