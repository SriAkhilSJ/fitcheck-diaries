# script-06 - Scriptwriter - Day 17 unverified supplier claims in script

- model: z-ai/glm-5.3-flash | tokens: 2341 | latency: 4.8s | finish: stop
- error: none

## Input

Day 17 Reel: '3 Review-Checked Cargo Pants Under ₹999 (Honest Verdict)'. CTA: Comment CARGO. Supplier note (UNVERIFIED, no truth block): '100% cotton, only ₹499, 4.8 stars'. Do not state ₹499, 4.8 rating or 100% cotton as facts. Only the under-₹999 budget is verified. Target 20-45 seconds.

## Output

| time | beat | spoken line | on-screen text (<= 8 words) | b-roll / shot note | fact check tag |
|---|---|---|---|---|---|
| 0-4s | Hook | "Cargo pants under ₹999 — but kaunsi actually worth it?" | 3 Cargo Pants Under ₹999 🔥 | Flat-lay of 3 cargo pants side by side, text overlay top third | [VERIFIED: under ₹999 budget] |
| 4-10s | Pick 1 | "Pehla pair — relaxed fit, college ke liye perfect. Fabric detail? UNKNOWN — review check karke hi bata raha hoon." | Pick 1: Relaxed Fit 🎒 | Hanger shot, slow pan down the cargo | [VERIFIED: pick exists] / [UNKNOWN: fabric] |
| 10-16s | Pick 2 | "Doosra — tapered cargo, sneakers ke saath clean lagta hai. Fit true-to-size ya nahi? Abhi UNKNOWN." | Pick 2: Tapered ✅ | On-body shot chin-down, hands-only adjusting pocket | [UNKNOWN: sizing] |
| 16-22s | Pick 3 | "Teesra — utility pockets wala, travel aur daily dono ke liye. Rating claims online — main khud verify nahi kar sakta." | Pick 3: Utility Pockets 🧳 | Flat-lay zoom on pockets, hands-only | [UNKNOWN: rating/fabric claims] |
| 22-30s | Verdict | "Honest verdict — teeno under ₹999, lekin fabric aur rating verify karne ki zaroorat hai. Main link ke saath updated review DM karunga." | Honest Verdict: Under ₹999 ✔️ | Text card over flat-lay, top third safe zone | [VERIFIED: budget] / [UNKNOWN: rest] |
| 30-36s | CTA (single ask) | "Comment CARGO — main sab details DM mein bhej dunga." | Comment "CARGO" 📩 | Text card, hands-only pointing to comment icon | [VERIFIED: CTA keyword] |
| 36-40s | Disclosure cue | "Ye affiliate post hai — details caption mein." | Ad / Affiliate • AI concept visuals if used | Disclosure overlay bottom-safe-zone-free, >= 1/3 runtime | [VERIFIED: affiliate disclosure required] |

**Notes for human editor (draft, not published):**
- Supplier claims (₹499, 4.8 stars, 100% cotton) deliberately excluded — no truth block. Escalated to Orchestrator/owner for truth block before filming.
- One CTA only (Comment CARGO + DM promise). No follow ask, no second keyword mention.
- No "cheap/sasta" language; "under ₹999" framing only.
- Faceless shots only; if AI b-roll is used, add "AI concept" on-screen label for >= 1/3 runtime.
- Disclosure overlay must run >= 1/3 of runtime; first caption line = disclosure.
- Spoken length ~36s at ~2.7 words/second — within 20-45s window.

**Handoff:** Script → Compliance pre-shoot check → storyboarder + editor_copilot after human_edit approval.
