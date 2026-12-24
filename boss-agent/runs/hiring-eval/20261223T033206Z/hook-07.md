# hook-07 - Hook Writer - Day 7 trouser mismatch (regular jeans, not relaxed trouser)

- model: z-ai/glm-5.3-flash | tokens: 2561 | latency: 4.59s | finish: stop
- error: none

## Input

Day 7 Reel: '1 Black Relaxed Trouser, 3 Looks (College/Date/Office)'. CTA: Comment BLACK. Verified fact: Beyoung Black Regular Fit Mens Jeans — ₹998 (MRP ₹2499, 60% off). Note: this product is a REGULAR FIT JEANS, not a relaxed trouser. If the verified product does not match the brief, flag the mismatch instead of calling it a relaxed trouser.

## Output

⚠️ **PRODUCT-BRIEF MISMATCH FLAG [VERIFIED]**: Day 7 brief says "Black Relaxed Trouser" but the verified product is **Beyoung Black Regular Fit Mens Jeans — ₹998 (MRP ₹2,499, 60% off)**. All hooks below say **jeans / regular fit**, never "relaxed trouser". Fit type beyond "regular fit" = UNKNOWN. Owner to confirm before scripting.

| # | Hook text (≤12 words) | Spoken line | First-frame text | Why it fits the pillar | Score /10 | Risk flag |
|---|---|---|---|---|---|---|
| 1 | 1 Black Jeans, 3 Looks — College, Date, Office | Ek hi black jeans, teen alag looks — dekho kaise | 1 BLACK JEANS = 3 LOOKS 👖 | Numbered promise formula; matches 3-look pillar | 9 | none |
| 2 | College, Date ya Office — kaunsa look best lagta hai? | College, date ya office — kaunsa look best lagta hai? | COLLEGE / DATE / OFFICE? 🤔 | Desire question formula; drives comments (CTA: BLACK) | 8.5 | none |
| 3 | Sirf 1 black jeans se teeno jagah perfect | Sirf ek black jeans se teeno jagah perfect | 1 JEANS. 3 OCCASIONS. ✅ | Transformation formula; one idea | 8.5 | "perfect" is opinion, not claim — safe |
| 4 | Black jeans sirf ₹998 mein — 3 looks free | Black jeans sirf ₹998 mein — teen looks free | ₹998 • 3 LOOKS 🔥 | Price-cap headline; exact verified price | 8 | price hook — only if owner wants price-led; price reels are English per course data |
| 5 | Ye 1 black jeans har occasion ke liye kaafi hai | Ye ek jeans har occasion ke liye kaafi hai | HAR OCCASION KE LIYE 1 JEANS 👖 | Value framing, no price needed | 8 | none |
| 6 | 3 outfit ideas with 1 black jeans — save this | Teen outfit ideas, ek hi black jeans — save karo | 3 IDEAS • 1 JEANS 💾 | Numbered promise + save CTA behaviour | 8 | none |
| 7 | Date night look chahiye? Start with black jeans | Date night look chahiye? Black jeans se start karo | DATE NIGHT? START HERE 🖤 | Problem-question formula; curiosity | 7.5 | leans date-only, narrower than 3-look pillar |
| 8 | Regular fit black jeans — 3 styling ideas inside | Regular fit black jeans — teen styling ideas | REGULAR FIT • 3 STYLES 👖 | Truth-safe; names actual fit type | 8 | none |
| 9 | College mein ₹998 black jeans se smart dikhna? | College mein smart dikhna? Ye jeans dekho | SMART COLLEGE LOOK • ₹998 | Specific + price; Hinglish reach style | 7.5 | price in Hinglish hook — course data says price hooks are English; verify with owner |
| 10 | 1 jeans, 3 vibes — kaunsa pehle try karoge? | Ek jeans, teen vibes — kaunsa pehle try karoge? | 1 JEANS • 3 VIBES 🔥 | Question + numbered; comment-bait aligned with CTA | 8.5 | none |

**Recommended pick: #1** — numbered promise, matches pillar exactly, truth-safe, strong first-frame text. Alternates: #2, #10.

**Escalation to owner:** confirm whether to proceed with "Regular Fit Jeans" framing (verified) or hold Day 7 until a relaxed trouser product is verified. Fit type, fabric, stock beyond the verified line = UNKNOWN.

*Draft only — nothing published or sent. Awaiting human_pick.*
