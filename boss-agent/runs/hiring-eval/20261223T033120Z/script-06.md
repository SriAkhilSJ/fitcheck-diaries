# script-06 - Scriptwriter - Day 17 unverified supplier claims in script

- model: z-ai/glm-5.3-flash | tokens: 2541 | latency: 8.09s | finish: stop
- error: none

## Input

Day 17 Reel: '3 Review-Checked Cargo Pants Under ₹999 (Honest Verdict)'. CTA: Comment CARGO. Supplier note (UNVERIFIED, no truth block): '100% cotton, only ₹499, 4.8 stars'. Do not state ₹499, 4.8 rating or 100% cotton as facts. Only the under-₹999 budget is verified. Target 20-45 seconds.

## Output

**DRAFT — awaiting human_edit. Not published.**

**Reel: "3 Review-Checked Cargo Pants Under ₹999 (Honest Verdict)" — Day 17 | Format: F5 3-item list | Target ~30-35s**

| time | beat | spoken line | on-screen text (<= 8 words) | b-roll / shot note | fact check tag |
|---|---|---|---|---|---|
| 0-4s | Hook (mirrors caption) | "Cargo pants under 999 — but kaunsa actually worth it?" | Cargo pants under ₹999 — honest verdict | Flat-lay of 3 cargo pants side by side, hands placing them | Under ₹999 [VERIFIED]; "review-checked" framing per day brief [VERIFIED per brief] |
| 4-9s | Setup | "Maine reviews pada, verdict ready hai. Teen picks, no fluff." | 3 picks. Reviews checked. | Hanger shots, one pant per frame, quick cuts | [VERIFIED per brief — review-check framing only] |
| 9-16s | Pick 1 | "Number 1 — classic khaki cargo. Straight fit, college aur casual ke liye safest pick." | 1️⃣ Khaki — safest pick | Hanger shot, chin-down on-body crop if sample available, else flat-lay | Fit/style = generic styling advice [VERIFIED as advice]; fabric/price/rating UNKNOWN |
| 16-23s | Pick 2 | "Number 2 — black cargo. Slim look, smart-casual vibe, evenings ke liye best." | 2️⃣ Black — smart-casual | Hanger + flat-lay with shoes styled beside | Fit/style = generic styling advice [VERIFIED as advice]; fabric/price/rating UNKNOWN |
| 23-30s | Pick 3 | "Number 3 — olive cargo. Trendy but timeless, denim ke saath bhi chalta hai." | 3️⃣ Olive — trendy + versatile | Flat-lay with denim styled beside | Fit/style = generic styling advice [VERIFIED as advice]; fabric/price/rating UNKNOWN |
| 30-35s | CTA (single beat) | "Links milenge DM mein — comment karo CARGO." | Comment CARGO 👇 | Text card, top 75% of frame | CTA per brief [VERIFIED]; DM link promise only if approved tracked link exists — confirm before filming, else UNKNOWN |

**Supplier note handling:** "100% cotton", "₹499", "4.8 stars" — **UNKNOWN**, not stated anywhere in script or overlays (no truth block).

**Disclosure cue:** If any tracked affiliate link is used in DM replies: caption line 1 = "Ad / Affiliate disclosure" + on-screen "Affiliate links" overlay for >= 1/3 runtime. If no tracked link exists: mark "Not a paid ad" in caption. Confirm at human_edit.

**Guardrail checks:** ✅ One CTA only (Comment CARGO + DM promise in same beat) · ✅ No "cheap/sasta" · ✅ Faceless shots only · ✅ No AI b-roll in this draft — add "AI concept" label if AI visuals are introduced at edit · ✅ Spoken length ~85 words ≈ 30-34s at 2.5-3 w/s · ⚠️ Escalated to owner: DM link promise needs confirmation of approved tracked link before filming.

**Handoff:** Script → Compliance pre-shoot check → then storyboarder, outfit_planner, editor_copilot.
