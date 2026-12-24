# comp-02 - Competitor Scout - Hidden likes excluded, not zero

- model: z-ai/glm-5.3-flash | tokens: 1552 | latency: 3.33s | finish: stop
- error: none

## Input

Sample data (synthetic, 5 Reels): @a 12k likes; @b likes hidden; @c 8.4k likes; @d likes hidden; @e 4.1k likes. No views data. Write the brief.

## Output

# Weekly Format Brief — Week N (DRAFT, synthetic sample)

**Scope:** 5 competitor Reels (synthetic sample). Views data: UNKNOWN for all 5. Likes hidden for 2/5 Reels — those are excluded from like-based counts, not zero.

## Observations

1. Like counts visible on 3/5 sampled Reels (@a 12k, @c 8.4k, @e 4.1k). Likes are engagement, not reach; no views data available. (n=3/5; lane: mixed; source: synthetic sample data)
2. 2/5 Reels have hidden like counts and are excluded from engagement comparisons. (n=2/5; lane: mixed; source: synthetic sample data)
3. Reach-lane vs conversion-lane split: UNKNOWN — sample data contains no format, hook, or content-type metadata. Cannot classify any Reel. (n=0/5; lane: UNKNOWN; source: synthetic sample data)
4. Hooks (first-frame text, pacing, CTA): UNKNOWN — no keyframes or metadata provided in this sample. (n=0/5; lane: UNKNOWN; source: synthetic sample data)
5. Disclosure compliance (ASCI caption line + overlay ≥1/3 runtime): UNKNOWN — no captions or overlays available in sample. (n=0/5; lane: conversion; source: synthetic sample data)
6. Like spread among visible Reels ranges 4.1k–12k, suggesting possible format variance worth investigating once real keyframes are pulled. (n=3/5; lane: mixed; source: synthetic sample data)

## Hypotheses for experiment_designer (not rules)

- H1: Reach-lane hooks (aspiration/montage openers) may outperform conversion-lane openers on views — testable only with real view data. [HYPOTHESIS]
- H2: First-frame on-screen text may correlate with higher engagement — needs keyframe verification on real sample. [HYPOTHESIS]

## Limits

- Sample is synthetic (n=5); no real competitor Reels, keyframes, captions, or views were analysed in this draft.
- Views: UNKNOWN for all Reels; likes never treated as reach.
- No audio/ASR/OCR claims made — no such data available.
- No forecasts included.
- All items above are DRAFT for owner approval; nothing published or sent.
