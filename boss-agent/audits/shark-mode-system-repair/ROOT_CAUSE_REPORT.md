# Root Cause Report — Shark Mode Phase 1

**Date:** 2026-12-24  
**Scope:** `boss-agent/` agent system (specs/skills/validation/pipelines) + Shark Mode run scripts under `runs/qualification/shark-mode-20261224/_pipeline/`.

## Summary

The system could produce plans, scripts, audits, and status text, but it lacked a machine-verifiable execution contract. Completion was inferred from agent text/file generation rather than from required artifacts, tool evidence, owner requirements, and independent QA. This allowed a “busy” workflow to look productive while the owner’s actual mission (qualified fashion Reel with locked character) remained undelivered.

## Root causes

| RC | Severity | Evidence (source) | Root cause | Impact | Repair |
|---|---|---|---|---|---|
| RC-1 | Critical | `runs/qualification/shark-mode-20261224/_pipeline/common.py` (`call()` saves markdown and returns `status="OK"` / warning on text output; no artifact contract) | Ad-hoc stage runner treated model output as stage success. | Docs could be produced while mandatory deliverables (character assets, final Reel) were missing. | Added `boss_agent/task_contracts.py` and `boss_agent/workflow_runner.py`; stages now evaluate artifacts/tool evidence/QA/owner requirements and return BLOCKED/FAILED/COMPLETE. |
| RC-2 | Critical | `boss_agent/output_validation.py` (text-pattern checks only: price/slur/disclosure/etc.) | Validation was text-only; no artifact existence, media validity, tool success evidence, or owner requirement checks. | Fake/optimistic completion and missing deliverables passed as “validated enough”. | Added owner-requirement validation (`boss_agent/owner_requirements.py`), fake-success/metric/action claim checks in `output_validation.py`, creative delivery gate in `creative_pipeline.py`. |
| RC-3 | Critical | No canonical owner-requirements file before Phase 1; requirements lived in chat/run docs. `agent_specs.py`/skills contain faceless blank-face defaults while owner requested natural non-oval face-visible mid-build Gen Z character. | Requirements were not machine-readable and conflicted across sources. | Character spec drift (faceless substitution), context truncation, and inconsistent decisions. | Added canonical `requirements/owner_requirements.json` + loader/validators; conflict detection for face-visible vs faceless rule. |
| RC-4 | High | `runs/qualification/shark-mode-20261224/_pipeline/stageC_select.py` passed truncated excerpts; `winning_concept.md` first version scored a hook-only proxy concept as missing. | No context-completeness gate for mandatory owner/mission inputs. | Wrong decision artifact produced confidently. | Added `validate_context_has_requirements()` and required-owner-requirements in stage contracts; tests cover missing OR-002 context. |
| RC-5 | High | `runs/qualification/shark-mode-20261224/character_attempts/attempt_log.md` is narrative; no raw provider response persisted in workflow logs. | Tool failure evidence was not captured as structured execution evidence. | Hard to independently verify generation failure; easy to overclaim or under-debug. | Task contracts require tool evidence objects (`executed/ok/error/output_path`) and fail when claimed success lacks output. |
| RC-6 | High | `boss_agent/cycle.py` models BLOCKED/AGENT_READY/DONE but creative qualification runs used separate scripts outside this state system; no required deliverable manifest. | Two systems existed: conservative task graph for scheduled runs, and unconstrained ad-hoc scripts for creative runs. | Creative runs bypassed execution discipline. | Reusable `workflow_runner`/contracts provide the same fail-closed pattern for creative/qualification workflows. |
| RC-7 | Critical | Shark Mode produced `owner_handoff.md` claiming independent audit attached before it existed (caught by audit), and edit/script/storyboard drifted from actual SRT. | No final completion gate comparing claims to real artifacts. | Misleading handoff/status risk. | Completion gate rejects missing QA/artifacts and fake success claims; workflow status is computed from stage results. |
| RC-8 | Medium | `owner_requirements` conflict: `agents/11-ai_lookbook_producer.md` and `skills/ai-lookbook-visual-prompts/SKILL.md` mandate blank featureless faceless model; owner feedback requires natural non-oval face-visible mid-build Gen Z character. | Policy conflict unresolved in source-of-truth docs. | Agents oscillate or silently pick one side. | Canonical requirements mark OR-008 as owner-decision conflict; validator detects conflict. Skill/spec text needs owner ruling before rewrite. |

## Evidence inspected

- Code: `boss_agent/agent_specs.py`, `agent_tools.py`, `output_validation.py`, `skills.py`, `creative_pipeline.py`, `phase1_pipeline.py`, `cycle.py`, `reel_pipeline.py`.
- Shark Mode artifacts: `runs/qualification/shark-mode-20261224/_pipeline/common.py`, `stageA.py`, `stageC_select.py`, `workflow_logs/stageA_summary.json`, `evaluation/independent_shark_audit.md`, `owner_handoff.md`, `character_attempts/attempt_log.md`, `character_compliance_report.md`.
- Stage 2 artifacts: `runs/qualification/stage2-fashion-reel-20261224/owner_handoff.md`, `quality_audit.md`.
- Competitor evidence: `compititor-research/phase1-wearing-diaries/research_coverage_report.md`, `reel_inventory.csv`.

## Remaining capability blockers (not code-fixable inside repo)

- No compliant character image generation route available in this run (`generate_image` provider error; Flow banned by compliance and unavailable/logged out; ChatGPT logged out/MFA inaccessible). 
- Owner policy conflict OR-008 unresolved in writing.
- No real final Reel render produced because compliant character assets do not exist.
- No live Instagram publish/Insights/comment-gate proof; affiliate links not approved/live.

## Proposed next repair targets (Phase 2)

1. Add a CLI to evaluate a run directory against a workflow manifest (`workflow.json`) and emit machine status.
2. Wire `task_contracts` into creative run scripts so ad-hoc `_pipeline` cannot mark COMPLETE.
3. After owner OR-008 decision, update agent/skill text consistently (face-visible allowed OR faceless preserved) and add golden tests.
4. Add real image/video tool adapters with structured evidence capture and provenance.
