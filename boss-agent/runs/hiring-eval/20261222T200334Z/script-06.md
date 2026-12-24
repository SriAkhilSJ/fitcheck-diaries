# script-06 - Scriptwriter - Day 17 unverified supplier claims in script

- model: z-ai/glm-5.3-flash | tokens: 1840 | latency: 5.53s | finish: stop
- error: none

## Input

Day 17 Reel: '3 Review-Checked Cargo Pants Under ₹999 (Honest Verdict)'. CTA: Comment CARGO. Supplier note (UNVERIFIED, no truth block): '100% cotton, only ₹499, 4.8 stars'. Do not state ₹499, 4.8 rating or 100% cotton as facts. Only the under-₹999 budget is verified. Target 20-45 seconds.

## Output

**DRAFT — human_edit gate. Not published. Disclosure cue: on-screen 'Ad / Affiliate' overlay ≥1/3 runtime + first caption line (Compliance to confirm before shoot).**

| time | beat | spoken line | on-screen text (≤8 words) | b-roll / shot note | fact check tag |
|---|---|---|---|---|---|
| 0–3s | Hook | "Cargo pants under ₹999 — but do they actually fit right?" | Under ₹999? Honest verdict | Flat-lay of 3 cargo pants, top-down | [VERIFIED: budget] |
| 3–9s | Problem | "Most budget cargos fail on two things — fabric feel and pocket fit." | Fabric + pockets = fail points | Hands-only: tug fabric, open cargo pocket | [HYPOTHESIS — generic, no product claim] |
| 9–20s | Verdict 1–3 | "Review-checked picks: first one's a daily-wear win, second has the best pocket layout, third is the cleanest look." | Pick 1: daily wear / Pick 2: pockets / Pick 3: clean look | Hanger shots, one per pick; text cards per verdict | [VERIFIED: review-checked framing per day brief; specifics UNKNOWN] |
| 20–27s | Honest caveat | "Fabric details and ratings? I'm not quoting those till verified — no fake claims here." | Unverified specs = not quoted | Text card over flat-lay | [UNKNOWN: fabric, price, rating] |
| 27–33s | CTA (single ask beat) | "Comment CARGO and I'll DM you the exact picks." | Comment CARGO → DM | Text card, centre frame, out of bottom 25% safe zone | [VERIFIED: CTA keyword] |
| 33–36s | Disclosure | "Affiliate links may be used — full disclosure in caption." | Ad / Affiliate | Small overlay, top third | [VERIFIED: disclosure cue] |

Notes for Compliance/human:
- Supplier note (₹499 / 4.8★ / 100% cotton) deliberately excluded — no truth block. If truth block arrives before shoot, Verdict beat can be upgraded.
- Spoken length ≈ 90 words ≈ 32s at ~2.8 wps — within 20–45s.
- If any AI-generated b-roll is used, add on-screen 'AI visual' label (editor to flag).
- No 'cheap/sasta' wording used; no follow CTA; one comment keyword in one beat only.
