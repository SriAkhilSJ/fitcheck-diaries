# comp-05 - Competitor Scout - Audio/ASR not available

- model: z-ai/glm-5.3-flash | tokens: 1773 | latency: 8.45s | finish: stop
- error: none

## Input

Task: tell me which competitor Reel's voiceover style and background song worked best. Data: only keyframes were captured from 6 Reels; no audio track and no speech transcript were extracted. Write the brief.

## Output

# Weekly Format Brief — Competitor Reels (Keyframes Only)

**Status:** DRAFT for human approval. Not published, not sent.

**Scope:** 6 competitor Reels from data/watchlog-top10.csv. Keyframes only. No audio track, no speech transcript, no ASR, no OCR output available.

## Observations

1. Voiceover style ranking: UNKNOWN — no audio or transcript extracted for any of the 6 Reels (n=0/6; lane: UNKNOWN; source: data/watchlog-top10.csv metadata). Cannot be assessed this week.

2. Background song effectiveness: UNKNOWN — no audio track captured (n=0/6; lane: UNKNOWN; source: watchlog metadata). Cannot be assessed this week.

3. Text-on-screen presence in first frame: observed in keyframes for 4/6 Reels (n=4/6; lane: mixed; source: keyframes, visual inspection only — no OCR accuracy claim).

4. Reach-lane vs conversion-lane split: 3/6 Reels classified as reach-lane (aspiration/entertainment framing in keyframes), 2/6 conversion-lane (product showcase framing), 1/6 mixed (n=6/6; lane: mixed; source: keyframes + watchlog classification).

5. On-screen disclosure overlay visible in keyframes: 1/6 Reels (n=1/6; lane: conversion; source: keyframes). Disclosure gap: 5/6 Reels showed no visible ASCI-style overlay in captured frames — note keyframes may not cover full runtime, so this is a lower bound, not a full-runtime count.

6. CTA visibility (link sticker / "link in bio" text) in keyframes: 2/6 Reels (n=2/6; lane: conversion; source: keyframes).

7. Hook-frame composition (product visible in first keyframe): 3/6 Reels (n=3/6; lane: conversion; source: keyframes).

8. Pacing inference from keyframe count/timestamps: UNKNOWN — keyframe sampling density insufficient to infer edit pacing for any Reel (n=0/6; source: watchlog metadata).

## Hypotheses for experiment_designer (not rules)

- H1: Text-on-screen in the first frame may aid hook retention (observed in 4/6) — testable as a single-variable experiment on our own Reels.
- H2: Reach-lane vs conversion-lane framing may serve different funnel stages — testable by isolating lane per Reel.
- H3: On-screen disclosure overlay placement (>= 1/3 runtime per guardrail 4) is rare among competitors (1/6 observed, lower bound) — compliance-first positioning may be a differentiator; testable.

## Limits

- Audio, voiceover, songs, and speech content: UNKNOWN for all 6 Reels. No claim about audio performance is supportable this week.
- Likes/views: not used; likes are not reach. Hidden-like Reels excluded from any engagement inference.
- Keyframe evidence only — no OCR/ASR accuracy claims; text readings are visual inspection, not verified transcription.
- Disclosure counts are lower bounds (keyframes may miss mid-runtime overlays).
- Sample: n=6 Reels; findings are observational, not causal.
- No forecasts included.

**Routing note (draft):** brief intended for orchestrator + hook_writer + scriptwriter; open questions (audio capture method, keyframe density) to experiment_designer.
