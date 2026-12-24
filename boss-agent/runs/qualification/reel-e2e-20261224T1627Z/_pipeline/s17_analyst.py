from common import call_agent, OUT
import json

CONTEXT = r"""
CURRENT FITCHECK STATE (2026-12-24): @fitcheck_.diaries has 0 posts (0 media_count); Instagram Insights (`instagram_manage_insights`) is not connected; only public own-media like_count/comments_count and account-level fields are currently available via the existing API; views/reach/retention/saves/shares/follows-from-post/clicks/orders/commission are INACCESSIBLE/UNKNOWN. The planned Reel is not published. No experiment data exists yet. Spend is INR 0; no paid boost. Phase 2 measurement rules: 72h likes_count/comments_count only until Insights is granted; same-age snapshots; medians with n; no causal/viral/significant claims from tiny n; missing metrics INACCESSIBLE.
"""

TASK = r"""
Act as Analyst. Produce the measurement-availability memo (`analyst_measurement_memo.md`) for the experiment plan and owner handoff.

Required Markdown:
1. Current baseline status: account has 0 posts; this Reel is not published; baseline likes/comments = NONE/NOT_RUN; views/reach/retention/saves/shares/clicks/orders/commission = INACCESSIBLE or UNKNOWN (do not invent).
2. Metric availability table: metric | available now? | source/tool | how to collect after publication | limitation. Include likes_count, comments_count, comment text/keyword echo, reach/views, saves, shares, watch time/retention, follows-from-post, profile visits, link clicks, DM states, orders, commission. Mark unsupported/inaccessible honestly.
3. 72h snapshot rules: same-age window 72h +/- 1h, record timestamp/timezone, n and denominator; comments top-sample limitations; medians not averages; no causal claims; one variable at a time.
4. Guardrails for analysis: do not call comments "buyers"; do not convert keyword echoes to sales; do not estimate missing metrics; report confounders (posting slot, date, asset/audio); label heuristics as unvalidated.
5. Recommended instrumentation checklist for after (only if) the owner publishes: record post ID/URL/time, 72h snapshot, comment taxonomy, any DM events only if live test approved, network reports only for actual commission, no paid tools.
6. Explicit statement: no publication and no live experiment measurement occurred; no fabricated metrics.

Output only complete Markdown (~500-750 words). Saved as `agent_outputs/analyst_measurement_memo_pretty.md`.
"""
r = call_agent("analyst", "17_analyst", TASK, context_text=CONTEXT, prefetch_tools=[
    ("instagram_status", {}, 1200),
    ("list_selected_products", {}, 400),
], max_tokens=2200)
print(json.dumps({k: v for k, v in r.items() if k != "content"}, ensure_ascii=False, indent=2))
print("--- preview ---")
print(r.get("content", "")[:1300])
(OUT / "agent_outputs" / "analyst_measurement_memo_pretty.md").write_text(r.get("content", "").strip() + "\n", encoding="utf-8")
