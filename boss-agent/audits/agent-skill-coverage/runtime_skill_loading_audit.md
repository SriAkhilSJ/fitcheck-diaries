# Runtime Skill Loading Audit — 19-Agent Coverage

**Date:** 2026-12-24 · **Branch:** `feat/19-agent-skill-coverage`  
**Scope:** actual discovery/loading/injection behaviour of `boss_agent/skills.py`, `run_agent.py`, `telegram.py`, `agent_tools.py`, `tool_loop.py`, tests and the 57-task evaluation. Read-only inspection + offline tests; no publish/DM/spend/account action.

---

## 1. Before vs after (findings)

| Check | As-found | After remediation | Evidence / test |
|---|---|---|---|
| Agents with mapped skills | **7/19** (content pod only) | **19/19**; all 18 skills mapped | `skills.validate_registry()` returns `[]`; `test_registry_is_valid_and_all_19_agents_mapped` |
| Skill count | 8 | **18** (8 rewritten + 10 new) | `skills.all_skills()` count 18; all have 11 required sections |
| Many-to-many reuse | content skills reused by 1–3 agents | Shared across pods (e.g., compliance 6 agents, product/affiliate 7, evidence 6, hinglish 5, visual provenance 4); not 1-agent-1-skill | `test_many_to_many_mapping_and_cross_pod_reuse` |
| Runtime loading in `run_agent.py` | Called `with_skills(spec.id, spec.system_prompt())`; unknown/missing raised unhandled | Loads skills with env; `SkillError` caught, printed to stderr, exit code 2; no model call on failure | `run_agent.py`; `test_run_agent_dry_run_reports_skills` |
| Runtime loading in Telegram `/ask` | **Bypassed skills**: `spec.system_prompt()` only | Now `with_skills` for orchestrator; roster user prompt includes each agent's mapped `skills=...`; skill error raises visible routing failure | `telegram.py::_route_goal`; `test_telegram_route_goal_loads_orchestrator_skills_and_capabilities` |
| Runtime loading in eval | Old exam only content 7 (one task); baseline had no tools | New 57-task eval: skilled mode loads all 19 agents' mapped skills; baseline doesn't; both get same read-only tool brief; 114/114 judged | `evals/run_skill_coverage_eval.py`; `evaluation_outputs/records.json`; `results.json` |
| Unrelated skill injection | `names` override allowed any skill, silently | Per-agent mapping is explicit; `skills_prompt(..., names=[...])` rejects any skill not mapped to that agent (`SkillError`) and logs | `test_skill_loading_and_unauthorized_skill_rejection_logged` |
| Unknown skill / path traversal | `skill_path` joined raw name; `load_skill("...")` only checked file existence; invalid name could escape expected path | Regex `^[a-z0-9][a-z0-9-]{0,63}$`; resolved path must stay inside `SKILLS_DIR`; unknown/invalid/traversal raises `SkillError` | `test_unknown_skill_and_path_traversal_rejected` |
| Missing skill file | Raised `SkillError` with no log; no dedicated failure state | Logs JSON event to `FITCHECK_SKILL_LOG` or `boss-agent/state/skill_failures.log` (agent, skill, error, timestamp; no prompt/secrets/args); fails closed | `test_missing_skill_file_logged_and_fails_closed` |
| Skill-loading failure visibility | No persistent log; some harness paths could crash/not record | `run_agent.py` returns 2 + stderr; eval catches `SkillError` and records `NOT_RUN` with error; `with_skills`/`skills_prompt` log every failure | `test_context_budget_handling_fails_visibly`; code paths |
| Missing-skill fake success | Not explicitly blocked | Fail-closed: no skills fallback silently to base prompt; no tool/model call when loading fails in `run_agent` | above tests |
| Context-size handling | No skill size or total pack limit | `MAX_SKILL_CHARS=6500`; `MAX_SKILL_PACK_CHARS=23000`; `MAX_SYSTEM_PROMPT_CHARS=32000`; over-limit raises `SkillError` and logs; all 19 current prompts fit | `test_context_budget_handling_fails_visibly`; max current prompt **31,232** chars (`ai_lookbook_producer`), max skill **6,392** chars (`content-quality-bar`), max pack **22,189** chars (`compliance_checker`) |
| Registry completeness | Not checked; stale agent ids could remain | `validate_registry()` checks roster↔mapping equality, missing/empty/oversized/unmapped skills; `--validate` CLI exits 1 on errors | `python -m boss_agent.skills --validate` → `OK: 19 agents, 18 skills, all mapped and loaded` |
| Orchestrator capability discovery | `skills_list` returned only content-agent map; description said "content agents" | `skills_list` returns `{agents: <19-agent mapping>, errors: validate_registry()}`; description updated; orchestrator is only agent allowlisted for `skills_list` | `test_tool_permissions_preserved_and_orchestrator_can_discover_skills` |
| Skill grants tool permissions? | No mechanism; risk docs could imply | No tool change; `TOOL_ALLOWLIST` unchanged; `with_skills` mutates only prompt string; tests compare allowlist before/after; hooks cannot call `verify_price`/`skills_list` | `test_tool_permissions_preserved...`; `test_tool_loop.py`; Competitor Scout allowlist exact 7 preserved |
| Prompt-priority conflict | Older specs/course lessons allowed price hooks/price totals and direct DM promises; skills couldn't safely override higher-priority text | Updated `agent_specs.py` + `course_lessons.py` + `SHARED_GUARDRAILS` to current zero-price public content, non-delivery `Follow and comment — KEYWORD` default, follow-gated DM flow, compliance gate; regenerated 19 agent cards | changed files + 262 tests OK |

---

## 2. Current prompt-budget audit (all 19 agents, final skills)

| Agent | Mapped skill packs | System prompt + skills (chars) | Skill pack chars |
|---|---|---:|---:|
| orchestrator | orchestration-routing, experiment-performance-analysis, compliance-gate-playbook | 22,162 | 15,645 |
| competitor_scout | evidence-backed-research | 10,259 | 5,065 |
| product_sourcer | product-affiliate-verification, evidence-backed-research | 16,919 | 10,870 |
| customer_listener | evidence-backed-research, community-management-playbook | 14,643 | 9,815 |
| hook_writer | content-quality-bar, hook-formulas, hinglish-copywriting | 21,842 | 15,448 |
| scriptwriter | content-quality-bar, lookbook-script-t11, hook-formulas, hinglish-copywriting | 27,002 | 20,064 |
| storyboarder | content-quality-bar, storyboard-shotlist, ai-lookbook-visual-prompts, visual-asset-provenance | 30,053 | 21,612 |
| outfit_planner | content-quality-bar, outfit-budget-rules, ai-lookbook-visual-prompts | 24,084 | 16,936 |
| editor_copilot | content-quality-bar, edl-checklist, storyboard-shotlist, visual-asset-provenance | 28,915 | 21,218 |
| caption_seo | content-quality-bar, caption-seo-pack, hook-formulas, hinglish-copywriting | 27,589 | 20,310 |
| ai_lookbook_producer | content-quality-bar, ai-lookbook-visual-prompts, lookbook-script-t11, visual-asset-provenance | 31,232 | 21,412 |
| dm_concierge | dm-follow-gate-playbook, product-affiliate-verification, hinglish-copywriting, compliance-gate-playbook | 28,607 | 21,587 |
| community_manager | community-management-playbook, hinglish-copywriting, dm-follow-gate-playbook, compliance-gate-playbook | 25,830 | 20,532 |
| analyst | experiment-performance-analysis, evidence-backed-research, product-affiliate-verification | 21,051 | 16,229 |
| experiment_designer | experiment-performance-analysis, evidence-backed-research | 14,651 | 10,424 |
| affiliate_ops | product-affiliate-verification, financial-reconciliation, compliance-gate-playbook | 21,475 | 15,888 |
| merchant_relations | product-affiliate-verification, compliance-gate-playbook, evidence-backed-research | 21,195 | 16,355 |
| finance_tax | financial-reconciliation, product-affiliate-verification | 15,022 | 10,403 |
| compliance_checker | compliance-gate-playbook, product-affiliate-verification, dm-follow-gate-playbook, visual-asset-provenance | 28,663 | 22,189 |

**Budget:** `MAX_SKILL_CHARS=6500`, `MAX_SKILL_PACK_CHARS=23000`, `MAX_SYSTEM_PROMPT_CHARS=32000`. No current prompt exceeds the budget. Note: `TextBrain` OpenCode CLI has a ~28,000-character argument limit (`OPENCODE_ARG_PROMPT_LIMIT`); large prompts fall back to Copilot CLI in default chains. The evaluation recorded provider fallbacks; no silent fake success.

---

## 3. Loading stages & guarantees

1. **`run_agent.py`** — loads `with_skills(spec.id, spec.system_prompt(), env=env)` for every agent before prompt assembly; catches `SkillError`, writes visible stderr, returns exit 2. **Draft only**, no publish/send/spend.
2. **`Telegram /ask`** (`telegram.py::_route_goal`) — loads orchestrator skills via `with_skills`; includes all 19 agents and their mapped skills in the user roster; raises visible error if orchestrator skill loading fails. No gate/approval/tool permission changes.
3. **Evaluation** — `evals/run_skill_coverage_eval.py` builds baseline (spec only) vs skilled (`with_skills`) prompts; catches `SkillError` and records `NOT_RUN` with the error; same read-only `inject_tools` context for both modes; judge never sees mode/skills.
4. **Tool loop** — `tool_loop.py` receives already-built messages; it does not add skills itself. `agent_tools.run_tool` still enforces `TOOL_ALLOWLIST` + gates; skills cannot expand it. `skills_list` is allowlisted only for orchestrator.
5. **Failure logging** — `skills._log_skill_failure` appends JSONL to `FITCHECK_SKILL_LOG` or `state/skill_failures.log`; fields `ts, agent_id, skill, error` (truncated 300); no prompt content, secrets or args. `skill_failures.log` is under ignored `state/`.
6. **No silent success** — missing file, empty file, oversize skill/pack/prompt, invalid name, unknown agent, unauthorized skill request all raise `SkillError`; callers either return an error or record `NOT_RUN`.

---

## 4. Tests run for runtime loading

`python -m unittest discover -s tests` → **262 tests OK** (248 baseline + 14 new). New tests in `tests/test_skill_coverage.py`: registry validity/all-19 mapping; many-to-many/cross-pod reuse; 11 sections per skill; correct loading + unauthorized skill rejection + logging; unknown skill/path traversal; unknown agent rejection; missing file logging; context-budget failures; tool allowlist preservation + orchestrator `skills_list`; Telegram `/ask` loads orchestrator skills/roster; `run_agent --dry-run` reports skills; agent-specific output validation (10 checks). Existing test `test_unmapped_agent_gets_no_skill_block` was replaced with stronger all-agents-mapped + unknown-agent-rejected assertions; old price-rule assertion was updated to the new zero-price rule (documented in `implementation_change_log.md`).
