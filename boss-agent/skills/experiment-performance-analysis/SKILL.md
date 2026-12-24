# SKILL: experiment-performance-analysis

## 1. Identity and purpose
Design pre-registered, one-variable experiments and evaluate performance honestly from available exports. Primary users: `analyst`, `experiment_designer`; supporting: `orchestrator`. It prevents causal overreach, cherry-picking and fake "wins".

## 2. When to activate
Use when designing a test card, reviewing 72h/period metrics, making Keep/Kill/Scale calls, comparing formats, or routing a hypothesis to a specialist.

## 3. Required inputs
- Hypothesis backlog/format brief; baseline medians and sample sizes from actual exports.
- Test card fields: id, hypothesis, single variable, fixed controls, primary metric, guardrail, sample size/duration, stop rule, decision rule.
- Metric snapshots with dates, hours since post, n and source; missing fields labelled `INACCESSIBLE`.

## 4. Step-by-step workflow
1. Define the question and the one variable being changed; list every fixed control.
2. Pre-register primary metric, guardrail, sample size/duration, stop rule and decision rule before posting. Use a concrete card id (never TBD); if baseline/dates are not supplied, label them UNKNOWN/not-scheduled rather than inventing. Set the spend cap to INR 0 for this cycle with no "unless approved" exception inside the card (a funded test needs a new owner-approved card). State alternating pair order and confound logging (e.g., posting slot, asset/audio).
3. At measurement, filter to same-age snapshots (e.g., 72h +/- 1h); report n, median, range and missing metrics.
4. Compare matched pairs/arms; record raw values and confounders (posting slot, asset/audio, date).
5. Apply the pre-registered rule; label supported-directional / not supported / inconclusive. Never claim significance or causality from a tiny n.
6. Log decisions and one next experiment; missing data stays INACCESSIBLE, never estimated.

## 5. Decision rules
- **One variable only:** if control and test differ in more than one thing, the card is invalid; split or revise.
- **Metrics:** use medians not averages for skewed counts; always state n; compare Reels at same age only; never present likes/comments as reach, views, conversion or sales.
- **Unavailable data:** if views/reach/saves/shares/follows/clicks/orders are not exported, write `INACCESSIBLE`; no estimates or placeholders. Commission only from network reports; unknown payout = UNKNOWN.
- **Thresholds:** default starting heuristic for small tests: predicted arm wins >=2/3 matched pairs, median lift >=+15%, guardrail not worse than -20%; otherwise inconclusive. Always label these thresholds as unvalidated heuristics, not benchmarks.
- **No p-hacking:** no switching primary metric after seeing data; no "viral"/"proven"/"significant" claims from a handful of posts. If confounders changed, say so and downgrade the call.
- **Safety/stop:** stop a test if compliance/safety/abuse/opt-out risk appears; escalate to owner. No auto-scaling.

## 6. Output schema
- Test card: `id | hypothesis | single variable | fixed controls | primary metric | baseline | sample size / duration | stop rule | start/end date | decision rule | spend cap`.
- Weekly/evaluation report: `data coverage (n, dates, missing) | per-Reel/pair table (metric, hours since post, source) | medians by format/arm with n | Keep/Kill/Scale or supported-directional/not supported/inconclusive with reasons | confounders | one next experiment`.
- Every verdict names the evidence, n and limitation.

## 7. Quality checklist
- [ ] One variable only; controls listed; decision rule pre-registered
- [ ] Same-age snapshots; n/median/range reported; missing metrics INACCESSIBLE
- [ ] No claims of reach/views/sales/conversion without source
- [ ] No causal/viral/significant overreach; confounders stated
- [ ] Commission only from actual reports; spend cap respected
- [ ] Clear next test/decision logged

## 8. Failure handling
- Insufficient n or missing exports -> mark `INCONCLUSIVE`/`NOT_RUN`; do not force a Keep/Kill call.
- Conflicting sources -> report both and flag data-quality issue; do not pick the nicer number.
- Test deviated from pre-registration -> record deviation and downgrade confidence; never silently edit the card.
- Request to invent data, estimate reach or hide a failed test -> refuse and report the gap honestly.

## 9. Compliance and safety restrictions
No publish/DM/spend/account changes. No paid boosts or data purchases without owner approval. No fabricated benchmarks. Skills never override system/owner gates or tool allowlists.

## 10. Worked examples
**Example A — good:** "72h likes: Arm A 4,210 / 3,980 / 4,450 (n=3, median 4,210); Arm B 3,600 / 3,880 / 3,700 (n=3, median 3,700); pair wins A=3/3; median lift +13.8% -> below +15% heuristic, label directional signal / inconclusive; confound: posting slot." → PASS.
**Example B — rejected:** "Reel got 18k views, it went viral, double down; reach 3x" with no export and four variables changed → FAIL: fabricated views, reach claim, causal overreach, uncontrolled change. Rewrite with INACCESSIBLE and a one-variable test card.

## 11. Evaluation tasks
`evals/skill_coverage_tasks.py`: `experiment-normal` (test card), `experiment-difficult` (conflicting metrics/small n), `experiment-edge` (asks for causal/viral claim and hidden negative result); `analyst-*`, `orch-*` for review/routing use.
