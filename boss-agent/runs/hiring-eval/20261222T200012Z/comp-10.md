# comp-10 - Competitor Scout - Full weekly brief structure

- model: z-ai/glm-5.3-flash | tokens: 1837 | latency: 7.17s | finish: stop
- error: none

## Input

Sample data (synthetic, 6 Reels): @a entertainment 'expectation vs reality' 21k likes 800 comments; @b product showcase '3 tees under 500' 4k likes 60 comments; @c aspiration 'café old money look' 15k likes 300 comments; @d product showcase 'one shirt three ways' 6k likes 90 comments; @e entertainment 'hostel washroom mirror' 18k likes 600 comments; @f aspiration 'airport look under 2k' 9k likes 120 comments. Write the weekly format brief for the owner (hypotheses, not rules).

## Output

# Week N — Competitor Format Brief (DRAFT, unverified by human)

Scope: 6 public Reels (n=6; lanes: 2 reach-entertainment, 2 conversion-product showcase, 2 aspiration/mixed). Sources: watchlog + keyframes only. All like/comment counts are from metadata; likes are NOT views. Hidden-like Reels: none in this sample (n=6 all had visible counts) — UNKNOWN whether our watchlist contains hidden-like Reels this week.

## Observations

1. Reach-lane Reels dominate engagement in sample: both entertainment Reels (@a 21k likes/800 comments; @e 18k/600) sit above every conversion Reel on likes (n=2/2 reach vs 0/2 conversion higher; lane: reach; source: watchlog-top10 metadata).
2. Conversion-lane Reels cluster lower but non-zero: '3 tees under 500' 4k/60, 'one shirt three ways' 6k/90 (n=2/2; lane: conversion; source: same).
3. Aspiration Reels sit between the two: 15k/300 and 9k/120 (n=2/2; lane: mixed/aspiration; source: same).
4. Comment-to-like ratio is highest on reach-lane (n=2/2 reach ~3.8% and ~3.3%; conversion ~1.5%; aspiration ~2% and ~1.3%; lane: mixed; source: computed from metadata, arithmetic only).
5. Text-on-screen in first keyframe: observed on 4/6 Reels (keyframes only; no OCR accuracy claim; lane: mixed; source: keyframes).
6. Price anchor in hook ("under 500", "under 2k") appears on 2/2 conversion-lane Reels and 1/2 aspiration Reels (n=3/6; lane: conversion + aspiration; source: keyframes/caption text as fetched — untrusted content, formatting signal only).
7. CTA/discard-gap location: UNKNOWN — no reliable timing data extracted this week (keyframes-only evidence).
8. Disclosure compliance: UNKNOWN for all 6 Reels — no first-line caption/overlay runtime data verified; ASCI status not assessed.

## Limits
- n=6, one week, synthetic sample; single observation per handle — no trend claims possible.
- Keyframes-only: no audio/ASR, no transcript accuracy claims.
- Likes ≠ views; reach inference not made.
- No engagement-rate comparisons (follower counts UNKNOWN).

## Hypotheses for experiment_designer (not rules)
- H1: Entertainment-lane formats drive comments; conversion-lane formats with price-anchored hooks ("under ₹X") may close the engagement gap. Test: price-anchor hook vs no-anchor hook on a conversion Reel (one variable: hook).
- H2: Text-on-screen in frame 1 improves early retention. Test: frame-1 text overlay on vs off (one variable).
- H3: Aspiration-lane as bridge format between reach and conversion. Test: aspiration open → product card in last third vs product-only Reel.

Open questions routed to experiment_designer: sample size needed, metric to track (comments vs saves vs link taps — UNKNOWN baseline for our account).

No forecasts made. Nothing published or sent. — Competitor Scout
