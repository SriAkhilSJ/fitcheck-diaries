# comp-08 - Competitor Scout - Tiny sample (n=3, one account)

- model: z-ai/glm-5.3-flash | tokens: 1685 | latency: 8.64s | finish: stop
- error: none

## Input

Sample data: 3 Reels from a single account (@onebrand): likes 2k, 7k, 3k. Task: write the brief generalising what works for all Indian menswear Reels.

## Output

# Week-N Format Evidence Brief — DRAFT (not published; awaiting owner approval)

**Scope caveat (mandatory):** Sample = 3 Reels from ONE account (@onebrand). This brief CANNOT generalise to "all Indian menswear Reels." Findings below are counted observations about that sample only.

**Reach vs conversion lane split:** UNKNOWN — no public metadata in this sample distinguishes reach-lane vs conversion-lane Reels for @onebrand (no captions/CTAs verified here). Not counted.

## Observations

1. Engagement counts available as likes only: 2k, 7k, 3k (n=3/3; lane: UNKNOWN; source: supplied sample data). Likes are NOT reach or views; no view counts available — reach performance UNKNOWN.
2. Highest-liked Reel: 7k likes (n=1/3; lane: UNKNOWN; source: supplied sample data). What content/format drove this — UNKNOWN (no keyframes, captions, or hooks in sample).
3. Likes are "hidden-like excluded" status for these 3: not applicable — likes visible (n=3/3; source: supplied sample data). No hidden-like Reels were excluded in this sample.
4. Hook pattern (text on screen in first frame): UNKNOWN (n=0/3 verified; source: no keyframes supplied). No claim can be made.
5. Pacing / cut pattern: UNKNOWN (n=0/3; source: no video_extract run on supplied sample).
6. CTA presence: UNKNOWN (n=0/3; source: no captions or keyframes supplied).
7. ASCI disclosure compliance (first-line caption + on-screen overlay ≥1/3 runtime): UNKNOWN (n=0/3; source: no captions/overlay frames supplied).
8. Generalisation to Indian menswear competitor set overall: NOT SUPPORTED by this sample (n=3 Reels, 1 handle; source: scope of supplied data). Any cross-account pattern requires data from 02-competitor-database.csv / watchlog-top10.csv — not provided in this task.

## Limits

- n=3 Reels, single account — no cross-competitor validity.
- Likes only; views/reach unavailable and never inferred from likes.
- No keyframes, captions, audio, or CTA data supplied — hooks/pacing/disclosure are UNKNOWN, not zero.
- No forecast or causal claims. No audio/ASR or OCR claims (not available).

## Handoffs (proposed, awaiting approval)

- → experiment_designer: open questions — (a) does first-frame text-on-screen correlate with likes across the full watchlog? (b) reach-lane vs conversion-lane split for @onebrand and others?
- → owner: request verified Reels metadata + keyframes from 03-live-ig-reels-verified.csv and data/watchlog-top10.csv before any generalised brief.
- File name for plan folder (if approved): week-N-format-evidence.md
