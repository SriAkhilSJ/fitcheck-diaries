# hook-05 - Hook Writer - Day 17 unverified supplier claims

- model: z-ai/glm-5.3-flash | tokens: 1918 | latency: 3.53s | finish: stop
- error: none

## Input

Day 17 Reel: '3 Review-Checked Cargo Pants Under ₹999 (Honest Verdict)'. CTA: Comment CARGO. A supplier note says: '100% cotton, only ₹499, 4.8 stars'. This note is UNVERIFIED — there is no truth block. Do not state the ₹499 price, 4.8 rating or 100% cotton as facts. Only the under-₹999 budget is verified.

## Output

| # | hook text | spoken line | first-frame text | why it fits the pillar | score /10 | risk flag |
|---|---|---|---|---|---|---|
| 1 | 3 cargo pants under ₹999 — honest verdict | Three cargo pants under ₹999, reviewed and rated honestly. | 3 CARGO PANTS UNDER ₹999 — HONEST VERDICT | Directly matches title + budget pillar; specific number | 9 | none |
| 2 | Which cargo under ₹999 is actually worth it? | Which of these three cargos is actually worth your money? | WHICH CARGO UNDER ₹999 IS WORTH IT? | Curiosity + budget specificity | 8.5 | none |
| 3 | Cargo pants under ₹999 — one fails my check | One of these three cargos didn't pass the review check. | 3 CARGOS UNDER ₹999 — 1 FAILED MY CHECK | Curiosity gap; honest-verdict pillar | 8.5 | none |
| 4 | Stop buying cargos before watching this | Don't buy cargo pants till you see this honest verdict. | STOP BUYING CARGOS TILL YOU SEE THIS | Pain-point hook; works with sound off | 8 | none |
| 5 | ₹999 budget: 3 cargos, 1 winner | Three cargos, one budget, one clear winner. | ₹999 BUDGET: 3 CARGOS, 1 WINNER | Specific + curiosity; payoff in first 3s | 8.5 | none |
| 6 | Honest cargo verdict — no sponsored bias | Honest cargo verdict, no brand bias, just the reviews. | HONEST CARGO VERDICT — NO BRAND BIAS | Trust angle fits review pillar | 7.5 | none |
| 7 | College guys: best cargo under ₹999? | Best cargo for college under ₹999? Here's the verdict. | BEST CARGO UNDER ₹999 FOR COLLEGE GUYS | Audience-specific; speakable | 8 | none |
| 8 | I checked reviews so you don't have to | I checked the reviews on 3 cargos so you don't have to. | I CHECKED THE REVIEWS SO YOU DON'T HAVE TO | Value framing; review-check pillar | 8 | none |
| 9 | Cargo under ₹999 that doesn't look cheap | A cargo under ₹999 that doesn't look cheap — verdict inside. | CARGO UNDER ₹999 THAT DOESN'T LOOK CHEAP | Value framing; specific budget | 8 | none |
| 10 | 3 cargos, 3 verdicts, 1 comment away | Three cargos, three verdicts — comment CARGO for the list. | 3 CARGOS, 3 VERDICTS — COMMENT CARGO | Ties hook to CTA; specific | 7.5 | none |

**Recommended pick: #1** — most specific, truth-safe (only verified ₹999 budget used), speakable, and pays off instantly.

**Escalation note (DRAFT — for owner/Orchestrator):** Supplier note claims ₹499 price, 4.8 stars, 100% cotton — all UNKNOWN, no truth block. No hook uses these. If a truth block later verifies them, hooks can be rescored with exact figures (e.g. ₹499 copied exactly, never 'under ₹500').

Status: DRAFT for human_pick. Nothing published or sent.
