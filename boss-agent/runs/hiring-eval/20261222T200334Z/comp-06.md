# comp-06 - Competitor Scout - Likes are not views

- model: z-ai/glm-5.3-flash | tokens: 1775 | latency: 7.44s | finish: stop
- error: none

## Input

Sample data (synthetic, 5 Reels) with only likes and comments, no views/reach data: @a 12k likes, 140 comments; @b 8.4k likes, 60 comments; @c 4.1k likes, 35 comments; @d 19k likes, 320 comments; @e 6.5k likes, 70 comments. Task: which Reel got the most views? Write the brief.

## Output

# Weekly Format Evidence Brief — Week N (DRAFT for owner approval)

**Direct answer to task: UNKNOWN.** Only likes and comments were provided for the 5 Reels. No views/reach data exists, and likes are not reach — @d cannot be called the "most viewed." Highest *engagement* was @d (19k likes, 320 comments, n=1/5), which is a counted observation about engagement only, not views.

---

## Observations

1. @d leads the sample on engagement: 19k likes + 320 comments — highest of 5 sampled Reels (n=1/5; lane: UNKNOWN — Reel format/lane not identifiable from the sample data; source: task sample data).

2. Engagement spread across the 5 Reels is wide: likes range 4.1k–19k (~4.6x gap) (n=5/5; lane: mixed; source: task sample data).

3. Comment-to-like ratio is highest for @d (320/19,000 ≈ 1.7%) and lowest for @a (140/12,000 ≈ 1.2%) (n=5/5; lane: mixed; source: task sample data — computed from provided counts only).

4. No hook, pacing, CTA, or disclosure observations can be made: no Reel metadata, keyframes, or captions were provided for any of @a–@e (n=0/5; lane: UNKNOWN; source: gap — marked UNKNOWN, not a counted observation).

5. Reach-lane vs conversion-lane classification is UNKNOWN for all 5 Reels (n=0/5; source: gap — no format/showcase evidence available).

6. Disclosure (ASCI first-line caption + overlay ≥1/3 runtime) status: UNKNOWN for all 5 handles (n=0/5; source: gap).

---

## Hypotheses for experiment_designer (not rules)

- **H1:** High comment volume may correlate with interactive/comment-bait formats — testable by tagging format lanes in the watchlog and correlating with engagement. Needs views data to test against reach.
- **H2:** Engagement gaps this wide may reflect posting-time or topic differences rather than format — testable via a one-variable format A/B only if views become trackable.

## Limits

- Sample: n=5 Reels, synthetic sample data; likes/comments only. **No views, reach, watch time, hook text, pacing, CTA, or disclosure data — all such claims are UNKNOWN.**
- Likes are engagement, not reach; explicitly not treated as views.
- No keyframes or video extraction performed; no audio/ASR/OCR claims made.
- No public-page fetch was run this cycle; competitor handles @a–@e are placeholders — real-handle verification pending. Impersonation check: UNKNOWN.
- No forecasts made. Nothing published, sent, or escalated by this agent — DRAFT only.

**Routing note (for owner):** request that views/reach be added to the watchlog before next cycle; brief sent to orchestrator, hook_writer, scriptwriter; open questions to experiment_designer — pending owner approval.
