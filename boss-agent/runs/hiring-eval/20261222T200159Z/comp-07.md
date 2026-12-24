# comp-07 - Competitor Scout - Disclosure gaps from sampled frames

- model: z-ai/glm-5.3-flash | tokens: 1575 | latency: 3.91s | finish: stop
- error: none

## Input

Sample data: 5 competitor Reels; in the sampled keyframes (first frame + keyframes) no disclosure text is visible in any of them. Task: report what this means.

## Output

# Weekly Format Brief — Competitor Disclosure Observation (DRAFT, not published)

**Scope:** 5 sampled competitor Reels; evidence = first frame + keyframes only.

## Observations

1. **Disclosure absence in sampled keyframes:** 0/5 sampled Reels show any visible disclosure text (e.g., "Paid partnership", "#ad", affiliate label) in the first frame or sampled keyframes (n=0/5; lane: mixed; source: keyframes from video_extract on public Reels). This is a **disclosure gap signal**, not proof of non-compliance — see Limits.

2. **First-frame text/hooks:** Text-on-screen presence in first frame was checked only where keyframes were extractable; per-Reel counts recorded in data/watchlog-top10.csv. Exact count this week: UNKNOWN (not stated in provided sample data).

3. **Lane split (reach vs conversion):** Lane classification for the 5 sampled Reels: UNKNOWN — sample data does not state which Reels were reach-lane vs conversion-lane. Not counted; flagged for next watchlog pass.

4. **Pacing/CTA observations:** UNKNOWN — no keyframe timing or CTA data provided in this sample; no counted observation possible.

5. **Views/reach:** UNKNOWN — no view counts provided; likes (if any) are not reach and are excluded from any reach claim. Hidden-like Reels would be excluded, not treated as zero.

## Hypotheses for experiment_designer (not rules)

- **H1:** Competitors in this set routinely omit first-frame disclosure → our differentiator could be visible ASCI-compliant disclosure in frame 1 + overlay ≥1/3 runtime (conversion-lane trust test). One variable: disclosure placement only.
- **H2:** If disclosure absence correlates with conversion-lane product Reels, a "disclosed showcase" format may outperform on saves/clicks. Needs our own A/B, not competitor inference.

## Limits

- Evidence is **keyframes-only**; no audio, ASR, or OCR claims. Disclosure may exist in caption (not sampled) or in frames not extracted — actual compliance status of competitors: UNKNOWN.
- n=5 is a small sample; no generalization beyond the sampled Reels.
- No forecasts, no reach metrics, no like-based reach claims.
- No private data accessed; public pages only.
- This brief is a DRAFT for owner approval; nothing published or sent.

**Routing:** to orchestrator + hook_writer + scriptwriter; H1/H2 to experiment_designer.
