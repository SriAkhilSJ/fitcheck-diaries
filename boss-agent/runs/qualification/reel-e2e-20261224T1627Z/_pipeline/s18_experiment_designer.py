from common import call_agent, OUT
import json

analyst = (OUT / "agent_outputs" / "analyst_measurement_memo_pretty.md").read_text(encoding="utf-8")
opp = (OUT / "opportunity_selection.md").read_text(encoding="utf-8")
script = (OUT / "final_script.md").read_text(encoding="utf-8")
CONTEXT = (
    "=== ANALYST MEASUREMENT MEMO ===\n" + analyst[:5000]
    + "\n\n=== OPPORTUNITY SELECTION (hypotheses) ===\n" + opp[:3500]
    + "\n\n=== PLANNED REEL ===\n" + "Title: 3 BASICS → 5 LOOKS; 54s; 5 looks; CTA `Follow and comment — TEE`; hooks: F5/occasion-led. "
    + script[:2200]
)

TASK = r"""
Act as Experiment Designer. Produce the final `experiment_plan.md` deliverable for the Reel package.

This is a PLANNED experiment only: the Reel is not published, no performance data exists, and no experiment has run. Clearly distinguish planned vs completed. Use the analyst memo: currently only 72h likes_count/comments_count are accessible; reach/views/retention/saves/shares/follows/clicks/orders/commission are INACCESSIBLE/UNKNOWN; spend cap INR 0; no paid boost.

Required Markdown:
1. Status/scope: PLANNED — NOT_RUN; no post, no spend, no data fabricated.
2. Experiment card table with ALL fields: `id | hypothesis | single variable | fixed controls | primary metric | secondary metrics | baseline | sample size / duration | stop rule | start/end date | decision rule | spend cap`.
   - Use concrete id e.g. `fc-r01-hook-pair`; start/end `not scheduled — owner approval required`.
   - Hypothesis: numbered-promise hook vs occasion-question hook for the same 5-look body; or if the first Reel is the baseline, state clearly that this Reel is baseline observation and the matched test follows. Pick ONE clean single variable; fixed controls include same 5 looks/timing/CTA/cover palette/posting slot.
   - Primary metric: 72h comments_count (available). Secondary: 72h likes_count; comment theme/keyword-echo rate (manual classification); saves/shares/reach/watch time INACCESSIBLE until Insights scope granted. Do not use views/reach as measured.
   - Baseline: UNKNOWN/no posts; first baseline snapshot will be recorded, not compared as causal proof. Sample size/duration: 72h +/-1h per Reel; for matched test 3 matched pairs planned (2 arms x 3) over ~2 weeks, only if owner approves; mark planned/not scheduled.
   - Success threshold / decision rule: for baseline, no pass/fail threshold; for follow-up matched pairs use pre-registered heuristic: predicted arm wins >=2/3 pairs, median lift >=+15%, guardrail likes_count not worse than -20%; otherwise inconclusive. Explicitly label thresholds as unvalidated heuristics, not benchmarks/significance.
   - Stop rule: stop/abandon on compliance/safety/abuse/opt-out risk; no auto-scale; if Insights unavailable or snapshots missing, mark INCONCLUSIVE/NOT_RUN; no p-hacking or switching primary metric.
   - Spend cap: INR 0; no paid boost/ads.
3. Comparison strategy: matched pairs (same body, duration, CTA, disclosure, format, posting slot; only hook variable differs), alternate order, log confounders; why pairs not averages.
4. What will be learned / what will NOT be learned: directional response signal only; NOT reach, retention, sales, commission, causal lift, or "viral" proof; audience demographics unavailable.
5. Data to collect after publication (only if owner publishes): post ID/date/time IST, 72h snapshot, likes/comments counts, redacted comment theme/keyword counts, DM states only if live approved, network reports only for actual commission; Insights metrics remain INACCESSIBLE until granted.
6. Planned measurement table: Reel/pair | arm | hook variable | posting slot | 72h window | likes_count | comments_count | keyword/theme count | status = PLANNED / NOT_RUN; no numeric performance values.
7. Owner decisions/blockers: audio approval, external_publish gate, Insights scope, real-comment DM test (if future delivery CTA), no spend.
8. Honesty/limitations: 3 tasks/57 tasks? (no, this is experiment; just small sample, one judge? n/a) — small n, confounders, no causal claims, no fabricated baseline.

Output only complete Markdown (~1,000-1,400 words). It will be saved directly as `experiment_plan.md`.
"""
r = call_agent("experiment_designer", "18_experiment_designer", TASK, context_text=CONTEXT, prefetch_tools=[
    ("list_selected_products", {}, 400),
], max_tokens=3400)
print(json.dumps({k: v for k, v in r.items() if k != "content"}, ensure_ascii=False, indent=2))
print("--- preview ---")
print(r.get("content", "")[:1700])
(OUT / "experiment_plan.md").write_text(r.get("content", "").strip() + "\n", encoding="utf-8")
