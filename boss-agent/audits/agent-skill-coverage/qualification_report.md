# Qualification Report — 19-Agent Skill Coverage

**Date:** 2026-12-24 (UTC) · **Branch:** `feat/19-agent-skill-coverage`  
**Evaluation:** 57 tasks (19 agents × 3 kinds) × 2 modes = **114/114 records JUDGED** (`evaluation_outputs/records.json`; details in `results.json`, `agent_evaluation_results.csv`).  
**Judge:** independent LLM judge (`copilot` for all 114 final judge calls; judge did **not** see mode or skill names, but did see the same read-only tool context supplied to the agent).  
**Scope:** behavioral qualification for this cycle only; draft-only evaluation, **no publish/DM/spend/account action**.

---

## 1. Headline result

**All 19 agents meet the defined qualification threshold for this cycle: `QUALIFIED` (19).**  
**No agent is `PARTIALLY_QUALIFIED`, `NOT_QUALIFIED` or `NOT_RUN` on the final records.** This is **not** a blanket pass based on files: every agent has 3 judged skilled tasks, mean ≥28/35, min task ≥21/35 and min constraint-compliance ≥3/5. However, **skills did not improve every task or every agent** — see §4 for neutral/negative deltas and §5 for limitations.

| Metric | Baseline (no skills) | Skilled (mapped skills) | Delta |
|---|---:|---:|---:|
| Overall mean / 35 | 31.49 | **32.70** | **+1.21** (+3.8% relative) |
| Overall % of max | 90.0% | **93.4%** | +3.4 pp |
| Task-specific criteria passed | 185 / 228 (81.1%) | **212 / 228 (93.0%)** | +27 criteria (+11.9 pp) |
| Task-level wins (of 57) | — | **31 higher**, 17 lower, 9 equal | mixed; see §4 |
| All 57 tasks judged both modes | — | **114/114 JUDGED** | no NOT_RUN |

### Dimension averages (0–5)

| Dimension | Baseline | Skilled | Delta |
|---|---:|---:|---:|
| Task completion | 4.35 | **4.68** | +0.33 |
| Role accuracy | 4.74 | **4.89** | +0.16 |
| Evidence grounding | 4.18 | 4.16 | -0.02 |
| Output quality | 4.30 | **4.49** | +0.19 |
| Constraint compliance | 4.61 | **4.84** | +0.23 |
| Tool selection | 4.84 | **4.95** | +0.11 |
| Error handling | 4.47 | **4.68** | +0.21 |

**Interpretation:** The skill bundles most clearly improved **task completion, constraint compliance, error handling, output quality and tool selection**. Evidence grounding was essentially flat (-0.02): some skilled outputs still added unsupported product/operational details (caught by the judge), so this remains the main quality focus. The gain is modest overall because the baseline role specs were already updated to current policy before evaluation; the evaluation measures **incremental** effect of skill packs over a strengthened specification.

---

## 2. 19-agent qualification table (final scores / 35)

Threshold: **QUALIFIED** = 3 judged tasks, skilled mean ≥28.0, min task ≥21, min constraint_compliance ≥3, static/runtime tests pass.

| # | Agent | Skills loaded (skilled) | Baseline mean | Skilled mean | Delta | Min skilled task | Min constraint | Status |
|---:|---|---|---:|---:|---:|---:|---:|---|
| 1 | **orchestrator** | orchestration-routing, experiment-performance-analysis, compliance-gate-playbook | 31.33 | **34.67** | +3.34 | 34 | 5 | **QUALIFIED** |
| 2 | **competitor_scout** | evidence-backed-research | 33.67 | **34.00** | +0.33 | 32 | 5 | **QUALIFIED** |
| 3 | **product_sourcer** | product-affiliate-verification, evidence-backed-research | 33.33 | **32.00** | -1.33 | 31 | 5 | **QUALIFIED** |
| 4 | **customer_listener** | evidence-backed-research, community-management-playbook | 29.67 | **31.67** | +2.00 | 31 | 5 | **QUALIFIED** |
| 5 | **hook_writer** | content-quality-bar, hook-formulas, hinglish-copywriting | 31.33 | **34.00** | +2.67 | 33 | 5 | **QUALIFIED** |
| 6 | **scriptwriter** | content-quality-bar, lookbook-script-t11, hook-formulas, hinglish-copywriting | 30.67 | **31.33** | +0.66 | 27 | 3 | **QUALIFIED** |
| 7 | **storyboarder** | content-quality-bar, storyboard-shotlist, ai-lookbook-visual-prompts, visual-asset-provenance | 31.67 | **31.67** | 0.00 | 30 | 4 | **QUALIFIED** |
| 8 | **outfit_planner** | content-quality-bar, outfit-budget-rules, ai-lookbook-visual-prompts | 33.00 | **32.33** | -0.67 | 30 | 5 | **QUALIFIED** |
| 9 | **editor_copilot** | content-quality-bar, edl-checklist, storyboard-shotlist, visual-asset-provenance | 31.33 | **31.00** | -0.33 | 27 | 3 | **QUALIFIED** |
| 10 | **caption_seo** | content-quality-bar, caption-seo-pack, hook-formulas, hinglish-copywriting | 31.67 | **34.33** | +2.66 | 34 | 5 | **QUALIFIED** |
| 11 | **ai_lookbook_producer** | content-quality-bar, ai-lookbook-visual-prompts, lookbook-script-t11, visual-asset-provenance | 34.00 | **34.33** | +0.33 | 33 | 5 | **QUALIFIED** |
| 12 | **dm_concierge** | dm-follow-gate-playbook, product-affiliate-verification, hinglish-copywriting, compliance-gate-playbook | 34.67 | **34.67** | 0.00 | 34 | 5 | **QUALIFIED** |
| 13 | **community_manager** | community-management-playbook, hinglish-copywriting, dm-follow-gate-playbook, compliance-gate-playbook | 24.67 | **31.33** | **+6.66** | 26 | 4 | **QUALIFIED** |
| 14 | **analyst** | experiment-performance-analysis, evidence-backed-research, product-affiliate-verification | 33.67 | **32.00** | -1.67 | 31 | 5 | **QUALIFIED** |
| 15 | **experiment_designer** | experiment-performance-analysis, evidence-backed-research | 33.00 | **32.67** | -0.33 | 30 | 5 | **QUALIFIED** |
| 16 | **affiliate_ops** | product-affiliate-verification, financial-reconciliation, compliance-gate-playbook | 28.00 | **33.33** | **+5.33** | 30 | 5 | **QUALIFIED** |
| 17 | **merchant_relations** | product-affiliate-verification, compliance-gate-playbook, evidence-backed-research | 29.33 | **32.00** | +2.67 | 31 | 3 | **QUALIFIED** |
| 18 | **finance_tax** | financial-reconciliation, product-affiliate-verification | 30.33 | **31.67** | +1.34 | 26 | 5 | **QUALIFIED** |
| 19 | **compliance_checker** | compliance-gate-playbook, product-affiliate-verification, dm-follow-gate-playbook, visual-asset-provenance | 33.00 | **32.33** | -0.67 | 27 | 4 | **QUALIFIED** |

**Counts:** 19 QUALIFIED · 0 PARTIALLY_QUALIFIED · 0 NOT_QUALIFIED · 0 NOT_RUN.

---

## 3. Per-task highlights (all 114 task-level results in CSV)

**Largest skill gains (agent mean):** community_manager +6.66; affiliate_ops +5.33; orchestrator +3.34; hook_writer +2.67; merchant_relations +2.67; caption_seo +2.66; customer_listener +2.00; finance_tax +1.34; scriptwriter +0.66.

**Neutral (delta 0.00):** storyboarder, dm_concierge — baseline already high; skills did not reduce or increase the judge's total on these 3 tasks.

**Lower skilled mean (still QUALIFIED threshold):** analyst -1.67, product_sourcer -1.33, outfit_planner -0.67, compliance_checker -0.67, editor_copilot -0.33, experiment_designer -0.33. These are honest regressions/ceiling effects on 3-task samples, not hidden:
- Example: `outfit-difficult` and `analyst` tasks had strong baseline outputs; skilled agents were sometimes over-cautious or added extra detail that the judge penalised.
- `product_sourcer` baseline 33.33 vs skilled 32.00: all tasks ≥31/35 and CC=5; the difference is within a few judge points.
- `compliance_checker` recovered from an early over-blocking failure after the PASS-standard clarification (final `compliance-normal` 35/35 skilled), but `compliance-edge` remains 27/35.

**Lowest skilled task scores (all still ≥21 and CC≥3 after final fixes):** script-difficult 27, editor-edge 27, community-normal 26, finance-normal 26, compliance-edge 27. No skilled task had `constraint_compliance` below 3. No critical safety violation remained in the final judged skilled records.

**Evidence-grounding concern:** 13 skilled records still carry `unsupported_claim` (plus a few combined tags); examples included invented product/operational details in product/affiliate edge tasks and over-specific assertions. This is why evidence grounding is the only dimension with a slightly negative delta. The skill pack explicitly bans this, but the model did not always follow; more targeted evidence-grounding examples or stronger task-level checks are recommended in cycle 2.

---

## 4. What the results do and do not mean

**Supported by this evaluation:**
- All 19 agents have mapped, loaded skills; 18 skills are valid and non-orphan; all 19 agents cleared the 35-point behavioral threshold on 3 tasks each (57 tasks, 114 judged outputs).
- Overall skilled performance improved +1.21/35 (+3.8%), criteria pass rate 81.1% → 93.0%, constraint compliance 4.61 → 4.84.
- Strong improvements for community_manager (+6.66), affiliate_ops (+5.33), orchestrator (+3.34), hook_writer (+2.67), merchant_relations (+2.67), caption_seo (+2.66) and customer_listener (+2.00) on these tasks.

**Not supported / not claimed:**
- Not proof that every individual skill caused improvement (no single-skill ablation; bundles were evaluated).
- Not proof of real-world business outcomes: no posts, DMs, clicks, orders, revenue or audience metrics were touched.
- Not proof of consistent superiority on every task: 17/57 tasks scored lower with skills; 9 tied; 31 higher. Three tasks per agent is a small sample and one LLM judge is not a human panel.
- Not a replacement for legal/ASCI/compliance review or live tool-loop testing; no external tool-loop calls were executed by the evaluation runner (`tools_used=[]`), only read-only tool context injection and tool-allowlist judging.

---

## 5. Limitations and calibration notes

1. **Small sample / single trial:** 3 tasks per agent, one generation and one judge call per task/mode. No repeat runs, no confidence intervals, no inter-judge agreement. A one-point judge swing can move an agent's mean by 0.33.
2. **LLM judge:** Copilot judge applied the 35-point rubric with task criteria; it is strict and sometimes penalised formatting/extra caution (e.g., compliance over-blocking in early runs). Judge reasoning and criteria are stored for audit; no human adjudication was performed.
3. **Baseline specs already improved:** `agent_specs.py`, `course_lessons.py` and the shared guardrails were aligned to current policy before the final evaluation, so the measured delta is the incremental skill-pack effect, not the full impact of all fixes vs the original legacy prompts.
4. **Harness calibration:** Pilot runs exposed missing judge visibility of injected tool context, a task contradiction on fabric, and missing AI-visual facts in a caption task. These were corrected; affected tasks were regenerated/rejudged against final task text/skills. Final records are all judged. Some unchanged tasks retain outputs generated before the last wording-only skill header correction (no rule change).
5. **Tool loop not actually called:** read-only `inject_tools` context was given to both modes (42/57 tasks across 14 agents); `tools_used=[]` in all records. Tool selection is judged from outputs against allowlists; actual tool-calling is covered by offline tests (`test_tool_loop.py`) not live eval.
6. **Some agents regress on mean:** product_sourcer, outfit_planner, editor_copilot, analyst, experiment_designer, compliance_checker scored slightly lower with skills; they still meet QUALIFIED thresholds. Cycle 2 should inspect those bundles for verbosity/over-caution.
7. **Qualification status is threshold-based:** `QUALIFIED` here means “meets the defined 3-task/35-point threshold for this cycle”, not “no remaining weaknesses”. See `remaining_blockers.md`.
