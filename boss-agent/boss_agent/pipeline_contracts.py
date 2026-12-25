"""Pipeline stage contracts for FitCheck creative qualification runs.

This module closes the integration gap between the ad-hoc `_pipeline` scripts
(which could report OK on text output) and the machine-verifiable contract
system. Every creative-qualification stage now has a defined contract with
required artifacts, tool evidence, owner requirements, and completion state.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Mapping

from .task_contracts import (
    ArtifactSpec,
    StageContract,
    BLOCKED,
    FAILED,
    COMPLETE,
    evaluate_stage,
    evaluate_workflow,
)

# ---------------------------------------------------------------------------
# Stage contract definitions for the Shark Mode creative qualification
# ---------------------------------------------------------------------------

SHARK_STAGE_CONTRACTS: dict[str, StageContract] = {
    "A_research": StageContract(
        id="A_research",
        title="Stage A: 8 research/business agents",
        outputs=(
            ArtifactSpec("competitor_evidence_audit", "competitor_evidence_audit.md", kind="markdown", min_bytes=100),
            ArtifactSpec("product_accuracy_audit", "product_accuracy_audit.md", kind="markdown", min_bytes=100),
            ArtifactSpec("character_compliance_report", "character_compliance_report.md", kind="markdown", min_bytes=100),
        ),
        required_owner_requirements=("OR-005", "OR-006"),
        required_tools=(),
        requires_independent_qa=False,
        description="Research, product truth, compliance pre-flight. Artifacts must exist and be non-empty.",
    ),
    "B_creative_battle": StageContract(
        id="B_creative_battle",
        title="Stage B: hooks, concepts, styling, storyboard, editor critique",
        outputs=(
            ArtifactSpec("creative_concepts_battle", "creative_concepts_battle.md", kind="markdown", min_bytes=100),
            ArtifactSpec("outfit_plan", "outfit_plan.md", kind="markdown", min_bytes=100),
        ),
        required_owner_requirements=("OR-001", "OR-002", "OR-003"),
        required_tools=(),
        requires_independent_qa=False,
        description="Creative battle. Must not claim final Reel or character qualification.",
    ),
    "C_selection": StageContract(
        id="C_selection",
        title="Stage C: orchestrator selects winning concept",
        outputs=(
            ArtifactSpec("winning_concept", "winning_concept.md", kind="markdown", min_bytes=100),
        ),
        required_owner_requirements=("OR-001", "OR-002", "OR-005", "OR-007"),
        required_tools=(),
        requires_independent_qa=False,
        description="Concept selection. Must score all actual scripts; no proxy/missing-concept claims.",
    ),
    "D_final_script": StageContract(
        id="D_final_script",
        title="Stage D: final script, storyboard, edit timeline, caption, funnel",
        outputs=(
            ArtifactSpec("script_voiceover", "script_voiceover.md", kind="markdown", min_bytes=100),
            ArtifactSpec("storyboard", "storyboard.md", kind="markdown", min_bytes=100),
            ArtifactSpec("edit_timeline", "edit_timeline.md", kind="markdown", min_bytes=100),
            ArtifactSpec("caption", "caption.md", kind="markdown", min_bytes=100),
            ArtifactSpec("affiliate_funnel_status", "affiliate_funnel_status.md", kind="markdown", min_bytes=100),
        ),
        required_owner_requirements=("OR-001", "OR-002", "OR-003", "OR-004", "OR-006", "OR-007"),
        required_tools=(),
        requires_independent_qa=False,
        description="Final creative artifacts. Must not claim final Reel or VO-in-rendered-video.",
    ),
    "E_compliance": StageContract(
        id="E_compliance",
        title="Stage E: compliance pre-flight",
        outputs=(
            ArtifactSpec("final_compliance_preflight", "evaluation/final_compliance_preflight.md", kind="markdown", min_bytes=100),
        ),
        required_owner_requirements=("OR-001", "OR-002", "OR-003", "OR-006", "OR-007", "OR-008"),
        required_tools=(),
        requires_independent_qa=False,
        description="Compliance pre-flight. Must return BLOCK when character/visuals missing.",
    ),
    "F_voiceover": StageContract(
        id="F_voiceover",
        title="Stage F: actual voiceover generation",
        outputs=(
            ArtifactSpec("voiceover_mp3", "voiceover.mp3", kind="audio", min_bytes=100),
            ArtifactSpec("subtitles", "subtitles.srt", kind="srt", min_bytes=10),
        ),
        required_owner_requirements=("OR-004",),
        required_tools=("generate_voiceover",),
        requires_independent_qa=False,
        description="VO artifact must exist and be real audio. Music-only not acceptable when VO claimed.",
    ),
    "G_independent_audit": StageContract(
        id="G_independent_audit",
        title="Stage G: independent adversarial audit",
        outputs=(
            ArtifactSpec("independent_audit", "evaluation/independent_shark_audit.md", kind="markdown", min_bytes=100),
        ),
        required_owner_requirements=("OR-001", "OR-002", "OR-003", "OR-004", "OR-005", "OR-006", "OR-007", "OR-008"),
        required_tools=(),
        requires_independent_qa=True,
        description="Independent audit must exist and pass. Agent self-assessment is not sufficient.",
    ),
    "H_handoff": StageContract(
        id="H_handoff",
        title="Stage H: owner handoff + provenance",
        outputs=(
            ArtifactSpec("README", "README.md", kind="markdown", min_bytes=100),
            ArtifactSpec("owner_handoff", "owner_handoff.md", kind="markdown", min_bytes=100),
            ArtifactSpec("provenance", "provenance.json", kind="json", min_bytes=10),
            ArtifactSpec("tests_results", "tests_results.md", kind="markdown", min_bytes=100),
        ),
        required_owner_requirements=("OR-001", "OR-002", "OR-003", "OR-004", "OR-005", "OR-006", "OR-007", "OR-008"),
        required_tools=(),
        requires_independent_qa=True,
        description="Handoff must not pre-claim audit attachment or fake completion.",
    ),
}


def get_contract(stage_id: str) -> StageContract:
    if stage_id not in SHARK_STAGE_CONTRACTS:
        raise KeyError(f"unknown stage contract: {stage_id}")
    return SHARK_STAGE_CONTRACTS[stage_id]


def all_stage_ids() -> list[str]:
    return list(SHARK_STAGE_CONTRACTS.keys())


def run_stage_contract(
    stage_id: str,
    *,
    root: "Path",
    agent_output: str = "",
    tool_evidence: dict | None = None,
    context: str = "",
    independent_qa: dict | None = None,
    owner_approved_external_actions: bool = False,
    character_manifest: dict | None = None,
    extra_validators: list | None = None,
    env: dict | None = None,
    producing_agent_id: str | None = None,
    trusted_reviewers: list[str] | tuple[str, ...] | set[str] | None = None,
    mandatory_criteria: list[str] | tuple[str, ...] | None = None,
) -> dict:
    """Evaluate one stage against its contract. Returns a machine-readable result dict."""
    from .task_contracts import evaluate_stage
    contract = get_contract(stage_id)
    result = evaluate_stage(
        contract,
        root=root,
        agent_output=agent_output,
        tool_evidence=tool_evidence,
        context=context,
        independent_qa=independent_qa,
        owner_approved_external_actions=owner_approved_external_actions,
        character_manifest=character_manifest,
        extra_validators=extra_validators,
        env=env,
        producing_agent_id=producing_agent_id,
        trusted_reviewers=trusted_reviewers,
        mandatory_criteria=mandatory_criteria,
    )
    return {
        "stage_id": result.stage_id,
        "status": result.status,
        "complete": result.status == "COMPLETE",
        "validation_errors": result.validation_errors,
        "owner_requirement_errors": result.owner_requirement_errors,
        "blocked_reason": result.blocked_reason,
        "artifacts": result.artifacts,
        "independent_qa": result.independent_qa,
    }


def evaluate_shark_workflow(
    *,
    root: "Path",
    stage_results: dict,
    required_stage_ids: list[str] | None = None,
) -> dict:
    """Centrally evaluate whether the Shark Mode workflow is complete."""
    from .task_contracts import evaluate_workflow
    stages = [SHARK_STAGE_CONTRACTS[sid] for sid in (required_stage_ids or all_stage_ids())]
    # Convert dict results back to StageResult objects
    from .task_contracts import StageResult
    sr = {}
    for sid, r in stage_results.items():
        sr[sid] = StageResult(
            stage_id=sid,
            status=r.get("status", "FAILED"),
            validation_errors=list(r.get("validation_errors", [])),
            owner_requirement_errors=list(r.get("owner_requirement_errors", [])),
            blocked_reason=r.get("blocked_reason", ""),
            artifacts=list(r.get("artifacts", [])),
            independent_qa=dict(r.get("independent_qa", {})),
        )
    return evaluate_workflow(stages, sr, required_stage_ids=required_stage_ids or all_stage_ids())
