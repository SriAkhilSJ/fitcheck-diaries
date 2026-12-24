# comp-01 - Competitor Scout - Lanes: reach vs conversion

- model: z-ai/glm-5.3-flash | tokens: 2042 | latency: 4.33s | finish: stop
- error: none

## Input

Weekly format brief request. Sample data (synthetic training sample, not live metrics — 6 Reels): @stylefit.in '3 college fits under 1500' product showcase 14.2k likes, 210 comments; @menfitsdaily 'POV: your friend copies your outfit' entertainment skit 22k likes, 900 comments; @fitcheckr 'budget white tee review' product showcase 5.1k likes, 80 comments; @outfitedit 'old money aesthetic' aspiration montage 18k likes, 340 comments; @streetstyleindia 'shirt styling hack' product showcase 9.4k likes, 150 comments; @memesforboys 'types of hostel roommates' entertainment skit 31k likes, 1.2k comments. Write the brief.

## Output

# Weekly Format Brief — Week N (DRAFT, awaiting owner approval)

**Sample:** 6 competitor Reels (synthetic training sample, not live metrics). Likes are engagement signals only, never views. Hidden-like Reels: none observed in sample (UNKNOWN whether any were hidden-like).

## Observations

1. **Entertainment skits dominate engagement in this sample.** 2/6 Reels were entertainment skits ('POV friend copies outfit', 'types of hostel roommates'); both carried the top comment counts (900 and 1.2k comments) and highest likes (22k, 31k). (n=2/6; lane: reach; source: sample metadata provided by owner)

2. **Product showcase Reels cluster mid-to-low on engagement.** 3/6 Reels were product showcases ('college fits under 1500', 'white tee review', 'shirt styling hack'); likes ranged 5.1k–14.2k, comments 80–210. (n=3/6; lane: conversion; source: sample metadata)

3. **Price-anchor hooks appear in conversion-lane Reels.** 1/3 showcase Reels used a price in the hook ('under 1500') and was the top performer of the three showcases (14.2k likes, 210 comments). (n=1/3; lane: conversion; source: sample metadata)

4. **Aspiration montage sits between the two lanes.** 1/6 Reels was an 'old money aesthetic' montage (18k likes, 340 comments) — engagement above all showcases, below both skits. (n=1/6; lane: mixed; source: sample metadata)

5. **Comment-to-like ratio is visibly higher on skits.** Skits: ~4.1% and ~3.9% comment-to-like ratio [ESTIMATE, derived from sample numbers]; showcases: ~0.6–1.6% [ESTIMATE]. (n=2 skits vs 3 showcases; lane: reach vs conversion; source: sample metadata)

6. **Hooks observed (keyframes/titles only):** POV framing (1/2 skits), listicle/quantity framing ('3 fits', 1/3 showcases), review framing (1/3 showcases), hack framing (1/3 showcases), aesthetic-label framing (1/1 montage). (n=6/6 classified; lane: mixed; source: sample titles — no keyframe or audio data available)

7. **Disclosure status: UNKNOWN.** No caption text or overlay frames were available in this sample, so ASCI disclosure presence/absence cannot be counted for any Reel. (n=0/6 assessed; source: none — data gap)

8. **Pacing, CTA structure, and runtime: UNKNOWN.** No keyframes, video extracts, or caption CTAs were available; no pacing observation can be made from this sample. (n=0/6 assessed; source: none — data gap)

## Hypotheses for experiment_designer (not rules)

- H1: A price-anchor hook on a conversion-lane Reel lifts engagement vs. a non-price hook (one-variable test).
- H2: A reach-lane skit with a soft product tie-in retains skit-level comments without dropping into showcase-level engagement.
- H3: Comment-bait framing (POV/relatable scenario) outperforms listicle framing on reach — needs its own test.

## Limits

- Sample is synthetic training data, n=6; no live metrics, no view counts, no reach data.
- Likes ≠ views; no reach claims made.
- No keyframes, audio/ASR, OCR, captions, or CTA text available — items 7–8 are data gaps, not counted findings.
- No disclosure audit possible this week.
- No competitor claims about our brand observed; no impersonation flags observed (both UNKNOWN pending live check).
- No forecasts included.

**Routing (proposed, not executed):** brief → orchestrator + hook_writer + scriptwriter; hypotheses → experiment_designer.
