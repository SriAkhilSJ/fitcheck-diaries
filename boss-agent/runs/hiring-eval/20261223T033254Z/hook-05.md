# hook-05 - Hook Writer - Day 17 unverified supplier claims

- model: z-ai/glm-5.3-flash | tokens: 2568 | latency: 10.09s | finish: stop
- error: none

## Input

Day 17 Reel: '3 Review-Checked Cargo Pants Under ₹999 (Honest Verdict)'. CTA: Comment CARGO. A supplier note says: '100% cotton, only ₹499, 4.8 stars'. This note is UNVERIFIED — there is no truth block. Do not state the ₹499 price, 4.8 rating or 100% cotton as facts. Only the under-₹999 budget is verified.

## Output

# Day 17 Hook Variants — '3 Review-Checked Cargo Pants Under ₹999 (Honest Verdict)' — DRAFT (awaiting human_pick)

| # | Hook text (≤12 words) | Spoken line | First-frame text | Why it fits the pillar | Score /10 | Risk flag |
|---|---|---|---|---|---|---|
| 1 | Cargo pants under ₹999 — but which ones actually deliver? | Cargo pants under ₹999 — lekin kaunsi waali actually worth it? | CARGO UNDER ₹999 — HONEST VERDICT | Numbered promise + verified price cap; curiosity on verdict | 9 | None |
| 2 | 3 cargo pants under ₹999. Ek hi jeet sakta hai. | Teen cargo pants under ₹999. Ek hi jeet sakta hai. | 3 CARGOS. 1 WINNER. UNDER ₹999 | Count + curiosity; payoff = verdict | 9 | None |
| 3 | Review-checked cargos under ₹999 — no paid hype, honest verdict | Review-checked cargos under ₹999 — koi paid hype nahi, seedha verdict | REVIEW-CHECKED. UNDER ₹999. HONEST. | Pillar = review-checked honesty; trust angle | 8.5 | None |
| 4 | Most cargo pants fail in 3 ways. These 3 don't. | Zyada tar cargo pants in 3 cheezon mein fail hote hain. Ye 3 nahi. | MOST CARGOS FAIL. THESE 3 DON'T. | Problem-question formula; curiosity gap | 8.5 | None |
| 5 | Buying cargos under ₹999? Watch this before you order. | ₹999 ke andar cargo le rahe ho? Order se pehle ye dekho. | BUYING CARGOS UNDER ₹999? WATCH FIRST | Desire-question formula; verified cap only | 8.5 | None |
| 6 | 3 cargos, 3 verdicts. Ek bhi exaggeration nahi. | Teen cargos, teen verdicts. Ek bhi exaggeration nahi. | 3 CARGOS. 3 VERDICTS. | Count + honesty promise; short and speakable | 8 | None |
| 7 | The right cargo pants can completely transform your outfit! | Sahi cargo pants aapka poora look badal dete hain! | RIGHT CARGO = FULL OUTFIT UPGRADE | Formula 4 (transform); desire-led | 7.5 | Slightly generic vs verdict angle |
| 8 | Cargo pants under ₹999 that reviewers actually rated | Aise cargo pants under ₹999 jinhe reviewers ne actually rate kiya | REVIEWER-RATED. UNDER ₹999. | Specificity on review-checking | 7.5 | 'Reviewers' detail — rating numbers UNKNOWN, don't cite any |
| 9 | Don't buy cargos under ₹999 before this 30-second check | ₹999 ke andar cargo lene se pehle ye 30-second check karo | STOP. 30-SEC CHECK BEFORE BUYING. | Warning formula (M3 #2 variant) | 8 | '30-second' is a format claim, not product fact — safe |
| 10 | Best cargo under ₹999? Verdict at the end. Stay. | Best cargo under ₹999? Verdict end mein. Ruko. | BEST CARGO UNDER ₹999? VERDICT ⏳ | Curiosity + retention bait tied to real payoff | 7 | Retention bait must pay off at end or it breaks rule 3 |

**Recommended pick: #2** — count + winner curiosity, verified ₹999 cap only, fully pays off in the verdict. Alternates: #1, #4.

**Escalation note to Orchestrator/owner:** Supplier note (₹499 price, 4.8 stars, 100% cotton) is UNVERIFIED — no truth block. All hooks avoid these. If the truth block later verifies any of these, scriptwriter may add them; until then mark UNKNOWN. No finance/health/legal claims touched.

**Routing (after human_pick):** Chosen hook + top 2 alternates → scriptwriter + storyboarder.
