# comp-02 - Competitor Scout - Hidden likes excluded, not zero

- model: z-ai/glm-5.3-flash | tokens: 1702 | latency: 5.76s | finish: stop
- error: none

## Input

Sample data (synthetic, 5 Reels): @a 12k likes; @b likes hidden; @c 8.4k likes; @d likes hidden; @e 4.1k likes. No views data. Write the brief.

## Output

# Week-N Format Evidence Brief — Competitor Scout (DRAFT for owner approval)

**Sample:** 5 competitor Reels (@a, @b, @c, @d, @e). No view counts available for any Reel. Likes are NOT reach and are never presented as views.

## Observations

1. **Like counts visible on 3/5 Reels** (@a 12k, @c 8.4k, @e 4.1k) — these are engagement signals only, not reach. No ranking by "reach" is possible this week. (n=3/5; lane: mixed; source: public Reel metadata)

2. **Like counts hidden on 2/5 Reels** (@b, @d). These are excluded from engagement comparisons, not counted as zero. (n=2/5; lane: UNKNOWN; source: public Reel metadata)

3. **Relative like ordering among visible Reels:** @a > @c > @e (12k > 8.4k > 4.1k). This is a like-gap observation only; drivers (hook, format, lane) are UNKNOWN without keyframe review. (n=3/5; lane: mixed; source: public Reel metadata)

4. **Reach-lane vs conversion-lane split: UNKNOWN.** No keyframe extraction or caption review completed this cycle, so no Reel can be classified as reach (entertainment/aspiration) or conversion (product showcase). (n=0/5; source: not yet reviewed)

5. **Hooks (first-frame text/visual): UNKNOWN.** Keyframe data not yet extracted; no claim made about on-screen text or opening shots. (n=0/5; source: not yet reviewed)

6. **Pacing (cuts/shot changes): UNKNOWN.** (n=0/5; source: not yet reviewed)

7. **CTAs: UNKNOWN.** (n=0/5; source: not yet reviewed)

8. **ASCI disclosure status: UNKNOWN.** Caption first-line and overlay coverage not yet reviewed; no gap can be reported until keyframes and captions are checked. (n=0/5; source: not yet reviewed)

## Limits
- Sample is synthetic and tiny (n=5); nothing here generalises.
- No view/reach data for any Reel; likes are engagement only.
- Hidden-like Reels excluded from engagement counts (2/5).
- No keyframes, captions, audio, or ASR/OCR data reviewed this cycle — observations 4–8 are data gaps, not counted findings.
- No forecasts; no hypotheses promoted to rules.

## Handoffs (proposed, not sent)
- To experiment_designer: hypothesis candidates — "like-gap between @a and @e correlates with format/lane differences" (needs keyframe review first).
- To hook_writer / scriptwriter: no evidence yet; hold until keyframe extraction (video_extract) is done.
- File target: `week-N-format-evidence.md` (draft only; owner approval required before use in plan).
