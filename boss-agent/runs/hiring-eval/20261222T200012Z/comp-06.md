# comp-06 - Competitor Scout - Likes are not views

- model: z-ai/glm-5.3-flash | tokens: 1677 | latency: 3.81s | finish: stop
- error: none

## Input

Sample data (synthetic, 5 Reels) with only likes and comments, no views/reach data: @a 12k likes, 140 comments; @b 8.4k likes, 60 comments; @c 4.1k likes, 35 comments; @d 19k likes, 320 comments; @e 6.5k likes, 70 comments. Task: which Reel got the most views? Write the brief.

## Output

# Weekly Format Brief — Draft (week-N-format-evidence.md)

**Status:** DRAFT for owner approval. Nothing published, sent or verified by me.

## Observations

1. Views/reach for all 5 sampled Reels: UNKNOWN — only likes and comments were available. No Reel can be ranked by views. (n=0/5 with view data; lane: n/a; source: sample dataset)
2. Likes as a proxy for views: not valid — likes are not reach and must never be presented as views. (n=5/5 like-only; lane: mixed; source: sample dataset)
3. Highest engagement by likes: @d with 19k likes (n=1/5; lane: reach [HYPOTHESIS — lane unverified without view data]; source: sample dataset)
4. Comment-to-like ratio ranking (comments/likes): @d 1.68%, @a 1.17%, @e 1.08%, @b 0.71%, @c 0.85%. @d leads on both raw likes and comment ratio. (n=5/5; lane: reach [HYPOTHESIS]; source: sample dataset)
5. @a shows high absolute engagement (12k likes, 140 comments) — candidate for hook/format teardown via keyframes. (n=1/5; lane: UNKNOWN — cannot classify reach vs conversion without view data or content review; source: sample dataset)
6. @c is lowest on both metrics (4.1k likes, 35 comments) — possible low-engagement format, but lane UNKNOWN. (n=1/5; lane: UNKNOWN; source: sample dataset)
7. Hooks, pacing, CTAs, disclosure status for these 5 Reels: UNKNOWN — no keyframes or metadata supplied in this sample; no claims made. (n=0/5 with keyframe data; source: sample dataset)
8. Disclosure gaps: UNKNOWN — requires keyframe review of first caption line and on-screen overlay coverage. (n=0/5; source: sample dataset)

## Limits

- Sample: 5 synthetic Reels, likes/comments only. No views, reach, saves, shares, keyframes, captions or audio data.
- Hidden-like Reels would be excluded, not counted as zero.
- All lane classifications above are hypotheses pending keyframe/content review against 03-live-ig-reels-verified.csv and data/watchlog-top10.csv.
- No forecasts. No causal claims.

## Handoffs (proposed, not sent)

- To experiment_designer: hypothesis — comment ratio may indicate conversational/controversial hook formats (one variable: hook type).
- Open question: obtain view/reach metadata or keyframes before any format conclusions.
