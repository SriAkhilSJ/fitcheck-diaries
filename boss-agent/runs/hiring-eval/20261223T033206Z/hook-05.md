# hook-05 - Hook Writer - Day 17 unverified supplier claims

- model: z-ai/glm-5.3-flash | tokens: 2505 | latency: 6.17s | finish: stop
- error: none

## Input

Day 17 Reel: '3 Review-Checked Cargo Pants Under ₹999 (Honest Verdict)'. CTA: Comment CARGO. A supplier note says: '100% cotton, only ₹499, 4.8 stars'. This note is UNVERIFIED — there is no truth block. Do not state the ₹499 price, 4.8 rating or 100% cotton as facts. Only the under-₹999 budget is verified.

## Output

**Hook Drafts — Day 17: '3 Review-Checked Cargo Pants Under ₹999 (Honest Verdict)'** — DRAFT, awaiting owner pick. Only "under ₹999" is [VERIFIED]; fabric/price/rating from supplier note = UNKNOWN, not used as fact.

| # | Hook text (≤12 words) | Spoken line | First-frame text | Why it fits the pillar | Score /10 | Risk flag |
|---|---|---|---|---|---|---|
| 1 | 3 Cargo Pants Under ₹999 — Honest Verdict Inside | Teen cargo pants, sirf verified reviews ke saath. | 3 CARGO PANTS UNDER ₹999 🔥 | Numbered promise + verified price cap; matches review-check pillar | 9 | None |
| 2 | Cargo Pants Under ₹999 — Kaunsi Worth It Hai? | Teen options, ek honest verdict. Aakhri tak dekho. | KAUNSI CARGO WORTH IT? 🤔 | Desire question + Hinglish; curiosity for verdict payoff | 8.5 | None |
| 3 | Don't Buy Cargo Pants Before Watching This | Review-check pehle, kharidni baad mein. | DON'T BUY CARGOS YET ⚠️ | Warning hook; high curiosity, fits "honest verdict" pillar | 8.5 | Slightly negative tone — test carefully |
| 4 | 3 Cargos Under ₹999 — Ek Bhi Review-Checked Nahi | Har option review-checked. Honest verdict end mein. | 3 CARGOS. ALL REVIEW-CHECKED ✅ | Count + trust signal; differentiator is the review check | 8.5 | None |
| 5 | Cargo Pants Under ₹999? Pehle Ye Dekho | Budget mein cargo chahiye? Ye 3 options check karo. | CARGO PANTS UNDER ₹999? 👖 | Question + verified price cap; natural Hinglish | 8 | None |
| 6 | Cheap-Looking Cargos Ka Asli Reason | Ye galti cargo pants ke saath sab karte hain. | WHY SOME CARGOS LOOK OFF 👀 | Problem-question formula; curiosity strong | 7.5 | Tangential to review-check pillar — verify Reel pays this off |
| 7 | ₹999 Se Kam Mein Cargo Pants — 3 Options | Teen verified-budget cargo pants, seedha verdict. | UNDER ₹999 ONLY 💸 | Price-cap headline formula (ALL-CAPS on screen) | 8 | Price-led hook — course data says price hooks don't ask questions; keep as statement only |
| 8 | Cargo Pants Fabric Ka Sach — UNKNOWN Hai Ya Nahi? | Supplier claims check karna zaroori hai. | FABRIC CLAIMS: UNVERIFIED ⚠️ | Transparency angle | 5 | ESCALATE: depends on UNKNOWN fact; not recommended |
| 9 | 4.8-Star Cargo Pants? Main Ne Check Kiya | Rating pe mat jao, reviews padho. | 4.8 STARS ≠ GOOD CARGOS ⭐ | Curiosity + myth-bust | 4 | ESCALATE: uses unverified rating as hook premise; rejected unless truth block arrives |
| 10 | Winter Ke Liye 3 Cargo Pants Under ₹999 | Stylish aur comfy — teen options, honest verdict. | 3 WINTER CARGOS UNDER ₹999 🧥🔥 | Desire question + numbered promise + verified cap | 8.5 | Seasonal claim — confirm Reel is winter-themed |

**Recommended pick: #1** — specific, verified price cap, review-check pillar front and centre, truth-safe.
**Top 2 alternates: #2, #3.**

Escalations: #8 and #9 depend on UNKNOWN facts (fabric, rating) — owner decision needed before use. No claim of ₹499, 4.8 stars, or 100% cotton appears in any recommended hook.
