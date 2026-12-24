# Phase 6 — Content Production Engine & Standard Operating Procedure (SOP)

**Brand:** `fitcheck.diaries`  
**Niche:** Indian Men's Clothing & Budget Fashion (Instagram Reels + Affiliate)  
**Target Audience:** Indian college students, young professionals, budget-conscious style buyers (Tier 1–3 India)  
**Stack Policy:** Free / open-source / low-cost tools only. **Google Flow is explicitly excluded from this workflow per project requirement.**

---

## 1. End-to-End Content Production Pipeline

```text
1. Product Discovery (Myntra / Amazon.in / Ajio / Meesho / D2C sales)
        ↓
2. Product Evaluation (rating, reviews, fabric, price, stock, return policy, affiliate eligibility)
        ↓
3. Product Reference Collection (SKU URL, fabric GSM/blend, exact color, fit, price snapshot, official image reference)
        ↓
4. Content Concept & Pillar Assignment (Reach / Trust / Discovery / Conversion)
        ↓
5. Hook Generation (first 1–3 seconds visual + text + spoken/audio hook)
        ↓
6. Storyboard & Shot List (scene-by-scene timing, overlays, transitions)
        ↓
7. AI Image / Visual Asset Generation (OPTIONAL — default is real footage, flat-lay board, or graphic card; AI styling preview only with truth-source lock + label; NO Google Flow)
        ↓
8. AI Video / Image-to-Video (OPTIONAL — valid only on commercial-safe tiers/local models; otherwise ₹0 Ken Burns / zoom-pan motion in VN / Instagram Edits / DaVinci / HyperFrames)
        ↓
9. Video Editing & Sound Design (pacing, captions, beat sync, hook freeze-frame, ASCI disclosure overlay)
        ↓
10. Product Accuracy & Compliance Verification (mandatory human QA gate!)
        ↓
11. Caption, Instagram SEO & CTA Prep (keyword-rich caption, alt text, comment keyword, disclosure)
        ↓
12. Affiliate Link Generation & Tracking ID (Amazon/EarnKaro/Wishlink/Cuelinks sub-ID)
        ↓
13. Instagram Publishing (native IG / Meta Business Suite — human approves first!)
        ↓
14. Analytics Capture (24h, 72h, 7d metrics + click/order log → optimization loop)
```

> **AI Usage Rule (applies to Steps 7–8):** Real footage of the actual garment or a colour-matched flat-lay/outfit board is the default and lowest-risk option. AI images/video are **optional styling-concept illustrations only** — they must never be presented as proof of the real product's fit, fabric, sheen, or as a photo of the creator wearing it (see Section 8.1 and Section 10). AI-assisted visuals require an on-screen `"AI styling concept"` label, a caption note, and the platform AI-info label where available.
>
> **Disclosure gate (ASCI India):** Affiliate disclosure must appear in the **first 2 lines of the caption (before "… more")** AND as an on-screen overlay on the Reel (≥ 3 seconds for Reels ≤ 15s; ≥ 1/3 of runtime for Reels > 15s and < 2 min). Where voiceover is used, state the disclosure verbally in the first 10 seconds. AI/virtual styling visuals must be labelled as AI-generated (see Section 10 and `05-workflows-and-youtube-library.md` §5).

---

## 2. Recommended Tool Stack (Non-Flow, Beginner / Low-Cost)

> **Exclusion Note:** Google Flow is intentionally excluded from the active stack. All tool choices below use free tiers, open-source workflows, or existing system tools. Exact pricing and free-tier limits are cross-referenced and verified in `05-workflows-and-youtube-library.md`.

| Pipeline Step | Free / Open-Source Primary | Optional Paid Upgrade (Later) | Notes |
|---|---|---|---|
| Research & Scripting | Gemini (free web/app or Google AI Studio free tier — rate-limited), ChatGPT (free tier), local Ollama | Plus/Pro plans if hitting limits | Use prompts from `08-ai-prompt-library.md`; free tiers may train on inputs — don't paste personal data |
| Product Reference Storage | Local folder + Google Sheets / Notion free | Airtable | Store exact SKU URL, price, date, size chart |
| Graphic Cards / Flat-Lays / Carousels | Canva (free), Figma (free) | Canva Pro | Keep brand fonts/colors consistent |
| AI Image / Styling Preview (Optional) | **Flat-lay/cards in Canva free** (default, ₹0, lowest risk). If GPU: Fooocus / ComfyUI + **FLUX.1 [schnell] (Apache 2.0 — commercial-safe)**. Paid-per-image APIs (fal.ai / Replicate / Fashn.ai trial credits) only if needed | Monthly image credits after revenue | **Licence gate:** `FLUX.1 [dev]` = non-commercial; **IDM-VTON = CC BY-NC-SA 4.0 (non-commercial — NOT for monetized affiliate Reels)**; Hugging Face Spaces are demos with volatile uptime/terms. Verify model card + commercial terms before any monetized use. Web tools (Ideogram/Gemini image/Microsoft Designer free tiers) have daily quotas, watermark/usage limits & variable terms — check before use |
| AI Image-to-Video (Optional) | **₹0 default:** zoom/pan/Ken Burns + beat cuts in VN / Instagram Edits / HyperFrames / DaVinci. If GPU: **Wan 2.2 (Apache 2.0, local)** | Commercial-tier Kling/Runway/Hailuo/Luma plan **only after revenue** | **No Google Flow.** **Free cloud video tiers (Kling free Basic = variable monthly login credits, no fixed daily allowance listed Dec 2026; Runway 125 one-time credits; Hailuo trial; Luma limited) are watermarked and/or non-commercial — NOT usable in monetized affiliate Reels.** Paid commercial tier or local Wan 2.2 only |
| Video Editing | **VN Video Editor** / **Instagram Edits** (free in India, up to 4K, no watermark) / **DaVinci Resolve Free** / **HyperFrames** (Apache 2.0 HTML-to-video) | Optional pro plugins later | **CapCut is banned in India** (Section 69A IT Act, since July 2020) — do not use (even via VPN). Use India-legal editors above |
| Voiceover (Optional) | Own phone mic (best trust) or local open-source TTS (e.g., Chatterbox — check licence); free cloud TTS (Gemini TTS / Edge-TTS) only if output terms permit commercial use | ElevenLabs | Free cloud AI tiers may train on your inputs or restrict commercial use — check terms. Hinglish voiceovers feel far more natural with a real voice |
| Scheduling | **Meta Business Suite** (free, official) / Native Instagram scheduling / `openpost` | Buffer / Metricool | Meta Business Suite avoids third-party restrictions |
| Link-in-Bio & DM Funnel | **Wishlink Engage** / **Zorcha Free** / **SuperProfile AutoDM Free** / **LinkDM Free** (1,000 DMs/mo) + Wishlink/Linktree/custom page | Paid tier once DM volume exceeds free cap | **Note:** ManyChat Free is now capped at **25 Active Contacts/mo** (test-only). Use Meta Graph API–compliant tools and follow Meta official rules (750 Private Replies/hr cap) |
| Tracking & Analytics | Instagram Insights + Google Sheets | Looker Studio dashboard | Track by Reel ID + affiliate sub-ID |

### 2.1 Tool Comparison & Free-Tier Limitations (Snapshot — re-verify live before paying)

> **Snapshot note:** Limits below mirror the research snapshot in `05-workflows-and-youtube-library.md` §3 and were spot-checked on 21 Dec 2026 where noted. Free tiers, credits and licence terms are volatile — re-check the vendor/model page before depending on any quota for a live Reel.

| Job to Be Done | Option A (₹0 default) | Option B (₹0 alternative / upgrade) | Free-Tier Reality & Key Limitation | Verdict for `fitcheck.diaries` |
|---|---|---|---|---|
| **Edit Reels (mobile)** | **VN Video Editor** — free, no forced watermark (removable outro clip), multi-track, keyframes, speed curves | **Instagram Edits** (Meta) — free in India, no watermark, up to 4K export, auto-captions, noise reduction | VN: some effects/packs/cloud are paid. Edits: some AI features roll out regionally and may change. Trending IG audio is safest when posted natively (save as Draft). | **Primary daily editors.** Both India-legal |
| **Edit Reels (desktop / batch)** | **DaVinci Resolve Free** — no watermark, up to UHD 3840×2160 @ 60fps | **HyperFrames** (Apache 2.0) — HTML/CSS/GSAP → MP4 via headless Chrome + FFmpeg; needs Node.js v22+ | Resolve Free: 8-bit codecs only; no Magic Mask, AI noise reduction or multi-GPU. HyperFrames: CLI learning curve; best for templated overlays/cards, not live-action grading. | Use Resolve for colour-true garment grading; HyperFrames for repeatable price/verdict cards |
| **Banned editor** | — | CapCut (any tier) | Blocked in India since July 2020 (Section 69A IT Act); not on Indian app stores | **Do not use** |
| **AI image (styling preview)** | **FLUX.1 [schnell]** local via ComfyUI/Fooocus — Apache 2.0, commercial use allowed | Paid per-image APIs (Fashn.ai trial credits → $0.075/credit, min $7.50; fal.ai / Replicate pay-per-run) | Schnell needs ~8–12 GB VRAM (quantized), 14–16 GB (FP8), 24–32 GB (FP16/BF16). `FLUX.1 [dev]` weights are **non-commercial**. Free web generators have daily quotas/watermarks and change terms often. | Local Schnell if GPU exists; otherwise **flat-lay/cards in Canva free** (no AI garment render) |
| **Virtual try-on / garment swap** | Original flat-lay or real try-on footage | Paid commercial VTO API (Fashn.ai / fal.ai) | **IDM-VTON code + weights = CC BY-NC-SA 4.0 → non-commercial only** (verified on official repo/model card, Dec 2026). Local run needs ≥16 GB VRAM. HF Spaces are research demos with variable uptime and terms. Kolors VTO terms/licence must be checked per model card. 2D VTO cannot guarantee true fit/fabric physics. | **Do not use IDM-VTON or non-commercial Spaces for monetized affiliate content.** Use only for private learning, or pay for a commercial-licensed API |
| **AI video (image-to-video)** | **Wan 2.2** local (Apache 2.0) — free if GPU is available; otherwise Ken Burns / zoom-pan motion in VN/Edits/HyperFrames | Paid commercial tiers: Kling Standard ~$7–$10/mo, Hailuo ~$10.50–$14.99/mo, Runway Standard $15/mo | Kling free Basic = variable monthly login credits (no fixed daily allowance listed, Dec 2026 snapshot), watermarked, **non-commercial**. Runway free = 125 credits one-time, watermarked. Hailuo = expiring trial credits, watermarked. Luma free = limited credits, watermark/queue. Free outputs are unsuitable for monetized Reels. AI motion can morph buttons/prints. | **Skip cloud AI video in Month 1.** Use ₹0 pan/zoom motion; pay only after revenue |
| **AI copy / research** | Gemini free web / ChatGPT free / local Ollama | ChatGPT Go $8, Plus $20; Gemini AI Pro $19.99 | Rate-limited; free tiers may use inputs for training (do not paste private data); models hallucinate specs — always paste a truth source and run Prompt 5.1 | Use with truth-source paste + human QA gate |
| **Design / cards** | Canva Free / Figma Starter | Canva Pro ~$18/mo, Figma Pro ~$16–$20/mo | Canva Free: 5 GB, 1 brand kit, ~20 AI uses/mo, no BG remover. Figma Starter: 3 files, 500 AI credits/mo | Canva Free is enough for flat-lay boards and price cards |
| **Scheduling** | Meta Business Suite (official) / native IG scheduler | Buffer free / Metricool free | Meta: up to 25 posts/Reels per day, 30 days ahead; requires IG Professional + FB Page; some desktop schedulers limit trending audio. Buffer Free: 10 queued posts/channel. Metricool Free: 20 posts/month. | Meta Business Suite primary; post natively when using trending audio |
| **Comment-to-DM** | Wishlink Engage / Zorcha Free / SuperProfile AutoDM Free / LinkDM Free (1,000 DMs/mo) | Paid tiers once caps bite | SuperProfile Free: 1 keyword/automation, 10 leads cap, branding. LinkDM Free: 1,000 DMs/mo, 1 account. **ManyChat Free = 25 Active Contacts/mo (test-only).** Meta ceiling: 750 Private Replies/hour/account | Official-API tools only; never browser bots/scrapers |

---

## 3. Product Evaluation Scorecard (Before Making Any Reel)

Only feature a product if it passes **at least 5 out of 6** gates:

- [ ] **Price Band Fit:** Fits target persona (e.g., ₹299–₹699 basics/tees, ₹599–₹1,299 shirts/trousers/cargos, ₹999–₹2,499 outerwear/shoes).
- [ ] **Rating & Social Proof:** ≥ 4.0★ average with meaningful review count (check customer review photos for fabric reality & sizing!).
- [ ] **Fabric Transparency:** Product listing states real fabric (e.g., 100% cotton, cotton-linen blend, GSM if given) rather than vague descriptions.
- [ ] **Stock & Sizes:** At least S, M, L, XL in stock at time of publishing (no dead links on viral Reels!).
- [ ] **Commission / Affiliate Eligibility:** Confirmed eligible on your active affiliate program (verify exact category rate & restrictions in `04-affiliate-programs-comparison.md`).
- [ ] **Low Return Red Flags:** Reviews don't repeatedly complain "thin/see-through", "wrong color", "terrible stitching", or "shrinks 2 sizes".

---

## 4. Ten Reusable Reel Templates (Execution-Ready)

### Template 1: "Price vs. Look" Budget Outfit Breakdown (12–18 sec)
- **Goal:** Reach + Product Discovery + Conversion
- **Structure:** 0–2s hook (full outfit flat-lay or wear-test + "Under ₹1,499?") → 2–5s Top + price overlay → 5–8s Bottom + price overlay → 8–11s Footwear/Watch + total → 11–15s Full look recap + CTA ("Comment `FIT` for links").
- **Best Pillars:** Budget Fashion, College Outfits.

### Template 2: "3 Mistakes vs. 1 Fix" (15–22 sec)
- **Goal:** Viral Reach + Saves + Authority
- **Structure:** 0–3s bold problem hook ("Why your ₹800 outfit looks ₹200") → 3–7s Mistake 1 (fit/length) + visual X → 7–11s Mistake 2 (color/shoes) → 11–15s Mistake 3 (accessories/tuck) → 15–20s Clean fixed outfit + CTA ("Save this for your next purchase").
- **Best Pillars:** Educational, Old Money, Minimalist.

### Template 3: "₹X vs. ₹Y Aesthetic Comparison" (10–15 sec)
- **Goal:** Reach + Comments (Debate)
- **Structure:** 0–2s split-screen or rapid cut ("₹799 Myntra vs ₹3,999 Zara-style") → 2–8s detail zoom (collar, drape, color match) → 8–12s honest trade-off note (fabric difference!) → 12–15s "Which one are you picking? 1 or 2?"
- **Best Pillars:** Discovery, Old Money, Streetwear.

### Template 4: "One Piece, 3 Ways" Capsule Reel (15–20 sec)
- **Goal:** High Saves + Repeat Product Clicks
- **Structure:** 0–2s show 1 hero item (e.g., white linen shirt or black pleated trouser) → 2–7s Look 1: College → 7–12s Look 2: Date / Café → 12–17s Look 3: Office / Smart Casual → 17–20s CTA ("Comment `LINKS` for all 3 combos").
- **Best Pillars:** Minimalist, Capsule Wardrobe, Trust.

### Template 5: "Honest Fabric & Review Check" (18–25 sec)
- **Goal:** Trust + High Purchase Intent (no fluff!)
- **Structure:** 0–3s "I checked the reviews so you don't waste ₹899" → 3–8s fabric/GSM specs + close-up texture → 8–13s real sizing warning ("Size up if broad shoulders") → 13–18s pros vs cons (2 pros, 1 honest con) → 18–23s Verdict ("Buy / Skip") + CTA.
- **Best Pillars:** Trust-building, Conversion.

### Template 6: "Top 3 Finds Under ₹[X] This Week" (15–20 sec)
- **Goal:** Conversion + Habit Series
- **Structure:** 0–2s series title card (`UNDER ₹799 FINDS #04`) → 2–7s Find #1 + 1-line why → 7–12s Find #2 + 1-line why → 12–17s Find #3 + best overall → 17–20s CTA ("Comment `DROP4` for direct links").
- **Best Pillars:** Product Discovery, Weekly Series.

### Template 7: "Color Combo Cheat Sheet" (10–14 sec)
- **Goal:** Massive Saves & Shares (Faceless-friendly!)
- **Structure:** 0–2s "3 color combos that NEVER fail on Indian skin tones" → 2–5s Combo 1 (e.g., Olive + Cream + Brown) with garment swatches/cards → 5–8s Combo 2 (Navy + White + Tan) → 8–11s Combo 3 (Charcoal + Black + Silver) → 11–14s CTA ("Save + comment `COMBO` for budget picks").
- **Best Pillars:** Faceless Educational, Trust.

### Template 8: "Occasion / Weather Rescue" (14–20 sec)
- **Goal:** Relatable Reach (Indian context)
- **Structure:** 0–3s "40°C Indian summer outfit that doesn't scream sweat" → 3–7s Why polyester fails → 7–13s Breathable cotton-linen pick + light color palette → 13–18s Complete outfit total cost → 18–20s CTA ("Comment `SUMMER`").
- **Best Pillars:** Seasonal Demand, Relatable Reach.

### Template 9: "Rating / Roasting Fit Archetype" (12–18 sec)
- **Goal:** Entertainment + Comments + Follows
- **Structure:** 0–3s "Typical 1st-year vs final-year college fit" → 3–8s "Before" silhouette (illustrated/flat-lay/AI concept, respectful humor) → 8–14s "Upgrade" outfit with exact swap list → 14–18s "Follow for daily fit upgrades + comment `UPGRADE`".
- **Best Pillars:** Entertainment, College Fashion.

### Template 10: "Sale Day / Steal Alert" (10–15 sec)
- **Goal:** Urgent Affiliate Clicks (EORS / BBD / GIF / Weekend Drops)
- **Structure:** 0–2s urgent badge (`EORS DROP — CHECK PRICE`) → 2–9s rapid 3-item showcase with **approximate** price range & note "Prices change live — check link" → 9–13s "Filter by size fast" → 13–15s CTA ("Comment `SALE` before stock runs out").
- **Best Pillars:** Conversion (Time-Sensitive).

---

## 5. Fifty Ready-to-Use Content Ideas (`fitcheck.diaries`)

### Category A: College Fashion (1–10)
1. 5-day college outfit rotation under ₹3,500 total
2. Best solid oversized tees under ₹499 (cotton GSM check)
3. First-day-of-college outfit that isn't trying too hard
4. Cargo pants vs. relaxed chinos for daily campus wear
5. 3 backpack-friendly layering pieces for AC classrooms
6. College fest evening fit under ₹1,500
7. White sneaker alternatives under ₹1,200 (pros & cons)
8. Presentation day outfit for students (no boring uniform vibe)
9. Hostel laundry-friendly fabrics that barely wrinkle
10. Stop pairing skinny jeans with chunky sneakers — swap guide

### Category B: Affordable Streetwear (11–20)
11. Complete Indian streetwear starter kit under ₹2,999
12. Boxy fit vs. oversized fit — which suits your height?
13. 3 utility cargos under ₹999 compared by pocket & drape
14. Flannel overshirt layering for Bangalore/evening weather
15. Parachute pants: who should wear them & who should skip
16. Budget silver rings/chains that upgrade a plain black tee
17. Monochrome black streetwear fit under ₹1,999
18. Graphic tee rules: subtle back-print vs. loud logo trap
19. How to tuck a boxy tee cleanly (proportion fix)
20. Indie/homegrown budget streetwear finds vs. marketplace basics

### Category C: Old Money & Quiet Luxury on a Budget (21–30)
21. Budget "old money" summer starter pack under ₹2,500
22. Knit polo alternatives under ₹799 (what collar to look for)
23. Linen-blend vs. pure linen shirts under ₹1,200
24. Pleated trousers on slim vs. athletic Indian builds
25. 3 watches under ₹1,500 that give classic quiet-luxury energy
26. Loafers vs. clean minimal sneakers for smart casual
27. Neutral palette cheat sheet: cream, beige, olive, navy, brown
28. "Looks ₹5,000, costs ₹999" — 3 texture tricks
29. Monsoon-safe "old money" footwear & fabric swaps
30. Airport / travel outfit that looks effortless for under ₹2,000

### Category D: Minimalist & Young Professionals (31–40)
31. First-job smart-casual capsule (5 tops × 3 bottoms = 15 fits)
32. Wrinkle-resistant office shirts under ₹999
33. Best basic white tee criteria (collar thickness, opacity, length)
34. Friday office-to-dinner transition with 1 jacket swap
35. Date-night outfit under ₹1,800 (3 vibe options: café, dinner, rooftop)
36. Minimalist everyday watch + belt + shoe matching rule
37. Interview outfit mistakes freshers still make
38. Polo shirt fit checklist (sleeve length, shoulder seam, hem)
39. Capsule packing list for a 3-day weekend trip
40. 3 subtle grooming upgrades that matter more than a ₹3,000 shirt

### Category E: Seasonal, Festive & Comparison / Series (41–50)
41. 40°C Indian summer survival outfit under ₹1,200
42. Monsoon outfit checklist (quick-dry bottoms + no suede!)
43. Winter layering formula: 1 jacket × 3 ways under ₹2,000
44. Diwali / wedding sangeet kurta sets under ₹1,500
45. Independence / ethnic college day look under ₹999
46. Myntra vs. Amazon vs. Ajio — where to buy basics cheaper
47. "Comment your budget + occasion, I'll reply with a fit" (community series)
48. Top 3 under-₹599 wardrobe essentials (Weekly Finds #1)
49. Sale survival guide: how to spot fake MRP discounts
50. Grooming & accessory add-ons under ₹499 (perfume decants/deodorants, sunglasses, belts)

---

## 6. Twenty High-Retention Hooks (First 1–3 Seconds)

1. "Stop buying ₹799 shirts until you check this one tag."
2. "3 color combos that look expensive on literally every Indian skin tone."
3. "POV: You stopped dressing like a fresher and finally upgraded your fits."
4. "40°C outside and you're still wearing black polyester? Try this instead."
5. "I built a full college outfit for under ₹1,499 — here's every piece."
6. "Your outfit isn't ugly. Your *proportions* are off. Watch this."
7. "Don't waste money on Zara before checking these 3 budget basics."
8. "One black trouser. Three completely different vibes. Under ₹999."
9. "If you're under 5'8\", stop buying *these* oversized tees."
10. "3 signs a budget shirt will look cheap after 2 washes."
11. "Old money vs. Streetwear — which looks better under ₹2,000?"
12. "The only 5 basics you need for 90% of your week."
13. "Everyone wears white sneakers — here are 3 cleaner budget swaps."
14. "First job tomorrow? Copy this smart-casual formula."
15. "Rating outfit combos from ₹499 to ₹1,999 — wait for #3."
16. "Honest truth: skip this viral cargo pant if you want comfort."
17. "3 tiny swaps that turn a ₹600 tee into a clean fit."
18. "Wedding/festive look under ₹1,500 that doesn't scream last-minute."
19. "I checked 50+ customer reviews so you don't get scammed by product photos."
20. "Save this before the next Myntra / Amazon sale hits."

---

## 7. Ten CTA Variations (Matched to Funnel Stage)

| Stage | CTA Copy |
|---|---|
| DM Funnel (Primary) | "Comment **`FIT`** and I'll DM you the exact links + sizing note." |
| DM Funnel (Series) | "Comment **`DROP4`** for this week's under-₹799 list." |
| DM Funnel (Category) | "Comment **`LINEN`** for my shortlisted breathable shirts." |
| DM Funnel (Budget) | "Comment **`BUNDLE`** to get the full sub-₹999 bundle link." |
| Save Trigger | "Save this before your next shopping scroll — you'll need the combo." |
| Share Trigger | "Send this to that one friend still wearing skinny jeans in 2026." |
| Comment Debate | "Outfit 1 or 2? Drop your pick — I'll link the winner first." |
| Follow Trigger | "Follow `@fitcheck.diaries` for daily honest budget fits (no hype trash)." |
| Bio Link Fallback | "Links are also saved under **'Reel #XX'** in the bio link if DMs delay." |
| Trust / Community | "Comment your **height + budget** — I'll feature the best requests next." |

> **Keyword conventions (aligned with `07-30-day-content-calendar.md` and `09-conversion-funnel.md`):** one short uppercase token per Reel, no leading zeros on series numbers (`DROP1`, `DROP2`, `DROP3`, `DROP4`), series keywords rotated so an old Reel never triggers the wrong list. Show the keyword as on-screen text from ~second 10, say it in the VO/audio if used, and repeat it in the caption CTA. Do not use generic triggers (`hi`, `link`, emojis).

---

## 8. AI Fashion Model Consistency Workflow (Optional / Concept-Only)

### 8.1 Red Lines — What AI Must Never Be Used For
- **No fake proof:** Never present an AI image/clip as a real photo of you wearing or holding the garment, and never write "I wore/own/tested this" over AI visuals.
- **No fake fit/fabric claims:** An AI render must not be used to claim or imply how the garment actually fits (slim/boxy/oversized), its true fabric sheen, thickness, stretch, drape, opacity or colour accuracy. Say *"AI styling concept — check the listing for exact shade, fit and fabric"*.
- **No invented product features:** Do not let the model add or remove collars, buttons, pockets, zippers, prints, logos, pleats, cuffs or lining that the truth source (`product-meta.json`) does not list.
- **No undisclosed AI:** Any AI-generated model, scene or garment visual gets (a) an on-screen `"AI styling concept"` label, (b) the caption line *"AI styling concept preview; check product page for exact shade/fabric"*, (c) Instagram's AI-info label when available, and (d) where the account is framed as a virtual persona, an upfront disclosure that it is **AI-generated and not a real person** (ASCI virtual-influencer rule).
- **No non-commercial tools in monetized posts:** Do not publish outputs from tools whose terms are non-commercial/watermarked (see 8.5).

### 8.2 Step-by-Step Consistency System
1. **Create One Brand Style Muse ("Persona Sheet")** — only if you use an AI model rather than flat-lays:
   - Fill the fixed identity block in `08-ai-prompt-library.md` **Prompt 3.2A**: age 23, Indian man, medium-wheatish skin tone, 5'9" lean-athletic build, neat short black hair, light trimmed stubble, no tattoos/glasses/beard changes.
   - Save it once to `assets/brand-model/persona.json` (identity block + negative block + tool settings) and reuse it verbatim in every prompt.
2. **Generate & Freeze a 4–6 Image Reference Set** (`assets/brand-model/ref-01-front.png` … `ref-06-fullbody.png`):
   - Use **Prompt 3.2B** in one batch with the **same seed, sampler, steps, CFG and model** to produce front portrait, 3/4 left, 3/4 right, neutral full-body, and two relaxed poses.
   - Keep the seed + prompt version in `persona.json`; never mix in real people's photos without written consent.
3. **Lock Identity Per Reel (Consistency Loop):**
   - Start from a ref image using the tool's reference/character-lock feature (image-to-image / reference-only / character reference / ControlNet OpenPose / LoRA) where the tool supports it and its licence allows commercial use — check each feature's terms separately.
   - Change **only** the garment block + scene/pose. Keep the identity block, negative prompt and seed family constant.
   - For a 14–20s Reel you normally need only **2–4 stills**; animate them with slow zoom/pan in VN/Edits (zero distortion risk) rather than full AI motion.
4. **Consistency QA (reject the frame if any fail):**
   - Same face shape, jaw, nose, hairline, skin tone and build across all frames (no "cousin" drift between shots).
   - Hands/fingers, ears, teeth, eyes and shoelaces anatomically clean; no warped buttons or merged fabric.
   - Garment colour compared against the listing hex codes under neutral light; collar, placket, buttons, pockets, print, logo, sleeve length and hem match the truth source exactly.
   - Fit/silhouette matches the listing's stated cut (slim/regular/relaxed/boxy) and does not exaggerate muscles, height or drape.
   - On-screen AI label + caption AI note present (Section 10).
5. **Default to Flat-Lay / Editorial Cards (Lowest Risk):**
   - For a beginner affiliate account, **outfit-board flat-lays + colour-palette swatches + merchant-authorised thumbnails (only where permitted) + kinetic text overlays** in Canva Free outperform buggy AI hands/fabric distortion and avoid misrepresentation entirely.
   - Use AI model visuals **only** for concept/vibe illustration (e.g., "how this colour combo feels") with the explicit *"Styling concept preview"* label.

### 8.3 Tool Options for Consistency (Non-Flow, India-Safe)
| Option | Cost | Commercial-Use Gate | Practical Limitation |
|---|---|---|---|
| **Canva Free / Figma Starter flat-lay boards** (default) | ₹0 | Safe — your own layouts + your own photos or licensed assets | Not a model; no generated person at all |
| **ComfyUI / Fooocus + FLUX.1 [schnell]** (local GPU) + reference/character-lock nodes | ₹0 (hardware cost) | **Apache 2.0 — commercial use allowed** | Needs ~8–12 GB VRAM quantized (14–16 GB FP8; 24–32 GB FP16). Reference-lock node licences vary — check each. `FLUX.1 [dev]` is **non-commercial** |
| **Hosted paid APIs** (fal.ai / Replicate / Fashn.ai) | Pay-per-image (Fashn.ai $0.075/credit, min $7.50) | Commercial terms per vendor — verify | Only after revenue; still subject to the same accuracy red lines |
| **IDM-VTON (local ComfyUI or Hugging Face Space)** | ₹0 | **CC BY-NC-SA 4.0 — non-commercial only** (verified on official repo/model card, Dec 2026) | **Not for monetized affiliate Reels.** Learning/research only; ≥16 GB VRAM locally; demos have volatile uptime |
| **Kolors Virtual Try-On (Kling / HF Space / fal.ai)** | Free demo tiers / API per run (~$0.07/run on fal.ai) | Check model card + Space/Kling terms; free Kling tiers are non-commercial/watermarked | Demo uptime and licences change — verify before commercial use |
| **Free cloud AI video (Kling free / Runway free / Hailuo trial / Luma free)** | ₹0 | **Watermarked and/or non-commercial — do not publish on monetized Reels** | Only a paid commercial tier or local **Wan 2.2 (Apache 2.0)** is clean for monetized AI motion |

> **Fallback rule when in doubt:** ship the flat-lay/card version, not the AI person. A clean, honest flat-lay with exact hex-matched colours and real review insights is on-brand ("honest budget fits") and cannot be accused of fake fit or fake ownership.

---

## 9. Product Reference Image & Metadata Workflow

Before generating ANY visual, card or AI preview for a product:

### 9.1 Capture the Truth Source
1. Create a folder: `content/reel-XXX-slug/` with subfolders `assets/` (usable visuals), `exports/`, and `qa/` (screenshots + sign-off).
2. Save `product-meta.json` (template below) with:
   - Exact product title, brand, merchant, live product URL, SKU/variant ID
   - Price checked date + time + MRP vs discounted price (mark as `"approx. ₹XXX at time of posting — prices vary"`)
   - Fabric composition, GSM (only if stated), fit type, exact colour name
   - Available sizes at capture time + sizing feedback from real reviews (quote count)
   - Review summary: rating, review count, review-photo notes, top complaints
   - Affiliate program + commission rate + tracking sub-ID for this Reel
3. Capture **2–3 colour hex codes** (lit garment area, shadow area) from the official product page so Canva flat-lays and AI styling previews can be compared against the real shade.
4. Save a **full-page product screenshot** (price, MRP, fabric, size chart, date/time visible) into `qa/` — for internal accuracy QA only. It is **not** reposted unless merchant terms/licence explicitly allow it.
5. Build a one-line **Garment Truth Block** for prompts/AI tools: `[garment type] | colour [name + hex] | fabric [composition] | fit [cut] | collar/neckline | closure & button count | sleeve length/cuff | pockets | print/logo (state "none" if none) | hem | other visible details`.

```json
{
  "reel_id": "R07",
  "merchant": "Myntra",
  "affiliate_program": "Wishlink",
  "sub_id": "r07_trouser",
  "product_url": "https://...",
  "title": "Exact listing title",
  "brand": "Brand name",
  "price_checked_inr": 899,
  "mrp_inr": 1799,
  "price_checked_at": "2026-12-21T14:30+05:30",
  "price_overlay_text": "approx. ₹899 at time of posting — prices vary",
  "fabric": "60% cotton, 40% linen",
  "gsm_if_stated": null,
  "fit": "relaxed",
  "colour_name": "Dark Olive",
  "colour_hex": ["#4A553E", "#3B4533"],
  "sizes_in_stock": ["S", "M", "L", "XL"],
  "rating": 4.2,
  "review_count": 318,
  "sizing_note_from_reviews": "Runs slightly large; size down for a cleaner fit",
  "return_red_flags": ["colour slightly darker than photos"],
  "visual_type": "flat_lay_board | real_footage | ai_styling_concept",
  "ai_label_required": false,
  "garment_truth_block": "relaxed pleated trousers | dark olive #4A553E | cotton-linen | relaxed mid-rise | zip fly + button | no print/logo | 2 side pockets, 2 back welt pockets",
  "screenshot_file": "qa/listing-2026-12-21.png",
  "qa_status": "PASS",
  "qa_reviewer": "human name/initials",
  "qa_date": "2026-12-21"
}
```

### 9.2 Reference Image Sourcing Ladder (Safest → Riskiest)
| Tier | Source | Allowed Use in Reels / AI Tools |
|---|---|---|
| **1 — Safest** | Your own photo or flat-lay of a purchased item; brand press kit; authorised creator-hub assets (e.g., Myntra Ultimate Glam Clan if accepted) within their licence; assets offered inside Wishlink/EarnKaro for sharing | Any format, per the licence terms |
| **2 — Conditional** | Merchant-native sharing tools / Instagram product tags / affiliate-network native embeds | Only inside the tool that provides them; do not strip or re-upload raw files |
| **3 — AI preview** | No usable photo? Build an AI styling preview from the **text truth source + hex codes only** (Prompt 3.4), clearly labelled | Styling concept only; never presented as the real product's fit/fabric evidence |
| **Never** | Manually downloaded Amazon images; reposted Myntra/Ajio/Flipkart studio or model photos without permission; merchant photos fed into an image generator without a licence | Copyright/Operating-Agreement risk → affiliate ban or strike |

> **Copyright & Platform Note:** Amazon Associates India Operating Agreement prohibits manually downloading/re-hosting Amazon product images (and **SiteStripe Image / Text+Image embeds are deprecated**), plus Amazon Apparel & Accessories pays only **1.50%** as verified in `04-affiliate-programs-comparison.md`. Prioritize **Wishlink / EarnKaro / Myntra Ultimate Glam Clan / D2C brand links**, and always verify merchant terms before placing raw product photos into Reels (see `05-workflows-and-youtube-library.md`).

---

## 10. Product Accuracy & Compliance Verification Workflow (Mandatory Human Gate)

**No Reel is published until every item below is checked by a human against `product-meta.json` + the listing screenshot.** Run **Prompt 5.1** (AI text QA) first, then complete this visual/audio sign-off yourself.

### 10.1 Product & Visual Accuracy
- [ ] **Colour Match:** Visual matches the listing colour/hex within reasonable lighting tolerance (no AI turning olive green into forest teal, cream into stark white, or navy into black).
- [ ] **Fit Honesty:** Visual depicts the actual cut stated on the listing (slim / regular / relaxed / boxy / oversized) and never exaggerates drape, thickness, sheen or muscle/height.
- [ ] **Details Honesty (AI & illustration especially):** Compare side-by-side with the listing screenshot — collar/neckline type, placket, button count, zipper, pockets (count + placement), print/logo/text, sleeve length/cuff, hem, pleats/rise. **Zero hallucinated, missing or altered features.**
- [ ] **AI Render Red Lines:** AI visual is labelled as a styling concept, is not framed as the creator's own photo/try-on, and no text claims real-world fit/fabric proof from it.
- [ ] **People & Anatomy Check (AI or composite):** Hands/fingers, teeth, eyes, ears, laces, seams clean; same persona (face, hair, skin tone, build) as the reference set across every frame; no plastic skin or merged garments.
- [ ] **No Fake Wear-Test Claim:** Never write *"I wore this for 3 months"*, *"I own this"* or *"best quality I've tested"* unless true. Use honest curation framing: *"Shortlisted from specs & reviews"*, *"Review-checked pick"*, or *"Outfit styling guide"*.
- [ ] **Price, Stock & Variant Honesty:** Overlay/caption uses `"approx. ₹XXX — checked [date]"` (or `"prices vary"`), never invents fake MRP discounts or fake scarcity; the exact colour/size/variant linked is in stock at publish time.

### 10.2 Disclosure (ASCI India + Platform)
- [ ] **Caption Disclosure (upfront):** Correct label — `Affiliate` / `#Affiliate` / `#Ad` / `Sponsored` — sits in the **first 2 lines of the caption, before "… more"**, not buried in hashtags or only in bio. Pair with: *"Affiliate links — I may earn a small commission at no extra cost to you."* Add Amazon's required associate statement in bio if Amazon links are used.
- [ ] **On-Screen Video Disclosure:** `Affiliate` (or `Ad`) overlay is clearly visible on the Reel for **≥ 3 seconds when the Reel is ≤ 15s**, and for **≥ 1/3 of runtime when the Reel is > 15s (and < 2 min)**. With voiceover, also say the disclosure in the first 10 seconds. *(Summary of ASCI Influencer Guidelines; 05 §5 is a conservative superset.)*
- [ ] **AI Disclosure (if any AI model/scene/garment visual is used):** On-screen note `"AI styling concept"` + caption line *"AI styling concept preview; check product page for exact shade/fabric"* + Instagram's AI-info label where available. If the account presents an AI persona as a virtual influencer, add an upfront *"AI-generated virtual stylist — not a real person"* disclosure.
- [ ] **Platform Tools:** Use Instagram's paid-partnership label when applicable (in addition to own disclosure); never hide disclosures only in hashtags or bio.

### 10.3 Sign-Off Record
- [ ] Log the result in `content/qa-log.csv`: `reel_id, qa_date, reviewer, prompt_5_1_verdict, visual_check (PASS/FIX), disclosure_check (PASS/FIX), notes, published (Y/N)`.
- [ ] Any **FIX** item blocks export/publish until the asset is corrected and re-checked. When in doubt on an AI garment render, replace it with a flat-lay/card visual.

---

---

## 11. Standard Reel Storyboard Template

Copy for every Reel before editing:

```markdown
# Storyboard: Reel #___ — [Working Title]
- **Pillar:** Reach / Trust / Discovery / Conversion
- **Template Used:** #___
- **Target Audience:** College / Young Pro / Streetwear / Old Money
- **Primary Keyword (SEO):** _______________________
- **Comment Keyword (DM):** _______________________
- **Total Target Length:** ____ sec (ideal: 11–20s)
- **Aspect Ratio:** 9:16 (1080 × 1920, safe zones respected!)
- **Visual Type:** Real footage / Flat-lay board / AI styling concept (if AI → label required)
- **Products Linked:** [ID / Name / Merchant / approx. price on date]
- **Truth Source Lock:** [colour hex + fabric + fit + key details — copied from `product-meta.json`]

| Time | Visual / Scene | On-Screen Text (Safe Zone) | Audio / VO | Transition |
|---|---|---|---|---|
| 0.0–2.5s | [Strong hook visual / movement] + [Affiliate label overlay if not shown later] | [BOLD 4–7 WORD HOOK] | [Hook SFX + beat/VO] | Hard cut |
| 2.5–6.0s | [Item 1 / Mistake 1] | [approx. price / Spec / Tip] | [VO / rhythm] | Whip / match cut |
| 6.0–10.0s | [Item 2 / Mistake 2] | [approx. price / Spec / Tip] | [VO / rhythm] | Cut on beat |
| 10.0–14.0s | [Item 3 / Final Fix] | [Total cost / Verdict] | [Beat peak] | Zoom / slide |
| 14.0–17.0s | [Full outfit summary card] + [persistent `Affiliate` label + `AI styling concept` label if used] | [Comment `KEYWORD` for links] | [Outro VO + verbal disclosure] | Loop frame |

- **Cover Frame Text (3–5 words, center 4:5 grid crop!):** _______________________
- **Disclosure Timing Plan:** Affiliate overlay ≥ 3s (Reel ≤ 15s) or ≥ 1/3 runtime (Reel > 15s); verbal disclosure in first 10s if VO used.
- **Disclosure Check:** [ ] `Affiliate`/#Ad in caption first 2 lines  [ ] on-screen `Affiliate` overlay timed  [ ] AI label on-screen + caption (if AI used)  [ ] IG AI-info label (if AI used)
```

---

## 12. Pre-Publish Editing Checklist

- [ ] Resolution **1080×1920**, 30fps (or 60fps for smooth motion), H.264 MP4, high bitrate (editing checklist applies to VN / Instagram Edits / DaVinci Resolve Free / HyperFrames — **not CapCut**).
- [ ] **Safe zones respected:** No critical text in top 220px, bottom 420px (caption/audio UI), or right 140px (like/comment icons).
- [ ] **Cover frame** centered inside the 4:5 profile grid crop so profile looks clean & cohesive.
- [ ] **Hook lands in < 1.5 seconds** — no slow fade-ins, no "Hey guys welcome back".
- [ ] **Visual change every 2–3 seconds** to sustain retention; **visuals are your own footage/flat-lay or labelled AI styling concept** (no unlicensed merchant photos, no non-commercial/watermarked AI clips).
- [ ] **Audio balanced:** VO (if any) at -6 to -3 dB, background music ducked to -22 to -16 dB.
- [ ] **Audio rights:** trending audio added/posted natively in Instagram (or royalty-free/own audio); no ripped commercial tracks.
- [ ] **Readable captions:** High contrast, max 2 lines, consistent brand font (e.g., Inter / Poppins / Plus Jakarta Sans Bold); captions don't collide with disclosure labels or the keyword CTA.
- [ ] **ASCI affiliate disclosure overlay:** `Affiliate` / `Ad` label clearly visible on-screen for **≥ 3 seconds** if Reel ≤ 15s, or **≥ 1/3 of runtime** if Reel > 15s; verbal disclosure in first 10s if VO used; caption disclosure sits in the **first 2 lines before "… more"**.
- [ ] **AI label (if AI model/scene/garment visual used):** on-screen `"AI styling concept"` label + caption note + IG AI-info label where available; no fake "I wore this" framing.
- [ ] **Price overlays** show `approx.` or `checked [date]`; no invented discounts.
- [ ] **No watermarks** from editing apps or AI generators (export cleanly via India-legal free tools: VN Video Editor, Instagram Edits, DaVinci Resolve Free, or HyperFrames).
- [ ] **Spelling & ₹ symbol** checked; keyword in caption matches the keyword on-screen and in the DM automation rule.
- [ ] **Product Accuracy + Disclosure gates** signed off (Section 10; Prompt 5.1 verdict attached in `qa-log.csv`).
- [ ] **Seamless loop** tested (end frame flows naturally back to start).

---

## 13. Publishing → Analytics Handoff (Closes the Loop)

1. **Before publishing:** confirm affiliate link + Reel sub-ID (`rXX_*`), auto-DM keyword rule active, and stock/price still live (re-check if > 24h since capture).
2. **Publish** via native Instagram or Meta Business Suite (human approves); for trending audio, save as Draft in IG/Edits and post natively.
3. **Capture metrics at 24h, 72h and 7d** into the 4-layer tracking sheet defined in `09-conversion-funnel.md` §6: Views, Reach, 3s Hold %, Avg Watch Time, Saves, Shares, Comments, Profile Visits, Follows, DM Triggers, DM Link Clicks, Bio Link Clicks.
4. **Weekly review:** run **Prompt 6.1** (Weekly Performance Analyst) with at least Reach + 3s Hold % + Avg Watch Time + Saves + Shares + DM Triggers + Link Clicks; log one-variable experiments per `07-30-day-content-calendar.md` §5 and feed winners back into Section 4 templates and Section 6 hooks.
