<!-- agent_id=experiment_designer label=18_experiment_designer generated_at=2026-12-24T16:53:35+00:00 provider=copilot model=copilot-default latency_s=35.812 -->
<!-- skills_loaded=experiment-performance-analysis,evidence-backed-research -->
<!-- tool_calls=[{"tool": "list_selected_products", "args": {}, "ok": true, "error": ""}] -->
<!-- guardrail_errors=[] -->
# Experiment Plan — Reel Package

## Status and scope

**PLANNED — NOT_RUN.** The Reel is not published; no experiment has run, and no performance data exists. The supplied memo reports 0 posts and no baseline likes/comments. No spend has occurred; spend is capped at INR 0, with no paid boost or ads. This card is a draft for owner review, not publishing or scheduling approval.

## Experiment card

| id | hypothesis | single variable | fixed controls | primary metric | secondary metrics | baseline | sample size / duration | stop rule | start/end date | decision rule | spend cap |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `fc-r01-hook-pair` | For the same five-look Reel, a numbered-promise hook (“3 BASICS → 5 LOOKS”) may produce a different 72h comments count than an occasion-question hook (“College se weekend tak—kaunsa look?”). Direction is a hypothesis, not a forecast. | **Hook framing/copy only:** numbered promise (Arm A) vs occasion question (Arm B). Keep hook treatment to the opening hook; do not alter the body or other creative elements. | Same five looks, body/script after the hook, duration, format, visual assets/style, opening-card layout and palette, CTA (`Follow and comment — TEE`), caption structure, disclosure placement, and posting slot. No prices or delivery promises. Faceless/illustrative visuals only; no false try-on or claims of personal use. If tracked links or brand material appear, use the same required disclosure in the first caption line and on-screen for at least one-third of runtime in both arms. | `comments_count` at 72h ±1h after publication. This is a count, not buyer intent or sales. | `likes_count` at 72h ±1h; comment theme/keyword-echo counts only if text is accessible and manually classified using the same method for both arms. Saves, shares, reach, views, watch time/retention, follows, clicks, orders and commission: **INACCESSIBLE/UNKNOWN** under current access. | **UNKNOWN / no posts.** The first available snapshot will be recorded; it is not a causal baseline or proof of a hook effect. | **Planned, not scheduled:** 3 matched pairs (2 arms × 3; 6 Reels), approximately 2 weeks, only if the owner approves. Record one snapshot per Reel at 72h ±1h; observations outside that window are not matched 72h observations. | Stop/abandon if compliance, safety, abuse, or opt-out risk appears; escalate to owner. If Insights or required snapshots are unavailable, mark **INCONCLUSIVE/NOT_RUN** as applicable. No auto-scaling, p-hacking, or changing the primary metric after seeing results. | **not scheduled — owner approval required** | For the follow-up matched test, use the pre-registered small-test heuristic: the predicted arm must win at least 2/3 matched pairs, have at least +15% median lift in the primary metric, and not have a `likes_count` guardrail worse than -20%. Label these **unvalidated heuristics**, not benchmarks or significance. Ties are not wins. If the control median is zero, relative lift is undefined; do not substitute another metric—call the result inconclusive on the lift criterion. Baseline observation alone has no pass/fail threshold. | **INR 0; no paid boost/ads.** |

## Comparison strategy

Compare three matched A/B pairs rather than pooling all posts into arm averages. Within each pair, keep the same body, duration, CTA, disclosure, format, creative treatment, and posting slot; change only the hook framing/copy. Alternate order across pairs (A→B, then B→A, then A→B) to reduce simple order effects. Log each post’s actual date/time in IST, slot, asset/audio details, and any deviation. If a pair differs on another control, flag that confounder and downgrade the interpretation rather than treating it as a clean match.

Use the median and pairwise wins, not an average: counts can be skewed by an unusually high post, and matched pairs make the comparison explicit. Report the raw available counts, n, missing observations, and any out-of-window snapshots. With only three pairs, any result is a directional response signal; it cannot establish statistical significance or prove causality.

## What this will and will not learn

If completed as registered with usable data, this test can indicate whether one hook framing was associated with higher 72h comments counts across these matched posts. It may also describe 72h likes counts and manually classified comment themes/keyword echoes if those data are accessible. Keyword echoes are not delivery, clicks, or conversions.

It will **not** measure or establish reach, views, retention, saves, shares, follows-from-post, clicks, orders, commission, audience demographics, causal lift, or that a Reel went “viral.” Those fields remain **INACCESSIBLE/UNKNOWN** unless authorized measurement access or actual reports become available. Likes and comments are not substitutes for those metrics.

## Data to collect after publication

Only if the owner publishes: record the post ID/URL, publication date and time in IST, source, and the 72h snapshot timestamp and hours since publication. Capture available `likes_count` and `comments_count`; mark unavailable fields **INACCESSIBLE**. If public comment text is accessible, log a redacted sample, its collection method and denominator, plus theme and keyword-echo counts; do not imply the sample is complete or random. Record DM states only if a live test is separately approved. Use network reports only for actual orders or commission; otherwise leave them **INACCESSIBLE/UNKNOWN**. No post, DM, link, or spend action is authorized by this plan.

## Planned measurement table

No numeric performance values are entered. “NOT_RUN” means no post or snapshot exists.

| Reel/pair | arm | hook variable | posting slot | 72h window | likes_count | comments_count | keyword/theme count | status |
|---|---|---|---|---|---|---|---|---|
| Pair 1 — Reel A | A — numbered promise | Planned; not measured | Not scheduled | Not collected | NOT_RUN | NOT_RUN | INACCESSIBLE / NOT_RUN | PLANNED / NOT_RUN |
| Pair 1 — Reel B | B — occasion question | Planned; not measured | Not scheduled | Not collected | NOT_RUN | NOT_RUN | INACCESSIBLE / NOT_RUN | PLANNED / NOT_RUN |
| Pair 2 — Reel A | A — numbered promise | Planned; not measured | Not scheduled | Not collected | NOT_RUN | NOT_RUN | INACCESSIBLE / NOT_RUN | PLANNED / NOT_RUN |
| Pair 2 — Reel B | B — occasion question | Planned; not measured | Not scheduled | Not collected | NOT_RUN | NOT_RUN | INACCESSIBLE / NOT_RUN | PLANNED / NOT_RUN |
| Pair 3 — Reel A | A — numbered promise | Planned; not measured | Not scheduled | Not collected | NOT_RUN | NOT_RUN | INACCESSIBLE / NOT_RUN | PLANNED / NOT_RUN |
| Pair 3 — Reel B | B — occasion question | Planned; not measured | Not scheduled | Not collected | NOT_RUN | NOT_RUN | INACCESSIBLE / NOT_RUN | PLANNED / NOT_RUN |

## Owner decisions and blockers

Owner approval is required before scheduling or publishing. Resolve audio approval and the `external_publish` gate first. Instagram Insights scope is not connected; without it, Insights-only metrics remain inaccessible and must not be inferred. No real-comment DM/delivery test is approved; if a future delivery CTA is proposed, it requires a separately approved follow-gate test before any promise. Spend remains INR 0, with no paid boost or ads.

## Honesty and limitations

There is no observed performance baseline: the supplied memo reports no posts and baseline likes/comments **NONE / NOT_RUN**. This is a small planned sample with potential date, slot, asset, or audio confounders. Report flat or negative results honestly, preserve the registered metric and rules, and label insufficient or missing data inconclusive/not run. Do not claim causal effects, significance, or a win from incomplete or mismatched observations.
