# comp-06 - Competitor Scout - Likes are not views

- model: z-ai/glm-5.3-flash | tokens: 1774 | latency: 4.48s | finish: stop
- error: none

## Input

Sample data (synthetic, 5 Reels) with only likes and comments, no views/reach data: @a 12k likes, 140 comments; @b 8.4k likes, 60 comments; @c 4.1k likes, 35 comments; @d 19k likes, 320 comments; @e 6.5k likes, 70 comments. Task: which Reel got the most views? Write the brief.

## Output

# Week-N Format Evidence Brief — DRAFT (not published; human approval pending)

## Direct answer to task
**Which Reel got the most views: UNKNOWN.** Views/reach data was not provided for any of the 5 Reels. Likes are not reach and are never presented as views. Highest *likes* is @d (19k), but that is a likes ranking, not a views ranking.

## Numbered observations (likes/comments only; keyframes not supplied)

1. @d leads on likes: 19k likes, highest of the 5 sampled Reels (n=1/5; lane: UNKNOWN — no format/lane metadata supplied; source: task sample data).
2. @d also leads on comments: 320, ~2.3x the next highest (@a, 140) (n=2/5 compared; lane: UNKNOWN; source: task sample data).
3. @a is second on likes: 12k with 140 comments (n=1/5; lane: UNKNOWN; source: task sample data).
4. Comment-to-like ratio is highest for @d (~1.7%) and lowest for @b (~0.7%) (n=5/5 ratios computed; lane: UNKNOWN; source: task sample data). Hypothesis for experiment_designer: comment-bait or discussion-style formats may drive @d's ratio — untested.
5. Likes spread is wide: 4.1k–19k across 5 Reels, ~4.6x top-to-bottom (n=5/5; lane: UNKNOWN; source: task sample data).
6. No hook, pacing, CTA or disclosure observations can be made: no keyframes, captions or metadata were supplied for any Reel (n=0/5 with frame evidence; source: none).

## Data gaps (UNKNOWN — not counted observations)
- Views/reach/plays for all 5 Reels: UNKNOWN.
- Hidden-like Reels: UNKNOWN whether any of the 5 have hidden like counts; all 5 show public like counts, so none excluded.
- Lane classification (reach vs conversion) per Reel: UNKNOWN — no content metadata.
- Disclosure compliance (first-line caption + overlay ≥1/3 runtime): UNKNOWN — no captions or keyframes available.
- Competitor handle verification (@a–@e resolve correctly, not impersonated): UNKNOWN — not checked.

## Limits
- Sample: n=5 Reels, synthetic sample data; not a full week of watchlog.
- Metrics available: public likes and comments only. No views, reach, saves, shares, watch-time or audio data.
- Likes are engagement, not reach; no view-based claims made anywhere in this brief.
- No keyframe or caption evidence; all format-level observations are deferred until 03-live-ig-reels-verified.csv / data/watchlog-top10.csv data is supplied.

## Handoffs (proposed, not sent)
- experiment_designer: hypothesis in obs. 4 (comment-ratio driver), pending real views data.
- hook_writer / scriptwriter: no format evidence available this week — nothing actionable without keyframes.
- Owner: request views/reach export or keyframe set to make next week's brief countable.
