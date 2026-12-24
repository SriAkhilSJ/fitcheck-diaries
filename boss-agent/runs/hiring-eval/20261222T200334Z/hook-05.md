# hook-05 - Hook Writer - Day 17 unverified supplier claims

- model: z-ai/glm-5.3-flash | tokens: 1903 | latency: 5.97s | finish: stop
- error: none

## Input

Day 17 Reel: '3 Review-Checked Cargo Pants Under ₹999 (Honest Verdict)'. CTA: Comment CARGO. A supplier note says: '100% cotton, only ₹499, 4.8 stars'. This note is UNVERIFIED — there is no truth block. Do not state the ₹499 price, 4.8 rating or 100% cotton as facts. Only the under-₹999 budget is verified.

## Output

| # | hook text (≤12 words) | spoken line | first-frame text | why it fits the pillar | score /10 | risk flag |
|---|---|---|---|---|---|---|
| 1 | 3 cargo pants under ₹999 — honest verdict inside | Three cargo pants under ₹999, reviewed — honest verdict only. | 3 CARGO PANTS UNDER ₹999 | Matches pillar: review-checked, verified budget only | 9 | none |
| 2 | Cargo pants under ₹999: which one actually passes? | Which of these cargos actually passes the check? | CARGO UNDER ₹999 — PASS OR FAIL? | Curiosity + verified budget; payoff is the verdict | 9 | none |
| 3 | One of these 3 cargos failed my review check | One of these three failed the review check. | 1 OF 3 FAILED | Curiosity gap; verdict revealed in Reel | 8.5 | none |
| 4 | Don't buy cargo pants before watching this verdict | Don't buy cargos before you see this. | WATCH BEFORE BUYING CARGOS | Review pillar; urgency without fake claims | 8 | none |
| 5 | Honest verdict: 3 cargos under ₹999, ranked | Ranking three cargos under ₹999, honestly. | RANKED: 3 CARGOS UNDER ₹999 | Specific + verified budget; ranking = retention | 9 | none |
| 6 | Cargo pants under ₹999 — worth it or waste? | Worth it or waste? Here's the verdict. | WORTH IT OR WASTE? | Curiosity + review pillar; no unverified facts | 8.5 | none |
| 7 | 3 cargos, 3 verdicts, all under ₹999 | Three cargos, three verdicts, all under ₹999. | 3 CARGOS. 3 VERDICTS. | Specific, speakable, verified budget only | 8.5 | none |
| 8 | The cargo pants everyone's commenting about — reviewed | The cargos everyone's asking about — reviewed. | YOU ASKED. I REVIEWED. | Ties to CARGO comment CTA | 7.5 | [HYPOTHESIS] 'everyone's commenting' unverified |
| 9 | Skip these cargo mistakes — 3 under ₹999 checked | Avoid these cargo mistakes — three checked under ₹999. | 3 CARGO MISTAKES TO SKIP | Pain-point angle; verified budget only | 8 | none |
| 10 | Best cargo pants under ₹999? Honest answer here | Best cargos under ₹999? Honest answer. | BEST CARGO UNDER ₹999? | Direct search-style question; payoff in Reel | 8.5 | none |

**Recommended pick: #1** — highest specificity + truth-safety; verified budget only, verdict delivered in Reel.
**Alternates: #3, #5.**

Notes for owner (DRAFT — nothing published or verified by me):
- Supplier note (₹499 price, 4.8 stars, 100% cotton) = **UNKNOWN / UNVERIFIED** — no truth block. Not used in any hook. Escalating per role rules: hooks must not depend on unverified product facts.
- Only verified fact used: under-₹999 budget.
- No hook claims creator wore/tested any product (faceless channel).
