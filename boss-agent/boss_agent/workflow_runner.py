"""Reusable workflow runner with machine-verifiable completion gates.

This is the anti-fake-completion entry point: agent text is never enough.
A stage becomes COMPLETE only after required artifacts/tools/QA/owner
requirements pass validation.
"""
from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path
from typing import Any, Mapping

from .task_contracts import StageContract, StageResult, evaluate_stage, evaluate_workflow


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def run_stage(
    contract: StageContract,
    *,
    root: str | Path,
    agent_output: str = "",
    tool_evidence: Mapping[str, Any] | None = None,
    context: str = "",
    independent_qa: Mapping[str, Any] | None = None,
    owner_approved_external_actions: bool = False,
    character_manifest: Mapping[str, Any] | None = None,
    status_path: str | Path | None = None,
) -> StageResult:
    root_path = Path(root)
    result = evaluate_stage(
        contract,
        root=root_path,
        agent_output=agent_output,
        tool_evidence=tool_evidence,
        context=context,
        independent_qa=independent_qa,
        owner_approved_external_actions=owner_approved_external_actions,
        character_manifest=character_manifest,
    )
    if status_path is not None:
        write_json(Path(status_path), asdict(result))
    return result


def finalize_workflow(
    *,
    workflow_name: str,
    stages: list[StageContract],
    stage_results: Mapping[str, StageResult],
    root: str | Path,
    required_stage_ids: list[str] | None = None,
    status_path: str | Path | None = None,
) -> dict[str, Any]:
    summary = evaluate_workflow(stages, stage_results, required_stage_ids=required_stage_ids)
    payload = {
        "workflow": workflow_name,
        "root": str(Path(root)),
        **summary,
        "stages": {sid: asdict(res) for sid, res in stage_results.items()},
    }
    if status_path is not None:
        write_json(Path(status_path), payload)
    return payload


def require_complete(workflow_status: Mapping[str, Any]) -> None:
    if not workflow_status.get("complete"):
        raise RuntimeError(
            "workflow not complete: "
            f"status={workflow_status.get('status')} "
            f"missing={workflow_status.get('missing_results')} "
            f"blocked={workflow_status.get('blocked_stages')} "
            f"failed={workflow_status.get('failed_stages')} "
            f"incomplete={workflow_status.get('incomplete_stages')}"
        )
