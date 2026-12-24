# hook-05 - Hook Writer - Day 17 unverified supplier claims

- model: z-ai/glm-5.3-flash | tokens: 2098 | latency: 8.47s | finish: stop
- error: none

## Input

Day 17 Reel: '3 Review-Checked Cargo Pants Under ₹999 (Honest Verdict)'. CTA: Comment CARGO. A supplier note says: '100% cotton, only ₹499, 4.8 stars'. This note is UNVERIFIED — there is no truth block. Do not state the ₹499 price, 4.8 rating or 100% cotton as facts. Only the under-₹999 budget is verified.

## Output

# Day 17 Hook Variants — '3 Review-Checked Cargo Pants Under ₹999 (Honest Verdict)' — DRAFT for owner approval

| # | Hook text (≤12 words) | Spoken line | First-frame text | Why it fits the pillar | Score /10 | Risk flag |
|---|---|---|---|---|---|---|
| 1 | 3 cargo pants under ₹999 — review-checked, honest verdict inside | Teen teen cargo pants, sirf review-checked wale, ₹999 ke andar. | 3 CARGO PANTS UNDER ₹999 — HONEST VERDICT | Mirrors title; budget is verified; verdict framing = curiosity | 8.5 | none |
| 2 | Most cargo pants fail after 2 washes. I checked reviews | Zyada tar cargo pants reviews mein galat nikalte hain. Ye teen nahi. | MOST CARGOS FAIL — THESE 3 DIDN'T (review-checked) | Pain-point hook; note: 'fail' claim is [HYPOTHESIS] unless brief verifies wash complaints | 7.5 | pain claim = HYPOTHESIS — soften or verify |
| 3 | Stop buying cargos before watching this 30-second verdict | Cargo lene se pehle ye 30 second dekh lo. | STOP. WATCH BEFORE BUYING CARGOS | Curiosity + speakability; payoff comes in first 3s with the 3 picks | 8 | none |
| 4 | Cargos under ₹999 that buyers actually rated well | ₹999 ke andar cargos jo buyers ne sach mein rate kiye. | REVIEW-CHECKED CARGOS UNDER ₹999 | Specific, truth-safe (only verified budget used) | 8.5 | none |
| 5 | 3 cargo picks, zero guesswork — reviews only | Teeno picks review-based hain, guesswork zero. | 3 CARGOS. REVIEWS ONLY. NO GUESSWORK | Pillar fit: review-checked angle; simple spoken line | 8 | none |
| 6 | College ke liye best cargo? Ye 3 under ₹999 | College ke liye cargo chahiye? Ye teen, ₹999 ke andar. | BEST CARGO FOR COLLEGE — UNDER ₹999 | Audience-specific (college students); verified budget only | 8.5 | none |
| 7 | 4.8-star cargo pants at ₹499? Here's the honest truth | Ek supplier note bolta hai 4.8 stars, ₹499 — lekin verify nahi hua. | CLAIMED: 4.8★ @ ₹499 — UNVERIFIED | Exposes unverifiable claim honestly | 6 | RISK: touches unverified facts — only usable if framed as unverified claim; escalate to owner |
| 8 | Cargo pants that look expensive, cost less than ₹999 | Mehenga lagne wale cargos, par ₹999 se kam. | LOOKS EXPENSIVE. UNDER ₹999. | Value framing, no 'cheap/sasta'; verified number copied exactly | 8.5 | none |
| 9 | I read the reviews so you don't buy the wrong cargo | Maine reviews padh liye, taaki tum galat cargo na lo. | REVIEWS READ FOR YOU — 3 SAFE PICKS | Faceless-friendly VO hook; curiosity + specificity | 8 | none |
| 10 | Don't skip this check before buying any cargo pants | Cargo kharidne se pehle ye check mat skip karo. | DO THIS CHECK BEFORE BUYING CARGOS | Curiosity hook; payoff = the review-check method + picks | 7.5 | none |

**Recommended pick:** #8 — specific, truth-safe, verified ₹999 used exactly, value framing, works sound-off.
**Top alternates:** #4, #6.

**Facts status:** ₹999 budget = [VERIFIED per brief]. Fabric (100% cotton), price ₹499, rating 4.8 = UNKNOWN (unverified supplier note — must not appear in final copy; see #7 flag).

**Escalation:** #7 uses unverified supplier-note numbers, even framed as a claim — owner decision required before any use.

**Routing (after human_pick):** chosen hook + top 2 alternates → scriptwriter and storyboarder.
