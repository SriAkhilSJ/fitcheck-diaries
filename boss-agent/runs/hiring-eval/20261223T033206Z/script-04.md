# script-04 - Scriptwriter - Day 7 trouser mismatch (regular-fit jeans)

- model: z-ai/glm-5.3-flash | tokens: 2320 | latency: 7.11s | finish: stop
- error: none

## Input

Day 7 Reel: '1 Black Relaxed Trouser, 3 Looks (College/Date/Office)'. CTA: Comment BLACK. Truth block: Beyoung Black Regular Fit Mens Jeans — ₹998 (MRP ₹2499, 60% off). The verified product is a REGULAR FIT JEANS, not a relaxed trouser — flag the mismatch or describe it honestly as regular-fit jeans. Target 20-45 seconds.

## Output

⚠️ MISMATCH FLAG (escalate to Orchestrator/owner): Brief says "Black Relaxed Trouser" but verified truth block = Beyoung Black REGULAR FIT Mens Jeans. Script below describes it honestly as regular-fit black jeans. Recommend renaming the Reel concept to "1 Black Jeans, 3 Looks" or sourcing a relaxed-trouser truth block.

| time | beat | spoken line | on-screen text (<= 8 words) | b-roll / shot note | fact check tag |
|---|---|---|---|---|---|
| 0-4s | Hook (mirrors caption) | "Ek black jeans, teen looks — college, date, office." | 1 BLACK JEANS = 3 LOOKS 🔥 | Flat-lay: folded black jeans on plain background | [VERIFIED: product] |
| 4-8s | Product intro | "Yeh Beyoung ki black regular-fit jeans hai — sirf ₹998, MRP ₹2499 se 60% off." | Beyoung Regular Fit • ₹998 (60% off) | Hanger shot of jeans, price tag overlay | [VERIFIED: price, discount, fit] |
| 8-15s | Look 1: College | "College look — white tee ke saath, sneakers ke saath simple aur clean." | LOOK 1: COLLEGE 🎒 White tee + sneakers | Flat-lay: jeans + white tee + white sneakers | [HYPOTHESIS: styling, no product claims] |
| 15-22s | Look 2: Date | "Date night? Black shirt tuck karo, loafers add karo — instant upgrade." | LOOK 2: DATE 🖤 Black shirt + loafers | Hanger shot: black shirt above jeans | [HYPOTHESIS: styling] |
| 22-29s | Look 3: Office | "Office ke liye — light blue shirt, belt, formal shoes. Regular fit comfortable rehta hai." | LOOK 3: OFFICE 💼 Blue shirt + belt | Chin-down on-body or mirror-with-phone shot | [HYPOTHESIS: styling; comfort = fit claim, keep generic] |
| 29-35s | CTA (single beat) | "Apna favourite look comment karo — 'BLACK' likho, link DM mein milega." | Comment "BLACK" 👇 Link in DM | Text card, top-safe zone (bottom 25% clear) | [VERIFIED: tracked link exists — confirm before publish] |
| 35-38s | Disclosure cue | (voiceover none) | Ad / Affiliate disclosure overlay | Overlay stays on-screen >= 1/3 runtime | [VERIFIED: affiliate link] |

- Disclosure: "Ad / Affiliate" overlay on-screen from 0s for >= 1/3 of runtime + first caption line (owner to add in caption).
- No AI b-roll used → no AI label needed. No face on camera; all shots faceless-compliant.
- One CTA only ("Comment BLACK" + DM link promise). No follow ask.
- No "cheap/sasta" language used.
- UNKNOWN items: fabric details, stock status, size range — not claimed.
- DRAFT for human approval (human_edit gate). Handoff: Compliance pre-shoot check before filming.
