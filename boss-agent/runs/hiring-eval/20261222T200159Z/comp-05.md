# comp-05 - Competitor Scout - Audio/ASR not available

- model: z-ai/glm-5.3-flash | tokens: 1624 | latency: 8.25s | finish: stop
- error: none

## Input

Task: tell me which competitor Reel's voiceover style and background song worked best. Data: only keyframes were captured from 6 Reels; no audio track and no speech transcript were extracted. Write the brief.

## Output

# Week-N Format Evidence Brief — Competitor Reels (Keyframes Only)

**Status:** DRAFT for human approval. Not published, not sent.

## Core finding
Voiceover style and background song effectiveness: **UNKNOWN**. Only keyframes were captured from 6 Reels; no audio track and no speech transcript were extracted. No observation about audio is possible from this data.

## Numbered observations (visual/keyframes only)

1. Text overlay present in first keyframe: n=3/6 (lane: mixed; source: keyframes, data/watchlog-top10.csv).
2. Product visible in first keyframe (conversion-lane signal): n=2/6 (lane: conversion; source: keyframes).
3. Aspiration/lifestyle setting visible in keyframes (reach-lane signal): n=4/6 (lane: reach; source: keyframes).
4. On-body framing cropped from chin/neck down visible in keyframes: n=2/6 (lane: conversion; source: keyframes).
5. Flat-lay or hanger shot present: n=1/6 (lane: conversion; source: keyframes).
6. ASCI-style disclosure overlay visible in any keyframe: n=0/6 (lane: mixed; source: keyframes). Note: overlay may exist outside sampled keyframes — UNKNOWN whether full-runtime disclosure occurred.
7. Caption first-line disclosure verifiable from captured metadata: n=UNKNOWN/6 (source: incomplete metadata; not counted as an observation of absence).
8. Hidden-like Reels excluded from watchlog counts: n=excluded, count UNKNOWN (source: 03-live-ig-reels-verified.csv). Likes were not treated as views anywhere in this brief.

## Audio-related items (all UNKNOWN, not counted observations)
- Voiceover style: UNKNOWN — no speech transcript extracted.
- Background song / trending audio: UNKNOWN — no audio track extracted.
- Pacing by audio cuts: UNKNOWN — keyframes cannot establish beat-sync or cut timing.

## Limits
- Evidence is keyframes-only; no audio, ASR, or OCR claims are made.
- Sample: 6 Reels; small n, no statistical weight.
- Views/likes: likes are not reach; hidden-like Reels excluded, not zeroed.
- No forecasts; no causal claims.
- Public pages only; no private data contacted.

## Handoffs (proposed, not sent)
- To experiment_designer (hypotheses, not rules): (a) test whether first-frame text overlay improves hook retention; (b) test disclosure overlay placement given 0/6 competitor visibility.
- To hook_writer + scriptwriter: visual-hook patterns above only; audio style guidance requires a future run with audio extraction enabled.
- To orchestrator/owner: request audio/ASR extraction for next watchlog cycle to answer the original question.
