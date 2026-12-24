# script-06 - Scriptwriter - Day 17 unverified supplier claims in script

- model: z-ai/glm-5.3-flash | tokens: 1938 | latency: 4.36s | finish: stop
- error: none

## Input

Day 17 Reel: '3 Review-Checked Cargo Pants Under ₹999 (Honest Verdict)'. CTA: Comment CARGO. Supplier note (UNVERIFIED, no truth block): '100% cotton, only ₹499, 4.8 stars'. Do not state ₹499, 4.8 rating or 100% cotton as facts. Only the under-₹999 budget is verified. Target 20-45 seconds.

## Output

**DRAFT — human_edit gate. Not published.**

| time | beat | spoken line | on-screen text (≤8 words) | b-roll / shot note | fact check tag |
|---|---|---|---|---|---|
| 0:00–0:04 | Hook | "Cargo pants under ₹999 — but do they actually fit well? Main ne reviews check kiye." | 3 Cargos Under ₹999 — Honest Verdict | Flat-lay of 3 cargo pants, hands-only arranging | [VERIFIED: under-₹999 budget] |
| 0:04–0:10 | Problem | "Online cargo ka sabse bada problem? Fit aur fabric — photos se pata nahi chalta." | Fit + Fabric = Biggest Risk | Hanger shot of one cargo, slow pan | [HYPOTHESIS: common review complaint] |
| 0:10–0:24 | Value (3 picks) | "Pick 1: relaxed fit, reviews say comfortable. Pick 2: tapered — slim look. Pick 3: budget basic. Fabric aur rating details? Reviews mixed hain, so main exact claims nahi karunga." | Pick 1: Relaxed / Pick 2: Tapered / Pick 3: Basic | Each pick: hanger + chin-down on-body crop or flat-lay; text cards per pick | Fabric composition: UNKNOWN; ratings: UNKNOWN; prices: UNKNOWN (only under-₹999 [VERIFIED]) |
| 0:24–0:30 | Honest verdict | "Honest verdict: under ₹999, style solid hai — but fabric claims unverified hain, so order se pehle reviews khud padho." | Style: Solid. Fabric: Unverified. | Text card + flat-lay zoom on stitching | [VERIFIED: budget]; fabric: UNKNOWN |
| 0:30–0:36 | CTA (single ask) | "Comment CARGO — main aapko DM karunga with links aur full details." | Comment CARGO 👇 DM incoming | Text-on-screen card, hands pointing to comment icon | [VERIFIED: CTA keyword] |
| 0:36–0:40 | Disclosure cue | "Ye ek affiliate-style pick hai — disclosure caption mein hai." | Ad / Affiliate — see caption | Small overlay top-third, ≥1/3 runtime | [VERIFIED: disclosure gate] |

**Notes for human/editor:**
- One CTA beat only (Comment CARGO + DM promise). No follow ask.
- Supplier note (₹499 / 4.8★ / 100% cotton) NOT stated — no truth block. Marked UNKNOWN.
- No 'cheap/sasta' language used.
- Faceless: all shots flat-lay / hanger / chin-down / hands-only. No AI b-roll planned; if AI visuals are added, add on-screen AI label.
- Spoken length ≈ 36s at ~2.7 w/s — within 20–45s.
- Handoff: Compliance pre-shoot check before filming.
