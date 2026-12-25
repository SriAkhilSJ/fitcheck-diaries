"""Migrated Shark Mode pipeline entry point using task contracts.

This replaces the ad-hoc `_pipeline` scripts that could report OK on text output.
Every stage is evaluated against its contract: required artifacts must exist and
validate, tool evidence must be present, owner requirements must be satisfied,
and independent QA must pass when required.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

from .pipeline_contracts import (
    all_stage_ids,
    get_contract,
    run_stage_contract,
    evaluate_shark_workflow,
)
from .owner_requirements import validate_context_has_requirements
from .tool_evidence import verify_evidence


def _load_tool_ledger(root: Path, env: dict | None = None) -> list[dict]:
    """Load raw ledger records without silently dropping invalid/failed entries."""
    from .tool_evidence import load_ledger

    resolved_env = dict(env or {"FITCHECK_RUN_DIR": str(root)})
    ledger = root / "tool_evidence_ledger.json"
    if not ledger.is_file():
        return []
    return load_ledger(resolved_env, strict=True)


def _read_artifact_text(root: Path, name: str, max_chars: int = 300) -> str:
    p = root / name
    if not p.is_file():
        return ""
    try:
        return p.read_text(encoding="utf-8", errors="replace")[:max_chars]
    except OSError:
        return ""


def _build_stage_results(root: Path, stages: list[str]) -> dict:
    """Build stage results from the run directory using contract evaluation."""
    results = {}
    run_env = {"FITCHECK_RUN_DIR": str(root)}
    from .tool_evidence import LedgerError
    ledger_error = ""
    try:
        ledger = _load_tool_ledger(root, env=run_env)
    except LedgerError as exc:
        ledger = []
        ledger_error = str(exc)

    # Build context from actual artifact evidence ONLY (not from requirements file)
    # This prevents the context check from being vacuously satisfied by the
    # requirements themselves.
    artifact_texts = []
    for md in ["winning_concept.md", "competitor_evidence_audit.md", "character_compliance_report.md",
               "script_voiceover.md", "storyboard.md", "edit_timeline.md", "caption.md",
               "owner_handoff.md", "README.md", "timing_map.md", "evaluation/independent_shark_audit.md"]:
        txt = _read_artifact_text(root, md, 500)
        if txt:
            artifact_texts.append(txt)
    real_context = " ".join(artifact_texts)[:8000]
    if len(real_context) < 40:
        real_context = "insufficient artifact evidence for owner requirements"

    # Check for structured QA result file
    qa_result_path = root / "evaluation" / "qa_result.json"
    structured_qa = None
    if qa_result_path.is_file():
        try:
            structured_qa = json.loads(qa_result_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            structured_qa = None

    # Check for character manifest file
    char_manifest_path = root / "character_manifest.json"
    char_manifest = None
    if char_manifest_path.is_file():
        try:
            char_manifest = json.loads(char_manifest_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            char_manifest = None
    else:
        attempt_log = root / "character_attempts" / "attempt_log.md"
        if attempt_log.is_file():
            char_manifest = {
                "character_qualification_status": "FAILED",
                "mid_build": False,
                "natural_non_oval_face": False,
                "bright_genz": False,
                "consistent_identity": False,
                "assets": [],
                "old_asset_reuse": False,
            }

    for sid in stages:
        contract = get_contract(sid)
        tool_ev = {}
        for tool in contract.required_tools:
            if ledger_error:
                tool_ev[tool] = {"executed": False, "ok": False, "error": f"ledger corrupted: {ledger_error}"}
                continue
            matching = [
                r for r in ledger
                if r.get("tool_name") == tool and (not r.get("stage_id") or r.get("stage_id") == sid)
            ]
            if matching:
                last = matching[-1]
                errs = verify_evidence(last, env=run_env)
                tool_ev[tool] = {
                    "executed": True,
                    "ok": last.get("success", False) and not errs,
                    "error": last.get("error", "") or ("; ".join(errs) if errs else ""),
                    "output_path": last.get("output_path", ""),
                    "execution_id": last.get("execution_id", ""),
                }
            else:
                tool_ev[tool] = {"executed": False, "ok": False, "error": "no verified ledger entry"}
        qa = {}
        trusted_raw = os.environ.get("FITCHECK_TRUSTED_REVIEWERS", "")
        trusted_reviewers = (
            {r.strip() for r in trusted_raw.split(",") if r.strip()}
            if trusted_raw.strip()
            else {"independent_auditor", "compliance_checker", "owner"}
        )
        if contract.requires_independent_qa:
            if structured_qa is not None:
                from .owner_requirements import validate_structured_qa_result
                qa_errors = validate_structured_qa_result(
                    structured_qa,
                    expected_run_id=root.name,
                    expected_stage_id=sid,
                    producing_agent_id="orchestrator",
                    trusted_reviewers=trusted_reviewers,
                    ledger_records=ledger,
                    env=run_env,
                )
                if qa_errors:
                    qa = {**structured_qa, "status": "FAIL", "detail": "; ".join(qa_errors)}
                else:
                    qa = dict(structured_qa)
            else:
                audit_path = root / "evaluation" / "independent_shark_audit.md"
                if audit_path.is_file():
                    qa = {"status": "FAIL", "detail": "prose-only audit is not a structured QA result; create evaluation/qa_result.json"}
                else:
                    qa = {"status": "MISSING", "detail": "independent audit file missing"}

        vo_claimed = sid in ("F_voiceover", "G_independent_audit", "H_handoff")
        vo_path = root / "voiceover.mp3"
        has_audio = vo_path.is_file() and vo_path.stat().st_size > 0
        result = run_stage_contract(
            sid,
            root=root,
            agent_output="",
            tool_evidence=tool_ev,
            context=real_context,
            independent_qa=qa,
            character_manifest=char_manifest,
            env={"FITCHECK_RUN_DIR": str(root)},
            producing_agent_id="orchestrator",
            trusted_reviewers=trusted_reviewers,
        )
        if sid == "F_voiceover":
            from .owner_requirements import validate_voiceover_claim
            vo_errors = validate_voiceover_claim(
                claims_voiceover=vo_claimed,
                audio_path=str(vo_path) if vo_path.is_file() else None,
                video_has_audio=None,
            )
            if vo_errors:
                result["validation_errors"] = list(result.get("validation_errors", [])) + vo_errors
                if result["status"] == "COMPLETE":
                    result["status"] = "FAILED"
                    result["complete"] = False
            if vo_path.is_file() and vo_path.stat().st_size > 0:
                try:
                    header = vo_path.read_bytes()[:4]
                    if header[:2] not in (b"\xff\xfb", b"\xff\xf3", b"\xff\xf2", b"ID3"):
                        result["validation_errors"] = list(result.get("validation_errors", [])) + ["voiceover.mp3 does not appear to be a valid MP3 (bad magic bytes)"]
                        if result["status"] == "COMPLETE":
                            result["status"] = "FAILED"
                            result["complete"] = False
                except OSError:
                    pass
        results[sid] = result
    return results


def main(argv=None):
    parser = argparse.ArgumentParser(description="Run Shark Mode pipeline through task contracts")
    parser.add_argument("--root", required=True, help="Path to run directory")
    parser.add_argument("--stage", default=None, help="Run a single stage")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args(argv)

    root = Path(args.root)
    if not root.is_absolute():
        root = (ROOT / root).resolve()
    if not root.is_dir():
        print(f"ERROR: run directory not found: {root}", file=sys.stderr)
        return 1

    os.environ.setdefault("FITCHECK_RUN_DIR", str(root))

    if args.stage:
        stages = [args.stage]
    else:
        stages = all_stage_ids()

    stage_results = _build_stage_results(root, stages)
    workflow = evaluate_shark_workflow(root=root, stage_results=stage_results)

    if args.json:
        output = {
            "workflow": workflow,
            "stages": stage_results,
        }
        print(json.dumps(output, ensure_ascii=False, indent=2))
    else:
        print(f"\n=== Shark Mode Contract Evaluation ===")
        print(f"Run dir: {root}")
        print(f"Workflow status: {workflow['status']} (complete={workflow['complete']})")
        print(f"Required stages: {len(workflow['required_stages'])}")
        print(f"Missing: {workflow['missing_results']}")
        print(f"Blocked: {workflow['blocked_stages']}")
        print(f"Failed: {workflow['failed_stages']}")
        print(f"Incomplete: {workflow['incomplete_stages']}")
        print()
        for sid in stages:
            r = stage_results[sid]
            print(f"  {sid:25s} {r['status']:12s} errors={len(r['validation_errors'])}")
            for e in r["validation_errors"][:3]:
                print(f"    - {e[:120]}")
        print()
        if workflow["complete"]:
            print("WORKFLOW COMPLETE")
        else:
            print("WORKFLOW NOT COMPLETE")
            if workflow["blocked_stages"]:
                print(f"  Blocked stages: {', '.join(workflow['blocked_stages'])}")
            if workflow["failed_stages"]:
                print(f"  Failed stages: {', '.join(workflow['failed_stages'])}")

    return 0 if workflow["complete"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

