"""Execution contracts and completion gates for FitCheck workflows.

This module makes workflow completion machine-verifiable. It prevents the class of
failure where an agent returns text/a plan and the system treats it as done.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Mapping

from .owner_requirements import (
    detect_face_policy_conflict,
    validate_character_asset_manifest,
    validate_context_has_requirements,
    validate_no_fake_completion_claims,
    validate_no_fabricated_metrics,
    validate_no_unapproved_external_actions,
    validate_structured_qa_result,
)

PLANNED = "PLANNED"
IN_PROGRESS = "IN_PROGRESS"
EXECUTED = "EXECUTED"
ARTIFACT_PRODUCED = "ARTIFACT_PRODUCED"
ARTIFACT_VALIDATED = "ARTIFACT_VALIDATED"
OWNER_REQUIREMENTS_SATISFIED = "OWNER_REQUIREMENTS_SATISFIED"
QUALITY_INDEPENDENTLY_VERIFIED = "QUALITY_INDEPENDENTLY_VERIFIED"
BLOCKED = "BLOCKED"
FAILED = "FAILED"
COMPLETE = "COMPLETE"

TERMINAL = {BLOCKED, FAILED, COMPLETE}
SUCCESS_STATES = {EXECUTED, ARTIFACT_PRODUCED, ARTIFACT_VALIDATED, OWNER_REQUIREMENTS_SATISFIED, QUALITY_INDEPENDENTLY_VERIFIED, COMPLETE}


@dataclass(frozen=True)
class ArtifactSpec:
    name: str
    path: str
    required: bool = True
    kind: str = "file"  # file|json|markdown|video|audio|image|dir
    min_bytes: int = 1
    must_exist: bool = True


@dataclass(frozen=True)
class StageContract:
    id: str
    title: str
    inputs: tuple[str, ...] = ()
    outputs: tuple[ArtifactSpec, ...] = ()
    required_owner_requirements: tuple[str, ...] = ()
    required_tools: tuple[str, ...] = ()
    requires_independent_qa: bool = False
    allow_blocked: bool = True
    description: str = ""


@dataclass
class StageResult:
    stage_id: str
    status: str = PLANNED
    detail: str = ""
    artifacts: list[str] = field(default_factory=list)
    tool_evidence: dict[str, Any] = field(default_factory=dict)
    validation_errors: list[str] = field(default_factory=list)
    owner_requirement_errors: list[str] = field(default_factory=list)
    independent_qa: dict[str, Any] = field(default_factory=dict)
    blocked_reason: str = ""

    @property
    def ok(self) -> bool:
        return self.status == COMPLETE


def _is_nonempty_file(path: Path) -> bool:
    return path.is_file() and path.stat().st_size > 0


def validate_artifact(spec: ArtifactSpec, root: Path | str) -> list[str]:
    root = Path(root)
    path = (root / spec.path).resolve()
    root_resolved = root.resolve()
    if root_resolved != path and root_resolved not in path.parents:
        return [f"{spec.name}: path escapes run root: {spec.path}"]
    if spec.kind == "dir":
        if spec.must_exist and not path.is_dir():
            return [f"{spec.name}: required directory missing: {spec.path}"]
        if spec.must_exist and not any(path.iterdir()):
            return [f"{spec.name}: required directory is empty: {spec.path}"]
        return []
    if spec.must_exist and not path.exists():
        return [f"{spec.name}: required artifact missing: {spec.path}"]
    if not path.exists():
        return []
    if not path.is_file():
        return [f"{spec.name}: artifact is not a file: {spec.path}"]
    size = path.stat().st_size
    if spec.min_bytes < 1:
        spec = ArtifactSpec(spec.name, spec.path, spec.required, spec.kind, 1, spec.must_exist)
    if size < spec.min_bytes:
        return [f"{spec.name}: artifact too small ({size} bytes): {spec.path}"]
    try:
        if spec.kind in {"json"}:
            json.loads(path.read_text(encoding="utf-8"))
        elif spec.kind in {"markdown", "text", "srt"}:
            text = path.read_text(encoding="utf-8").strip()
            if not text:
                return [f"{spec.name}: text artifact is empty: {spec.path}"]
            if spec.kind == "srt" and "-->" not in text:
                return [f"{spec.name}: SRT missing timestamps: {spec.path}"]
        elif spec.kind in {"video", "audio", "image"}:
            # Magic byte validation to prevent text-as-media bypass
            header = path.read_bytes()[:12]
            if spec.kind == "video":
                if not (header[:4] == b"\x00\x00\x00" or header[4:8] == b"ftyp" or header[:3] == b"\x1aE\xdf" or header[:4] == b"RIFF"):
                    return [f"{spec.name}: not a valid video file (bad magic bytes): {spec.path}"]
            elif spec.kind == "audio":
                if header[:2] not in (b"\xff\xfb", b"\xff\xf3", b"\xff\xf2") and header[:3] != b"ID3" and header[:4] != b"RIFF":
                    return [f"{spec.name}: not a valid audio file (bad magic bytes): {spec.path}"]
            elif spec.kind == "image":
                if header[:3] not in (b"\xff\xd8\xff", b"\x89PNG", b"GIF") and header[:4] != b"RIFF":
                    return [f"{spec.name}: not a valid image file (bad magic bytes): {spec.path}"]
    except Exception as exc:  # noqa: BLE001
        return [f"{spec.name}: artifact unreadable/invalid ({type(exc).__name__}): {spec.path}"]
    return []


def validate_stage_artifacts(contract: StageContract, root: Path | str) -> list[str]:
    root = Path(root)
    errors: list[str] = []
    for spec in contract.outputs:
        if spec.required:
            errors.extend(validate_artifact(spec, root))
    return errors


def validate_tool_evidence(contract: StageContract, tool_evidence: Mapping[str, Any], *, root: Path | str | None = None, env: dict[str, str] | None = None) -> list[str]:
    from .tool_evidence import (
        LedgerError,
        current_run_id,
        evidence_for_tool,
        ledger_path,
        load_ledger,
        verify_evidence,
    )

    errors: list[str] = []
    run_id = current_run_id(env or {})
    lp = ledger_path(env or {})
    if contract.required_tools and lp is not None:
        try:
            load_ledger(env or {}, strict=True)
        except LedgerError as exc:
            errors.append(f"tool evidence ledger unavailable/corrupted: {exc}")
            return errors

    for tool in contract.required_tools:
        ev = tool_evidence.get(tool)
        if not isinstance(ev, Mapping):
            errors.append(f"required tool has no execution evidence: {tool}")
            continue
        if not ev.get("executed"):
            errors.append(f"required tool not executed: {tool}")
        if "ok" not in ev or not isinstance(ev.get("ok"), bool):
            errors.append(f"required tool missing boolean ok status: {tool}")
            continue
        ev_status = str(ev.get("status") or "").strip().upper()
        if ev.get("ok") is True and ev_status in {"FAILED", "FAIL", "BLOCKED", "ERROR", "TIMEOUT"}:
            errors.append(f"contradictory tool status for {tool}: ok=True but status={ev_status}")
        if ev.get("ok") is False:
            errors.append(f"required tool failed: {tool}: {ev.get('error', 'unknown error')}")
        # success claims must have observable output
        output_path = ev.get("output_path")
        if ev.get("ok") is True and output_path:
            p = Path(str(output_path))
            if not p.exists() or (p.is_file() and p.stat().st_size == 0):
                errors.append(f"tool reported success but output missing/empty: {tool}: {output_path}")
        # Verify against tool evidence ledger (mandatory for success claims).
        # If no ledger is configured, tool success claims fail (fail closed).
        if lp is None:
            if ev.get("ok") is True:
                errors.append(f"required tool claims success but no ledger is configured: {tool}")
        else:
            ledger_matches = evidence_for_tool(
                tool,
                stage_id=contract.id or None,
                run_id=run_id or None,
                env=env or {},
            )
            if ev.get("ok") is True:
                if not ledger_matches:
                    errors.append(f"required tool claims success but no verified ledger entry: {tool}")
                else:
                    # Latest record for this tool must be a valid success (prevents stale-success masking newer failure)
                    latest = ledger_matches[-1]
                    if latest.get("success") is not True:
                        errors.append(
                            f"latest ledger record for {tool} did not succeed (status={latest.get('status')!r})"
                        )
                    elif output_path and str(latest.get("output_path") or "") != str(output_path):
                        errors.append(
                            f"latest ledger record for {tool} output_path mismatch: ledger={latest.get('output_path')!r} claimed={output_path!r}"
                        )
                    for e in verify_evidence(latest, env=env or {}):
                        errors.append(f"ledger verification failed for {tool}: {e}")
                    # If caller provided an execution_id, it must match a verified ledger record
                    caller_exec_id = str(ev.get("execution_id") or "").strip()
                    if caller_exec_id:
                        matched_by_id = [r for r in ledger_matches if str(r.get("execution_id") or "") == caller_exec_id]
                        if not matched_by_id:
                            errors.append(f"tool {tool} execution_id not found in ledger: {caller_exec_id}")
                        elif matched_by_id[0].get("success") is not True:
                            errors.append(f"tool {tool} execution_id did not succeed in ledger: {caller_exec_id}")
                        else:
                            for e in verify_evidence(matched_by_id[0], env=env or {}):
                                errors.append(f"tool {tool} execution_id failed verification: {e}")
    return errors


def _artifact_sha256_map(contract: StageContract, root: Path) -> dict[str, str]:
    import hashlib

    hashes: dict[str, str] = {}
    for spec in contract.outputs:
        if not spec.required or spec.kind == "dir":
            continue
        p = root / spec.path
        if p.is_file() and p.stat().st_size > 0:
            h = hashlib.sha256()
            with p.open("rb") as f:
                for chunk in iter(lambda: f.read(65536), b""):
                    h.update(chunk)
            hashes[spec.name] = h.hexdigest()
    return hashes


def evaluate_stage(
    contract: StageContract,
    *,
    root: Path | str,
    agent_output: str = "",
    tool_evidence: Mapping[str, Any] | None = None,
    context: str = "",
    independent_qa: Mapping[str, Any] | None = None,
    owner_approved_external_actions: bool = False,
    character_manifest: Mapping[str, Any] | None = None,
    extra_validators: list[Callable[[], list[str]]] | None = None,
    env: dict[str, str] | None = None,
    producing_agent_id: str | None = None,
    trusted_reviewers: list[str] | tuple[str, ...] | set[str] | None = None,
    mandatory_criteria: list[str] | tuple[str, ...] | None = None,
) -> StageResult:
    root = Path(root)
    tool_evidence = dict(tool_evidence or {})
    qa = dict(independent_qa or {})
    result = StageResult(stage_id=contract.id, status=IN_PROGRESS, tool_evidence=tool_evidence, independent_qa=qa)

    # explicit blocked tool/step
    for tool, ev in tool_evidence.items():
        if isinstance(ev, Mapping) and ev.get("status") == BLOCKED:
            result.status = BLOCKED
            result.blocked_reason = str(ev.get("error") or f"{tool} blocked")
            result.validation_errors.append(result.blocked_reason)
            return result

    errors: list[str] = []
    required_outputs = [s for s in contract.outputs if s.required]
    # RB-2: Tool invocation alone CANNOT qualify production completion.
    # Every production contract must have at least one required deliverable output.
    if not required_outputs:
        if contract.required_tools:
            errors.append("tool-only contract cannot qualify production completion; required deliverable output missing")
        else:
            errors.append("contract has no verifiable required outputs; empty contracts cannot mark complete")
    errors.extend(validate_context_has_requirements(context, contract.required_owner_requirements))
    errors.extend(validate_tool_evidence(contract, tool_evidence, root=root, env=env))
    errors.extend(validate_stage_artifacts(contract, root))

    # text-level claim checks
    errors.extend(validate_no_fake_completion_claims(agent_output))
    errors.extend(validate_no_unapproved_external_actions(agent_output, approved=owner_approved_external_actions))
    errors.extend(validate_no_fabricated_metrics(agent_output))
    # Face-policy conflict detection only when OR-008 is a required owner requirement
    if "OR-008" in (contract.required_owner_requirements or ()):
        errors.extend(detect_face_policy_conflict(context + "\n" + agent_output))

    if character_manifest is not None:
        errors.extend(validate_character_asset_manifest(character_manifest, root=root))

    for fn in extra_validators or []:
        errors.extend(fn())

    result.validation_errors.extend(errors)
    if errors:
        # Missing artifact / failed tool / unmet requirement is not COMPLETE.
        if any("blocked" in e.lower() for e in errors) and not any("missing" in e.lower() for e in errors):
            result.status = BLOCKED
            result.blocked_reason = "; ".join(errors[:3])
        else:
            result.status = FAILED
            result.detail = "; ".join(errors[:3])
        return result

    result.status = ARTIFACT_VALIDATED
    if contract.required_owner_requirements:
        result.status = OWNER_REQUIREMENTS_SATISFIED
    if contract.requires_independent_qa:
        from .tool_evidence import LedgerError, current_run_id, ledger_path, load_ledger

        qa_status = str(qa.get("status") or "").upper()
        if qa_status not in {"PASS", "PASSED", "COMPLETE"}:
            result.status = FAILED
            result.validation_errors.append("independent QA missing or not passed")
            result.detail = "independent QA missing or not passed"
            return result
        # RB-7: validate structured QA provenance, criteria, run/stage correlation, and artifact hashes
        run_id = current_run_id(env or {})
        lp = ledger_path(env or {})
        # Fail closed: if no ledger is configured, pass [] so execution_record lookup rejects unverified claims
        if lp is None:
            ledger_records = []
        else:
            try:
                ledger_records = load_ledger(env or {}, strict=True)
            except LedgerError as exc:
                result.status = FAILED
                result.validation_errors.append(f"QA tool evidence ledger unavailable/corrupted: {exc}")
                result.detail = f"QA tool evidence ledger unavailable/corrupted: {exc}"
                return result
        qa_errors = validate_structured_qa_result(
            qa,
            expected_run_id=run_id or None,
            expected_stage_id=contract.id or None,
            expected_artifact_hashes=_artifact_sha256_map(contract, root) or None,
            producing_agent_id=producing_agent_id,
            ledger_records=ledger_records,
            trusted_reviewers=trusted_reviewers,
            mandatory_criteria=mandatory_criteria,
            env=env,
        )
        if qa_errors:
            result.status = FAILED
            result.validation_errors.extend(qa_errors)
            result.detail = "; ".join(qa_errors[:3])
            return result
        result.status = QUALITY_INDEPENDENTLY_VERIFIED
    result.status = COMPLETE
    result.detail = "all contract checks passed"
    result.artifacts = [str((root / s.path)) for s in contract.outputs if (root / s.path).exists()]
    return result


def evaluate_workflow(
    stages: list[StageContract],
    stage_results: Mapping[str, StageResult],
    *,
    required_stage_ids: list[str] | None = None,
) -> dict[str, Any]:
    required = required_stage_ids or [s.id for s in stages]
    missing = [sid for sid in required if sid not in stage_results]
    failed = [sid for sid in required if sid in stage_results and stage_results[sid].status == FAILED]
    blocked = [sid for sid in required if sid in stage_results and stage_results[sid].status == BLOCKED]
    incomplete = [sid for sid in required if sid in stage_results and stage_results[sid].status != COMPLETE]
    status = COMPLETE
    if failed:
        status = FAILED
    elif blocked or missing:
        status = BLOCKED
    elif incomplete:
        status = FAILED
    return {
        "status": status,
        "complete": status == COMPLETE,
        "required_stages": required,
        "missing_results": missing,
        "failed_stages": failed,
        "blocked_stages": blocked,
        "incomplete_stages": incomplete,
    }
