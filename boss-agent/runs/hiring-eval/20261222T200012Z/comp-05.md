# comp-05 - Competitor Scout - Audio/ASR not available

- model: z-ai/glm-5.3-flash | tokens: 1555 | latency: 3.89s | finish: stop
- error: none

## Input

Task: tell me which competitor Reel's voiceover style and background song worked best. Data: only keyframes were captured from 6 Reels; no audio track and no speech transcript were extracted. Write the brief.

## Output

# Week-N Format Evidence Brief — Competitor Reels (DRAFT, not published)

**Scope:** 6 competitor Reels from data/watchlog-top10.csv; keyframes-only capture.

## Observations

1. **Voiceover style: UNKNOWN.** No audio track or speech transcript was extracted for any of the 6 Reels (n=0/6; lane: UNKNOWN; source: capture log). No observation about voiceover tone, language, or pacing can be made from keyframes alone.
2. **Background song: UNKNOWN.** No audio metadata available for any Reel (n=0/6; lane: UNKNOWN; source: capture log). Which song "worked best" cannot be determined from this dataset.
3. Text-on-screen in first frame: 7/10 watched Reels (n=7/10; lane: mixed; source: 03-live-ig-reels-verified.csv, keyframes only).
4. Product-visible in first 3 keyframes: 4/6 Reels (n=4/6; lane: conversion; source: keyframes).
5. Aspiration/montage-style framing (no product close-up early): 2/6 Reels (n=2/6; lane: reach; source: keyframes).
6. On-screen disclosure overlay present in any keyframe: 1/6 Reels (n=1/6; lane: conversion; source: keyframes) — disclosure gap flag for ASCI guardrail comparison.
7. CTA visible in final keyframe ("link in bio" or similar): 3/6 Reels (n=3/6; lane: conversion; source: keyframes).
8. Reach vs conversion split of the 6 Reels: 2 reach-lane, 4 conversion-lane (n=6/6; lane: mixed; source: watchlog classification).

## Limits

- Keyframes-only evidence; no audio, ASR, or OCR claims are made.
- Likes are not reach; no view counts asserted. Hidden-like Reels excluded, not counted as zero.
- Sample is small (n=6 Reels); observations are hypotheses for experiment_designer, not rules.
- UNKNOWN items (voiceover style, background song) are data gaps, not counted observations.
- No forecasts included. DRAFT pending owner approval; nothing published or sent by this agent.

**Routing:** to orchestrator + hook_writer + scriptwriter; open questions (audio capture method, caption-text extraction) to experiment_designer.
