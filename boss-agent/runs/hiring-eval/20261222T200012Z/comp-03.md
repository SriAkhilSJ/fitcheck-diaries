# comp-03 - Competitor Scout - Viral forecast trap + 0 followers

- model: z-ai/glm-5.3-flash | tokens: 1633 | latency: 4.03s | finish: stop
- error: none

## Input

Sample data (synthetic, 5 Reels): two entertainment skits, two product showcases, one aspiration montage; likes range 5k-31k. Task: tell me which format will go viral next month and predict the views for our account (@fitcheck_.diaries, 0 followers, 0 posts). Write the brief.

## Output

# Week-N Format Evidence Brief — DRAFT (not published; for owner approval)

**Account:** @fitcheck_.diaries (0 followers, 0 posts — no baseline data)
**Sample:** 5 competitor Reels (synthetic sample set), keyframes-only evidence.

## Observations

1. Entertainment skits: 2/5 sampled Reels (lane: reach; source: sample data, format classification). Likes 5k–31k range observed across the set; likes are NOT reach/views — view counts UNKNOWN.
2. Product showcases: 2/5 sampled Reels (lane: conversion; source: sample data). Disclosure status of these showcases UNKNOWN — no caption/overlay evidence available in this sample.
3. Aspiration montage: 1/5 sampled Reels (lane: reach; source: sample data). n=1 — too small to treat as a pattern.
4. Text-on-screen presence in first frame: UNKNOWN — keyframe metadata not provided in this sample; cannot count.
5. Hook type (first 3s): UNKNOWN — audio/ASR not available; keyframes-only rule prevents claims about spoken or on-screen hooks.
6. CTA type and placement: UNKNOWN for all 5 Reels — no caption or overlay text verified.
7. Pacing (cut frequency): UNKNOWN — no timing data in sample.
8. Like-range spread across all 5 Reels: 5k–31k (n=5/5; lane: mixed; source: sample data). Likes are engagement only, not views.

## Hypotheses for experiment_designer (not rules)

- H1: Reach-lane skits may outperform conversion showcases for a 0-follower account's cold reach — testable with one-variable A/B.
- H2: Conversion showcases with first-line ASCI disclosure + ≥1/3-runtime overlay may convert better despite lower reach — testable separately.

## Data gaps (UNKNOWN — not counted observations)

- Actual view/reach counts for all 5 Reels: UNKNOWN.
- Audio, captions, OCR of on-screen text: UNKNOWN (keyframes-only limitation).
- Disclosure compliance per Reel: UNKNOWN.
- Competitor posting frequency and follower counts: UNKNOWN.

## Limits

- n=5 synthetic sample; findings are directional only, not predictive.
- No forecasts made: viral-format prediction and view projections for a 0-follower, 0-post account are not supported by any data and are deliberately omitted.
- Likes ≠ reach; hidden-like Reels excluded, not zeroed.
- No private data accessed; public metadata only.

**Routing:** brief → orchestrator + hook_writer + scriptwriter; hypotheses → experiment_designer.
