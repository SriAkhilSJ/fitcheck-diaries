# comp-07 - Competitor Scout - Disclosure gaps from sampled frames

- model: z-ai/glm-5.3-flash | tokens: 1616 | latency: 8.12s | finish: stop
- error: none

## Input

Sample data: 5 competitor Reels; in the sampled keyframes (first frame + keyframes) no disclosure text is visible in any of them. Task: report what this means.

## Output

# Week-N Format Evidence Brief (DRAFT — not published; pending human approval)

**Scope:** 5 sampled competitor Reels; evidence = first frame + keyframes only.

## Observations

1. **No on-screen disclosure visible in sampled keyframes:** 5/5 Reels show no disclosure text (e.g., #ad, paid partnership overlay) in any sampled frame (n=5/5; lane: mixed; source: keyframes from sampled Reels). This is a **disclosure gap signal**, not proof of non-disclosure — see Limits.
2. **Caption-line disclosure status:** UNKNOWN — captions were not part of the sampled evidence set; ASCI requires first-caption-line disclosure, which keyframes cannot confirm or deny.
3. **Audio/voiceover disclosure status:** UNKNOWN — no audio or ASR data available in this sample; no claim made either way.
4. **Whether these Reels used tracked/affiliate links at all:** UNKNOWN — link presence and affiliation were not verified in this sample; without a tracked link, ASCI disclosure may not be triggered, so "missing disclosure" cannot be asserted as a violation.
5. **Lane split of the 5 Reels (reach vs conversion):** UNKNOWN — lane classification was not completed in this sample pass; to be filled from 03-live-ig-reels-verified.csv in the next pass.
6. **Engagement context:** UNKNOWN — views/likes were not part of this evidence set; no engagement figures are claimed. (Note: likes, even if available, are not reach.)

## Hypotheses for experiment_designer (not rules)

- H1: Competitors in this set may be under-disclosing on-screen; our account can differentiate by making ASCI disclosure visible early (overlay ≥ 1/3 runtime) without losing watch-through. One variable: disclosure placement only.
- H2: If disclosure absence correlates with higher completion in the reach lane, test a lighter-weight disclosure treatment (small persistent overlay) vs. none — only where a tracked link is present, disclosure is mandatory and non-negotiable.

## Limits

- Evidence is keyframes-only; no audio, ASR, OCR, or caption data was available. No accuracy claims beyond visible frame text.
- n=5 is a small sample; not representative of the full competitor set (UNKNOWN for the remaining handles in 02-competitor-database.csv).
- Hidden-like Reels excluded, not counted as zero; no view counts available.
- "No disclosure visible in keyframes" ≠ "no disclosure exists" — mid-video frames and captions were not sampled.
- No forecasts made. No competitor was contacted; public pages only.
- Nothing in this brief was published, sent, or verified externally; DRAFT status only.
