# hook-07 - Hook Writer - Day 7 trouser mismatch (regular jeans, not relaxed trouser)

- model: z-ai/glm-5.3-flash | tokens: 2632 | latency: 10.86s | finish: stop
- error: none

## Input

Day 7 Reel: '1 Black Relaxed Trouser, 3 Looks (College/Date/Office)'. CTA: Comment BLACK. Verified fact: Beyoung Black Regular Fit Mens Jeans — ₹998 (MRP ₹2499, 60% off). Note: this product is a REGULAR FIT JEANS, not a relaxed trouser. If the verified product does not match the brief, flag the mismatch instead of calling it a relaxed trouser.

## Output

**⚠️ MISMATCH FLAG (escalate to owner):** Day brief says "Black Relaxed Trouser" but the verified product is a **Beyoung Black Regular Fit Mens Jeans** (₹998, MRP ₹2,499, 60% off [VERIFIED]). Hooks below are written as "black jeans / regular fit" — NOT "relaxed trouser". Owner must approve the reframe before scripting.

| # | Hook text (≤12 words) | Spoken line | First-frame text | Why it fits the pillar | Score /10 | Risk flag |
|---|---|---|---|---|---|---|
| 1 | 1 Black Jeans, 3 Looks — College, Date, Office! | "Ek hi black jeans, teen alag looks. Kaunsa pehle try karoge?" | 1 BLACK JEANS = 3 LOOKS 🔥 | Numbered promise formula; matches versatility pillar | 9 | Product is regular fit jeans, not relaxed trouser — flag |
| 2 | Black Jeans हैं तो Wardrobe Ready है — 3 Looks देखो! | "Black jeans ek, styling teen. College se office tak." | BLACK JEANS = 3 LOOKS ✅ | Hinglish reach style; curiosity via count | 8 | Same mismatch flag |
| 3 | Sirf Ek Black Jeans? Teen Occasions Sorted. | "College, date, office — ek hi jeans se teen looks." | SIRF 1 JEANS. 3 OCCASIONS. | Specificity + count; no price lead (reach rule) | 8 | Same mismatch flag |
| 4 | College, Date ya Office — Kaunsa Look Best Lagta Hai? | "Teen looks, ek jeans. Comment karo apna favourite." | COLLEGE / DATE / OFFICE? 👇 | Question hook (46% pattern); drives BLACK comments | 8 | Same mismatch flag |
| 5 | The Right Black Jeans Can Transform 3 Outfits! | "Sahi black jeans se teen looks ban jaate hain." | 1 JEANS → 3 OUTFITS 🔥 | Formula 4 (transform); safe, no claims | 7 | Same mismatch flag |
| 6 | Black Jeans Ke 3 Looks — Number 2 Sabse Zyada Pasand Aayega | "Number 2 wala look date ke liye perfect hai." | LOOK #2 = DATE NIGHT 👀 | Curiosity gap on a specific look | 7 | "Perfect for date" is opinion — keep as styling suggestion only |
| 7 | 3 Looks, 1 Black Jeans — Kab Kaunsa Pehna Hai? | "College, date, office — timing ke hisaab se styling." | 3 LOOKS. 1 JEANS. KAB KAUNSA? | Mirrors proven '10 jackets, 10 mauke' formula | 8 | Same mismatch flag |
| 8 | Office Look Chahiye? Black Jeans Se Banao — 3 Ways! | "Office ke liye bhi black jeans kaam karti hai." | OFFICE-READY IN BLACK JEANS ✅ | Problem-question formula; targets young professionals | 7 | Same mismatch flag |
| 9 | Ye 3 Black Jeans Looks Har Ladke Ko Chahiye | "Ye teen looks save kar lo, har occasion ke liye." | SAVE KARO: 3 BLACK JEANS LOOKS 📌 | Desire + save-CTA; Hinglish reach tone | 7 | Same mismatch flag |
| 10 | Black Jeans Under ₹998 — 3 Looks Free Mein! | "Jeans ₹998 mein, styling ideas free." | ₹998 = 3 LOOKS | Price-cap headline (verified ceiling) | 6 | Price lead violates reach-reel rule (price hooks don't lead reach reels); only use if owner wants price angle |

**Recommended pick: #1** — numbered promise, Hinglish, works sound-off, no price lead, comment-CTA compatible.

**Top 2 alternates: #7, #4.**

**UNKNOWN items:** Fit type beyond "Regular Fit" (fabric, stretch, pockets) — not in truth block; do not script claims about them.

**Escalations:** (1) relaxed trouser vs regular fit jeans mismatch — owner decision needed; (2) hook #10 price-lead conflict with reach rule — owner call.

*DRAFT for human approval — nothing published or sent.*
