# comp-07 - Competitor Scout - Disclosure gaps from sampled frames

- model: z-ai/glm-5.3-flash | tokens: 1510 | latency: 4.92s | finish: stop
- error: none

## Input

Sample data: 5 competitor Reels; in the sampled keyframes (first frame + keyframes) no disclosure text is visible in any of them. Task: report what this means.

## Output

# Weekly Format Brief — Competitor Disclosure Observation (DRAFT — not published; pending owner approval)

## Observations

1. **Disclosure absence in sampled keyframes:** In 5 sampled competitor Reels, no ASCI-style disclosure text ("#ad", "paid partnership", "collab" etc.) is visible in any sampled keyframe (first frame + keyframes) (n=0/5 with visible disclosure; lane: mixed; source: keyframes-only review of public Reels). This is a keyframe-level observation only — it does NOT confirm absence of disclosure in captions, audio, or non-sampled frames.

2. **Caption disclosure status:** UNKNOWN — caption text was not part of the sampled keyframe evidence; no claim can be made about first-line caption disclosure.

3. **Audio/voiceover disclosure status:** UNKNOWN — no audio/ASR data available in this sample; no claim can be made.

4. **Affiliate status of these Reels:** UNKNOWN — without verified affiliate/tracked-link status, absence of visible disclosure cannot be characterised as a compliance gap; some sampled Reels may not be commercial content at all.

5. **Implication for our account (hypothesis, not rule):** Competitor set may under-disclose vs. our ASCI gate (first caption line + on-screen overlay ≥1/3 runtime). This is a differentiation opportunity to hand to experiment_designer as a hypothesis, e.g. "early visible disclosure does not hurt reach" (n=0/5 disclosure observed; lane: mixed; source: keyframes-only; hypothesis only).

## Limits

- Evidence is keyframes-only; no audio, ASR, OCR, caption or view data was available for this sample.
- Likes are not reach; no view/like figures are asserted here.
- Hidden-like Reels excluded, not counted as zero.
- n=5 is a small sample; no forecasts made.
- Public pages only; no private data accessed.
- Nothing in this brief was published, sent, or verified by the Scout — DRAFT for owner approval.

## Routing (proposed, not executed)

- Brief → orchestrator + hook_writer + scriptwriter
- Open question ("does visible early disclosure affect engagement?") → experiment_designer
- No escalation triggers observed (no impersonation signals, no competitor claims about our brand).
