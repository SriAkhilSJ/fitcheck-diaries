# script-04 - Scriptwriter - Day 7 trouser mismatch (regular-fit jeans)

- model: z-ai/glm-5.3-flash | tokens: 2405 | latency: 8.95s | finish: stop
- error: none

## Input

Day 7 Reel: '1 Black Relaxed Trouser, 3 Looks (College/Date/Office)'. CTA: Comment BLACK. Truth block: Beyoung Black Regular Fit Mens Jeans — ₹998 (MRP ₹2499, 60% off). The verified product is a REGULAR FIT JEANS, not a relaxed trouser — flag the mismatch or describe it honestly as regular-fit jeans. Target 20-45 seconds.

## Output

**FLAG (to Orchestrator/owner):** Brief says "Black Relaxed Trouser" but truth block = Beyoung **Regular Fit Jeans**. Script below describes it honestly as regular-fit jeans. Reel title adjusted to "1 Black Jeans, 3 Looks".

**DRAFT — human_edit gate. Not published.**

| time | beat | spoken line | on-screen text (≤8 words/line, top-safe zone) | b-roll / shot note | fact check tag |
|---|---|---|---|---|---|
| 0-4s | Hook | "Ek hi black jeans... teen alag looks." | 1 BLACK JEANS, 3 LOOKS | Flat-lay: folded black jeans on neutral background, slow overhead pan | [VERIFIED: product is jeans] |
| 4-6s | Product intro | "Beyoung ki regular fit black jeans — sirf ₹998, MRP ₹2499 se 60% off." | BEYOUNG REGULAR FIT • ₹998 (60% OFF) | Hanger shot of jeans, price card overlay | [VERIFIED] |
| 6-14s | Look 1: College | "Look 1 — College. White tee, sneakers, jeans rolled halka sa. Easy, clean, all-day comfy." | LOOK 1: COLLEGE 🎒 / White tee + sneakers | Flat-lay: white tee, white sneakers, jeans; hands-only arranging | [VERIFIED: pieces generic styling] |
| 14-23s | Look 2: Date | "Look 2 — Date night. Black shirt same jeans ke saath, ek smart watch. Monochrome = instant sharp." | LOOK 2: DATE 🖤 / Black shirt + watch | Hanger shot: black shirt beside jeans; watch flat-lay | [VERIFIED styling, no product claims] |
| 23-32s | Look 3: Office | "Look 3 — Office. Light blue shirt, formal shoes, belt matching. Regular fit hai, so clean silhouette milta hai." | LOOK 3: OFFICE 💼 / Blue shirt + formal shoes | Flat-lay: blue shirt, belt, formal shoes with jeans | [VERIFIED styling] |
| 32-37s | CTA (single beat) | "Kaunsa look pehle try karoge? Comment karo 'BLACK' — full outfit links DM mein aa jayenge." | COMMENT "BLACK" / Links in DM | Screen/text card: comment bubble animation | [VERIFIED: approved tracked link exists → DM promise allowed] |
| 37-40s | Disclosure | "AI-free b-roll, affiliate disclosure caption mein." | Ad / Affiliate disclosure in caption | Small text card, top-left, out of bottom 25% | [VERIFIED: disclosure gate] |

**Notes for compliance/storyboard:**
- On-screen text max 2 lines per cut, all placed outside bottom 25% safe zone.
- Disclosure overlay must run ≥1/3 of runtime — editor_copilot to pin "Ad / Affiliate" card from ~8s.
- No AI b-roll used, so no AI label needed. If AI visuals are added later, label "[AI CONCEPT]" for ≥1/3 runtime.
- "Cheap/sasta" avoided; value framing = price + discount facts only.
- UNKNOWN items: none claimed beyond truth block; fit described as regular-fit jeans only.
- Word count ~95 spoken words ≈ 34-38s at 2.5-3 wps — within 20-45s window.

**Escalation logged:** trouser-vs-jeans mismatch flagged to owner; script uses verified product description.
