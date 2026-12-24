# Deliverable 8 — AI Content Prompt Library (`fitcheck.diaries`)

**Tool Compatibility:** Chat/LLM prompts (Sections 1, 2, 5, 6) work in Gemini (free), ChatGPT (free), Claude, or local open-source LLMs (Ollama). Visual prompts (Section 3) work with **Canva Free / Figma** (flat-lay boards — default) or **local ComfyUI / Fooocus + FLUX.1 [schnell] (Apache 2.0)** and paid commercial APIs. Motion prompts (Section 4) are for **commercial-licensed tiers or local Wan 2.2 (Apache 2.0)** only.  
**Exclusions:** **Google Flow is excluded** per project requirement. **CapCut is excluded** (banned in India — use VN Video Editor, Instagram Edits, DaVinci Resolve Free, or HyperFrames).  
**Snapshot:** Tool free tiers, quotas and model licences below reflect the 21 Dec 2026 check (sources in `05-workflows-and-youtube-library.md` §3); they change often — re-verify live before relying on a quota or licence.  
**Core Rule:** Truth source first. Every prompt gets verified facts from `product-meta.json` (see `06-content-production-sop.md` §9), and every output goes through the **Product Accuracy & Compliance Gate** (Section 5 here + `06-content-production-sop.md` §10) before publishing.

---

## 0. How to Use This Library (Read First)

1. **Placeholders:** Replace every `[BRACKETED]` value. Delete `(optional)` items you don't need. Prices always use `approx. ₹XXX — checked [DATE]`.
2. **Anti-hallucination rule:** Paste only verified facts into the truth-source field. If a spec isn't in the truth source, the AI must write `[NOT STATED]` — never infer GSM, fabric %, fit, discounts or features. Any invented detail fails QA.
3. **Recommended production order per Reel:** Prompt 1.1 / 1.3 (research + truth-source card) → Prompt 2.1 (hook) → Prompt 2.2 (storyboard) → Prompt 3.1 / 3.4 (flat-lay or truth-locked AI preview; Prompt 3.2A/3.2B only if using an AI muse, Prompt 3.3 for concept stills) → Prompt 4.1–4.3 (optional motion) → edit in VN / Instagram Edits / DaVinci / HyperFrames → Prompt 2.3 (caption + SEO + disclosures) → Prompt 5.1 + 5.2 (**mandatory gate**) → publish → Prompt 6.1 (weekly analytics) and 6.2 (DM replies).
4. **Non-negotiable compliance block (India):**
   - **Caption (ASCI):** the disclosure label — `Affiliate` / `#Affiliate` / `#Ad` / `Sponsored` — must be in the **first 2 lines of the caption, before "… more"**, never buried in hashtags or only in bio. Pair it with: *"Affiliate links — I may earn a small commission at no extra cost to you."* (If Amazon links are used, keep Amazon's associate statement in bio too.)
   - **On-screen Reel label:** `Affiliate` (or `Ad`) overlay visible for **≥ 3 seconds when the Reel is ≤ 15s**, and **≥ 1/3 of the runtime when the Reel is > 15s (and < 2 min)**. If there is a voiceover, say it aloud in the first 10 seconds.
   - **AI label:** any AI-generated model, scene or garment visual needs an on-screen `"AI styling concept"` label, the caption line *"AI styling concept preview; check product page for exact shade/fabric"*, and Instagram's AI-info label where available. If the account presents a virtual persona, add an upfront *"AI-generated virtual stylist — not a real person"* disclosure.
   - **Misrepresentation red line:** AI visuals are styling concepts only — never claim or imply they show the real product's fit, fabric, sheen or colour accuracy, and never write "I wore / own / tested this" over them.
5. **India-safe tool guardrails:** No Google Flow. No CapCut. Do not publish outputs from **IDM-VTON (CC BY-NC-SA 4.0 — non-commercial)**, **FLUX.1 [dev] (non-commercial weights)**, or **free cloud AI-video tiers (Kling free, Runway free, Hailuo trial, Luma free — watermarked and/or non-commercial)** in monetized affiliate content. Use FLUX.1 [schnell] (Apache 2.0), Wan 2.2 (Apache 2.0), paid commercial tiers, or ₹0 flat-lay + pan/zoom motion. Free LLM tiers may train on your inputs — don't paste personal or private data.

---

## 1. Market & Product Research Prompts

### Prompt 1.1 — Product Review Red-Flag Auditor
```text
Act as a brutally honest Indian men's fashion buyer.
Analyze these product specs and pasted customer reviews for a men's [ITEM TYPE] priced at ₹[PRICE] on [PLATFORM].

Specs (verified truth source — do not add facts beyond this): [PASTE SPECS]
Reviews (positive + negative, include dates if visible): [PASTE 10-20 REVIEWS]

Return:
1. Fabric reality check (breathability in 35-40°C Indian weather, opacity, shrinkage/pilling risk) — mark any inference as "inferred from reviews"
2. Sizing verdict (true to size / runs small / runs large / best body types) with the review evidence
3. Top 3 honest pros
4. Top 3 real cons or dealbreakers
5. Honest recommendation: BUY / BUY WITH CAVEAT / SKIP
6. One 12-word trust-building line I can safely say in an Instagram Reel (do NOT claim I personally own/wore it)
7. "NOT STATED" list: facts that are missing from the specs and must NOT be claimed in content (e.g., GSM, fabric %, origin)
```

### Prompt 1.2 — Outfit Combo Builder (Budget-Locked)
```text
Build 3 complete men's outfit combinations for [OCCASION: college / café date / smart-casual office / festive] in India during [SEASON: summer / monsoon / winter].
Total outfit budget MUST stay under ₹[BUDGET] (excluding watch if optional).
Audience: Indian men aged 18–26, [SKIN TONE / HEIGHT NOTE optional].
Use only these verified products where listed (do not invent prices or specs): [PASTE OPTIONAL SHORTLIST]

For each combo return:
- Top (type, exact color, recommended fabric, target price range)
- Bottom (fit, exact color, fabric, target price range)
- Footwear (style, color, target price range)
- 1 optional accessory under ₹499
- Why the color palette works
- One common mistake to avoid
- Estimated total cost (clearly labelled "estimate" unless verified prices were supplied)
```

### Prompt 1.3 — Product Truth-Source Card & Garment Truth Block Extractor
```text
You are a product-data QA assistant for @fitcheck.diaries. Convert the pasted listing details into a strict truth-source card. Do NOT guess or fill gaps — use null or "NOT STATED" wherever the listing does not say.

Pasted listing (title, brand, merchant, URL, price/MRP, fabric, fit, colour, sizes, rating/review count, review notes, date/time checked): [PASTE]
Affiliate program + sub-ID: [PASTE]

Return:
1. A JSON object with exactly these fields: reel_id, merchant, affiliate_program, sub_id, product_url, title, brand, price_checked_inr, mrp_inr, price_checked_at, price_overlay_text ("approx. ₹XXX at time of posting — prices vary"), fabric, gsm_if_stated, fit, colour_name, colour_hex, sizes_in_stock, rating, review_count, sizing_note_from_reviews, return_red_flags, visual_type, ai_label_required, garment_truth_block, screenshot_file, qa_status, qa_reviewer, qa_date.
2. One-line Garment Truth Block: [garment type] | colour [name + hex] | fabric [composition] | fit [cut] | collar/neckline | closure & button count | sleeve length/cuff | pockets | print/logo ("none" if none) | hem | other visible details.
3. A "Claims I may safely make" list (max 5) and a "Claims I must NOT make" list (anything NOT STATED, fit guarantees, personal ownership, fabric performance beyond the listing).
```

---

## 2. Hook, Script & Storyboard Prompts

### Prompt 2.1 — Viral Hook Generator (Indian Context)
```text
Generate 15 Instagram Reel hooks (max 10 words each) for the account @fitcheck.diaries (budget men's clothing affiliate, India).
Topic: [TOPIC]
Aesthetic: [College / Streetwear / Old Money / Minimalist]
Tone: Direct, friend-to-friend, zero cringe salesy hype, light Hinglish allowed for 3 options.
Truth-source facts allowed (do not invent numbers): [PASTE 1-3 VERIFIED FACTS, e.g., approx price band, fabric]

Mix these angles:
- 3 Mistake/warning hooks
- 3 Price/value shock hooks (use "approx." where prices vary)
- 3 Indian climate/relatability hooks
- 3 Comparison ("X vs Y") hooks
- 3 Curiosity/checklist hooks

For each hook, also write a 1-line visual opening (first 1.5 seconds). Flag any hook that needs an unverified claim removed.
```

### Prompt 2.2 — 15-Second Reel Script & Storyboard Writer
```text
Write a fast-paced [12–20]-second Instagram Reel storyboard for @fitcheck.diaries.
Goal: [Reach / Saves / Comments / Affiliate Clicks]
Template: [e.g., Price vs Look / 3 Mistakes vs 1 Fix / Honest Review Check — see 06-content-production-sop.md §4]
Visual type: [Real footage / Flat-lay board / AI styling concept (labelled)]
Products (verified facts only — do NOT invent specs; write [NOT STATED] if unknown):
1. [NAME | COLOR | FABRIC | APPROX PRICE | FIT]
2. [NAME | COLOR | FABRIC | APPROX PRICE | FIT]
3. [NAME | COLOR | FABRIC | APPROX PRICE | FIT]

Output a Markdown table with columns:
| Time (sec) | Visual / Framing | On-Screen Text (max 6 words) | Audio / VO Note | Transition |

Then output:
- Hook line + why it lands in under 1.5 seconds
- CTA keyword: [KEYWORD] (shown on-screen from ~second 10, spoken in VO, repeated in caption)
- Disclosure timing plan: where the on-screen "Affiliate" (or "Ad") label sits and for how many seconds (≥3s if Reel ≤15s; ≥1/3 runtime if >15s); verbal disclosure line for the first 10 seconds if VO is used
- AI label line if visual type is AI styling concept: on-screen "AI styling concept" + caption note

Constraints:
- Hook must land in under 1.5 seconds (no intro greeting).
- Visual change every 2–3 seconds.
- Respect IG 9:16 safe zones (top 220px, bottom 420px, right 140px clear of critical text).
- Never claim I personally own/tested/wore the item.
- Prices always written as "approx. ₹XXX".
- End with CTA: "Comment '[KEYWORD]' for exact links."
```

### Prompt 2.3 — Caption, Instagram SEO, ASCI Disclosure & AI Label Generator
```text
Write an Instagram Reel caption pack for @fitcheck.diaries.
Topic: [TOPIC]
Primary SEO keyword phrase: [e.g., budget men's college outfit India]
Comment keyword for DM: [KEYWORD]
Verified product facts (truth source): [PASTE NAME | COLOUR | FABRIC | FIT | APPROX PRICE | CHECKED DATE]
Did we use AI styling visuals? [YES / NO]
Affiliate links used? [YES]
Reel length (seconds): [12–20]

Format (in this exact order):
- Line 1 (MUST start with the disclosure label + scroll-stopper hook containing the keyword, < 125 chars total): e.g., "Affiliate | Budget men's college outfit under ₹1,500 in India — 3 pieces, honest fit notes"
- Line 2: plain-language disclosure: "Affiliate links — I may earn a small commission at no extra cost to you."
- Lines 3–5: short scannable value lines (prices marked "approx. ₹XXX — checked [DATE]", one real sizing/fabric note from reviews; do not invent specs)
- CTA line: "Comment [KEYWORD] and I'll DM the links + sizing note" + fallback ("also saved in bio link under Reel #XX")
- If AI visuals used: "AI styling concept preview; check the product page for exact shade/fabric."
- 3–5 tightly relevant hashtags only (no spam, not used as the disclosure)
- 1 descriptive Alt Text sentence (garment type + colour + aesthetic + India context)

Also output:
1. On-screen disclosure overlay text + timing: "Affiliate" (or "Ad") visible ≥3s if Reel ≤15s, or ≥1/3 of runtime if Reel >15s
2. If AI visuals used: on-screen label text ("AI styling concept") + IG AI-info label reminder
3. A 10-second verbal disclosure line if a voiceover is used: e.g., "Some links are affiliate links — no extra cost to you."
4. A self-check line confirming: no personal ownership claims, no guaranteed fit/fabric claims, no unverified numbers.
```

### Prompt 2.4 — Weekly 7-Reel Slate Planner (Batch Production)
```text
Plan a 7-Reel week for @fitcheck.diaries (Indian men's budget fashion affiliate) using ONLY the templates and pillars in 06-content-production-sop.md and the ideas/hooks already listed there (adapt, don't invent new claims).

Inputs:
- Last 14 days of metrics or "new account" if none: [PASTE OR "new account"]
- Verified products ready in my truth-source library: [PASTE NAME | CATEGORY | APPROX PRICE | MERCHANT | VERIFIED FACT]
- Week number and theme focus: [WEEK / FOCUS]
- Winning aesthetic from last week (if any): [AESTHETIC]

Return a Markdown table:
| Day | Pillar (Reach/Trust/Discovery/Conversion) | Template # | Working Title | Hook # or new hook (max 10 words) | Product(s) | Comment Keyword | Visual Type (Real / Flat-lay / AI concept) | Single Variable Being Tested |

Rules:
- Keep the 4-pillar mix close to 30% Reach / 30% Trust / 25% Discovery / 15% Conversion.
- Every product cell must come from the supplied verified list; write "TBD — verify product" if none fits.
- One keyword per Reel, uppercase, no leading zeros for series (DROP1, DROP2...).
- Mark any Reel planned as an AI styling concept so it gets the AI label.
- Do not reuse a keyword already used for a different product list.
```

---

## 3. Faceless / Flat-Lay & AI Visual Prompts (Non-Flow, Commercial-Safe)

> **Before generating any image:** fill the Garment Truth Block from `product-meta.json`. **Flat-lays in Canva/Figma are the default and lowest-risk format.** AI model/scene visuals are optional styling concepts that must be labelled. Only use models/tools whose licence permits commercial use (FLUX.1 [schnell] = Apache 2.0; FLUX.1 [dev] = non-commercial; **IDM-VTON = CC BY-NC-SA 4.0 non-commercial**). Never feed downloaded merchant photos into a generator without a licence.

### Prompt 3.1 — Clean Editorial Flat-Lay Outfit Board (Lowest Misrepresentation Risk)
```text
Minimalist editorial menswear flat-lay photography arranged neatly on a warm light-beige textured matte studio backdrop.
Items arranged in a clean grid with balanced spacing, matching these verified colours/details exactly (do not add logos, prints, pockets or accessories not listed):
- Top: [EXACT COLOR + HEX, e.g., cream #EFE7D8] [GARMENT, e.g., textured cotton knit polo shirt — collar: [COLLAR], buttons: [COUNT], fit: [FIT]], neatly folded shoulders
- Bottom: [EXACT COLOR + HEX, e.g., dark olive #4A553E] [GARMENT, e.g., relaxed pleated cotton trousers — fit: [FIT], pleats: [YES/NO]], neatly folded
- Footwear: [STYLE, e.g., minimalist off-white leather-look low-top sneakers]
- Accessories: [e.g., slim brown leather strap watch with silver dial, matte black sunglasses]

Soft diffused natural window lighting from the left, crisp gentle shadows, clean e-commerce magazine aesthetic, zero text, zero brand logos, zero watermarks, vertical 9:16 composition leaving clean negative space at top 20% and bottom 25% for caption overlays and disclosure labels.
```

### Prompt 3.2A — Brand Style Muse Persona Sheet (Identity Lock)
*Run once. Save the output JSON + identity text to `assets/brand-model/persona.json` and reuse verbatim in every AI model prompt. If your account is presented as a virtual persona, it must carry an upfront "AI-generated virtual stylist — not a real person" disclosure.*
```text
Act as an AI art director creating a reusable identity sheet for a fictional AI brand muse used ONLY for clearly-labelled "AI styling concept" visuals on an Indian men's budget-fashion Instagram page. The persona is not a real person and must not resemble any real individual or celebrity.

Persona spec (keep fixed):
- Age: 23, Indian man
- Skin tone: medium wheatish
- Build: 5'9" lean-athletic, natural proportions (no exaggerated muscles)
- Hair: neat short black hair; Facial hair: light trimmed stubble
- Expression: relaxed, confident, friendly
- Default setting: minimal sunlit warm-cream plastered wall / modern Indian café courtyard
- Aesthetic: clean, premium, believable, no plastic skin, no heavy airbrushing

Return:
1. A compact "IDENTITY BLOCK" paragraph (60–80 words) that I can paste verbatim into every image prompt, containing all fixed traits above.
2. A "NEGATIVE BLOCK" for the same persona.
3. A "CONSISTENCY SETTINGS" line: seed, sampler, steps, CFG, aspect ratio (9:16), and the recommendation to reuse the same model version.
4. A compliance reminder: outputs must carry the on-screen "AI styling concept" label and may never be described as a real person or as proof of a product's real fit/fabric.
```

### Prompt 3.2B — Consistent Reference Set Generator (4–6 Images)
*Generate these once with the same seed/model/settings from Prompt 3.2A and store as `ref-01-front.png` … `ref-06-fullbody.png`. These are identity anchors, not product content.*
```text
Using the IDENTITY BLOCK and NEGATIVE BLOCK from Prompt 3.2A, generate [1 image per prompt, same seed/sampler/steps/model for all]:
- Image 1: front-facing chest-up portrait, neutral calm expression, plain warm-cream wall, soft morning window light
- Image 2: three-quarter left portrait, same outfit and lighting
- Image 3: three-quarter right portrait, same outfit and lighting
- Image 4: full-body neutral standing pose facing camera, plain neutral base outfit (plain white crew-neck tee, relaxed dark grey trousers, plain white sneakers — no logos), arms relaxed, head-to-toe in frame with headroom
- Image 5: relaxed half-body pose leaning slightly against the same wall, natural hands
- Image 6: casual walking full-body pose, mid-stride, same base outfit

Technical: 50mm lens look, natural morning daylight, realistic fabric drape and wrinkles, neutral muted colour grading, authentic subtle film grain, no exaggerated muscles, no plastic skin, no brand logos, no text, no watermarks, 9:16 vertical.
After generating, list which images keep the same face, hair, skin tone and build; discard and regenerate any that drift.
```

### Prompt 3.3 — Consistent Indian Male Styling Preview (Concept Only, Reference-Locked)
*Use ONLY after Prompt 3.2A/3.2B exist. Attach a reference image from the set if the tool supports image reference/character lock. Always label outputs `"AI styling concept — verify exact fit/fabric on listing"`. Never state or imply this is the creator or that it shows the product's actual fit/fabric.*
```text
Use the attached reference image [ref-01-front.png] as the identity anchor for the fictional AI brand muse. Keep the face, hair, skin tone, build and age exactly consistent with the reference image. Do not redesign the person.

Full-body candid editorial styling concept of the same 23-year-old Indian man (5'9" lean-athletic build) standing against a minimal sunlit warm-cream plastered wall in a modern Indian café courtyard.
Wearing (verified truth block — copy exactly, do not add or remove any feature):
- Top: [EXACT GARMENT DESCRIPTION — color + hex, collar, sleeve length, closure/buttons, fit, fabric texture]
- Bottom: [TROUSER DESCRIPTION — exact cut, color + hex, rise, pleats, pockets]
- Footwear: [FOOTWEAR — exact style and colour]
Locked details: [GARMENT TRUTH BLOCK]. If any detail is not listed above, leave it plain and generic — do NOT invent logos, prints, pockets, zippers, buttons, collars or accessories. Do not change the fit to look slimmer or bulkier than stated.
Natural morning daylight, 50mm lens, realistic fabric behaviour, neutral muted colour grading, authentic film grain, no exaggerated muscles, no plastic skin, no logos, no text, no watermarks, 9:16 vertical aspect ratio with extra headroom and bottom space for UI safe zones and an "AI styling concept" label.
```

### Prompt 3.4 — Product-Accurate AI Garment Preview Built ONLY From Truth Source (No Merchant Photo Fed)
*Use when you have no licensed photo and want a styling preview from listing facts only (never upload a downloaded Amazon/Myntra studio photo as the garment input). Ask for a rack/ghost-mannequin or flat-lay presentation so no human wearer is implied. Compare the output against the listing screenshot before use.*
```text
Create a clean studio "AI styling concept" visual of a single garment using ONLY the verified text description below. Do not reproduce any specific brand's photograph or logo. Do not add, remove or reinterpret any feature.

Garment truth block (verified): [PASTE GARMENT TRUTH BLOCK — garment type | colour name + hex | fabric look | fit | collar/neckline | closure & button count | sleeve length/cuff | pockets | print/logo: none | hem | other details]

Presentation: [ghost-mannequin / neat flat-lay on warm light-beige textured backdrop / hanger on plain warm-cream wall], centred, soft diffused window light from the left, true-to-listing colour, visible fabric texture as described (do not make it glossier, thinner or more luxurious than stated), zero text, zero brand logos, zero watermarks, vertical 9:16 with clean negative space top 20% and bottom 25% for overlays and labels.

After generating, list every visible detail in the image and flag anything that differs from the truth block (collar, buttons, pockets, print, colour, fit).
```

### Prompt 3.5 — Texture & Color-Palette Swatch Visual (For Educational Reels)
```text
Overhead minimalist studio still life showing three neatly folded men's fabric swatches side by side in [COLOR 1 + HEX, e.g., warm cream linen-cotton], [COLOR 2 + HEX, e.g., muted olive twill], and [COLOR 3 + HEX, e.g., espresso brown leather belt accent], resting on a pale limestone surface with soft natural morning sunlight casting subtle shadows. Ultra-clean quiet-luxury lookbook aesthetic, visible realistic weave texture, zero text, zero logos, vertical 9:16 frame. This is a colour-palette illustration, not a product photograph.
```

### Prompt 3.6 — Negative Prompt Block (For FLUX / Fooocus / ComfyUI / SDXL)
```text
text, watermark, signature, fake brand logo, added logo, added print, extra buttons, missing buttons, changed collar, extra pockets, missing pockets, warped zippers, blurry, distorted hands, extra fingers, fused fingers, deformed hands, extra limbs, plastic skin, overly airbrushed, glossy fabric, floating clothes, mismatched shoes, mismatched colours, cropped head, cropped feet, neon oversaturated lighting, messy cluttered background, low resolution, celebrity likeness, real person likeness
```

---

## 4. Non-Flow, Commercial-Safe Image-to-Video Motion Prompts (Optional B-Roll)

> **Licence gate before you paste:** use these prompts ONLY in **local Wan 2.2 (Apache 2.0)** or a **paid commercial-tier** video tool (e.g., paid Kling/Runway/Hailuo/Luma plan). Free cloud tiers — Kling free Basic (variable monthly login credits, watermarked/non-commercial), Runway 125 one-time credits, Hailuo trial, Luma free — are **watermarked and/or non-commercial** and must **not** appear in monetized affiliate Reels. **No Google Flow.** If you don't have a commercial-safe video tool, use Prompt 4.3 (₹0 pan/zoom in VN / Instagram Edits / DaVinci / HyperFrames) — it cannot morph garment details.

### Prompt 4.1 — Subtle Lookbook Camera Push-In
```text
Slow smooth cinematic camera push-in (dolly in) toward the outfit flat-lay on the warm beige backdrop. Gentle shifting natural window sunlight across the fabric weave. Garments remain completely still and unchanged in shape, colour, and details. No morphing, no warping, no added objects, steady 24fps, 4 seconds.
```

### Prompt 4.2 — Subtle Model Turn / Walk-In (Concept Reels Only)
*Only for labelled AI styling concepts; never presented as real try-on footage.*
```text
Subtle natural slow-motion movement: the man shifts weight gently and adjusts his watch cuff with one hand while looking slightly off-camera. Light breeze subtly moves the hem of the cotton shirt. Camera holds a steady gentle zoom-in. Clothing colour, collar, fit, buttons, pockets and print stay strictly locked and identical to the source frame. Face, hair and build stay identical to the source frame. No morphing, no warping, no added objects, 4 seconds.
```

### Prompt 4.3 — ₹0 Still-to-Motion Edit Recipe (No AI Video Tool Needed — Recommended Default)
```text
You are a Reel editor using VN Video Editor / Instagram Edits / DaVinci Resolve Free / HyperFrames. Turn this set of still images into a [12–20]-second 9:16 motion sequence with zero AI morphing risk.

Stills: [LIST IMAGES IN ORDER WITH SHOT TYPE]
Beat/audio: [TRENDING AUDIO / SOFT BEAT / VO]
Text overlays: [ON-SCREEN TEXTS IN ORDER]

For each still return: start/end scale (e.g., 100% → 108%), pan direction (subtle left/right/up), duration in seconds, cut/transition type (hard cut on beat, whip, match cut), and where overlays sit inside safe zones (top 220px, bottom 420px, right 140px clear). Keep every garment detail visually unchanged — only scale and position move. Include a slot for the persistent "Affiliate" label (≥3s if Reel ≤15s; ≥1/3 runtime if >15s) and, if any still is AI-generated, a persistent "AI styling concept" label. End on a clean summary card with the comment keyword. List the final export settings (1080×1920, 30fps, H.264 MP4, high bitrate).
```

---

## 5. Quality Assurance & Anti-Hallucination Gate (Mandatory Before Publishing)

### Prompt 5.1 — Pre-Publish Compliance & Accuracy Auditor (Text Gate)
```text
You are a strict pre-publish compliance and accuracy auditor for @fitcheck.diaries (Indian men's clothing affiliate). Your job is to catch anything that could mislead a buyer or breach ASCI India / platform disclosure rules. Do not rewrite facts to be nicer — flag and fix.

INPUTS
Product truth source (only these facts may be claimed): [PASTE product-meta.json / GARMENT TRUTH BLOCK / specs & price checked date]
Draft script / VO: [PASTE SCRIPT]
Draft caption: [PASTE CAPTION]
On-screen text & overlay plan: [PASTE OVERLAY TEXTS + TIMINGS]
Reel length (seconds): [XX]
Visual type: [Real footage / Flat-lay / AI styling concept]
AI tools used (if any): [TOOL NAMES OR NONE]
Affiliate links used? [YES / NO]  Comment keyword: [KEYWORD]

AUDIT RULES — check every one and cite the exact offending line:
1. UNSUPPORTED CLAIM: any spec, GSM, fabric %, fit guarantee, price, discount, rating or performance claim not present in the truth source (e.g., calling a blend "100% pure linen", inventing "40% off").
2. FAKE OWNERSHIP / TESTIMONIAL: any personal-experience claim ("I wear this daily", "I own this", "best quality I've tested") unless explicitly confirmed true in the truth source.
3. PRICE HONESTY: every price is written as "approx. ₹XXX" with a checked date; no invented MRP, fake discount, or fake scarcity/urgency.
4. AI MISREPRESENTATION: if AI visuals are used, check there is no claim or framing that the AI image shows the real product's fit/fabric/shade, no "try-on" or "me wearing it" implication, and no invented garment features in the on-screen or spoken description.
5. CAPTION DISCLOSURE (ASCI): a permitted label (Affiliate / #Affiliate / #Ad / Sponsored) appears in the first 2 lines of the caption, before any "more" cut, not buried in hashtags or only in bio; plain-language commission note is present.
6. VIDEO DISCLOSURE (ASCI): on-screen "Affiliate" or "Ad" overlay is planned for ≥3 seconds if the Reel is ≤15s, or ≥1/3 of runtime if >15s and <2min; if VO is used, a verbal disclosure appears in the first 10 seconds.
7. AI DISCLOSURE: if AI visuals are used, there is an on-screen "AI styling concept" label + caption line "AI styling concept preview; check product page for exact shade/fabric" + IG AI-info label reminder; if a virtual persona is presented, there is an upfront "AI-generated virtual stylist — not a real person" disclosure.
8. KEYWORD & CTA CONSISTENCY: comment keyword is one uppercase token, appears on-screen and in the caption, and matches the DM automation rule; a bio-link fallback is included.
9. SPAM / HOOK: hashtags are 3–5 and relevant; the hook lands in ≤1.5 seconds with no greeting intro.
10. TOOL & RIGHTS RISK: flag any mention of Google Flow, CapCut, non-commercial tools (IDM-VTON, FLUX.1 [dev], free watermarked AI-video tiers), unlicensed merchant images, or watermarked clips. Flag missing Amazon associate statement if Amazon links are used.

OUTPUT FORMAT
- VERDICT: PASS or FIX REQUIRED
- VIOLATIONS: numbered table | Rule # | Severity (BLOCKER / MAJOR / MINOR) | Exact offending text | Required fix |
- CORRECTED CAPTION: full rewritten caption with disclosure in the first 2 lines, approx. prices with date, CTA, AI note if applicable, 3–5 hashtags, alt text
- ON-SCREEN DISCLOSURE PACK: overlay text + start/end seconds for the "Affiliate" label; AI label text if applicable; verbal disclosure line for VO
- TRUTH-SOURCE DIFF: any claim in the script/caption that is missing from the truth source
```

### Prompt 5.2 — Visual Product-Accuracy Gate (Image vs Listing — Use With a Vision-Capable LLM, Human Has Final Say)
```text
You are a product-accuracy reviewer for @fitcheck.diaries. Compare the generated or edited visual against the official product listing screenshot and truth block. Be nitpicky: your job is to reject anything that misrepresents the product.

Truth block: [PASTE GARMENT TRUTH BLOCK + HEX CODES]
Listing screenshot: [ATTACH / PASTE DESCRIPTION]
Visual to check: [ATTACH IMAGE / FRAME]
Visual type: [Real photo / Flat-lay board / AI styling concept]

Check and answer each with PASS / FAIL / NOT VISIBLE:
1. COLOUR: garment colour and hex family match the listing under neutral light (no olive→teal, cream→stark white, navy→black)
2. SILHOUETTE / FIT: cut matches the stated fit (slim / regular / relaxed / boxy / oversized); no exaggerated drape, thickness, sheen or stretch
3. COLLAR / NECKLINE: type matches (e.g., polo collar, camp collar, crew neck, spread collar)
4. CLOSURE: buttons/zipper/placket count and placement match; none added or missing
5. POCKETS: count, type and placement match; none hallucinated or missing
6. PRINT / LOGO / TEXT: exactly as listed ("none" if none); no invented brand mark
7. SLEEVES / HEM / OTHER: sleeve length, cuffs, hem, pleats, rise match the listing
8. HUMAN ANATOMY (if a person is shown): hands/fingers, face symmetry, eyes, teeth, ears, laces, seams look natural; same identity as the reference set across frames
9. AI LABEL: "AI styling concept" label present (if AI visual) and no framing that implies real fit/fabric proof
10. WATERMARK / ARTEFACTS: no tool watermarks, stray text, warped edges or merged garments

OUTPUT:
- VERDICT: PASS or REJECT
- FAIL ITEMS with what differs and what to change in the prompt/composite
- SAFEST FIX: regenerate with corrected prompt, switch to a flat-lay/card, or drop the visual
```

---

## 6. Analytics & Optimization Prompts

### Prompt 6.1 — Weekly Performance Analyst
```text
Act as an Instagram growth analyst for @fitcheck.diaries (men's fashion affiliate, India).
Analyze this week's Reel metrics (columns follow the 4-layer tracking sheet in 09-conversion-funnel.md §6):
[PASTE CSV/TABLE: Reel ID | Topic | Pillar | Length (s) | Views | Reach | 3s Hold % | Avg Watch Time (s) | Saves | Shares | Comments | Profile Visits | Follows | DM Triggers | DM Link Clicks | Bio Link Clicks | (optional) Confirmed Orders]

Return:
1. Top 2 winners and an exact hypothesis for WHY they worked (hook vs topic vs format vs CTA vs length) — cite the metric differences
2. Bottom 2 performers and the single variable most likely causing drop-off
3. 3 concrete experiments for next week (change only 1 variable per experiment; state the metric that decides success)
4. 1 format to turn into a recurring series
5. Derived rates where the inputs exist: Save Rate (saves/reach), Comment Keyword Rate (dm_triggers/views), DM→Link Click Rate (dm_link_clicks/dm_triggers), Overall View-to-Click Rate ((dm_link_clicks + bio_link_clicks)/views)
6. Sample-size warning for any Reel with < 500 views (treat results as directional, not conclusive)
```

### Prompt 6.2 — Comment-to-DM Reply Pack Writer
```text
Write 3 friendly, short, non-spammy Instagram DM auto-reply templates for @fitcheck.diaries (India).
Keyword triggered: [KEYWORD]
Reel # and short title: [REEL #XX | SHORT TITLE]
Bundle / Product (verified facts only): [NAME + APPROX PRICE RANGE + SIZING NOTE]
Link placeholder: [AFFILIATE_OR_COLLECTION_LINK]

Rules:
- Under 350 characters each
- Include the sizing caveat placeholder (e.g., "Check the size chart — runs slightly slim")
- Include a brief affiliate note ("Affiliate link — no extra cost to you")
- Include 1 helpful follow-up question to spark a genuine reply (helps deliverability)
- Deliver the links immediately — do not require a follow before sending on the first message
- No pushy urgency tricks, fake scarcity, or guaranteed fit/quality claims
- Do not use link shorteners forbidden by the affiliate program (e.g., no bit.ly for Amazon); keep Amazon's native short link and tag
- Respect Meta's 24-hour messaging window and the 750 Private Replies/hour account ceiling; no more than one optional follow-up
```
