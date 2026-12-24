<!-- agent_id=analyst label=17_analyst generated_at=2026-12-24T16:52:59+00:00 provider=copilot model=copilot-default latency_s=30.234 -->
<!-- skills_loaded=experiment-performance-analysis,evidence-backed-research,product-affiliate-verification -->
<!-- tool_calls=[{"tool": "instagram_status", "args": {}, "ok": true, "error": ""}, {"tool": "list_selected_products", "args": {}, "ok": true, "error": ""}] -->
<!-- guardrail_errors=[] -->
# Measurement-Availability Memo — Draft for Owner Review

## Current baseline status

[VERIFIED — provided runtime state] The account has **0 posts** (`media_count: 0`). The planned Reel is **not published**. Baseline likes/comments: **NONE / NOT_RUN**. No experiment data exists. Instagram Insights (`instagram_manage_insights`) is not connected. Only public own-media `like_count`, `comments_count`, and account-level fields are currently available through the existing API.

Views, reach, retention, saves, shares, follows-from-post, clicks, orders, and commission are **INACCESSIBLE or UNKNOWN** as specified below. Spend is INR 0; no paid boost. The selected products do not establish post performance or commission.

## Metric availability

| Metric | Available now? | Source/tool | How to collect after publication | Limitation |
|---|---|---|---|---|
| `likes_count` | No post data; field available | Existing API, public own-media fields | Capture at the 72h snapshot | No baseline while there are 0 posts |
| `comments_count` | No post data; field available | Existing API, public own-media fields | Capture at the 72h snapshot | Count is not buyer intent or sales |
| Comment text / keyword echo | INACCESSIBLE now | Text access not confirmed by available API | If publicly accessible, manually log a defined sample and taxonomy | Sample may be incomplete or non-random; echoes are not conversions |
| Reach / views | INACCESSIBLE | Insights not connected | Only collect if owner-approved Insights access later provides it | Do not infer from likes or other counts |
| Saves | INACCESSIBLE | Insights not connected | Only collect if an authorized export provides it | Not available in current fields |
| Shares | INACCESSIBLE | Insights not connected | Only collect if an authorized export provides it | Not available in current fields |
| Watch time / retention | INACCESSIBLE | Insights not connected | Only collect if an authorized export provides it | No estimates or proxy metrics |
| Follows-from-post | INACCESSIBLE | Insights not connected | Only collect if an authorized export provides it | Account-level follower fields do not attribute follows to a post |
| Profile visits | INACCESSIBLE | Insights not connected | Only collect if an authorized export provides it | No post-attributed field available |
| Link clicks | INACCESSIBLE | No connected click export provided | Use an owner-approved, documented source if one becomes available | Do not treat comments or profile activity as clicks |
| DM states | INACCESSIBLE; no live test | No approved live test or DM event data | Log only if a live test is explicitly approved; record states, not inferred outcomes | No DM automation or unapproved delivery promises |
| Orders | INACCESSIBLE | No order report provided | Reconcile only from an actual order/network report | Comments and clicks are not orders |
| Commission | UNKNOWN | No affiliate commission report provided | Record only from an actual network report | No forecast or inferred payout |

## 72h snapshot rules

Compare only snapshots taken **72h +/- 1h** after each post. Record the post ID, snapshot timestamp, timezone, hours since publication, source, sample size (`n`), and denominator for any sampled comments. If a snapshot falls outside the window, flag it and do not compare it as a matched 72h observation. For comments, document the collection method and top-sample limitation; do not present a selected sample as all comments.

Report medians, not averages, and include `n` for every comparison. With no posts, medians are **NOT_RUN**. Do not make causal, viral, or significance claims from small samples. Change one variable at a time; if multiple elements changed, record the confounders and downgrade the conclusion.

## Analysis guardrails

Do not call comments “buyers” or convert keyword echoes into sales. Do not estimate missing metrics; mark them **INACCESSIBLE** or **UNKNOWN**. Record potential confounders, including posting slot, date, and asset/audio. Any decision threshold or heuristic must be labelled **unvalidated**; no threshold is evidence of a benchmark or causal effect.

## After-publication instrumentation checklist

Only if the owner publishes:

- Record the post ID/URL, publication timestamp, and timezone; take a 72h +/- 1h snapshot and log source, `n`, and denominator.
- Capture available `likes_count` and `comments_count`; leave unavailable fields marked **INACCESSIBLE**.
- If public comment text is accessible, record the taxonomy and sampling method, including keyword echoes and sample limitations.
- Log DM events only if a live test is explicitly approved; do not imply delivery or sales from DM activity.
- Use network reports only for actual orders or commission; unknown payout remains **UNKNOWN**.
- Keep spend at INR 0; use no paid tools.

**No publication and no live experiment measurement occurred. No metrics have been fabricated.**
