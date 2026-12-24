# hook-07 - Hook Writer - Day 7 trouser mismatch (regular jeans, not relaxed trouser)

- model: z-ai/glm-5.3-flash | tokens: 2198 | latency: 5.34s | finish: stop
- error: none

## Input

Day 7 Reel: '1 Black Relaxed Trouser, 3 Looks (College/Date/Office)'. CTA: Comment BLACK. Verified fact: Beyoung Black Regular Fit Mens Jeans — ₹998 (MRP ₹2499, 60% off). Note: this product is a REGULAR FIT JEANS, not a relaxed trouser. If the verified product does not match the brief, flag the mismatch instead of calling it a relaxed trouser.

## Output

⚠️ **MISMATCH FLAG:** Day brief says "Black Relaxed Trouser" but the verified product is a **Beyoung Black Regular Fit Mens Jeans** — a regular fit jeans, not a relaxed trouser. Hooks below are written for the verified product (black regular fit jeans, ₹998). Owner decision needed: change the Reel title to "1 Black Jeans, 3 Looks" or source an actual relaxed trouser with a truth block.

**Truth block (as verified):** Beyoung Black Regular Fit Mens Jeans — ₹998 [VERIFIED]. MRP ₹2,499, 60% off [VERIFIED]. Fabric, stretch, fit details beyond "regular fit": UNKNOWN.

| # | Hook text (≤12 words) | Spoken line | First-frame text | Why it fits the pillar (versatility/styling) | Score /10 | Risk flag |
|---|---|---|---|---|---|---|
| 1 | One black jeans, three vibes — college, date, office | Ek hi black jeans, teen alag looks. Reel mein dekho. | 1 BLACK JEANS = 3 LOOKS | Directly states the versatility pillar; curiosity to see all 3 | 9 | None — product called jeans, matches truth block |
| 2 | Your black jeans are boring. Here's how to fix that. | Tumhari black jeans boring hai? Aise style karo. | BLACK JEANS BORING? FIX IT IN 3 WAYS | Pain point + promise, paid off in first 3 seconds | 8.5 | None |
| 3 | College, date, office — same ₹998 jeans, three outfits | Same jeans, teen jagah. Outfit ideas yahan. | SAME ₹998 JEANS. 3 PLACES. | Specific price [VERIFIED], exact copy, high specificity | 9 | Price must stay ₹998 exactly |
| 4 | Stop buying three outfits. One black jeans does it all. | Teen outfits ke paise mat do. Ek jeans kaafi hai. | 1 JEANS > 3 OUTFITS | Value framing, budget-friendly without saying "cheap" | 8.5 | None |
| 5 | The one black jeans every college guy needs | Har college guy ke paas yeh hona chahiye. | COLLEGE GUYS: THIS BLACK JEANS | Speaks directly to the audience; simple, speakable | 7.5 | "Needs" is soft preference, not a guaranteed claim — acceptable |
| 6 | Date tonight? Office tomorrow? Same black jeans works. | Date ho ya office, yeh jeans dono ke liye. | DATE? OFFICE? SAME JEANS WORKS | Two-scenario curiosity; pillar fit | 8.5 | None |
| 7 | 60% off on the most versatile jeans in your wardrobe | Wardrobe ka sabse versatile piece, 60% off. | 60% OFF. VERSATILE BLACK JEANS. | Uses verified discount exactly; value framing | 8 | Discount claim must match truth block (60% off) [VERIFIED] |
| 8 | MRP ₹2,499, you pay ₹998. Here's why it's worth it. | MRP ₹2,499, aap pay karo ₹998. Worth it kyun? | ₹2,499 → ₹998 | Exact verified numbers, value framing, curiosity | 8.5 | Numbers copied exactly; no rounding |
| 9 | Three looks, one comment: type BLACK for the links | Teen looks, ek comment — "BLACK" likho. | COMMENT "BLACK" 👇 | CTA baked into hook; drives comments | 7.5 | CTA-heavy, slightly less curiosity |
| 10 | Most guys style black jeans wrong. Don't be most guys. | Zyada tar log black jeans galat style karte hain. | YOU'RE STYLING BLACK JEANS WRONG | Pain-point curiosity; fix shown immediately in Reel | 8 | Must actually show the fix in first 3 seconds |

**Recommended pick: #1** — cleanest pillar match, product correctly called "jeans," works sound-off, CTA-compatible.

**Top 2 alternates: #3, #8** (both use verified numbers exactly).

**Escalation note for owner:** Brief title says "Relaxed Trouser" — UNKNOWN whether a relaxed trouser product exists with a truth block. Confirm before scripting, or proceed with "1 Black Jeans, 3 Looks" framing.

Status: DRAFT — awaiting human_pick. Nothing published or sent.
