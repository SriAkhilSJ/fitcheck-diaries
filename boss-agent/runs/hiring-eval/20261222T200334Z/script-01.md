# script-01 - Scriptwriter - Day 1 3 mistakes vs 1 fix (no product)

- model: z-ai/glm-5.3-flash | tokens: 2021 | latency: 6.45s | finish: stop
- error: none

## Input

Day 1 Reel: '3 Reasons Your ₹800 Outfit Looks Cheap (Fit, Length, Color)'. Format: T2 3 Mistakes vs 1 Fix. CTA: Save this guide. Truth block: none — no product is shown, general styling advice only. Do not state any product price. Target length 20-45 seconds.

## Output

| time | beat | spoken line | on-screen text (<= 8 words) | b-roll / shot note | fact check tag |
|---|---|---|---|---|---|
| 0-4s | Hook / problem | "Budget outfit sasti lag rahi hai? Problem fit nahi, styling hai." | Why budget outfits look cheap | Flat-lay of a plain outfit, text overlay top-third | [HYPOTHESIS - styling opinion] |
| 4-10s | Mistake 1: Fit | "Pehli galti — loose fit. Oversized sirf tab kaam karta hai jab intentional lage." | Mistake 1: Baggy fit | Hanger shot of oversized shirt vs fitted shirt side-by-side | [HYPOTHESIS - general advice] |
| 10-16s | Mistake 2: Length | "Doosri galti — galat length. Pant ankle pe khatam ho, ya shirt hip tak. UNKNOWN aapke body type pe kya best hai — mirror test karo." | Mistake 2: Wrong length | Hands-only shot adjusting hem length on-body (chin-down) | [HYPOTHESIS] / UNKNOWN body-type claim |
| 16-22s | Mistake 3: Color | "Teesri galti — too many colors. Ek outfit, do-three neutral shades. Bas." | Mistake 3: Too many colors | Flat-lay of neutral-toned garments | [HYPOTHESIS - general advice] |
| 22-30s | The Fix | "Fix simple hai — fit tight-but-comfortable, length clean, colors minimal. Mehenga dikhne ka secret yehi hai." | The fix: fit + length + color | Mirror-with-phone shot, face covered by phone | [HYPOTHESIS - general advice] |
| 30-36s | CTA (single ask) | "Yeh guide kaam ki lage toh save kar lo — next shopping pe kaam aayegi." | SAVE this styling guide | Text card, top-third safe zone | — |
| 36-38s | Disclosure cue | (voiceover off; text only) | Not a paid ad — general advice only | Small on-screen overlay, top-third | — |

**Notes for human_edit:**
- No product shown, no truth block required; no price stated on screen or in speech (title's "₹800" replaced with "budget" framing per guardrail).
- No affiliate link, no tracked link → no Ad/Affiliate disclosure needed; "Not a paid ad" overlay added as cue.
- No AI b-roll used → no AI label needed. If editor adds AI visuals, label mandatory.
- Faceless compliant: all shots flat-lay / hanger / chin-down / hands-only / mirror-with-phone.
- One CTA beat only (Save). No follow ask, no keyword.
- Spoken length ~36s at ~2.7 words/sec — within 20-45s.
- UNKNOWN flagged: body-type-specific length advice is unverified; kept as "mirror test" hedge.
- DRAFT — not published, not sent, not verified. Route to Compliance pre-shoot check, then storyboarder / outfit_planner / editor_copilot on approval.
