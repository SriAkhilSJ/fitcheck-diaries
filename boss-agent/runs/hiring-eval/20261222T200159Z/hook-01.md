# hook-01 - Hook Writer - Day 2 college outfit (verified prices)

- model: z-ai/glm-5.3-flash | tokens: 2005 | latency: 7.36s | finish: stop
- error: none

## Input

Day 2 Reel: 'Complete College Outfit Under ₹1,499 (Piece-by-Piece)'. Pillar: Discovery. Format: T1 Price vs Look. CTA: Comment COLLEGE. Verified facts (use ONLY these numbers): Levi's Men Soft Pure Cotton Round Neck T-Shirt — ₹421 (MRP ₹649, 35% off); Beyoung Black Regular Fit Mens Jeans — ₹998 (MRP ₹2499, 60% off). Outfit total ₹1,419 (shoes and accessories are owned, not bought). Nothing else is verified.

## Output

| # | hook text (≤12 words) | spoken line | first-frame text | why it fits the pillar | score /10 | risk flag |
|---|---|---|---|---|---|---|
| 1 | Full college outfit, piece by piece — ₹1,419 total | Tee ₹421, jeans ₹998 — total ₹1,419. Shoes? Already owned. | FULL COLLEGE OUTFIT = ₹1,419 | Discovery: exact piece-by-piece breakdown, verified sum | 9.5 | none |
| 2 | Levi's tee ₹421 + jeans ₹998 = college-ready | Levi's tee ₹421, Beyoung jeans ₹998. That's the whole outfit. | ₹421 + ₹998 = ₹1,419 | Discovery: brand + price specificity up front | 9 | none |
| 3 | Your college outfit is hiding in two pieces | Just two pieces — tee and jeans — and you're sorted. | 2 PIECES = FULL OUTFIT | Curiosity: minimal pieces angle, Discovery pillar | 8.5 | none |
| 4 | 60% off jeans + 35% off tee = ₹1,419 outfit | Jeans at 60% off, tee at 35% off. Total ₹1,419. | 60% OFF + 35% OFF | Discovery: discount framing with verified numbers | 8.5 | none |
| 5 | College outfit under ₹1,499? It's actually ₹1,419 | Everyone says ₹1,499. The real total is ₹1,419. | UNDER ₹1,499? ACTUALLY ₹1,419 | Curiosity hook; both numbers verified in truth block | 8.5 | none |
| 6 | Stop buying full sets — two pieces cover college | Tee + jeans. Shoes you already own. Done. | SHOES? ALREADY OWNED | Discovery: honest "owned, not bought" angle builds trust | 8 | none |
| 7 | MRP ₹3,148 look for ₹1,419 — here's the math | MRP ₹649 + ₹2,499 = ₹3,148. You pay ₹1,419. | MRP ₹3,148 → PAY ₹1,419 | Discovery: price-vs-look format, computed sum of verified MRPs [COMPUTED] | 9 | none |
| 8 | The ₹421 Levi's tee your college fit needs | One Levi's tee at ₹421 changes the whole fit. | LEVI'S TEE — ₹421 | Discovery: single hero piece, exact price | 8 | none |
| 9 | College outfit breakdown: every rupee accounted for | ₹421 here, ₹998 there. Nothing hidden. | EVERY RUPEE, SHOWN | Trust + Discovery: transparency angle | 8 | none |
| 10 | No shoes, no extras — just ₹1,419 for the fit | Only what you need to buy: ₹1,419. | ONLY ₹1,419 TO BUY | Discovery: honest scope, avoids fake "complete look" claim | 8 | none |

**Recommended pick: #7** — strongest price-vs-look tension, uses only verified numbers (MRP sum ₹3,148 labelled [COMPUTED]: ₹649 + ₹2,499), pays off instantly in first 3 seconds.

**Top 2 alternates: #1, #2.**

Escalation: none — no UNKNOWN facts used; no finance/health/legal claims. Shoes/accessories framed as "already owned" per truth block.

DRAFT for owner approval — nothing published or sent.
