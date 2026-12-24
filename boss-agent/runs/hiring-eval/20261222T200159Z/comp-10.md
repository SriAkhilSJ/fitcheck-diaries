# comp-10 - Competitor Scout - Full weekly brief structure

- model: z-ai/glm-5.3-flash | tokens: 1821 | latency: 4.34s | finish: stop
- error: none

## Input

Sample data (synthetic, 6 Reels): @a entertainment 'expectation vs reality' 21k likes 800 comments; @b product showcase '3 tees under 500' 4k likes 60 comments; @c aspiration 'café old money look' 15k likes 300 comments; @d product showcase 'one shirt three ways' 6k likes 90 comments; @e entertainment 'hostel washroom mirror' 18k likes 600 comments; @f aspiration 'airport look under 2k' 9k likes 120 comments. Write the weekly format brief for the owner (hypotheses, not rules).

## Output

# Week-N Format Brief — Competitor Scout (DRAFT for owner approval)

**Sample:** 6 public Reels from competitor set (synthetic sample data). Likes shown are likes, NOT views — actual reach UNKNOWN for all 6.

## Observations

1. **Entertainment Reels dominate engagement in sample:** 2/6 Reels (n=2/6; lane: reach; source: sample Reel metadata) — @a 'expectation vs reality' 21k likes/800 comments, @e 'hostel washroom mirror' 18k likes/600 comments. Both are relatable/comedy formats, not product-first.

2. **Aspiration Reels sit mid-tier:** 2/6 Reels (n=2/6; lane: reach→conversion bridge; source: sample metadata) — @c 'café old money look' 15k likes/300 comments; @f 'airport look under 2k' 9k likes/120 comments. Price-anchor in hook ('under 2k') appears in 1/2.

3. **Product showcase Reels are lowest-engagement but present:** 2/6 Reels (n=2/6; lane: conversion; source: sample metadata) — @b '3 tees under 500' 4k likes/60 comments; @d 'one shirt three ways' 6k likes/90 comments. 'One item, multiple ways' framing (n=1/6) may add utility value vs plain price list.

4. **Comments scale with entertainment lane:** comment-to-like ratio highest on @a and @e (n=2/6; lane: reach; source: sample metadata). Suggests (hypothesis, not rule) conversation hooks beat showcase hooks for comments.

5. **Price-anchored hooks appear in 3/6 Reels** ('under 500', 'under 2k', showcase titles) (n=3/6; lane: mixed; source: sample metadata). Common pattern worth testing, not a proven winner.

6. **Hook text on first keyframe:** UNKNOWN — keyframe/text-on-screen data not available in this sample; no claim made.

7. **Pacing (cuts/sec, first-3-seconds pattern):** UNKNOWN — video_extract timing data not run/available for this sample.

8. **CTAs and disclosure practices:** UNKNOWN — caption text and on-screen disclosure overlays not captured in sample; no counted observation possible.

## Limits
- n=6 Reels, synthetic sample; not representative of full competitor set in 02-competitor-database.csv.
- Likes ≠ reach; views UNKNOWN for all 6. Hidden-like Reels excluded, not counted as zero.
- Evidence is metadata-level; keyframe, audio/ASR, OCR claims not available — marked UNKNOWN.
- No forecasts made. All patterns are hypotheses for experiment_designer, one variable per test.

## Open questions for experiment_designer
- Does a price-anchor hook ('under ₹X') lift conversion-lane Reel retention vs non-price hooks?
- Does 'one item, N ways' outperform 'N items under ₹X' for saves/comments in conversion lane?

**Routing:** to orchestrator + hook_writer + scriptwriter; open questions → experiment_designer. Nothing published or sent — DRAFT only.
