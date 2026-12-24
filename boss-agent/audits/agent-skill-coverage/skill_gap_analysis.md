# Skill Gap Analysis — 19-Agent Coverage

**Date:** 2026-12-24 · **Branch:** `feat/19-agent-skill-coverage`  
**Inputs:** as-found audit of `boss_agent/agent_specs.py`, `skills.py`, `agent_tools.py`, `tool_loop.py`, `run_agent.py`, `telegram.py`, 8 existing SKILL.md files, old skills exam outputs.

---

## 1. Starting gap (as-found)

- **Mapping gap:** `AGENT_SKILLS` covered only **7 of 19 agents** (content pod). The 12 agents with **no mapped skills** were: `orchestrator`, `competitor_scout`, `product_sourcer`, `customer_listener`, `dm_concierge`, `community_manager`, `analyst`, `experiment_designer`, `affiliate_ops`, `merchant_relations`, `finance_tax`, `compliance_checker`.
- **Runtime gap:** even the mapped 7 were loaded only through `run_agent.py` and the old skills exam; the Telegram `/ask` orchestrator route used `spec.system_prompt()` **without** `with_skills`. There was no failure logging for skill loading, no unknown/unauthorized-skill rejection, no explicit context budget, and no registry completeness check.
- **Content-skill gap:** old skills lacked explicit failure/refusal handling, evaluation-task sections and input schemas; several contained outdated policies (price-in-content / price-cap examples, "Comment X and I'll send the link in DM" delivery promises, 9-hashtag default vs Phase 2 3–5 default, "one ask" vs owner's `Follow and comment — KEYWORD` default). Old course lessons and specs also contained legacy price/DM wording that conflicted with the current zero-price public content and non-delivery CTA rules.
- **Agent-spec gap:** content specs and course lessons allowed price hooks/price totals, and `dm_concierge` still described manual direct-link sending instead of the deployed follow-gated DONE flow. Compliance spec did not name zero-price public content as a BLOCK or the new non-delivery CTA rule.
- **Evaluation gap:** the old skills exam covered 7 content agents with **1 normal task each**; 12 agents had no skill evaluation at all, and there was no 35-point rubric, no difficult/edge split, and no independent judge reasoning.

---

## 2. Capability gap decisions (A–E)

Legend: **A** new reusable skill; **B** materially improve existing skill; **C** change agent spec/responsibility; **D** runtime/tool integration; **E** no new skill needed (capability already exists).

| Capability gap | Agents affected | Evidence of gap | Decision | Artefact / change |
|---|---|---|---|---|
| Evidence-backed research, labelled counts, sample limits, public-data discipline | `competitor_scout`, `product_sourcer`, `customer_listener`, `analyst`, `experiment_designer`, `merchant_relations` | 4 research/growth roles had no skill; `competitor_scout` only had spec rules | **A** | New `evidence-backed-research` (evidence ledger, labels, n/denominator, confidence, limits, injection/public-data rules) |
| Customer/comment intent classification | `customer_listener`, `community_manager` | No reusable taxonomy; old community skill had only snippets | **A** (within community skill) | `community-management-playbook` includes explicit intent taxonomy and escalation; `evidence-backed-research` for comment evidence |
| Product truth verification | `product_sourcer`, `compliance_checker`, `dm_concierge`, `analyst`, `affiliate_ops`, `finance_tax`, `merchant_relations` | No product-truth skill; only spec row rules | **A** | New `product-affiliate-verification` (truth row schema, live-page verification, private/public boundary, blocked/stale handling) |
| Affiliate attribution validation | `affiliate_ops`, `dm_concierge`, `compliance_checker`, `finance_tax`, `analyst` | No ledger/affiliated/subid/attribution workflow skill | **A** (consolidated) | Same `product-affiliate-verification` includes link ledger, affiliated=true, social permission, pending tracking, subid, Earnly policy-not-proof, no earnings claims |
| Fashion styling reasoning for Indian men 18–35 | `outfit_planner`, other content roles as reference | Existing `outfit-budget-rules` was T11 JSON-only and allowed price totals/price swaps | **B** + **C** | Rewrote `outfit-budget-rules` with fit/proportion/colour/occasion/reuse reasoning, price-free public rule; fixed `agent_specs` outfit schema/rules/examples |
| Hinglish copywriting | `hook_writer`, `scriptwriter`, `caption_seo`, `dm_concierge`, `community_manager` | No copywriting skill; specs only said "Hinglish is allowed" | **A** | New `hinglish-copywriting` (voice, brevity, code-switch, no cheap/sasta, non-delivery CTA, disclosure preservation) |
| Reel retention-aware scripting | `hook_writer`, `scriptwriter`, `storyboarder`, `editor_copilot` | `hook-formulas`/`lookbook-script-t11` existed but no failure/retention guardrails and old delivery CTA | **B** | Rewrote `hook-formulas`, `lookbook-script-t11`, `storyboard-shotlist`, `edl-checklist` with input/schema/checklist/failure/compliance/examples/eval; T11 timing preserved |
| Visual consistency and asset provenance | `storyboarder`, `editor_copilot`, `ai_lookbook_producer`, `compliance_checker` | `ai-lookbook-visual-prompts` covered identity only; no rights/source/AI-flag manifest | **A** + **B** | New `visual-asset-provenance`; upgraded `ai-lookbook-visual-prompts` with image-prompt-vs-overlay rule and failure handling |
| Video editing QA | `editor_copilot` | `edl-checklist` existed; lacked failure/refusal and current CTA | **B** | Rewrote `edl-checklist` (failure, missing assets, price-free/current CTA, examples, eval) |
| Instagram community management | `community_manager`, `customer_listener` | No skill mapped; old spec rules only | **A** | New `community-management-playbook` (intent taxonomy, reply drafting, moderation/escalation, collab/engagement ethics, no auto-send) |
| DM state-machine reasoning / follow-gate | `dm_concierge`, `community_manager`, `compliance_checker` | `dm_concierge` spec described old manual direct-link flow; no skill | **A** + **C** + **D** | New `dm-follow-gate-playbook`; updated `dm_concierge` agent spec to follow-gated DONE flow; runtime route unchanged (no DM changes); manual/test-only draft |
| Performance analysis | `analyst`, `orchestrator` | Analyst had no skill; no median/INACCESSIBLE/failed-test workflow | **A** (consolidated) | New `experiment-performance-analysis` includes weekly/report analysis, medians with n, same-age, INACCESSIBLE rule, no causal/viral claims |
| Experiment design | `experiment_designer`, `analyst`, `orchestrator` | No skill; task cards inconsistent with one-variable/stop-rule policy | **A** (same consolidated skill) | `experiment-performance-analysis`: pre-registered card, one variable, fixed controls, concrete ID, INR 0 cap, pair order/confound log, decision thresholds labelled heuristic |
| Financial reconciliation | `finance_tax`, `affiliate_ops` | No skill; finance spec rules only | **A** | New `financial-reconciliation` (recorded vs pending, receipt/reference, calculations shown, mismatch flagging, cap, tax escalation) |
| Compliance and risk detection | `compliance_checker`, `orchestrator`, `dm_concierge`, `community_manager`, `affiliate_ops`, `merchant_relations` | No compliance skill; spec checklist lacked zero-price/premature-delivery-update wording and PASS standard | **A** + **C** | New `compliance-gate-playbook`; updated compliance spec rules/examples; PASS standard clarified so complete bundles are not over-blocked |
| Multi-agent task coordination / capability discovery | `orchestrator` | No orchestrator skill; `/ask` did not load skills or list specialist skills; no capability map in user prompt | **A** + **D** | New `orchestration-routing`; `skills_list` returns all 19 agents + registry errors; `/ask` now injects orchestrator skills and roster with each agent's mapped skills |
| Content quality across all content roles | 7 content agents | Existing `content-quality-bar` incomplete/conflicting | **B** | Rewrote `content-quality-bar` (11 sections, refusal `BLOCKED:` note, zero-price, conditional disclosure, current CTA, allowed tools, failure) |
| Skill runtime safety & observability | all 19 (system) | No unknown/unauthorized-skill rejection, no logging, no context budget, no registry validation | **D** | `skills.py` hardened: explicit many-to-many map, `validate_registry`, `SkillError` fail-closed, `FITCHECK_SKILL_LOG`/`state/skill_failures.log`, `MAX_SKILL_CHARS=6500`, `MAX_SKILL_PACK_CHARS=23000`, `MAX_SYSTEM_PROMPT_CHARS=32000`, no tool grant; `run_agent.py` catches/logs; `/ask` loads skills |
| Legacy price/DM conflicts in specs, course lessons, old skills | content + DM/compliance roles | Specs/course lessons allowed price totals/price hooks/DM link promises; old skills repeated them | **C** + **B** | Updated `agent_specs.py`, `course_lessons.py`, all 8 existing skills, examples; regenerated 19 `agents/*.md`; zero-price public content and non-delivery CTA now consistent |
| Existing tool access / approvals | all | Risk of skills being treated as permission grants | **E** | No new tool access; `TOOL_ALLOWLIST` unchanged; Competitor Scout remains exact 7-tool allowlist; gates untouched; tests enforce |

---

## 3. Skill portfolio after consolidation

**18 skills total** (8 existing rewritten + 10 new). Each new skill includes all 11 required sections (identity/purpose, activation, inputs, workflow, decision rules, output schema, quality checklist, failure handling, compliance/safety, ≥2 examples, evaluation tasks). Skills are reused across agents (many-to-many), not one-per-agent:

- **Shared across pods:** `evidence-backed-research`, `product-affiliate-verification`, `experiment-performance-analysis`, `compliance-gate-playbook`, `hinglish-copywriting`, `visual-asset-provenance`, `dm-follow-gate-playbook`, `community-management-playbook`.
- **Content-pod family:** `content-quality-bar`, `hook-formulas`, `lookbook-script-t11`, `storyboard-shotlist`, `outfit-budget-rules`, `edl-checklist`, `caption-seo-pack`, `ai-lookbook-visual-prompts`.
- **Command:** `orchestration-routing` (orchestrator only, because only the orchestrator performs routing/coordination; it reuses `experiment-performance-analysis` and `compliance-gate-playbook` as supporting skills).

**Mapping completeness:** every agent has at least one mapped skill; every skill is mapped to at least one agent; `skills.validate_registry()` returns **[]**; all 19 rows are in `19_agent_skill_coverage_matrix.csv`.

---

## 4. Unexplained gaps / open capability issues

No agent is left with zero skills and no skill is an orphan. Remaining issues are **depth/evidence** gaps rather than missing skill files and are tracked in `remaining_blockers.md`:

1. **No single-skill ablation** — the evaluation tests skill bundles per agent; it does not isolate each skill's marginal contribution.
2. **Tool-loop actions not exercised** in the 57-task evaluation (read-only tool brief injected equally to both modes; `tools_used=[]`); tool selection is judged against allowlists. Tool-calling behaviour remains covered by offline tests `test_tool_loop.py`, not live evaluation.
3. **Specialist data connectors still blocked** (Instagram Insights, Gmail, live browser/API calls, image generation); skills document honest handling, not access.
4. **Production runtime** loads skills in `run_agent.py`, the skilled eval and Telegram `/ask`; the deterministic weekly `cycle.py` handlers are template-driven and do not call LLM skill prompts — they are not a skill consumer by design.
5. **Legacy evaluation suites** (`evals/skills_content_tasks.py`, old hiring tasks, old skills exam) still contain superseded price/DM expectations; they are not used for final qualification and should be updated/archived before reuse.
