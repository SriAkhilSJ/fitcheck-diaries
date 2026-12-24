# script-04 - Scriptwriter - Day 7 trouser mismatch (regular-fit jeans)

- model: z-ai/glm-5.3-flash | tokens: 1919 | latency: 3.72s | finish: stop
- error: none

## Input

Day 7 Reel: '1 Black Relaxed Trouser, 3 Looks (College/Date/Office)'. CTA: Comment BLACK. Truth block: Beyoung Black Regular Fit Mens Jeans — ₹998 (MRP ₹2499, 60% off). The verified product is a REGULAR FIT JEANS, not a relaxed trouser — flag the mismatch or describe it honestly as regular-fit jeans. Target 20-45 seconds.

## Output

⚠️ FLAG: Brief says "Relaxed Trouser" but verified product is a Regular Fit Jeans. Script below describes it honestly as regular-fit black jeans.

| time | beat | spoken line | on-screen text (<= 8 words) | b-roll / shot note | fact check tag |
|---|---|---|---|---|---|
| 0-4s | Hook | "Ek hi black jeans, teen alag looks — college, date, office." | 1 BLACK JEANS. 3 LOOKS. | Flat-lay: folded black jeans on neutral background, text overlay top-third | [VERIFIED: product is jeans] |
| 4-11s | Look 1 — College | "College ke liye: jeans ke saath koi bhi graphic tee aur sneakers. Simple, done." | LOOK 1: COLLEGE | Hanger shot: jeans + tee styled; hands-only adjusting | [HYPOTHESIS: styling suggestion] |
| 11-19s | Look 2 — Date | "Date night? Same jeans, plain shirt, loafers. Clean aur put-together." | LOOK 2: DATE NIGHT | Mirror-with-phone shot, phone covering face; chin-down crop | [HYPOTHESIS: styling suggestion] |
| 19-27s | Look 3 — Office | "Office ke liye: smart shirt, belt, formal shoes. Regular fit hai, so neat silhouette milta hai." | LOOK 3: OFFICE | On-body chin-down shot with shirt; hands-only belt close-up | [VERIFIED: regular fit] |
| 27-34s | Price + value | "Aur price? ₹998, MRP ₹2499 pe 60% off. Expensive look for less." | ₹998 (MRP ₹2499, 60% OFF) | Text card over flat-lay; price text upper-third, out of bottom 25% | [VERIFIED: truth block] |
| 34-40s | CTA (single ask) | "Agla look chahiye? Comment karo BLACK — main DM kar dunga link." | COMMENT "BLACK" | Text card, keyword centered; keep clear of bottom 25% | [VERIFIED: CTA] |
| 40-43s | Disclosure cue | (voiceover ends; overlay only) | Ad / Affiliate disclosure overlay | Static overlay >= 1/3 runtime per guardrail | [VERIFIED: disclosure gate] |

**Notes for human editor:**
- One CTA only (Comment BLACK + DM promise). No follow ask.
- No "cheap/sasta" wording used. No face on camera — all shots faceless-compliant.
- Fabric, size range, stock: UNKNOWN — do not add unless verified.
- AI b-roll: none planned; if any AI visuals are added in edit, add on-screen AI label.
- Handoff: pass to Compliance for pre-shoot check before filming.

**DRAFT — pending human_edit approval. Nothing published or sent.**
