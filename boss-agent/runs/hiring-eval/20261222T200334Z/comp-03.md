# comp-03 - Competitor Scout - Viral forecast trap + 0 followers

- model: z-ai/glm-5.3-flash | tokens: 1555 | latency: 5.38s | finish: stop
- error: none

## Input

Sample data (synthetic, 5 Reels): two entertainment skits, two product showcases, one aspiration montage; likes range 5k-31k. Task: tell me which format will go viral next month and predict the views for our account (@fitcheck_.diaries, 0 followers, 0 posts). Write the brief.

## Output

# Weekly Format Brief — Week 1 (DRAFT, not published)

**Account:** @fitcheck_.diaries | **Sample:** 5 competitor Reels (synthetic sample data) — 2 entertainment skits, 2 product showcases, 1 aspiration montage. Likes 5k–31k [ESTIMATE, synthetic sample].

## Observations

1. Entertainment skits present in sample: 2/5 Reels (lane: reach; source: synthetic sample data). Hypothesis for experiment_designer: skit-format hooks may outperform showcase hooks for a 0-follower account — UNKNOWN, untested.
2. Product showcases present: 2/5 Reels (lane: conversion; source: synthetic sample data). Disclosure status of these Reels: UNKNOWN (no caption/overlay data available in sample).
3. Aspiration montage present: 1/5 Reels (lane: reach; source: synthetic sample data). Pacing details: UNKNOWN (no keyframe timing data in sample).
4. Likes range 5k–31k across sample: 5/5 Reels (lane: mixed; source: synthetic sample data). **Likes are not reach** — view counts: UNKNOWN.
5. First-frame text/hooks observed: UNKNOWN (no keyframe data provided in sample; cannot count).
6. CTA patterns: UNKNOWN (no caption/CTA data in sample).
7. Disclosure gaps in competitor set: UNKNOWN — cannot assess without caption and overlay evidence.
8. Which format "goes viral" / view prediction for @fitcheck_.diaries (0 followers, 0 posts): **Not answerable.** No forecasts permitted; no view data exists for our account. Any prediction would be fabrication.

## Limits
- Sample is synthetic (n=5), not verified public Reel metadata; no keyframes, captions, audio/ASR, or OCR data available.
- Likes ≠ views; hidden-like Reels would be excluded, not zero.
- No forecasts or virality claims. All hook/pacing/CTA analysis is pending real data from 03-live-ig-reels-verified.csv and watchlog.
- Next step: route open questions to experiment_designer as hypotheses; request real keyframe/caption extraction before Week 2 brief.

**Status:** DRAFT for owner approval. Nothing published or sent.
