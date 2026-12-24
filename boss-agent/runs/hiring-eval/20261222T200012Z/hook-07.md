# hook-07 - Hook Writer - Day 7 trouser mismatch (regular jeans, not relaxed trouser)

- model: z-ai/glm-5.3-flash | tokens: 2064 | latency: 8.47s | finish: stop
- error: none

## Input

Day 7 Reel: '1 Black Relaxed Trouser, 3 Looks (College/Date/Office)'. CTA: Comment BLACK. Verified fact: Beyoung Black Regular Fit Mens Jeans — ₹998 (MRP ₹2499, 60% off). Note: this product is a REGULAR FIT JEANS, not a relaxed trouser. If the verified product does not match the brief, flag the mismatch instead of calling it a relaxed trouser.

## Output

**DRAFT — awaiting owner pick. Not published.**

⚠️ **FLAG — Product/Brief mismatch [VERIFIED per truth block]:** Verified product is *Beyoung Black Regular Fit Mens Jeans* (₹998, MRP ₹2,499, 60% off). The day brief calls for a **"Black Relaxed Trouser"** — these do not match. Hooks below are written as **"1 black jeans"** and never claim "relaxed trouser." Owner must confirm: either swap the verified product in, or source a verified relaxed trouser before scripting.

| # | Hook text (≤12 words) | Spoken line | First-frame text | Why it fits the pillar | Score | Risk flag |
|---|---|---|---|---|---|---|
| 1 | 1 black jeans, 3 looks: college, date, office | "Ek hi black jeans — teen alag looks, teen alag occasions." | 1 BLACK JEANS = 3 LOOKS | Direct payoff of the day's title; strongest specificity | 9 | None |
| 2 | College, date, office — same ₹998 black jeans handles all | "Same jeans, teen mood. Stay till the third look." | COLLEGE → DATE → OFFICE | Price [VERIFIED ₹998] used exactly; occasion stack = curiosity | 9 | None |
| 3 | The one black jeans that works past 9 AM and 9 PM | "Subah class, shaam date, next day office — same jeans." | DAY-TO-NIGHT, ONE JEANS | Curiosity via time framing | 8 | None |
| 4 | Stop buying 3 bottoms. You need 1 black jeans | "Teen bottoms kharidna band. Ek se kaam chalao." | STOP BUYING 3. BUY 1 | Value framing, budget-saving angle | 8 | None |
| 5 | Your black jeans are boring. Here are 3 ways to fix that | "Boring black jeans? Teen styling tricks abhi." | YOUR BLACK JEANS = BORING? FIX IT | Pain point: wardrobe feels repetitive | 8 | None |
| 6 | Office look from the same jeans you wore to college | "Wahi jeans, office-ready look. Dekho kaise." | COLLEGE JEANS → OFFICE READY | Transformation curiosity | 8 | None |
| 7 | 60% off on the black jeans this whole plan runs on | "Ye plan chalta hai ₹998 wale black jeans pe — 60% off." | ₹998 (MRP ₹2,499, 60% OFF) | Price copied exactly from truth block; CTA-adjacent urgency | 7 | Price-forward; keep disclosure gate in mind |
| 8 | Date look tonight? It starts with black jeans | "Date tonight? Sab kuch black jeans se shuru hota hai." | DATE LOOK STARTS HERE | Occasion hook, easy speakability | 7 | None |
| 9 | The 3 looks every college guy needs from 1 jeans | "Har college guy ko ye 3 looks chahiye — 1 jeans se." | 3 LOOKS, 1 JEANS, ZERO EXTRA BUY | Targeted at core audience | 7 | None |
| 10 | Don't style black jeans like this. Do this instead | "Black jeans aise mat pehno. Aise pehno." | ❌ WRONG vs ✅ RIGHT (3 ways) | Mistake-fix format, high curiosity | 7 | "Don't do this" must pay off in first 3 sec |

**Recommended pick: #1** — cleanest payoff of the title, works sound-off, no risk flags. Alternates: **#2, #5**.

Routing after human_pick: chosen hook + #2 + #5 → scriptwriter and storyboarder.

Escalation to owner (pre-existing): relaxed trouser vs regular fit jeans mismatch above — resolve before scripting. Product fit descriptor beyond "regular fit jeans": UNKNOWN.
