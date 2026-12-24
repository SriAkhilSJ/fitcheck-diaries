# Remaining Blockers & Honest Limits — 19-Agent Skill Coverage

**Date:** 2026-12-24 · **Branch:** `feat/19-agent-skill-coverage`

This project achieved 19/19 qualified agents on a defined 3-task/35-point skill evaluation, 18/18 mapped skills, 14 new tests and a passing 262-test suite. It is **not** a claim that every agent is perfect or production-autonomous. Remaining limits:

---

## 1. Evaluation evidence limits

1. **Small sample:** 3 tasks/agent (57 tasks, 114 judged outputs), one generation run and one judge call per task/mode. No repeat trials, confidence intervals, inter-judge agreement or human panel. One judge point = 0.33 on an agent mean.
2. **LLM judge:** all final 114 judge calls were Copilot using the 35-point rubric; strict and occasionally sensitive to formatting/extra caution (e.g., compliance over-blocking in early runs). Judge reasoning/criteria are stored for audit; not human-adjudicated.
3. **Baseline is already improved:** role specs, course lessons and shared guardrails were updated to current policy before the final evaluation. The +1.21 overall delta is the **incremental skill-pack effect**, not total improvement vs the original legacy specs. A no-skills baseline score of 31.49/35 partly reflects this stronger spec.
4. **Skill lift is mixed:** 31/57 tasks scored higher with skills, 17 lower, 9 equal; 11 agents improved, 2 were neutral, 6 scored slightly lower on mean (analyst -1.67, product_sourcer -1.33, outfit_planner -0.67, compliance_checker -0.67, editor_copilot -0.33, experiment_designer -0.33). All still met the QUALIFIED threshold. Evidence grounding was flat/slightly negative (-0.02) and remains the main quality gap.
5. **No per-skill ablation:** evaluation tests skill bundles per agent. It does not prove each individual skill's marginal contribution (a skill can be useful but carried by others; a bundle can add verbosity).
6. **Qualification is cycle-specific:** `QUALIFIED` means the defined threshold for this cycle; re-run after any material skill/spec/model/provider change. It is not permanent certification.
7. **Iterative calibration:** pilot runs found and fixed judge/tool-context visibility, a fabric task contradiction, and missing AI-visual facts in a caption task; affected tasks were regenerated/rejudged. Final records are all `JUDGED`. Some unchanged tasks retain outputs from before final wording-only skill header alignment (no rule change).

---

## 2. Runtime / tooling limits

1. **Actual tool loop not exercised by the 57-task evaluation:** both modes received the same read-only `inject_tools` brief where applicable (42/57 tasks across 14 agents); `tools_used=[]` in all records. Tool *selection* is judged against allowlists; tool *execution* is covered by offline tests (`test_tool_loop.py`) but not live-evaluated. Two-phase planner calls and tool failures are not re-qualified here.
2. **Production runtime coverage is partial by design:** `run_agent.py`, the skilled eval and Telegram `/ask` load skills. The deterministic weekly `cycle.py` handlers and template-based bot commands (`/run`, `/plan`, `/publish` validation) do not call LLM skill prompts. If skills should drive every weekly auto-cycle draft, that is a separate integration change.
3. **Prompt budget is tight:** max skill-augmented prompt is 31,232 chars (`ai_lookbook_producer`) vs `MAX_SYSTEM_PROMPT_CHARS=32000`; max skill is 6,392 vs 6,500; max pack 22,189 vs 23,000. Adding more skills/instructions to 4-skill agents will fail closed with `SkillError` until trimmed or budgets deliberately raised. OpenCode CLI's ~28k arg limit causes fallback to Copilot for the largest packs.
4. **Provider cost/availability:** evaluation used existing Copilot CLI / OpenCode CLI chains (no new keys, paid APIs, plan upgrade or billing change). CLI token counts are not reported by providers; repeated full 114-call runs consume plan AI credits/time (~30–45 min on this PC). One transient Copilot error occurred on early caption runs and was retried successfully; no paid fallback (Velona credit exhausted).
5. **Legacy eval suites remain stale:** `evals/skills_content_tasks.py` (7 old content tasks), old `run_skills_exam.py` report and `runs/hiring-eval`/course task suites include superseded price/DM-delivery expectations. They are historical only, **not** used for qualification, and should be updated or archived before reuse. Old baseline Run `20261223T114807Z` had baseline without tool context and skilled with tools — not a fair comparison; the new harness fixed this.
6. **Skill failure log is append-only JSONL** at `FITCHECK_SKILL_LOG`/`state/skill_failures.log`; no rotation/alerting. `run_agent.py` surfaces failure to stderr and exits 2; eval records `NOT_RUN`. Monitor log in production.
7. **Unauthorized skill override is rejected**, but `load_skill("--skill")` CLI still allows printing any valid skill pack directly (read-only display, not injection); that is intentional for tooling.

---

## 3. Data / connector blockers (unchanged by this project)

- Instagram Insights not connected → views/reach/saves/shares/follows remain `INACCESSIBLE`; analyst tasks use supplied 72h likes/comments only.
- Auto-DM webhook is deployed and signed-event tested, but real-comment live test is pending (0 published Reels). Skills describe the hardened flow; no DM/webhook changes made.
- No live image-generation balance; `ai_lookbook_producer` prompt-only evaluation.
- Gmail not connected; merchant outreach stays draft-only.
- Third selected SKU (Myntra merchant page) has Earnly tracking pending; attribution excluded.
- Meta App Review/comment permissions pending; no workaround used.
- Old exposed credentials still await owner-approved rotation (pre-existing); no secrets were read/printed/committed in this project.

---

## 4. Business / publishing gates remain closed

- `@fitcheck_.diaries`: 0 posts; Reel v0.2 parked (owner rejected TTS audio); `external_publish` not approved.
- Phase 2 publishing plan is **not authorized**; this skill project did not publish, DM, comment, spend, change account config, change affiliate links, contact merchants or modify approval gates.
- Skills are draft/QA aids. Human/owner gates and compliance/legal review remain authoritative; `QUALIFIED` does not mean autonomous publishing or legal certification.

---

## 5. Recommended next cycle

1. Per-skill ablation (add/remove one skill at a time on targeted tasks) and repeat-run variance for any agent with mean <30 or negative delta.
2. Strengthen evidence-grounding examples/tests for product/affiliate/compliance edge tasks (main remaining failure category: `unsupported_claim`).
3. Update/retire legacy skill-eval and hiring-eval task suites so all future qualification uses current zero-price/non-delivery policies.
4. Add live tool-loop evaluation once connectors (Insights, Gmail, image tool) are owner-authorized; do not spend/activate without approval.
5. Decide whether the deterministic weekly cycle should invoke skill-backed agent calls; if yes, wire and re-test with owner gates.
6. Monitor skill failure log and prompt budgets when adding any new skill.
