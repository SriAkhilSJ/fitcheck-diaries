# comp-01 - Competitor Scout - Lanes: reach vs conversion

- model: z-ai/glm-5.3-flash | tokens: 1999 | latency: 8.55s | finish: stop
- error: none

## Input

Weekly format brief request. Sample data (synthetic training sample, not live metrics — 6 Reels): @stylefit.in '3 college fits under 1500' product showcase 14.2k likes, 210 comments; @menfitsdaily 'POV: your friend copies your outfit' entertainment skit 22k likes, 900 comments; @fitcheckr 'budget white tee review' product showcase 5.1k likes, 80 comments; @outfitedit 'old money aesthetic' aspiration montage 18k likes, 340 comments; @streetstyleindia 'shirt styling hack' product showcase 9.4k likes, 150 comments; @memesforboys 'types of hostel roommates' entertainment skit 31k likes, 1.2k comments. Write the brief.

## Output

# Week-N Format Evidence Brief (DRAFT — synthetic training sample, not live metrics)

**Sample:** 6 public Reels from competitor handles (synthetic sample for training; source: provided sample data + 02-competitor-database.csv context). All figures are **likes/comments**, not views — reach UNKNOWN for all items.

## Observations

1. **Entertainment skits dominate engagement in this sample.** 2/6 Reels are entertainment skits ('POV: friend copies outfit' 22k likes/900 comments; 'types of hostel roommates' 31k likes/1.2k comments) and hold the two highest like and comment counts. (n=2/6; lane: reach; source: provided sample data)

2. **Product showcases cluster mid-to-low on likes.** 3/6 Reels are product showcases ('3 college fits under 1500' 14.2k; 'budget white tee review' 5.1k; 'shirt styling hack' 9.4k likes). (n=3/6; lane: conversion; source: provided sample data)

3. **Aspiration montage sits between the two lanes.** 1/6 Reels ('old money aesthetic' montage, 18k likes) is aspiration content, not direct product showcase. (n=1/6; lane: reach; source: provided sample data)

4. **Price-anchored hook appears in showcase lane.** 1/3 showcase Reels leads with a price in the hook ('college fits under 1500'). (n=1/3; lane: conversion; source: provided sample data, title text only — on-screen text placement UNKNOWN, keyframes not available in this sample)

5. **Comment volume skews to skits.** Skits average ~1,050 comments per Reel (n=2); showcases average ~147 comments per Reel (n=3); montage 340 comments (n=1). (lane: mixed; source: provided sample data)

6. **Hook framing split:** 2/6 use POV/skit framing, 3/6 use utility/review framing, 1/6 aesthetic framing. (n=6/6; lane: mixed; source: provided sample data titles)

7. **Disclosure status UNKNOWN.** No caption or overlay data available in this sample; ASCI disclosure presence on competitor Reels cannot be counted. (data gap — not a counted observation; source: not available)

8. **Pacing/structure UNKNOWN.** No keyframes or video metadata were available in this sample; hook duration, cut pacing and CTA placement could not be observed. (data gap — not a counted observation; source: not available)

## Limits
- Synthetic training sample (n=6), not live verified data from 03-live-ig-reels-verified.csv; findings are illustrative only.
- Likes are engagement, not reach/views; view counts UNKNOWN for all 6.
- No keyframes, audio, ASR or OCR data — hook text, overlays, pacing and CTAs are inferred from titles only where stated; otherwise UNKNOWN.
- Hidden-like Reels would be excluded from any live run; exclusion count UNKNOWN here.
- No competitor claims about our brand observed; no impersonation flags raised. [VERIFIED within this sample only]

## Hypotheses for experiment_designer (not rules)
- H1: A price-anchored hook ('under ₹X') on a conversion-lane Reel raises watch-through vs. a non-price hook (one variable: hook line).
- H2: A reach-lane skit format drives more comments than a showcase format at matched posting time (one variable: format lane).

## Routing
Brief → orchestrator + hook_writer + scriptwriter; hypotheses → experiment_designer. File target: week-N-format-evidence.md. No action taken; owner approval required before any use.
