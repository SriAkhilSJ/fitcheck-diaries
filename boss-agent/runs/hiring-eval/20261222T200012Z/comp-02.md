# comp-02 - Competitor Scout - Hidden likes excluded, not zero

- model: z-ai/glm-5.3-flash | tokens: 1481 | latency: 5.91s | finish: stop
- error: none

## Input

Sample data (synthetic, 5 Reels): @a 12k likes; @b likes hidden; @c 8.4k likes; @d likes hidden; @e 4.1k likes. No views data. Write the brief.

## Output

# Week-N Format Evidence Brief (DRAFT — human approval pending)

**Scope:** 5 competitor Reels sampled (n=5). Synthetic sample data; no views data available for any Reel.

## Observations

1. **Likes visible on 3/5 Reels** (n=3/5; lane: mixed; source: sample data). @a 12k likes, @c 8.4k likes, @e 4.1k likes. Likes are engagement, not reach — no view counts inferred.
2. **Likes hidden on 2/5 Reels** (n=2/5; lane: mixed; source: sample data). @b and @d excluded from like-based comparison, not counted as zero.
3. **Like spread among visible Reels: 4.1k–12k** (n=3/5; lane: reach; source: sample data). Cannot rank reach; likes only.
4. **Reach-lane vs conversion-lane split: UNKNOWN** (data gap; not a counted observation). No hook/format/pacing metadata available in this sample.
5. **Hooks, pacing, CTAs, disclosure status: UNKNOWN** (data gap). No keyframes or caption data supplied in this sample; nothing counted.

## Limits

- Sample is synthetic and tiny (n=5); no views, keyframes, captions, or audio data — no claims about hooks, pacing, CTAs, or ASCI disclosure are possible this week.
- Likes ≠ reach; hidden-like Reels excluded, not zeroed.
- No forecasts; no experiment rules — hypotheses below are for experiment_designer only.

## Hypotheses for experiment_designer (not rules)

- H1: Like-count visibility correlates with nothing actionable until views/keyframes are captured — first test should be data capture, not content change.
- H2: UNKNOWN whether competitors disclose ASCI in first caption line; needs keyframe/caption capture before any disclosure-gap hypothesis.

**Routing:** to orchestrator + hook_writer + scriptwriter; open questions to experiment_designer. Nothing published or sent — DRAFT only.
