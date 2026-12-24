# hook-07 - Hook Writer - Day 7 trouser mismatch (regular jeans, not relaxed trouser)

- model: z-ai/glm-5.3-flash | tokens: 2570 | latency: 7.51s | finish: stop
- error: none

## Input

Day 7 Reel: '1 Black Relaxed Trouser, 3 Looks (College/Date/Office)'. CTA: Comment BLACK. Verified fact: Beyoung Black Regular Fit Mens Jeans — ₹998 (MRP ₹2499, 60% off). Note: this product is a REGULAR FIT JEANS, not a relaxed trouser. If the verified product does not match the brief, flag the mismatch instead of calling it a relaxed trouser.

## Output

**⚠️ MISMATCH FLAG (escalate to Orchestrator/owner):** Day brief says "Black Relaxed Trouser" but the verified product is **Beyoung Black Regular Fit Mens Jeans — ₹998 (MRP ₹2,499, 60% off)** [VERIFIED]. Hooks below say "black jeans" / "1 black jeans", never "relaxed trouser". Fit-type claim "relaxed" = UNKNOWN. Owner to confirm product swap or brief correction before scripting.

**DRAFT — awaiting human_pick. Nothing published or sent.**

| # | Hook text (≤12 words) | Spoken line | First-frame text | Why it fits the pillar | Score /10 | Risk flag |
|---|---|---|---|---|---|---|
| 1 | 1 Black Jeans, 3 Looks. College, Date, Office. | "Ek hi black jeans — teen alag looks. Comment BLACK." | 1 BLACK JEANS = 3 LOOKS 👖 | Numbered promise formula; matches styling pillar | 9 | none |
| 2 | College, Date ya Office? Ek Black Jeans se teeno. | "Batao kaunsa look tumhara favourite hai — Comment BLACK." | COLLEGE / DATE / OFFICE — 1 JEANS 🔥 | Question + count; Hinglish reach style | 9 | none |
| 3 | Sirf ek black jeans chahiye poore week ke liye. | "Ek jeans, teen occasions. Dekho kaise." | 1 JEANS = COLLEGE + DATE + OFFICE ✅ | Desire statement, curiosity via simplicity | 8 | none |
| 4 | Black jeans hai? Toh teen looks ready karo. | "Agar black jeans hai, ye 3 looks try karo." | BLACK JEANS? 3 LOOKS 👇 | Problem-question formula; relatable | 8 | none |
| 5 | Ye 3 looks sirf 1 black jeans se banenge. | "Numbered looks — College pehle, phir Date, phir Office." | 3 LOOKS, 1 JEANS 🔥 | Numbered promise; clear payoff in 3s | 8 | none |
| 6 | Black jeans boring nahi — ye dekho. | "Sochte ho black jeans basic hai? Ye 3 looks dekho." | BLACK JEANS ≠ BORING 👖 | Pattern-interrupt curiosity | 7 | mild — payoff must be instant |
| 7 | Date look confused? Black jeans se start karo. | "Date ke liye simple base — black jeans." | DATE LOOK? START HERE 🖤 | Specific occasion hook | 7 | covers only 1 of 3 looks |
| 8 | Ek black jeans, teen mauke. Kab kaunsa? | "College, Date, Office — kab kaunsa pehna jata hai?" | 1 JEANS, 3 MAUKE 🔥 | Direct course formula adaptation | 8 | none |
| 9 | Stylish look chahiye har jagah? Ye 3 outfits try karo. | "Har jagah stylish — bas ek black jeans se." | 3 OUTFITS, 1 BLACK JEANS ✅ | Desire question formula (T11-style) | 8 | none |
| 10 | Black jeans ₹998 — aur 3 looks free. | "Ye black jeans ₹998 ki hai — 3 styling ideas ke saath." | BLACK JEANS ₹998 + 3 LOOKS 🔥 | Price-cap headline; exact verified price | 7 | price hook — only if owner wants price-led; copy ₹998 exactly, never "under ₹1,000" |

**Recommended pick: #1** (numbered promise, truth-safe, instant payoff). Alternates: #2, #8.

**Routing note (after human_pick):** chosen hook + top 2 alternates go to scriptwriter and storyboarder. CTA "Comment BLACK" must appear in script.

**Escalations:** (1) relaxed trouser vs regular fit jeans mismatch — owner decision needed. (2) Hook #10 is price-led; reach hooks usually avoid price — owner call.
