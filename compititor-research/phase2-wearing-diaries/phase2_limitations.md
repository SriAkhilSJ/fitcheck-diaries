# Phase 2 Limitations, Confidence & Responsible-Use Notes

**Phase:** 2 — Evidence-Backed Competitor Reverse Engineering & Affiliate Growth Strategy  
**Prepared:** 2026-12-24 (UTC)  
**Applies to:** all files in `compititor-research/phase2-wearing-diaries/` and any agent drafting from them.  
**Labels:** `[VERIFIED]` observed in preserved evidence; `[TOOL ESTIMATE]` machine-derived draft; `[INTERPRETATION]` analyst inference; `[HYPOTHESIS]` untested; `[UNKNOWN]` not observable.

> **One-sentence limit:** Phase 2 is a careful reading of **18 public Reels, a tiny comment sample and no performance analytics** — it can tell FitCheck what the competitor visibly does and what is worth testing, but it **cannot** tell us why a Reel performed, how many people saw it, what it sold, or what will work for FitCheck.

---

## 1. Evidence and confidence levels used

| Label | Means | Typical confidence | Typical use in this workspace |
|---|---|---|---|
| `[VERIFIED]` | Directly observed in a preserved public snapshot/caption/frame or exact measurement recorded in Phase 1 | High for the snapshot; medium for analyst frame reading | Counts, captions, dates, on-screen text, CTA presence, profile/link snapshot |
| `[TOOL ESTIMATE]` | WatchReel/ASR/OCR/scene/loudness machine output | Medium for robust metrics; low–medium for transcripts/OCR; low for cut counts on same-background edits | WPM, OCR share, speech share, loudness, cuts, draft transcript |
| `[INTERPRETATION]` | Analyst explanation or categorisation that goes beyond the raw observation | Low–medium; always falsifiable by new data | “Two-lane architecture”, “why it might work”, audience jobs |
| `[HYPOTHESIS]` | Falsifiable proposition to test | None yet (untested) | H01–H12, strategy choices, 30-day experiments, Pinterest expectations |
| `[UNKNOWN]` | Not observable or not collected | None | Views, reach, retention, saves, shares, clicks, orders, commission, demographics, DM delivery |

**Important:** the label describes the *type* of statement, not a guarantee of truth. Even `[VERIFIED]` counts are a single 2026-12-24 snapshot and can change. No claim should be copied into a public caption or owner report without carrying its label/qualifier.

---

## 2. Dataset and sampling limits

1. **Small, non-random sample (n=18).** 17 Reels in the logged-out Dec 9–24, 2026 grid plus 1 older public Reel `DfojQYwxdpJ` (Nov 12, 2026). This is not a random sample of the account's history or of Indian men's fashion content.
2. **Not a full-account archive.** The logged-out grid rendered 24 items = 23 own posts + 1 @lookwell.diaries Reel. **126 older own posts** (149 − 23 visible own posts) are behind Instagram's login wall and were not accessed. Total Reel count is unknown; visible own posts are 23/149 = **15.4%** of reported posts. Six visible carousels were excluded from Reel analysis; they could follow different patterns.
3. **Older outlier distorts aggregates.** `DfojQYwxdpJ` (Nov 12) had 141,041 likes / 1,128 comments and had roughly six more weeks to accumulate than the Dec 9–24 Reels. Including it raises total likes to 244,754 and mean likes to ~13,597; the Dec-only median likes is 2,784 and range 143–29,267. Never use the all-18 mean or the 141k figure as a benchmark for FitCheck.
4. **Tiny comment sample.** 175 text-bearing comments across 16 Reels = ~2.1% of 8,452 comments. Two Reels had 0 comments. Samples are 1–12 comments per Reel, selected via yt-dlp's top-comment output, not random. Shares quoted in this workspace (e.g., “10/12”) describe the sample, **not** all commenters. No unique-commenter counts or identities are stored.
5. **No audience data.** No follower age, gender, city, income, language, buyer or interest data. FitCheck's 18–35 male target is a business positioning decision, not a Phase 1 finding. A few comments mention age 14, height, skin tone, etc.; those are anecdotal and not representative.
6. **Snapshot and seasonality.** All counts and labels are from 2026-12-24. December seasonal content (New Year, winter) and the account's posting order are baked into the sample. New Year edits posted Dec 10/12/13 may not generalise to other months or festivals.
7. **Off-niche and off-position items are in the denominator.** 4/18 Reels are hygiene cross-promos to @lookwell.diaries and 1/18 is a women's New Year experiment on a men's-focused account. They are retained for completeness and coverage arithmetic, but their lower likes cannot be used to claim “hygiene hurts reach” or “women's content fails”.
8. **Platform access scope.** Public logged-out pages and public video analysis only; no login, cookies or private data. The account's own future analytics are not available in Phase 2.

---

## 3. Measurement limits

1. **No views, reach, impressions, retention, saves, shares, profile visits or follows-from-post.** These are not public for competitor Reels. **0/18 Reels** have any of these metrics in the evidence pack. They are `[UNKNOWN]` everywhere and are never imputed.
2. **Likes and comments are not reach or purchase.** A like can come from an existing follower or a non-follower; a comment can be a keyword echo, bot, joke or genuine question. Comments/likes is a descriptive ratio only; it is **not** an engagement rate (no reach denominator), **not** a conversion rate and **not** revenue.
3. **Keyword echoes may inflate comments.** In the sample, requested words dominate some keyword Reels (`Pants` 10/12, `Jacket` 10/12, `Layer` 11/12, `Shampoo` 11/12, `Patch` 9/9, `Link` 10/12). One person can comment multiple times; the system cannot distinguish unique commenters, intent, delivery or satisfaction. Counts of comments should not be multiplied into “leads” or “customers”.
4. **Two hygiene Reels show the ratio trap.** `DhRdPAnT896` (222 likes, 53 comments, 23.87%) and `DhUCCkDhMT7` (143 likes, 18 comments, 12.59%) have high comments/likes with very low absolute volume and zero purchase evidence. A ratio alone is not success.
5. **Visual analysis is sampled, not continuous.** WatchReel extracted 40 keyframes per Reel = 720 frames; 90 keyframes copied (5 per Reel); contact sheets review 16 of 40 frames. Between-frame expressions, micro-motion, captions and swaps can be missed. Do not claim frame-accurate editing, exact count of every outfit swap, or continuous playback.
6. **Scene-cut detection undercounts same-background swaps.** WatchReel detected 1 cut on `DhP7zZNRBG_` despite roughly 10 jacket changes and 1 cut on `Dg7P0xqTlDx` despite 8+ jeans swaps. Cut counts and cuts-per-10s are unreliable as a pace proxy for same-background edits; `[TOOL ESTIMATE]` with a known failure mode.
7. **ASR is machine draft, uneven by Reel.** `base` on 16 Reels, `small` on 2. 5 Reels carry “speech not transcribed” warning stretches (`DhAdvzwxxL3`, `DhILyMnxm7e`, `DhJneY2TFzr`, `DhRdPAnT896`, `DhUCCkDhMT7`); 3 Reels have at least one suspect ASR segment (`DhILyMnxm7e`, `DhJneY2TFzr`, `DhKzBhMxjKv`). Known problematic stretches include `DhILyMnxm7e` (multiple), `DhUCCkDhMT7` (44.5–54.6 s warning), `DhRdPAnT896` (20.3–30.0 s warning) and `DhJneY2TFzr` (35.5–44.4 s warning); `DhC6yqxBxLo` tail is noted as garbled in the Phase 1 report, and `DhAdvzwxxL3` has short untranscribed gaps. Do not quote suspect/garbled ASR as verbatim speech; rely on caption/keyframes where possible.
8. **OCR is a draft.** PP-OCRv5 on sampled frames produced errors such as “Lenin pants” for “Linen pants”; some card text is truncated/merged. OCR share is the share of keyframes with text, not share of runtime with text. Exact on-screen claims must be checked against frames.
9. **No human listening.** Audio claims rely on WatchReel classification, transcript, loudness and page music attribution. Actual music prominence, song identity from audio, licensing and sound quality were not verified by ear. Loudness values are tool output; true-peak readings above 0 dBFS on some files are reported as tool output, not mastering fact.
10. **WPM depends on ASR words.** Word-per-minute figures inherit ASR errors and pause handling; use as rough descriptor only.
11. **Derived timeline limits.** Phase 1 derived timeline rows preserve analyst approximations and tool outputs; they do not add continuous coverage. `scripts/validate_phase2.py` verifies that every cited interval matches a preserved timeline row, not that the visual/audio interpretation within it is infallible.
12. **Raw media deleted.** Original downloaded video/audio was deleted after frame extraction; the workspace keeps reports, frames, transcripts and timelines. Exact re-analysis of audio/video would need a fresh download from the public URL.

---

## 4. Analytical and causal limits (why “why it works” is not proven)

1. **Everything is observational and confounded.** Reels differ simultaneously in date, topic, hook, length, format, CTA, audio, visual style, AI labels and placement. For example, the keyword-CTA Reels differ in length (19.9 s vs 59.7 s), niche (fashion vs hygiene), hook and absolute likes. No causal variable was manipulated by the competitor or by us.
2. **Posting date/order confounds.** The two men's New Year edits (2,784 vs 1,589 likes) differ in length, order and edit; the third women's edit (456 likes) differs in audience positioning. We cannot attribute the difference to any single factor.
3. **Outlier and small-n volatility.** One older outlier (141k) and a 29k rule Reel dominate rankings. With 18 Reels and a handful of formats, a single hit can make a pattern look stronger than it is. Our “top-six ratios are keyword Reels” finding is exact for this snapshot but may not replicate.
4. **Pattern fishing risk.** Phase 2 patterns were noticed after seeing the data; there was no pre-registration in Phase 1 and no control group. Labels like `[INTERPRETATION]` and `[HYPOTHESIS]` are there to stop these from hardening into laws. The 30-day plan is the first pre-registered attempt, and it is still small (3 pairs per block).
5. **Taxonomy is an analyst choice.** Primary categories/format families are a sensible judgement but not objective; a reel can belong to several categories. Format family names in `reel_reverse_engineering.json` are descriptive, not mutually exclusive natural kinds.
6. **No reach/follower-flow insight.** The account had 98,801 followers at snapshot; likes may reflect a large existing follower base, not discovery. FitCheck starts from 0 posts/followers. A format that gets likes for a 98.8k account may not get initial distribution for a new account; this is an unmeasured platform/dynamics risk.
7. **Tiny comment data cannot support percentages with confidence.** “32.6% link requests” and “29.7% keyword comments” describe the 175 sampled comments, not the full comments or the audience. Do not present them as audience survey results.
8. **The direction of causality may reverse.** Viewers might comment a keyword because a Reel already performed well; a high-performing Reel could also be one that happened to have a keyword CTA. Without experimental control, direction is unknown.
9. **Cross-account sister content is mixed in.** @lookwell.diaries appears in the main account grid and 4 hygiene Reels end with its follow card; the exact ownership/management arrangement and whether those Reels were cross-posted is unverified. Treating them as independent evidence for the main fashion account is unsafe.

---

## 5. Transfer limits: competitor → FitCheck

1. **Account maturity and audience are different.** @wearing.diaries had 98,801 followers and 149 posts at snapshot; FitCheck had 0 followers and 0 posts at last check. Follower trust, history, search authority and initial distribution are not comparable. Phase 2 cannot promise FitCheck the same likes/comments.
2. **Product/brand reality differs.** FitCheck currently has 3 selected SKUs (`levis_white_tee`, `beyoung_black_jeans`, `beyoung_white_polo`) and only 2 links verified as `affiliated=true`; 1 link has tracking pending. Competitor content shows many products/categories and unclear affiliate relationships; FitCheck cannot copy product breadth, price claims or links.
3. **FitCheck's constraints are stricter by design:** faceless, zero prices/currency in public content and visuals, AI concept visuals labelled on-screen and in caption, no fake try-on, ASCI disclosure, pre-registered CTA pattern, no auto-publish, owner gates and follow-gated DM flow. Competitor content does not consistently follow these; copying omission is not allowed.
4. **No copying of creative property.** Visual templates/format ideas can be studied, but competitor captions, images, edits, likeness, audio, logos and unique visual sequences must not be copied. Use FitCheck's own assets and licensed/approved audio only.
5. **Language and culture transfer.** Competitor captions/voice are Hinglish/Hindi; fit and occasion references are India-specific. FitCheck's exact wording, product availability and audience sub-segments are untested. Hinglish is a reasonable starting hypothesis, not a proven FitCheck requirement.
6. **No health/medical adjacency.** Competitor's 4 hygiene Reels use symptom/medical-style claims and low absolute likes on the fashion account. FitCheck should not use them as a template; any health claim requires expert/legal review and is outside Phase 2 scope.
7. **Pinterest not validated at all.** The Pinterest strategy has zero primary data; no account exists and platform behaviour/format specs/discovery traffic are unverified.

---

## 6. FitCheck execution and state limitations at Phase 2

- **No FitCheck content performance data exists in Phase 2.** The 30-day plan is prospective; no FitCheck Reel has been published and no owned metrics exist yet. All FitCheck numbers are therefore zero-data/testing artifacts, not results.
- **Reel production is blocked on audio.** Reel v0.2 is parked because the owner rejected its TTS announcer-style audio. The 30-day plan cannot start until the owner chooses an audio treatment; using the rejected style again is prohibited. No paid voice/TTS fallback is pre-authorized.
- **Approval gates are not granted for this plan.** `external_publish` is not approved; 24 test Reels are planned, not authorized. Publishing would require per-artifact owner gates.
- **DM live path is unproven with a real comment.** Backend verified with signed synthetic events; 0 published Reels means no real comment→DM test exists yet. Any public CTA that implies a link/details delivery is conditional and must be disabled or reworded until the real test passes.
- **No Instagram Insights yet.** `instagram_manage_insights` is not connected; views/reach/saves/shares/hold/watch-time/follows-from-post are **inaccessible**, not zero. `handlers.py` reports the insights measure step as `BLOCKED_CONNECTOR`.
- **Comment text automation is not assumed.** 175-comment sample exists from Phase 1; own-account comment export/automation access is not verified. Manual comment audits need owner access and privacy care.
- **Meta review/comment scope still pending.** Allowed-usage screencasts and `instagram_manage_comments` advanced access remain open items from owner-side state; no workaround is allowed. Real comment webhook behavior after a published Reel still needs verification.
- **Link attribution incomplete.** 1 of 3 selected links (Myntra merchant page) has Earnly tracking pending. Click/order attribution is unavailable for that link; no commission claim can be made for it.
- **Publishing path depends on image/audio assets and possibly paid tools.** Image generation/tool credits and paid APIs are constrained; no plan upgrade or paid fallback can be assumed. The experiment plan may need to slip if assets/audio are not approved.
- **Capacity risk.** 24 test Reels in 30 days (6/week) is ambitious for a solo owner with a parked pipeline. The plan provides an exploratory fallback (2 pairs/block, 16 posts) but that is underpowered; do not pretend a small fallback produced a confident “winner”.

---

## 7. Measurement and decision limits of the 30-day plan

1. **Primary metrics are weak proxies.** Without insights, E1/E4 use 72h likes as a directional top-funnel proxy; E2/E3 use 72h comments as the action proxy. Likes/comments do not measure reach, attention, saves, follows, clicks, orders or satisfaction.
2. **n=3 pairs per block is tiny.** Even a “2 of 3 pairs + ≥15% median lift” result is directional only; random variation, one outlier day, posting-time differences or a trending sound could drive it. No p-values or significance claims are justified.
3. **Thresholds are pre-registered heuristics, not platform benchmarks.** +15% median lift and −20% guardrail are practical starting rules; they have no external validation. They may need recalibration after multiple cycles.
4. **Arm separation may be imperfect.** E1 hook changes require matching opening VO/visual timing exactly; E3 changes spoken CTA while keeping caption/end card identical; E4 changes visual format while keeping script/CTA/length identical. Production shortcuts could introduce extra changes; any deviation must be logged and downgraded.
5. **Matched near-duplicate pairs risk audience fatigue or platform similarity effects.** Publishing two versions of the same concept within one week is a test design; it could depress or confound second-post performance. Alternating order helps but does not remove the risk.
6. **Own comment text access may be manual or incomplete.** If owner cannot export/access all comments, E2/E3/H10 audits rely on partial manual counts; label them as partial. No automated comment scraping is permitted.
7. **DM/funnel endpoints are unavailable or tiny at launch.** `dm_events` only helps after live flow and comments; with 0 followers/0 posts, volumes may be near zero. The absence of an order is not evidence the CTA failed or worked.
8. **E2/E3 require production readiness, not DM/link readiness.** These blocks use non-delivery `Follow and comment — KEYWORD` CTAs with no delivery promise; they still require owner-approved audio, compliant assets and publishing gates. Any future delivery-CTA variant separately depends on unresolved real-comment DM and tracked-link readiness; if not ready, defer that variant. A blocked test must be reported as blocked, not replaced by an unregistered A/B change.
9. **No measurement of saves/shares yet.** The reach-lane default “Save this” CTA is operating without a saves metric. Saves are inferred only from user action; no claim about save rate can be made until insights access exists.
10. **Metrics may change after snapshot.** 72h counts are a fixed early window; later views/comments may change the picture. Report the window with each number.

---

## 8. Compliance, legal and ethical limits

- **Not legal advice.** ASCI disclosure wording, platform policies, affiliate network terms and advertising law should be reviewed by the owner/qualified adviser before any public launch; this document translates project rules into practical checks only.
- **Platform rules can change.** Instagram/Pinterest format limits, hashtag norms, AI labelling, messaging windows, comment permissions and affiliate disclosure rules may change; verify current requirements in the official UI/help centre before production. Do not treat older research notes as current platform law.
- **ASCI disclosure:** FitCheck's rule is affiliate disclosure in first caption line + on-screen ≥1/3 runtime whenever a tracked link or brand material appears; if unsure whether a post counts, disclose. The competitor's sample lacked such text; that is not a defence.
- **AI disclosure and no fake try-on:** model outputs must be labelled AI concept; no AI image may claim to be the exact product, a real customer or a personal try-on. Platform AI-content labels must be used when available.
- **Price-free public content:** zero currency/price figures anywhere in public content/visuals. This is stricter than the competitor; it reduces “price bait” but may reduce click-through; that trade-off is accepted as a FitCheck rule, not tested here.
- **No prohibited wording:** no “cheap/sasta”, body shaming, medical/health claims, income claims, fake urgency, fake scarcity, unverified “best/#1”, guarantees, hate/harassment or minor-targeting.
- **Privacy:** no usernames in research deliverables, no PII in repo, no private-account/login bypass, no scraping beyond public pages, no storing DM content unnecessarily. Secrets in `.env`/state stay local and ignored; earlier exposed credentials still need owner-approved rotation.
- **Affiliate terms:** Cuelinks/Earnly/merchant terms are external and may restrict automation, paid ads, link modification or image use. Earnly is manual-only per project rules; Cuelinks requires `affiliated=true` before earning claims. Pending-link status must not be misrepresented.
- **No owner impersonation/auto-outreach:** no cold DMs, comments, emails or brand outreach by agents; owner sends anything external.
- **No spending/plan upgrades/billing changes** without explicit owner approval. Default to free/local tools; no paid audio/image fallback silently.

---

## 9. Pinterest-specific limitations

- Zero FitCheck or competitor Pinterest data; no account exists and no platform research was run in Phase 2.
- Suggested canvas size (1000×1500 / 2:3), title/description conventions, search behaviour and analytics names are unverified working assumptions; verify current Pinterest specs and terms in-app before producing.
- No outbound destination is confirmed in this workspace; the strategy defaults to save-only Pins until an approved owned page or verified tracked link is provided.
- Expected outcomes (saves, outbound clicks, traffic) are `[HYPOTHESIS]` and may be zero; no budget, time, ad spend or automation should be committed until a manual owner-approved pilot is reviewed.

---

## 10. What would change our mind (how to reduce uncertainty)

| Uncertainty | Next evidence (owner-approved only) | What would update our view |
|---|---|---|
| Are views/reach distributed differently across lanes? | Connect `instagram_manage_insights`; collect reach/views/3s hold/saves/shares at 72h for FitCheck Reels | A reach-lane Reel showing higher non-follower reach/saves than conversion Reels would support the two-lane hypothesis H06/E4 direction; a null result would weaken it |
| Does keyword CTA actually lift comments vs save-only? | Complete E2 (3 pairs) with same body and only CTA changed; if live DM passes, track DM stages separately | ≥2/3 pairs + ≥15% median comments lift with likes guardrail → directional support for H03; null/mixed → inconclusive/not supported |
| Does repeating keyword across 3 channels matter? | Complete E3 | Directional support only if ≥2/3 pairs + ≥15%; otherwise simplify CTA |
| Which visual format earns more likes? | Complete E4 (rapid swap vs flat-lay X/check) | Directional support for one arm; no reach/cause claim without insights |
| Do keyword commenters become DM/link recipients? | Live webhook real-comment test + `dm_events` stage counts (after owner approval) | Validated DONE → follow-check → link path and measured blocked/follow rates would replace UNKNOWN with early observed funnel data |
| Does the third product link earn commission? | Attach verified Earnly tracking and review actual reports | Only actual click/order/commission statements could support or refute earnings; otherwise remains UNKNOWN |
| Can we trust competitor transfer more? | Longer observation window, more Reels, more products, multiple accounts/categories; controlled tests on FitCheck | Broader, replicated evidence across accounts/time would raise confidence; none exists now |
| Can Pinterest contribute? | Owner-approved 28-day manual pilot with analytics/destination | Any real outbound clicks/saves would be a first signal; no data now |

---

## 11. Residual risks and stop conditions

**Residual risks even after following this plan:** tiny sample, unknown reach, platform algorithm changes, audience fatigue from pair tests, low DM volume, comment-permission delays, audio production delays, link-tracking gaps, AI asset quality/cost constraints, policy changes, and the general risk that a pattern seen on a 98.8k account does not transfer to a new account.

**Stop / escalate immediately if any of these occur:**
- A compliance failure (price/currency in public content, unlabeled AI, missing required disclosure, fake try-on, copied asset, prohibited wording).
- Harassment/body-shaming comments or DMs, or a safety/legal concern.
- Account restriction, DM block/report, or webhook signature/opt-out failure.
- A request to publish, send DMs, spend or change account config without explicit owner approval.
- Any agent draft that asserts views/reach/sales/commission without a connected source — stop and correct to `[UNKNOWN]`/`INACCESSIBLE`.

---

## 12. Responsible-use statement

Phase 2 is **decision support under uncertainty**, not a promise of growth, virality, conversions or income. Use it to run small, reversible, owner-approved tests with clear labels and honest metrics. Never present interpretations as facts, never fill missing metrics with guesses, never publish or DM without approval, and never copy competitor creative work.
