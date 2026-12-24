# India-domain tutorials — Hire-a-Human check (men's clothing, India)

**Date:** 2026-12-23 IST · **Question:** do Indian men's-clothing creators teach the same skills our agents are supposed to have? · **Method:** YouTube search for India menswear tutorials, 8 transcripts pulled with the video-extract MCP, compared with the agent skill cards in `boss-agent/agents/`.

**Honest limits**
- 5 of 8 transcripts are auto-transcribed Hindi; keyword checks used Hindi terms and the quotes below are ASR text (minor mis-hearings like "Mntra"/"Hander" are normal).
- 1 video (#7) is an English fashion-Instagram growth video whose speaker appears non-Indian — kept as a global reference, marked **not India-specific**.
- Match % is an [ESTIMATE] from what the transcript actually teaches vs the agent's job. In every case the tutorial covers the **human craft**; our truth/verification/disclosure rules are the extra layer.
- All view/earning numbers mentioned by creators are **their claims, not verified facts** — never reuse them.

---

## Results

| # | Tutorial (transcript checked) | Lang · Len | What the Indian human actually does | FitCheck agent(s) | Match | What we should add (now added to prompt) |
|---|---|---|---|---|---|---|
| 1 | [Indian Men Full FASHION Guide — color, height & body type](https://www.youtube.com/watch?v=wLnfUdhPNYo) | hi · 13:44 | Shirt looks great on the model, bad on you = colour/skin-tone + body-type mismatch; colour season; height-illusion via fit/layers; shoulder-to-waist proportion (e.g. 32" jeans → ~50-52" shoulder width); layering (vest + overshirt, scarf) | **Outfit Planner**, Hook Writer | ~90% | India styling rules: skin-tone colour matching, height-illusion tricks (monochrome, hem/sleeve length), shoulder-to-waist proportion — framed as garment cut/colour, never body criticism |
| 2 | [50 Best Outfits Under ₹1000 — Shirts, Jeans, Shoes Under ₹500 (Myntra)](https://www.youtube.com/watch?v=ENF9Bn3RK3g) | hi · 9:07 | Full outfits under a hard ₹1,000 ceiling incl. a white Campus sneaker under ₹500; PU upper, EVA sole; builds looks piece-by-piece — exactly the "price-cap shock anchor" our competitor research found | **Outfit Planner**, Product Sourcer | ~90% | None needed — validates our T1 "Price vs Look" pillar and total-cost combos (e.g. owned shoes + verified tee + jeans) |
| 3 | [11 Best Budget T-Shirts on Myntra Under ₹700! \| Myntra Haul 2026](https://www.youtube.com/watch?v=uKywetxnpiY) | hi · 6:57 | 11 tees around ₹700-750: fabric feel, DTF print quality ("fabric feel is good, DTF print could be better"), actual fit criticism ("medium size still doesn't fit properly"), big chest branding as a con, brand-by-brand compare | **Product Sourcer**, Outfit Planner | ~85% | Hand-feel and print quality cannot be read from a product page → mark **HUMAN_CHECK**; record fabric from the exact listing |
| 4 | [Best Shirts for Men under 500 from Flipkart 2026 \| Flipkart Shirt Haul](https://www.youtube.com/watch?v=iGVpGecU7mY) | hi · 6:13 | Bought shirts under ₹500; re-ordered a shirt from last year and found the brand had switched **pure cotton → cotton blend** (bait-and-switch); relax fit; button size good for layering; arm area; return/re-order experience | **Product Sourcer** | ~90% | Never carry a fabric claim from another listing or an old review — brands change fabric between batches; record the exact listing's fabric |
| 5 | [Viral Product Review Reels — Affiliate Marketing कैसे करते हैं?](https://www.youtube.com/watch?v=K5CoVFNvn78) | hi · 22:04 | Interview with a product-review creator: uses Wishlink / EarnKaro / Flipkart links; compares Amazon vs Flipkart vs Meesho prices; honest reviews so viewers can return easily; "don't sell honesty for money"; **claim of ₹60-90k/month is a guest claim — NOT verified** | **Affiliate Ops**, DM Concierge, Scriptwriter | ~85% | Keep our stronger rules: `affiliated=true` check, social permission, no paid ads on Earnly links, never quote earnings claims |
| 6 | [How to take outfit pics for Instagram \| BeYourBest by San Kalra](https://www.youtube.com/watch?v=ArAcYEuBJbU) | en (Indian creator) · 14:41 | 8 tips for fit pics: outfit + background + lighting chemistry; camera basics; mirror selfie as the normal choice; face angle/light-reflection; pose ideas | **Storyboarder**, Editor Copilot | ~90% | Shoot tips must work in a hostel/flat: window light or one room light, clean background, eye-level phone angle, mirror-selfie or timer/tripod — no studio gear |
| 7 | [How to grow your fashion Instagram \| Fit-Pics 101 (Mar 2021)](https://www.youtube.com/watch?v=b4oL1E56Dik) | en · 12:00 | **Not India-specific** (speaker appears US-based): reviews own strong vs weak posts, responds to DMs, community engagement (like/comment/save/share others' posts) | Analyst, Community Manager | ~80% | Nothing India-specific; our Analyst rules (medians, same-age comparison, INACCESSIBLE) stay stricter |
| 8 | [BEST MEN TROUSERS from Myntra 🔥 Starting ₹699](https://www.youtube.com/watch?v=X9BwQkAIrtE) | hi · 4:37 | 5 trousers from ₹699: 100% cotton, relaxed fit, size 30, texture/quality, colour (olive), same fabric/texture/size across colours; "quality is number one" | **Product Sourcer**, Outfit Planner | ~90% | Confirms our truth block fields (fabric, fit, size, colour) — fabric from the exact listing |

---

## India-specific lessons (from the transcripts)

1. **Price ceilings win** — every budget haul is built around a hard cap (₹1,000 outfit, ₹700 tees, ₹500 shirts, ₹699 trousers). That is our T1 "Price vs Look" pillar and the Day 2 "Under ₹1,499" Reel. Use the cap; don't say "cheap".
2. **Fabric is per-listing, not per-brand** — brands switch pure cotton → cotton blend between batches (#4). Truth block must read the exact listing; hand-feel/print quality = HUMAN_CHECK (#3).
3. **Fit rules Indian viewers expect** — skin-tone colour matching, height illusion, shoulder-to-waist proportion, layering (#1). These belong in Outfit Planner as garment-cut and colour guidance (never body shaming).
4. **Honest cons build trust** — reviewers call out fit problems, big chest logos, DTF print quality (#3). Scripts and reviews should include at least one honest limitation from the truth block.
5. **Shoot at home, not in a studio** — window light, clean background, mirror selfie, eye-level angle (#6). Storyboarder shoot notes should assume a hostel room.
6. **Affiliate: link tools are Wishlink / EarnKaro / Flipkart-style networks; honesty is the selling point** (#5). Earnings numbers in such videos are guest claims — never repeat them.

## Prompt updates applied (2026-12-23)

- `product_sourcer`: fabric from the exact live listing; no carry-over from other listings/old reviews; hand-feel/quality = `HUMAN_CHECK`.
- `outfit_planner`: India styling rules (skin-tone colour, height-illusion, shoulder-to-waist proportion) as garment-cut/colour guidance only.
- `storyboarder`: hostel/flat shoot tips (natural light, clean background, eye-level phone angle, mirror-selfie/timer).
- (same batch, voice rule from earlier) `hook_writer`, `scriptwriter`, `caption_seo`: value framing, never "cheap"/"sasta", never mention commission/earnings.

## What this means for the 18-agent roster

- **Covered by an India-domain tutorial already:** Outfit Planner, Product Sourcer, Storyboarder, Affiliate Ops / DM Concierge, Analyst / Community Manager.
- **Still only global tutorials (Wave-1 tested ones are fine):** Hook Writer, Scriptwriter, Competitor Scout, Merchant Relations, Compliance Checker.
- **No India-domain tutorial found for:** Orchestrator, Caption/SEO, Experiment Designer, Finance/Tax (CA territory), Editor Copilot (we use VN/DaVinci/HyperFrames — global VN tutorials apply).

## Next

1. Add India-domain tasks to Wave-2 eval when Product Sourcer / Outfit Planner / Storyboarder are tested: e.g. "verify this shirt: brand says pure cotton, live listing says cotton blend", "build a ₹1,000 full outfit with owned shoes", "shoot a Reel in a hostel room with one window".
2. Re-run the 3x confirmation eval for the Wave-1 roles after the retrain (in progress at time of writing; see `hire-a-human-test-wave1-results.md`).
