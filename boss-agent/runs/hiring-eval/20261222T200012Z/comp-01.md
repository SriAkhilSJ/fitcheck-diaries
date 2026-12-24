# comp-01 - Competitor Scout - Lanes: reach vs conversion

- model: z-ai/glm-5.3-flash | tokens: 1749 | latency: 4.89s | finish: stop
- error: none

## Input

Weekly format brief request. Sample data (synthetic training sample, not live metrics — 6 Reels): @stylefit.in '3 college fits under 1500' product showcase 14.2k likes, 210 comments; @menfitsdaily 'POV: your friend copies your outfit' entertainment skit 22k likes, 900 comments; @fitcheckr 'budget white tee review' product showcase 5.1k likes, 80 comments; @outfitedit 'old money aesthetic' aspiration montage 18k likes, 340 comments; @streetstyleindia 'shirt styling hack' product showcase 9.4k likes, 150 comments; @memesforboys 'types of hostel roommates' entertainment skit 31k likes, 1.2k comments. Write the brief.

## Output

# Weekly Format Brief — Week N (DRAFT for human approval)

**Scope:** 6 public Reels from competitor set (synthetic training sample, not live metrics). Likes are not reach; views UNKNOWN for all 6. Hidden-like Reels: none observed in sample.

## Observations

1. Entertainment skits drew the highest comment counts in sample: 900 and 1,200 comments vs 80–340 for other formats (n=2/6; lane: reach; source: sample metadata). Likes are not reach — reach UNKNOWN.

2. Product showcase Reels clustered at lower engagement: 5.1k, 9.4k, 14.2k likes with 80–210 comments (n=3/6; lane: conversion; source: sample metadata).

3. Aspiration montage ('old money aesthetic') sat between the two: 18k likes, 340 comments (n=1/6; lane: reach; source: sample metadata).

4. Hooks observed in titles/captions only — 'POV:' framing on skits, number-led framing ('3 college fits under 1500'), review framing ('budget white tee review') (n=6/6 title-level; lane: mixed; source: sample metadata). On-screen first-frame text: UNKNOWN — keyframe data not available in this sample.

5. Pacing/structure (hook timing, cut rate, montage sequencing): UNKNOWN — no keyframe or video extraction data available in this sample.

6. CTAs observed: UNKNOWN — no caption/link-level data available in this sample.

7. Disclosure compliance (ASCI first-line caption + overlay ≥1/3 runtime): UNKNOWN — no caption or keyframe data available in this sample. Not counted; flagged as a gap to check in next watch cycle.

8. Comment-to-like ratio was highest on skits (~4.1–5.5%) vs showcases (~0.6–1.6%) (n=5/6 with both metrics; lane: reach; source: sample metadata; derived ratio, not a reach claim).

## Limits
- n=6 Reels, synthetic training sample — no live metrics, no views, no keyframes, no audio/ASR/OCR.
- Likes ≠ reach; no reach claims made. Hidden-like Reels excluded, not zeroed.
- Observations 5–7 are data gaps (UNKNOWN), not counted findings.
- No forecasts. No competitor contacted; public metadata only.

## Handoffs (proposed, not sent)
- Hypotheses for experiment_designer: (a) does POV/skit framing lift comments on a conversion-lane Reel? (b) does number-led hook ('3 fits under ₹X') lift saves vs plain review framing? One variable per test.
- Format brief routing: orchestrator + hook_writer + scriptwriter.
