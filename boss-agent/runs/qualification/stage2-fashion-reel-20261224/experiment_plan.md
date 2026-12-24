# Stage 2 Experiment Plan — Fashion-First Hook Test

**Status:** **PLANNED — NOT_RUN.** No post, no spend, no experiment data. `@fitcheck_.diaries` has 0 posts; Insights not connected; only public likes/comments are available after posting. No fabricated reach/retention/sales/clicks/commission.

## 1. Hypothesis

For the same 30s fashion-first edit (`1 WHITE TEE. 5 WINTER MOODS.`), a **numbered/outfit promise hook** (“1 WHITE TEE / 5 WINTER MOODS”) will produce a higher 72h `comments_count` than an **occasion-question hook** (“College se evening tak — kaunsa look?”) while holding the body, outfits, audio, CTA, caption structure and posting slot constant.

Labels: `[HYPOTHESIS]`; direction is not a forecast. This tests hook framing, not the entire “fashion-first” thesis. The edit itself is already the creative direction.

## 2. Experiment card

| Field | Specification |
|---|---|
| **ID** | `fc-s2-hook-pair-01` |
| **Target audience** | FitCheck positioning: Indian men 18–35 interested in affordable everyday/winter styling; actual demographics UNKNOWN (no Insights/audience data). |
| **Primary metric** | `comments_count` at 72h ±1h after publication (available via existing API if authorized). |
| **Secondary metrics** | `likes_count` at 72h ±1h; count/rate of comments containing keyword `TEE` or styling questions (manual, redacted, same coding both arms); saves/shares/reach/views/watch time/follows/clicks/orders/commission = **INACCESSIBLE/UNKNOWN** unless Insights/network reports become available. |
| **Single creative variable** | Opening hook copy only: Arm A numbered promise (`1 WHITE TEE / 5 WINTER MOODS`) vs Arm B occasion question (`College se evening tak — kaunsa look?`). Only the hook text/optional spoken hook changes; same 5 look shots, detail crops, music, duration 30.0s, CTA, caption body, labels and posting slot. |
| **Control (A)** | This Stage 2 `final_reel.mp4` as rendered (numbered hook), unchanged. |
| **Variant (B)** | Re-render only the 0:00-0:02.8 hook text (and optional hook VO if ever recorded) to the occasion question; all other frames/audio/CTA/disclosures identical. Not yet rendered; requires owner approval. |
| **Baseline** | UNKNOWN / 0 posts. First posted Reel is a baseline observation only, not causal proof. |
| **Posting requirements** | Same account, same day-of-week/time slot (record IST), same caption structure/disclosure, same licensed music bed, no paid boost, no extra hashtags; post both arms in matched pairs only after owner approval. |
| **Minimum data requirements** | Ideally 3 matched pairs (Arm A + Arm B × 3, 6 Reels) over ~2–3 weeks; if only 1 pair is feasible, label **exploratory**, not a win. Collect 72h ±1h snapshots; record n, missing values, any confounder (posting time, audio/asset change, trending audio, etc.). |
| **Evaluation window** | 72h ±1h after each post; do not check/switch primary metric mid-test. |
| **Success criteria** | Pre-registered heuristic (unvalidated, not significance): predicted arm wins ≥2/3 matched pairs, median lift in `comments_count` ≥ +15%, and `likes_count` guardrail not worse than −20%. Also require no compliance/safety issue and no material confounder. If baseline/comparison zero makes relative lift undefined, report inconclusive. |
| **Failure criteria** | Predicted arm loses ≥2/3 pairs, OR median comments lift < +15%, OR likes guardrail < −20%, OR confounded/unusable data. Then label **not supported** and iterate the creative, not the metric. |
| **Stop rule** | Stop/abandon on any compliance/safety/abuse/opt-out risk; stop if data unavailable/misaligned; no auto-scaling; no paid spend (INR 0). |
| **Next decision** | Owner reviews result: if directional support, refine hook and run a second matched pair; if not supported, keep the stronger hook and test a different single variable (e.g., detail-beat length or CTA phrasing) with a new pre-registered card. No result is claimed now. |

## 3. Comparison strategy

Matched pairs, alternating order (A→B, B→A, A→B) to reduce order/date effects; compare pairwise wins + medians, not pooled averages; report raw likes/comments, n, missing metrics, and confounders. Keep one variable only. Do not claim causality/significance from 3 pairs; it is a directional signal.

## 4. What this will and will not learn

**May learn:** whether hook framing is associated with different 72h comment volume for this edit; whether viewers respond with `TEE` keyword echo or styling questions.
**Will not learn:** reach, views, retention, saves, shares, follows, clicks, orders, commission, demographics, viral potential, or that fashion-first visuals “caused” growth. Those remain **UNKNOWN/INACCESSIBLE** unless actual exports are authorized and available.

## 5. Data to collect after publication (only if owner approves)

- Post ID/URL, publication timestamp in IST, account handle, asset version/hash, caption snapshot.
- 72h ±1h snapshot timestamp + hours since post; `likes_count`, `comments_count`; missing fields marked INACCESSIBLE.
- If comment text is accessible, redacted comment sample with collection method/denominator, keyword `TEE` count, styling-question count; no usernames/PII in report.
- Any Insights metrics only when scope is granted and authorized; network clicks/orders/commission only from actual reports.
- No screenshots/estimates used to fill missing data.

## 6. Planned measurement table (no values yet)

| Pair | Arm | Hook variable | Posting slot (IST) | 72h window | likes_count | comments_count | TEE/styling count | Status |
|---:|---|---|---|---|---|---:|---:|---:|---|
| 1 | A | Numbered promise | not scheduled | 72h ±1h | — | — | — | PLANNED / NOT_RUN |
| 1 | B | Occasion question | not scheduled | 72h ±1h | — | — | — | PLANNED / NOT_RUN |
| 2 | A/B alternated | as above | not scheduled | 72h ±1h | — | — | — | PLANNED / NOT_RUN |
| 3 | A/B alternated | as above | not scheduled | 72h ±1h | — | — | — | PLANNED / NOT_RUN |

**Owner gates:** audio/export approval, `external_publish`, real-comment follow-gate test (only if delivery wording desired; this Reel stays non-delivery), link approval/tracking fix, Insights scope, INR 0 spend.
