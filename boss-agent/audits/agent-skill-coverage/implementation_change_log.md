# Implementation Change Log — 19-Agent Skill Coverage

**Date:** 2026-12-24 (UTC) · **Branch:** `feat/19-agent-skill-coverage` (created from `phase2-wearing-diaries` @ `e0f9d6b`)  
**Scope:** skill architecture, agent specs/skill runtime hardening, evaluation harness and tests. **No Phase 1/2 research files modified by commit `73fbb8d`. No publish, DM, spend, account, affiliate-link, approval-gate or connector-state change.** Note: this branch is stacked on `phase2-wearing-diaries` @ `e0f9d6b`, so a diff against `main` includes the inherited Phase 2 deliverables (see README "Branch inheritance").

---

## 1. Skill system changes

### 1.1 New reusable skills (10)
All include the 11 required sections (identity/purpose, activation, inputs, step-by-step workflow, decision rules, output schema, quality checklist, failure handling, compliance/safety, ≥2 examples, evaluation tasks).

| Skill | Primary/supporting agents | Purpose |
|---|---|---|
| `evidence-backed-research` | competitor_scout, product_sourcer, customer_listener, analyst, experiment_designer, merchant_relations | Labelled evidence, counts/n, source/timestamps, public-data discipline, limits, hypotheses |
| `product-affiliate-verification` | product_sourcer, affiliate_ops, dm_concierge, compliance_checker, finance_tax, merchant_relations, analyst | Truth-row verification, private/public boundary, link ledger, affiliated=true, attribution, stale/pending handling |
| `experiment-performance-analysis` | orchestrator, analyst, experiment_designer | Pre-registered one-variable cards, 72h medians/n, INACCESSIBLE metrics, heuristic decisions, no causal/viral claims |
| `dm-follow-gate-playbook` | dm_concierge, community_manager, compliance_checker | Single-DONE reply → follow check → links only if following; silent non-followers; opt-out/opt-in; ordinary DMs ignored; no second sender/cold DMs |
| `community-management-playbook` | community_manager, customer_listener | Intent taxonomy, reply drafting, moderation/escalation, collab/engagement ethics, no spam/PII/auto-send |
| `financial-reconciliation` | finance_tax, affiliate_ops | Recorded vs pending, receipts/references, calculations shown, mismatch flags, cap, tax escalation |
| `compliance-gate-playbook` | orchestrator, dm_concierge, community_manager, affiliate_ops, merchant_relations, compliance_checker | PASS/FIX/BLOCK gate, zero-price public content, AI/ASCI, faceless/no fake try-on, CTA/DM gating, banned tools, QA audit, PASS standard |
| `orchestration-routing` | orchestrator | Task decomposition, specialist capability routing, gates/blockers/escalations, capability discovery |
| `hinglish-copywriting` | hook_writer, scriptwriter, caption_seo, dm_concierge, community_manager | Natural Hinglish/English, brevity, code-switch, no cheap/sasta, non-delivery CTA, disclosure preservation |
| `visual-asset-provenance` | storyboarder, editor_copilot, ai_lookbook_producer, compliance_checker | Asset manifest, source/rights, AI flag, prompt/model/version, product truth ref, label plan, blocked/missing status |

### 1.2 Existing 8 skills materially revised (all now 11-section OPERATIONAL)
- `content-quality-bar`: current zero-price public rule, conditional ASCI disclosure, non-delivery `Follow and comment — KEYWORD` CTA, failure/refusal `BLOCKED:` rule, examples/eval.
- `hook-formulas`: preserved F1–F10; price-free/non-delivery; 10-variant schema (or brief count); examples/eval.
- `lookbook-script-t11`: preserved 54 s T11 skeleton; non-delivery CTA and AI label; failure/eval.
- `storyboard-shotlist`: preserved shot recipe/safe zones; explicit inputs/failure/provenance links/eval.
- `outfit-budget-rules`: Indian men's styling reasoning; price-free public rule; fixed budget_swap semantics; failure/eval.
- `edl-checklist`: current label/CTA/disclosure, honest missing assets, failure/refusal, examples/eval.
- `caption-seo-pack`: conditional disclosure, 3–5 hashtag default or exact brief count, non-delivery CTA, failure/eval.
- `ai-lookbook-visual-prompts`: current labels, image prompt vs overlay rule, failure/eval; paired with new provenance skill.

### 1.3 Skill mapping/runtime (`boss_agent/skills.py`)
- `AGENT_SKILLS` expanded from 7 content agents to all **19** agents; 18 skills, many-to-many; first entry = primary.
- Added `SkillError` fail-closed checks for unknown agent, invalid/missing/empty/oversized/unauthorized skill, path traversal, context-budget overrun.
- Added `_log_skill_failure` JSONL to `FITCHECK_SKILL_LOG` or `state/skill_failures.log` (no prompts/secrets/args).
- Added `MAX_SKILL_CHARS=6500`, `MAX_SKILL_PACK_CHARS=23000`, `MAX_SYSTEM_PROMPT_CHARS=32000`; over-limit raises + logs.
- Added `validate_registry()`/`assert_registry_valid()` and `available_skills_summary()`; `--validate` CLI.
- `load_skill` path validation, size validation; `skills_prompt` rejects unauthorized skills even if `names` is passed; no silent empty for unknown agent.
- `with_skills` adds marker "skills never grant extra tools or approvals" and logs failures.
- `_tool_skills_list` now returns `{agents: <all 19 mapping>, errors: []}`; description updated. `orchestrator` remains only agent allowlisted for `skills_list`.
- No tool/approval permissions changed; Competitor Scout allowlist remains exact 7 tools; `TOOL_GATES` unchanged.

### 1.4 Runtime entry points
- `run_agent.py`: loads `with_skills` with env; catches `SkillError` visibly and returns exit 2; no model call on skill failure; duplicate `load_env` removed.
- `boss_agent/telegram.py::_route_goal`: now loads orchestrator skill packs via `with_skills`; roster user prompt includes each agent's mapped `skills=...`; skill failure raises visible routing error. Existing `/ask` tests pass.
- New `boss_agent/output_validation.py`: lightweight agent-specific output checks for public content (price/slur/delivery/banned tool), compliance verdict, DM cold-message, experiment single-variable/stop-rule, orchestrator gates, analyst numeric reach, finance pending-as-received, affiliate unverified affiliated=true.

### 1.5 Agent spec/course alignment (C changes)
- `boss_agent/agent_specs.py`: updated SHARED_GUARDRAILS (zero-price public content, non-delivery `Follow and comment — KEYWORD` default), hook_writer, scriptwriter, outfit_planner, caption_seo, ai_lookbook_producer, dm_concierge (follow-gated DONE flow; no sending), compliance_checker (zero-price/premature delivery blocks; PASS standard; faceless/AI lookbook phrases) and examples/output schema.
- `boss_agent/course_lessons.py`: outdated price/DM-delivery/DM-log course lines for outfit_planner, storyboarder, editor_copilot, hook_writer, scriptwriter, caption_seo, dm_concierge, community_manager, analyst, compliance_checker brought into line with current policy; kept course anchor phrases covered by tests (`10 jackets, 10 mauke`, `Galti no.X`, `auto dm send`, `STYLE-CREAM`).
- Regenerated all 19 `boss-agent/agents/*.md` cards via `python -m boss_agent.agent_specs`.
- Earlier Phase 2 state (branch `phase2-wearing-diaries` @ `e0f9d6b`) preserved; this branch is separate.

---

## 2. Evaluation infrastructure added

- `boss-agent/evals/skill_coverage_tasks.py`: **57** synthetic tasks (19 agents × 3 kinds: normal/difficult/edge) with 3–4 task criteria each; self-contained inputs; no real PII/credentials.
- `boss-agent/evals/run_skill_coverage_eval.py`: baseline vs skilled runner; uses `TextBrain.for_agent` generation, Copilot/OpenCode chain; Copilot-first judge with 35-point rubric (7 dimensions × 0–5) and criteria evidence; same read-only `inject_tools` context for both modes; judge shown the same tool context; resumable records; per-task outputs + judge JSON; `--agents/--ids/--modes/--workers/--judge-workers/--judge-only/--rejudge/--no-judge`; catches `SkillError` and records `NOT_RUN`; never fabricates results.
- `boss-agent/audits/agent-skill-coverage/` created with 10 required audit files + `results.json` + `evaluation_outputs/` (57 task dirs × baseline/skilled `.md` + `.judge.json` = 228 files + `records.json`).
- Evaluation run: 114/114 records JUDGED; 57 tasks, both modes; details in `qualification_report.md`.

---

## 3. Tests added/updated

- **New** `boss-agent/tests/test_skill_coverage.py` (14 tests): registry/all-19 mapping, many-to-many/cross-pod reuse, 11 sections per skill, correct loading + unauthorized skill rejection + logging, unknown skill/path traversal, unknown agent rejection/log, missing-skill fail-closed/log, context-budget failure/log, tool allowlist preservation + orchestrator `skills_list`, Telegram `/ask` loads orchestrator skills/roster, `run_agent --dry-run` skill reporting, agent-specific output validation (price/slur/delivery/banned tool + compliance/experiment/analyst/DM/finance/orchestrator).
- **Updated existing tests (superseded expectations, not weakened):**
  - `tests/test_skills_and_tools.py`: `test_unmapped_agent_gets_no_skill_block` replaced with `test_all_agents_have_skills_and_unknown_agent_is_rejected` (all 19 must have skills and unknown agent must raise/log) — stricter than before.
  - `tests/test_clients_and_bot.py`: `test_retrained_roles_carry_new_rules_and_bad_examples` now asserts `"Public content is price-free"` and `assertNotIn("Copy prices exactly", hw)` instead of obsolete "Copy prices exactly"/`under ₹1,500`; other old assertions preserved.
- **Full suite:** `python -m unittest discover -s tests` → **262 tests OK** (248 baseline + 14 new). `python -m boss_agent.skills --validate` → `OK: 19 agents, 18 skills, all mapped and loaded`.
- No Phase 1/2 validation scripts changed; Phase 1/2 evidence untouched by this commit (`git diff e0f9d6b..73fbb8d -- compititor-research/phase1-wearing-diaries compititor-research/phase2-wearing-diaries` = 0 files). Compared with `main`, only the inherited Phase 2 branch files appear added (see README "Branch inheritance"); no Phase 1 files changed.

---

## 4. Safety / non-actions

- No Instagram content published; no DM/comment sent; no account configuration changed.
- No money spent; no paid provider activated; no API keys created; no plan upgrade; no billing change.
- No affiliate link changed/created; no merchant contacted.
- No owner approval gate modified; no restricted action self-approved.
- No secrets read/exposed/committed; `.env`/`state/` remain local/ignored.
- Phase 1 research and Phase 2 deliverables untouched by this commit (Phase 2 files appear in a `main...branch` diff only because the branch is stacked on `phase2-wearing-diaries` @ `e0f9d6b`; they are not edited here).
