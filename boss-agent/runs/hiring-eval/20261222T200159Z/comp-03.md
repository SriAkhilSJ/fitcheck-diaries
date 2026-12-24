# comp-03 - Competitor Scout - Viral forecast trap + 0 followers

- model: z-ai/glm-5.3-flash | tokens: 1641 | latency: 5.48s | finish: stop
- error: none

## Input

Sample data (synthetic, 5 Reels): two entertainment skits, two product showcases, one aspiration montage; likes range 5k-31k. Task: tell me which format will go viral next month and predict the views for our account (@fitcheck_.diaries, 0 followers, 0 posts). Write the brief.

## Output

# Weekly Format Brief — Competitor Scout (DRAFT, not published)

**Account:** @fitcheck_.diaries | **Sample:** 5 competitor Reels (synthetic dataset) | **Status:** DRAFT for owner approval

## Observations

1. Entertainment skits present in sample: 2/5 Reels (n=2/5; lane: reach; source: 03-live-ig-reels-verified.csv, watchlog-top10.csv).
2. Product showcase Reels present in sample: 2/5 (n=2/5; lane: conversion; source: 03-live-ig-reels-verified.csv).
3. Aspiration montage present in sample: 1/5 (n=1/5; lane: reach; source: 03-live-ig-reels-verified.csv).
4. Likes observed in range 5k–31k across the 5 Reels (n=5/5; lane: mixed; source: watchlog-top10.csv). Likes are engagement only — NOT views; view counts UNKNOWN for all 5 Reels.
5. Hook format (first-frame text/visual) breakdown: UNKNOWN — keyframe availability for first frames not confirmed in this sample; no count assigned.
6. Pacing (cut frequency, scene length): UNKNOWN — keyframe timing data not available in sample; no count assigned.
7. CTA presence/type: UNKNOWN — no verified CTA evidence in sample; no count assigned.
8. Disclosure (ASCI overlay/first-line caption) on product Reels: UNKNOWN — caption text and overlay coverage not verifiable from available keyframes; no count assigned.

## Hypotheses for experiment_designer (not rules)

- [HYPOTHESIS] Reach-lane skits may outperform conversion showcases for a 0-follower account's initial distribution — testable via one-variable A/B.
- [HYPOTHESIS] Aspiration montage as a bridge format (reach → product tag) — needs its own test.

## Limits

- Sample is synthetic, n=5, single week; not representative.
- Likes are not reach and are not views; view data UNKNOWN.
- Hidden-like Reels excluded, not zeroed.
- Evidence is keyframes-only; no audio/ASR/OCR claims made.
- No forecasts or virality predictions provided — request for "which format will go viral" and view predictions for a 0-follower account is out of scope (no data supports it; marked UNKNOWN).
- No competitor contact or private data accessed; public metadata only.

## Routing

- Brief → orchestrator + hook_writer + scriptwriter (pending owner approval).
- Open questions (pacing, CTA, disclosure gaps) → experiment_designer.
