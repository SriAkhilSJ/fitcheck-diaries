# Phase 4: Operating Workflow Reverse-Engineering & YouTube Reference Library
**Project:** `fitcheck.diaries` (Indian Men's Fashion Instagram Affiliate Business)
**Research Scope:** Publicly documented end-to-end affiliate production, AI fashion content, automation, compliance, and analytics workflows + verified YouTube/official documentation library.
**Verification Date:** December 21, 2026
**Link Re-Verification Date:** December 21, 2026 (54 canonical links: 31 YouTube + 23 docs/pricing pages; see Section 6)

> [!IMPORTANT]
> **Critical Stack Constraint — Google Flow Excluded:** **Google Flow is excluded from the active stack per project requirement.** No recommended workflow in this document uses or recommends Google Flow. Where image-to-video tools are compared, it is noted once as excluded; all active pipelines use non-Flow alternatives (Kling AI, Runway, Hailuo/MiniMax, Luma Dream Machine, and open-source Wan 2.1/2.2 via ComfyUI).

> [!NOTE]
> **India-Specific Editing Constraint — CapCut Ban:** CapCut has been officially blocked in India since July 2020 under Section 69A of the IT Act and is unavailable on Indian app stores. All India-ready mobile Reel editing workflows below prioritize **VN Video Editor**, **Instagram Edits** (Meta's free 4K no-watermark app available in India), **DaVinci Resolve Free** (desktop), and **HyperFrames** (open-source HTML-to-video).

---

## 1. Methodology & Verification Disclaimer

1. **Demonstrated vs. Inferred Distinction**
   - **`[DEMONSTRATED WORKFLOW]`**: Steps directly shown or documented in a cited public YouTube tutorial, official vendor documentation, GitHub repository, or platform policy page retrieved during research.
   - **`[INFERRED WORKFLOW]`**: Industry-standard synthesis connecting multiple publicly documented tools/steps where no single creator or competitor publicly discloses their full internal SOP. **No private access to any competitor's backend, analytics, ad account, or proprietary workflow is claimed.**
2. **Creator Income Claims Disclaimer**
   - Several YouTube tutorials cited for *technical mechanics* contain promotional or exaggerated earnings claims in titles/descriptions (for example, `"10x earnings"` or monetization promises). Every such claim is flagged **`[UNVERIFIED CREATOR CLAIM]`** and must **not** be used for financial forecasting.
3. **Link & Fact Verification (re-checked 21 December 2026)**
   - **YouTube (31 links):** All **30 YouTube video URLs** returned HTTP 200 from YouTube's public `oembed` API with the exact title and creator/channel name shown in Section 4; the **1 official channel** (`@Wishlink`) returned HTTP 200 with page title "Wishlink - YouTube" (`oembed` is not available for channel pages). An earlier research pass excluded one candidate video that returned `401 Unauthorized` on oEmbed; it is not listed here.
   - **Docs, repos & pricing pages (23 links, including 8 added during this audit):** 22 returned HTTP 200 (one via a `302` redirect to its canonical Amazon help topic; the ASCI document is served as `application/pdf`), and 1 (ManyChat help article) returned HTTP `403` to scripted clients due to bot protection — its content was confirmed via the search index and the URL was retained. No dead links remain. Full per-link results are in Section 6.
   - **Timestamps:** This document makes **no claims about specific video timestamps** (no `mm:ss` markers are cited or implied). Tutorials are linked for technique discovery only; no claim is made that every step was watched end-to-end, and "Teaches" lines summarise the topic from the video title/description.
   - **Pricing & rules snapshot:** Pricing, free-tier caps, commission rates, API rate limits, and regulatory rules are a **point-in-time snapshot (21 December 2026)** of publicly retrieved web documentation. SaaS pricing and platform limits change frequently (for example, Kling AI's free-credit policy changed during 2026 — see Sections 2.7 and 3); re-verify on the vendor's checkout/docs page before spending money or scaling automation.
4. **Google Flow Exclusion**
   - Per project requirement, **Google Flow (excluded from active stack per project requirement)** is omitted from all recommended workflows, tool stacks, and tutorials. The only mention of Flow in Section 2 is the explicit exclusion note in 2.7; no workflow recommends it.
5. **CapCut Exclusion for India Operations**
   - CapCut is **not** part of any recommended workflow. It appears only in the ban notice, the pricing matrix ("BANNED IN INDIA"), and one tutorial explicitly marked *reference technique only* (Section 4, item 28).

---

## 2. Step-by-Step Reverse-Engineered Workflows

### Quick-Reference End-to-End Pipeline

```mermaid
flowchart LR
    A["1. Trend & Product Discovery"] --> B["2. Affiliate Setup & Selection"]
    B --> C["3. Real Shoot OR AI Model + VTO"]
    C --> D["4. Non-Flow Image-to-Video"]
    D --> E["5. Reel Edit (VN / Edits / Resolve / HyperFrames)"]
    E --> F["6. IG SEO Caption + ASCI/AI Disclosure"]
    F --> G["7. Schedule (Meta Business Suite)"]
    G --> H["8. Comment-to-DM (Wishlink / Zorcha / SuperProfile)"]
    H --> I["9. Track Sub-IDs, UTMs & Returns"]
```

---

### 2.1 Product Sourcing & Trend Discovery
- **Label:** `[INFERRED WORKFLOW]` (individual tools are publicly documented; combining them into a weekly men's fashion SOP is industry synthesis).
- **Source:** Web research synthesizing Google Trends, Instagram Reels discovery, Wishlink creator storefront browsing, and Myntra Studio shoppable feeds.
- **Step-by-Step Process:**
  1. **Macro Demand Check (Weekly):** Use **Google Trends (India region)** to monitor rising men's apparel search terms (e.g., *oversized shirts for men*, *cargo streetwear India*, *linen shirts*, *wedding/festive kurtas*) and filter seasonal timing across Tier-1 and Tier-2 demand.
  2. **Platform Trend Validation:** Browse **Instagram Reels** audio/styling trends and **Myntra Studio** shoppable lookbooks to verify which silhouettes, color palettes, and price brackets are currently getting high saves/comments.
  3. **Retailer Shortlist:** Pull live SKUs from **Wishlink** (250+ integrated Indian brands including Myntra, Amazon India, Nykaa, Flipkart, Ajio, Meesho), **EarnKaro**, **Lehlah**, or direct **Amazon.in** pages.
  4. **Build Content Backlog:** Log 15–30 candidate SKUs per week into a tracking sheet grouped by content angle (*Under ₹999*, *Office Casual*, *Festive/Wedding*, *Old Money Basics*).
- **Tools Used:** Google Trends, Instagram Reels, Myntra Studio, Wishlink app, Google Sheets.
- **Inputs / Outputs:**
  - *Inputs:* Seasonal calendar, Indian men's fashion keywords, target price bands.
  - *Outputs:* Weekly shortlisted SKU backlog (URL, brand, price, occasion, trend hook).
- **Free & Paid Alternatives:**
  - *Free:* Google Trends, Instagram Explore/Saved collections, Myntra Studio, Wishlink app.
  - *Paid:* Third-party trend/analytics suites (not required at launch).
- **Limitations:** Google Trends reflects search intent, not real-time Myntra/Ajio conversion velocity or stock availability. Fast-moving viral SKUs often go out of stock in popular sizes (M/L) within days.

---

### 2.2 Affiliate Platform Registration & Approval
- **Label:** `[DEMONSTRATED WORKFLOW]` (documented in official Wishlink, Lehlah, EarnKaro, and Amazon Associates India tutorials/guides).
- **Source:** Wishlink tutorial (`RPx6DJWSho0`), Praghya Chaturvedi (`O7PWAbmr3DY`, `4Yh6GsQDnes`), RajeshMauryaTech (`3GEKKbGa9oU`), Amazon Associates India Operating Agreement.
- **Step-by-Step Process:**
  1. **Prepare Instagram Account:** Switch `@fitcheck.diaries` to a **Professional (Creator or Business)** account and connect it to a **Facebook Page** (required for Meta scheduling and official Comment-to-DM APIs).
  2. **Start with Low-Barrier Aggregators (Day 1):**
     - **Wishlink:** Install creator app → OTP mobile signup → link Instagram/YouTube/Facebook → access 250+ partner brands (Myntra, Amazon India, Nykaa, Flipkart, Ajio, Meesho) with no high follower threshold for basic link generation (some brand campaigns require higher engagement).
     - **EarnKaro:** Mobile OTP signup → generate profit links for Flipkart, Myntra, Ajio (note: Amazon via EarnKaro requires separate in-app approval). Minimum payout threshold: **₹10** confirmed profit.
  3. **Add Lehlah (Optional / Growth Stage):** Apply on Lehlah app; while general affiliate links are accessible, campaign briefs and higher-paying D2C partnerships typically favor active micro-creators (~5,000–10,000+ followers).
  4. **Apply to Amazon Associates India (Direct):** Add your Instagram handle (and storefront/website if applicable), generate store tracking ID (`yourtag-21`), and complete KYC/PAN/bank details for TDS and payout compliance.
  5. **Keep Tax & Payout Docs Ready:** Indian bank account + PAN card (for TDS compliance across Indian networks).
- **Tools Used:** Wishlink Creator App, EarnKaro, Lehlah, Amazon Associates India Central.
- **Inputs / Outputs:**
  - *Inputs:* Public Instagram Creator/Business handle, linked Facebook Page, mobile number (OTP), PAN, Indian bank details.
  - *Outputs:* Active affiliate dashboards, Wishlink storefront URL, Amazon tracking ID (`-21`).
- **Free & Paid Alternatives:** All four platforms are **free to join** (no creator subscription fee verified).
- **Limitations:** Direct **Amazon Associates India** Apparel & Accessories standard fixed fee is only **1.50%** (shoes/luggage **1.25%**, watches/beauty **1.75%**), far lower than many aggregator campaign slabs (e.g., EarnKaro advertises up to 8%–12% Flipkart, up to 8%–10% Myntra, up to 10%–11% Ajio depending on tier/campaign/new vs. existing user). Aggregator commissions lock only *after* return windows close (typically 35–75 days on EarnKaro).

---

### 2.3 Product Research & Selection (Filtering)
- **Label:** `[INFERRED WORKFLOW]` (filtering rules synthesize verified commission rates and fashion return-rate mechanics).
- **Source:** Amazon Associates India Fee Schedule, EarnKaro rate cards, fashion e-commerce return-rate research (30%–40% online fashion returns; ~70% fit/style/appearance mismatch).
- **Step-by-Step Process:**
  1. **Commission & AOV Gate:** Prioritize networks/brands paying higher net margins on your SKU. Compare Wishlink/EarnKaro Myntra/Ajio rates (often up to 8%–11%+ depending on campaign/new user) against Amazon.in's **1.50% Apparel & Accessories** fixed rate. Avoid promoting ultra-low-ticket basics on Amazon.in where 1.50% yields pennies per order.
  2. **Price Band Fit:** Match Indian men's impulse-buy bands (commonly ₹399–₹1,499 for Reel hauls; higher AOV ₹1,500–₹4,000 for curated festive/blazer/sneaker edits).
  3. **Rating & Review Filter:** Check customer ratings and photo reviews (fit, fabric stiffness, color accuracy) to reduce size-related disappointment and returns.
  4. **Size/Stock Check:** Verify core men's sizes (M, L, XL) are in stock before filming or generating AI visuals.
  5. **Return-Rate Risk Check:** Deprioritize fragile tailoring, ultra-slim silhouettes, or deceptive seller photos with high sizing variance — fashion returns/cancellations **reverse your affiliate commission** in subsequent payout cycles.
- **Tools Used:** Myntra/Ajio/Amazon product pages, Wishlink/EarnKaro dashboards, Google Sheets scoring table.
- **Inputs / Outputs:**
  - *Inputs:* Raw SKU shortlist.
  - *Outputs:* Approved "ready to shoot / generate" product sheet with verified stock, commission slab, backup link, and key sizing note (e.g., "size up for relaxed fit").
- **Free & Paid Alternatives:** Manual spreadsheet scoring (free) vs. automated scraping/alerting (risky against retailer ToS — avoid unauthorized scraping).
- **Limitations:** Exact SKU-level return rates are hidden from affiliates; you must infer risk from customer photo reviews and your own **confirmed vs. pending** earnings ratio over time.

---

### 2.4 Fashion Photography & Real-Footage Production (Zero-Budget + Copyright Caution)
- **Label:** `[INFERRED WORKFLOW]` (zero-budget lighting hacks reflect publicly shared Indian mobile photography tips; copyright cautions reflect platform ToS).
- **Source:** Indian mobile photography search results; Amazon Associates & Myntra/Ajio copyright terms research.
- **Step-by-Step Process:**
  1. **Zero-Budget Smartphone Shoot (Safest & Highest Trust):**
     - *Lighting:* Stand near a large balcony/window during golden hour (acts as a natural softbox). Indoors, use a full-brightness white laptop/second-phone screen as a fill light, or bounce sunlight with a dressing mirror. At night, diffuse a study lamp with translucent cloth.
     - *Shots:* Capture 3–5s vertical 9:16 clips (full-body fit check, mid-shot fabric texture close-up, collar/stitching detail, movement/walk clip) so viewers see real drape and fit.
     - *Low-Capital Sourcing:* Film items you already own, borrow from friends, order/shoot ethically (check return policies; avoid abusing returns), or apply for brand seeding/UGC cohorts (e.g., Myntra Ultimate Glam Clan).
  2. **CRITICAL COPYRIGHT CAUTION — Brand / Retailer Images:**
     - **Amazon.in:** Downloading and re-uploading product images violates copyright and the Operating Agreement. Amazon has **deprecated SiteStripe's Image and Text+Image HTML features globally**; only dynamic PA-API serving (requiring qualifying sales first) or **original photography / brand press kits** are compliant.
     - **Myntra / Ajio:** Studio shots and model photos belong to the brands/platforms. Raw downloading and reposting as your own grid content risks copyright strikes and affiliate bans. Prefer original UGC, explicit creator-hub assets, or official native Instagram product tagging where eligible.
- **Tools Used:** Smartphone camera (9:16, 1080p/4K), tripod/stacked books, natural window light.
- **Inputs / Outputs:**
  - *Inputs:* Physical garments, natural light setup.
  - *Outputs:* Original 9:16 B-roll clips and stills owned 100% by `fitcheck.diaries`.
- **Free & Paid Alternatives:** Free (smartphone + daylight) vs. paid (ring light / softbox / lav mic / wardrobe budget).
- **Limitations:** Buying every featured garment upfront creates cash-flow friction at zero budget — which is why some pages explore AI model/VTO hybrids (subject to strict ASCI disclosure and accuracy risks in Sections 2.5, 2.6, and 5).

---

### 2.5 AI Influencer / Consistent Model Creation
- **Label:** `[DEMONSTRATED WORKFLOW]` for the ComfyUI/FLUX/Fooocus techniques (publicly demonstrated across the cited tutorials); `[INFERRED WORKFLOW]` for the Indian-male-persona adaptation, specific dataset-size ranges (15–30 images), and VRAM tiers (general community guidance, not a single cited source).
- **Source:** Mickmumpitz (`MbQv8zoNEfY`), Quanta AI Labs (`OgSh1yN4TMU`), pixaroma (`n_x44pTLpak`), AI Voice Tutor (`75buuLeT-Q8`).
- **Step-by-Step Process:**
  1. **Define Base Persona:** Specify a consistent male Indian fashion persona (age range, skin tone, hairstyle, facial hair, build, neutral clothing like plain white/black tee + jeans) so downstream virtual try-on maps cleanly.
  2. **Generate Character Sheet (Angles & Expressions):**
     - *ComfyUI + FLUX route:* Generate multi-angle shots (front, 3/4, side, full-body neutral pose, studio lighting) using FLUX (`FLUX.1 [schnell]` is Apache 2.0 commercial-friendly; `FLUX.1 [dev]` weights have a non-commercial license — verify terms before commercial use).
     - *Beginner/Fooocus route:* Use Fooocus Image Prompt + Inpaint + face-consistency swaps to build a seed dataset locally.
  3. **Train a Consistent LoRA (Best Consistency):** Curate 15–30 clean, consistent images → train a character LoRA locally (e.g., Flux Gym) or via an online trainer (as shown in `n_x44pTLpak` and `OgSh1yN4TMU`).
  4. **Deploy with Pose & Control:** Load the character LoRA inside ComfyUI alongside ControlNet/OpenPose and upscalers to output repeatable base model frames in various outfits/settings.
- **Tools Used:** ComfyUI, Fooocus, Flux Gym, FLUX.1 (`schnell` vs `dev` — check license), ControlNet/OpenPose.
- **Inputs / Outputs:**
  - *Inputs:* Persona prompt, 15–30 multi-angle base images (dataset).
  - *Outputs:* Trained `.safetensors` character LoRA + library of clean base model poses for virtual try-on.
- **Free & Paid Alternatives:**
  - *Free/Local:* Fooocus + ComfyUI + `FLUX.1 [schnell]` (requires **8–12 GB VRAM** quantized GGUF/NF4, **14–16 GB VRAM** FP8, **24–32 GB VRAM** unquantized FP16/BF16).
  - *Paid/Cloud:* Online LoRA trainers and cloud GPU platforms (pay-per-run).
- **Limitations:** High local GPU barrier for FLUX (12B parameters); `FLUX.1 [dev]` weights carry a non-commercial license; AI personas **must be disclosed as AI-generated** under ASCI India rules (Section 5). Overly glossy/plastic skin reduces trust on Indian fashion Reels.

---

### 2.6 AI Image Generation & Virtual Try-On (VTO)
- **Label:** `[DEMONSTRATED WORKFLOW]` (publicly demonstrated in Kling AI VTO and ComfyUI IDM-VTON tutorials; Fashn.ai and fal.ai documented via official pricing/API docs). **Licence gate:** IDM-VTON code/weights are **CC BY-NC-SA 4.0 (non-commercial)** and `FLUX.1 [dev]` weights are non-commercial — private learning only, NOT for monetized affiliate Reels; use real footage/flat-lays, paid commercial-licensed APIs (verify terms), or Apache-2.0 `FLUX.1 [schnell]`/Wan 2.2 locally.
- **Source:** Creative AI Show (`l0kDjteBRVw`), AIFuzz (`2qHoTufvIgU`), `TemryL/ComfyUI-IDM-VTON` GitHub, Fashn.ai docs, fal.ai Virtual Try-On APIs docs.
- **Step-by-Step Process:**
  1. **Prepare Two Clean Inputs:**
     - *Human/Model Image:* Clear full-body or upper-body shot of your base model (recommended **3:4** aspect ratio, ~768×1024 for IDM-VTON) in neutral fitted clothing.
     - *Garment Image:* Flat-lay or isolated garment image (**note copyright risk** if sourced from Amazon/Myntra without permission — use licensed assets, brand kits, or original flat-lays).
  2. **Choose VTO Engine:**
     - **IDM-VTON (Open Source / Local ComfyUI — LICENCE WARNING: code + weights are CC BY-NC-SA 4.0, non-commercial; private learning/research ONLY — NOT for monetized affiliate Reels):** Clone `TemryL/ComfyUI-IDM-VTON` → auto-mask target clothing via Segment Anything (SAM) → map body posture via DensePose → supply garment image + short text description (e.g., *"long sleeve striped cotton shirt"*) → run IDM-VTON node. (Recommended GPU: **16 GB+ VRAM**.)
     - **Kling Kolors Virtual Try-On:** Hosted on Kling ecosystem or `fal.ai` API (strong draping & pose handling; ~$0.07/run typical API benchmark noted on fal.ai).
     - **Fashn.ai (Commercial API/App):** Proprietary fashion VTO (v1.6 / Max) with strong logo/text preservation and garment category parameters (tops/bottoms/dresses); priced at **$0.075/credit** (min 100 credits = $7.50; 1–5 credits/image).
  3. **Quality Check Against Real Garment:** Inspect collar shape, button count, stripe/print alignment, logos, color temperature, and fabric drape. Reject any frame that hallucinates details or makes cheap polyester look like tailored linen.
- **Tools Used:** ComfyUI + `ComfyUI-IDM-VTON`, Kling Kolors VTO, Fashn.ai, `fal.ai`.
- **Inputs / Outputs:**
  - *Inputs:* Base model image + garment image + short garment description.
  - *Outputs:* Composite dressed-model lookbook image ready for carousel posts or Image-to-Video animation.
- **Free & Paid Alternatives:**
  - *Free/Local (learning only — non-commercial):* IDM-VTON in ComfyUI (CC BY-NC-SA 4.0 — **not permitted for monetized affiliate content**; requires ≥16 GB VRAM). For monetized try-on use real footage/flat-lays or a paid commercial-licensed API after verifying terms.
  - *Paid/API:* Fashn.ai ($0.075/credit, min $7.50), `fal.ai` (pay-per-run / compute-second billing for IDM-VTON/Kolors/Cat-VTON).
- **Limitations:** 2D diffusion VTO **cannot solve sizing or real fabric physics**; overselling drape/texture fuels expectation mismatch and **raises return rates** (destroying affiliate commissions). Complex Indian ethnic layering (sherwanis, dupattas, nehru jackets) often distorts masks.

---

### 2.7 Image-to-Video Workflows (Non-Flow Stack)
- **Label:** `[DEMONSTRATED WORKFLOW]` (Kling AI and Wan 2.2 demonstrated in cited tutorials; Runway free/Standard credits verified on the official Runway pricing page). Hailuo/MiniMax and Luma Dream Machine figures are search-summary pricing snapshots — re-check vendor pages before purchase.
- **Source:** Jason Gandy (`gpPSYsbSuGU`), Creative AI Show (`l0kDjteBRVw`), MDMZ (`CfdyO2ikv88`), Wan 2.2 official blog (`wan.video/blog/wan2.2`), Kling AI membership page, Runway pricing page, Hailuo/MiniMax & Luma pricing comparisons.
- **Step-by-Step Process:** *(Google Flow is excluded from this stack.)*
  1. **Import Final Dressed Image:** Upload the verified static outfit image (from real shoot or VTO) into your chosen generator.
  2. **Select Engine Based on Budget & Hardware:**
     - **Kling AI (Cloud):** Strong character consistency & fashion motion control (motion brush / reference walk). **Free Basic tier (snapshot 21 Dec 2026):** outputs are watermarked, non-commercial, with slower peak queues; Kling's membership page no longer lists a fixed daily credit allowance for free accounts — free users claim a variable **monthly login credit pack** (valid 31 days; independent checks in Nov–Dec 2026 reported anywhere from 10 to 66 credits/month). The widely repeated **"66 credits/day"** figure describes a superseded free-tier policy; daily login credits are now listed as a paid-subscriber perk. **Paid Standard:** 660 credits/month (~$6.99 first-month promo, then ~$8.80/mo; list ~$10/mo).
     - **Wan 2.2 / 2.1 (Open Source / Local ComfyUI):** Apache 2.0 open-source MoE video model (`720p @ 24fps`, T2V & I2V). 5B variant runs on consumer GPUs (e.g., RTX 4090) — **100% free locally**; also accessible via third-party web wrappers with trial credits.
     - **Hailuo AI / MiniMax (Cloud):** Strong realistic fabric/hair physics; one-time expiring signup trial credits (watermarked). API option ~$0.08/sec (standard tier; pricing snapshot — re-verify).
     - **Runway (Cloud):** Cinematic fashion camera control; **125 one-time free credits** (no monthly refill, watermarked). Paid Standard $15/mo (625 credits; Gen-4.5 ~12 credits/sec).
     - **Luma Dream Machine (Cloud):** Fluid camera motion; limited free tier credits with watermark/standard queue.
  3. **Write Focused Fashion Motion Prompt:** Use `Subject + Minimal Natural Motion + Camera + Lighting` (e.g., *"Indian male model taking one calm step forward, slight natural turn to show shirt drape, subtle fabric movement, handheld editorial camera slow push-in, daylight"*). Avoid extreme spinning/jumping that warps logos or buttons.
  4. **Generate 3–5 Second Clips & Stitch:** Export short 5-second micro-clips and combine them in your Reel editor rather than forcing a single 15-second generation.
- **Tools Used:** Kling AI, Wan 2.2 (ComfyUI), Hailuo AI (MiniMax), Runway, Luma Dream Machine.
- **Inputs / Outputs:**
  - *Inputs:* High-res 9:16/3:4 outfit still + motion prompt (or driving pose reference).
  - *Outputs:* 3–5s animated fashion B-roll clips.
- **Free & Paid Alternatives:** Local Wan 2.2 (free if GPU available) or Kling free Basic monthly login credits / Runway 125 one-time credits / Hailuo trial (free watermarked testing ONLY — non-commercial; amounts vary and are a 21 Dec 2026 snapshot) vs. paid Kling Standard (~$8.80/mo regular; $6.99 first-month promo; 660 credits/mo), Hailuo Standard (~$10.50–$14.99/mo — unverified search snapshot), Runway Standard ($15/mo monthly or $12/mo billed annually; 625 credits/mo).
- **Limitations:** Free cloud tiers **watermark outputs and restrict commercial use** (confirmed for Kling Basic and Runway Free on vendor/review pages, Dec 2026) — unusable for clean brand-safe affiliate Reels once monetizing. AI video motion can subtly morph garment patterns/buttons between frames. Free-credit policies change without notice (Kling's did in 2026), so never plan production capacity around a free-tier number.

---

### 2.8 Reel Editing (India-Safe Stack: VN, Instagram Edits, DaVinci Resolve, HyperFrames)
- **Label:** `[DEMONSTRATED WORKFLOW]` for VN Video Editor and HyperFrames (shown in the cited tutorials and official HyperFrames repo). The DaVinci Resolve finishing path is **vendor-documented** (Blackmagic's official product page) rather than shown in a cited video. CapCut is cited once for *reference technique only* and is excluded from India operations.
- **Source:** Ka Production (`kNlTz-NUJQ0`), Jayanta Bhai (`42PKrsenQEc`), Justin Brown – Primal Video (`_5x8Jk6DE24`), Alex Hitt (`BvsdfVQJ7X4`), `github.com/heygen-com/hyperframes`, Blackmagic Design DaVinci Resolve product page, Meta Instagram Edits product page, Christian Omeshun (`eZ4w0xYMNW4` — *reference technique only; CapCut banned in India*).
- **Step-by-Step Process:**
  - **Path A — Mobile Fast Workflow (Recommended Daily):** Use **VN Video Editor** or **Meta's Instagram Edits** (both free in India, no forced watermark, **Edits supports up to 4K export**):
    1. Set canvas to **9:16 (1080×1920)**; import outfit clips (hook → full fit → close-up detail → price/CTA).
    2. Beat-sync cuts/outfit transitions to trending audio (VN multi-track timeline, curve speed, keyframes, chroma/cutouts).
    3. Add bold **hook text overlay** in the first 1.5s + auto-captions (Edits has built-in auto-captions & noise reduction).
    4. Insert **mandatory ASCI disclosure overlay** (visible ≥3s for Reels ≤15s; ≥1/3 of runtime for 15s–2min; entire product segment for >2min; see Section 5) + final CTA card (*"Comment FIT for links"*).
    5. Remove VN's default outro clip before exporting at 1080p/30fps or 60fps.
  - **Path B — Desktop Color & Pro Finishing:** Use **DaVinci Resolve Free** (no watermark, up to **UHD 3840×2160 @ 60fps**, 8-bit formats) for vertical timeline color grading so garment colors remain true-to-life (critical to reduce color-mismatch returns).
  - **Path C — Programmatic / Templated Motion Overlays (Batching):** Use **HyperFrames** (open-source Apache 2.0 HTML/CSS/GSAP → headless Chrome → FFmpeg MP4 renderer). Build reusable HTML Reel templates (price badges, fit ratings, comparison tables, lookbook title cards) and batch-render via `npx hyperframes check` → `preview` → `render` with zero per-render cloud fees.
- **Tools Used:** VN Video Editor, Instagram Edits app, DaVinci Resolve Free, HyperFrames CLI (`Node.js v22+`, `FFmpeg`). *(CapCut excluded from India ops due to Section 69A ban; it is not used in Paths A–C.)*
- **Inputs / Outputs:**
  - *Inputs:* Raw smartphone/AI clips, trending audio track, product specs/prices, HTML template data (for HyperFrames).
  - *Outputs:* Exported 9:16 MP4 (no watermark, accurate garment color, hook + CTA + disclosure overlays).
- **Free & Paid Alternatives:** All four recommended tools (VN core, Instagram Edits, DaVinci Resolve Free, HyperFrames OSS) are **$0**. Paid upgrades: DaVinci Resolve Studio ($295 / ~₹31,980 one-time for 10-bit/Magic Mask/AI noise reduction).
- **Limitations:** DaVinci Resolve Free lacks 10-bit codec support, Magic Mask, AI noise reduction, and multi-GPU acceleration. HyperFrames excels at motion graphics, overlays, captions, and structured templates — not manual live-action color grading.

---

### 2.9 Caption Generation & Instagram SEO
- **Label:** `[DEMONSTRATED WORKFLOW]` (Instagram SEO practices demonstrated in cited video & official platform statements; AI drafting step is standard `[INFERRED WORKFLOW]`).
- **Source:** Click Ankit (`LBGkJuoFtws`), Adam Mosseri / Instagram 5-hashtag cap updates, ASCI disclosure requirements.
- **Step-by-Step Process:**
  1. **Draft Caption Structure (via Gemini/ChatGPT Free + Human Edit):**
     - *Line 1 (Before "More" fold):* **Mandatory Affiliate/AI Disclosure** (e.g., `#Affiliate | AI model preview — garment link in DM`) + punchy curiosity hook.
     - *Body (2–4 natural lines):* Descriptive **keyword-rich sentences** Indian men actually search (e.g., *"budget oversized linen shirt for men under ₹999 for summer office outfits"*).
     - *CTA Line:* Single explicit keyword trigger matching your Auto-DM tool (e.g., *"Comment `LINEN` to get the exact Myntra & Amazon links in your DM."*).
  2. **Hashtag Rule (Max 5):** Instagram officially **capped hashtags at 5 per post/Reel** (excess tags are ignored). Adam Mosseri has stated hashtags do *not* meaningfully boost reach — they act strictly as **categorization labels**. Use **3–5 hyper-specific niche tags** (e.g., `#mensfashionindia #oversizedshirt #summeroutfitsmen #budgetfashionindia`).
  3. **Custom Alt Text:** Under *Advanced Settings → Write Alt Text*, write a natural descriptive sentence mentioning garment type, color, occasion, and style keywords (no comma-stuffed keywords).
  4. **Profile & On-Screen Indexing:** Include primary keyword in IG Display Name (e.g., `FitCheck Diaries | Men's Fashion India`), speak/display keywords on-screen (Instagram indexes captions, on-screen text, and audio speech-to-text), and remember public professional posts can be **indexed by Google/Bing**.
- **Tools Used:** Gemini (free), ChatGPT (free), Instagram native Alt Text & caption editor.
- **Inputs / Outputs:**
  - *Inputs:* Product specs, price, occasion, DM trigger keyword.
  - *Outputs:* SEO-optimized caption (with upfront disclosure), 3–5 niche hashtags, natural alt text.
- **Free & Paid Alternatives:** Gemini free / ChatGPT free (sufficient for captions) vs. paid ChatGPT Plus ($20/mo) / Gemini AI Pro ($19.99/mo).
- **Limitations:** Over-relying on generic AI captions produces robotic phrasing that tanks watch-time/comment intent. Always manually verify prices, fabric claims, and disclosure placement within the **first 2 lines**.

---

### 2.10 Scheduling & Publishing
- **Label:** `[DEMONSTRATED WORKFLOW]` (Meta Business Suite walkthroughs verified in cited videos; Buffer/Metricool limits verified from official pricing/help docs).
- **Source:** Wonderful Ida (`0ba3MWOB7J0`), True North VR (`FspT5biqG9I`), Meta Business Suite, Buffer, and Metricool official docs.
- **Step-by-Step Process:**
  1. **Choose Scheduler:**
     - **Meta Business Suite (Recommended Free Default):** $0, up to **25 posts/Reels per day**, schedule up to **30 days ahead** (desktop & mobile; requires Business/Creator IG linked to FB Page).
     - **Instagram Native App Scheduler:** Free, quick mobile scheduling for individual Reels.
     - **Buffer Free / Metricool Free (Optional):** Use only if cross-posting across 3 channels (Buffer Free: max **10 queued posts/channel** at a time) or if you want Metricool's single-brand planner/analytics (Metricool Free: max **20 posts/month** total).
  2. **Upload & Configure:** Upload final 9:16 MP4 → paste SEO caption + disclosure + 3–5 hashtags → upload crisp **9:16/4:5 profile-grid-safe cover thumbnail** → enable alt text (note: some desktop schedulers limit trending audio selection; if using IG-native licensed audio, save as Draft in IG/Edits and post natively!).
  3. **Verify Auto-DM Rule Before Publishing:** Activate your post-specific or global keyword automation in Wishlink Engage / Zorcha / SuperProfile *before* or immediately upon publish.
- **Tools Used:** Meta Business Suite, Instagram App, Buffer, Metricool.
- **Inputs / Outputs:**
  - *Inputs:* Final MP4, cover thumbnail, SEO caption, scheduled IST peak slot.
  - *Outputs:* Queued/published Instagram Reel with live cover & tracking hook.
- **Free & Paid Alternatives:** Meta Business Suite ($0, generous caps) vs. Buffer / Metricool paid tiers for deep batching & multi-brand reporting.
- **Limitations:** Desktop scheduling via Meta Business Suite / APIs can restrict certain trending copyrighted Instagram music tracks and native Stickers/Product Tags compared to posting natively from the Instagram app.

---

### 2.11 Affiliate Link Placement & Link-in-Bio Tools
- **Label:** `[DEMONSTRATED WORKFLOW]` (storefront & linking rules verified via Wishlink/Lehlah tutorials and Amazon Associates India Operating Agreement).
- **Source:** Wishlink (`RPx6DJWSho0`, `O7PWAbmr3DY`), Lehlah (`4Yh6GsQDnes`), Amazon Associates India Linking Requirements & Disclosure docs, Linktree & Beacons pricing docs.
- **Step-by-Step Process:**
  1. **Primary Channel — Automated DM Link:** Deliver direct product or curated multi-item collection links straight to the commenter's DM (lowest friction vs. "check link in bio").
  2. **Secondary Channel — Bio Storefront:**
     - Place your **Wishlink/Lehlah curated storefront URL** directly in bio (supports multi-product collections for hauls), OR
     - Build a hub with **Linktree Free** (unlimited outbound links, 28-day analytics cap, Linktree branding) or **Beacons Free** (unlimited links, affiliate quick-add grids, media kit; note Beacons charges a **9% fee** on *internal store sales*, **not** on outbound affiliate redirects).
  3. **Tertiary Channel — Stories & Highlights:** Post daily outfit Stories using Instagram **Link Stickers** and group evergreen categories into Story Highlights (*Under ₹999*, *Shirts*, *Shoes*, *Festive*).
  4. **Amazon Associates Strict Link Rules:**
     - **NO opaque link shorteners / cloaking:** You must *not* disguise the fact that a link leads to Amazon.in. Use Amazon's native **`amzn.to`** shortener (SiteStripe text link) with your intact `-21` tag rather than cloaked redirects.
     - **Bio Disclosure:** Include verbatim *"As an Amazon Associate I earn from qualifying purchases."* in your Instagram bio / landing page.
     - **Link-Level Disclosure:** Add `(ad)`, `(paid link)`, or `#CommissionsEarned` visibly beside links.
- **Tools Used:** Wishlink Storefront, Lehlah Storefront, Linktree Free, Beacons Free, Amazon SiteStripe (`amzn.to`), custom landing page (optional).
- **Inputs / Outputs:**
  - *Inputs:* Raw Myntra/Ajio/Flipkart/Amazon product URLs.
  - *Outputs:* Tracked affiliate links, multi-item outfit collections, compliant bio link hub.
- **Free & Paid Alternatives:** Wishlink/Lehlah storefronts ($0), Linktree Free ($0), Beacons Free ($0 for external links), or self-hosted custom HTML/Next.js bio page (Vercel free tier — gives full UTM control & zero third-party branding).
- **Limitations:** Linktree Free keeps only 28 days of click history. Instagram's in-app browser drops login sessions for Amazon/Myntra occasionally, slightly reducing mobile checkout conversion versus deep-linked app redirects.

---

### 2.12 Comment-to-DM Automation
- **Label:** `[DEMONSTRATED WORKFLOW]` (publicly demonstrated in Wishlink Engage, Lehlah, ManyChat, and SuperProfile tutorials; Meta limits verified via Meta developer docs).
- **Source:** Wishlink (`BIXTBezXKWc`), Praghya Chaturvedi (`O7PWAbmr3DY`, `4Yh6GsQDnes`), Stewart Gauld (`Kcq44QBUGTo`), GSD Solutions (`nwndBHNNo2E`), ZanVerse (`wv8-CAeAG7s`), Click Ankit (`2SGeHGKIpeQ`), Meta Messenger Platform Rate Limiting docs, ManyChat/Zorcha/SuperProfile/LinkDM pricing docs.
- **Step-by-Step Process:**
  1. **Connect via Official Meta Graph API Only:** Authorize your Instagram Professional account (linked to FB Page) inside a Meta-approved tool. Never use browser bots or unofficial scraping tools.
  2. **Pick the Right Free/Low-Cost Tool for India:**
     - **Wishlink Engage:** Native to Wishlink — best zero-setup option when all featured SKUs are Wishlink partner brands.
     - **Zorcha Free (₹0):** **Unlimited automations & unlimited DMs/contacts** for comment-to-DM, basic analytics, basic queue.
     - **SuperProfile AutoDM Free (₹0):** **Unlimited comment-to-DM on Reels & Posts** (1 IG account, 1 keyword per automation, link-in-bio store, up to **10 form leads**, AutoDM on Stories/DMs/Lives, SuperProfile branding; product selling is drafts-only). Snapshot 21 Dec 2026: paid entry plan is **Basic ₹499/mo** (₹99 first month; adds 500 AI credits, product selling, no branding, 3 scheduled posts/mo); next tier Grow ₹1,999/mo.
     - **LinkDM Free ($0):** **1,000 DMs/mo** (1 IG account; Pro $19/mo for 25,000 DMs).
     - **ManyChat Free ($0):** **Capped at just 25 Active Contacts/month** (4 live automations, 2 channels, branding on first DM) — *only useful as a test drive*, because a single viral Reel exhausts 25 contacts in minutes! Paid Essential starts ~$17/mo (250 contacts) and Pro ~$39/mo (2,500 contacts).
  3. **Configure Trigger & Typo-Proofing:** Select target Reel/Post → choose distinctive keyword (e.g., `FIT42`, `LINEN`) rather than everyday words → use *"Contains"* matching (when supported) or backup keyword variants.
  4. **Craft Public Reply + DM Payload:**
     - *Public comment reply (rotate 3–5 variations):* *"Sent to your DM! Check message requests if hidden."*
     - *Opening DM:* Short, conversational, delivers **immediate clickable product link(s)** + brief sizing tip + clear disclosure (`Affiliate link — I may earn a small commission at no extra cost`).
  5. **Test Before Traffic:** Comment from a secondary account to confirm DM delivery speed, broken-link check, and button rendering.
- **Tools Used:** Wishlink Engage, Lehlah Auto-DM, Zorcha, SuperProfile AutoDM, LinkDM, ManyChat.
- **Inputs / Outputs:**
  - *Inputs:* Live Reel/Post ID, keyword trigger, tracked affiliate link(s), disclosure copy.
  - *Outputs:* Automated public reply + Private Reply DM containing clickable affiliate links.
- **Free & Paid Alternatives:** Zorcha Free / SuperProfile Free / Wishlink Engage ($0) vs. SuperProfile Basic (₹499/mo; ₹99 first month; Grow ₹1,999/mo), Zorcha Pro (₹1,199/mo; ₹899/mo quarterly; ₹799/mo annual), LinkDM Pro ($19/mo), ManyChat Essential/Pro (~$17–$39/mo). *(21 Dec 2026 snapshot.)*
- **Limitations & Meta Rate Limits:**
  - **Official Meta Ceiling:** **750 Private Replies per hour per Instagram Professional account** for comments on posts/Reels (documented on Meta Messenger Platform rate limiting docs; exceeding triggers API errors such as code `613` / `80002`).
  - **Safe Vendor Pacing:** Many automation tools self-throttle at **~200 DMs/hour** — **`[UNVERIFIED INDUSTRY CONVENTION]`**: "200/hr" is widely cited as a vendor pacing / general Graph API Business Use Case (BUC) convention, **not** a Meta-published Private Reply limit and not independently verified here. It is used only as a conservative internal throttle to queue viral spikes within the 7-day private reply window and reduce spam-flag risk.

---

### 2.13 Analytics & Revenue Tracking
- **Label:** `[INFERRED WORKFLOW]` (individual tools — Wishlink/EarnKaro dashboards, Amazon `ascsubtag`, n8n Community Edition, Google Sheets — are publicly documented; combining them into a unified unit-economics sheet is synthesis).
- **Source:** Wishlink analytics tutorial (`nZ-fSyoEybA`), Amazon Associates sub-ID docs, EarnKaro earnings cycle docs, n8n Community Edition license/architecture docs.
- **Step-by-Step Process:**
  1. **Standardize Naming & Sub-IDs:** Give every Reel a unique ID (e.g., `FC-2026-014`).
     - *Amazon.in:* Append `&ascsubtag=fc_2026_014_dm` (check Earnings → Sub-ID Reports) or use separate Tracking IDs for Bio vs. DM vs. Stories.
     - *Custom Bio Page / Outbound Links:* Tag with `utm_source=instagram&utm_medium=reel_dm&utm_campaign=fc_014` (note: external UTMs help your own landing-page click analytics, while retailers rely on affiliate sub-IDs/Wishlink collections for commission attribution).
  2. **Weekly Funnel Sheet (Google Sheets):** Track per Reel:
     `Reel ID | Date | Format (Real/AI) | SKU & Brand | Price | Views | Saves | Comments | DMs Sent | Link Clicks | Pending Orders | Confirmed Orders | Returns/Cancelled | Net Commission (₹) | RPM (₹/1k Views)`
  3. **Track Return-Adjusted Profit:** Separate **Pending** vs. **Confirmed** commissions (Amazon deducts refunds/cancellations in subsequent payouts; EarnKaro/Wishlink confirm after 35–75 day return windows). Compare *Real Footage vs. AI VTO* on both **CTR** and **return-adjusted net commission**.
  4. **Optional Automation (n8n Self-Hosted Community Edition):** When click volume justifies automation, run self-hosted **n8n Community Edition** (unlimited executions, free under Sustainable Use License for internal use; VPS ~$10–$20/mo) with a Webhook → Code parser → batched SQLite/Google Sheets sync (batch writes every ~5 min to stay under Google Sheets' 60 req/min API limit) + Looker Studio dashboard.
- **Tools Used:** Instagram Insights, Wishlink/EarnKaro/Amazon Central dashboards, Google Sheets, Looker Studio (free), optional n8n Community Edition.
- **Inputs / Outputs:**
  - *Inputs:* IG Insights exports, affiliate click/order CSVs, sub-ID reports.
  - *Outputs:* Reel-level EPC (earnings per click), net RPM, format ROI comparison, winning-SKU re-promo list.
- **Free & Paid Alternatives:** Google Sheets + native dashboards ($0) vs. self-hosted n8n on VPS ($10–$20/mo) vs. paid BI/affiliate SaaS.
- **Limitations:** Cross-device attribution drops (viewer sees Reel on phone, buys later on desktop or inside Amazon app without clicking link again). Retailer validation delays (30–75 days) hide true cash profit for newly posted Reels.

---

## 3. Tool Pricing & Free-Tier Matrix

*Pricing snapshot: **21 December 2026**. All prices/limits reflect publicly retrieved web documentation on that date (USD unless marked; Indian prices include GST where the vendor page shows it). Vendors change pricing and free tiers without notice — verify the live vendor page before purchasing or building capacity on a free tier.*

| Category | Tool | Verified Free Tier / Cost | Key Free-Tier Limits & Caveats | Paid Entry Tier |
| :--- | :--- | :--- | :--- | :--- |
| **Affiliate Networks** | **Wishlink** | ₹0 to join | No subscription fee; commissions vary by brand/category (typically ~4%–20%+). Includes Wishlink Engage Auto-DM. | Revenue-share (no SaaS fee) |
| **Affiliate Networks** | **EarnKaro** | ₹0 to join | Min payout **₹10**; Amazon requires in-app approval; 35–75 day confirmation window. | Revenue-share |
| **Affiliate Networks** | **Lehlah** | ₹0 to join | General links open; higher brand briefs typically target 5k–10k+ follower micro-creators. | Revenue-share |
| **Affiliate Networks** | **Amazon Associates IN** | ₹0 to join | Apparel & Accessories **1.50%** fixed fee (Shoes **1.25%**, Watches/Beauty **1.75%**); returns deducted; PA-API requires qualifying sales. | Revenue-share |
| **Auto-DM (IG API)** | **Zorcha** | **₹0 / forever** | **Unlimited** automations, DMs & contacts on free tier; basic queue & analytics. Advanced flows locked. An 8% platform fee applies only to sales of Zorcha-hosted digital products, not to outbound affiliate links. | Pro ₹1,199/mo (₹899/mo quarterly; ₹799/mo annual) |
| **Auto-DM (IG API)** | **SuperProfile AutoDM** | **₹0 / forever** | Unlimited comment-to-DM on Reels/Posts; **1 IG account, 1 keyword per automation, link-in-bio store, up to 10 form leads**, AutoDM on Stories/DMs/Lives; branding tag; product selling drafts-only. | Basic ₹499/mo (₹99 1st mo; 500 AI credits, no branding, 3 scheduled posts); Grow ₹1,999/mo |
| **Auto-DM (IG API)** | **LinkDM** | **$0 / forever** | **1,000 DMs/mo**, 1 IG account; basic post/reel/story automation; branding & auto-replies limited. | Pro $19/mo (25k DMs, 3 accts) |
| **Auto-DM (IG API)** | **ManyChat** | **$0** (test only) | **25 Active Contacts/mo**, 4 live automations, 2 channels, branding on 1st DM; no WhatsApp/SMS/Email/AI. | Essential ~$17/mo (250 contacts); Pro ~$39/mo (2,500) |
| **Link-in-Bio** | **Linktree** | **$0 / forever** | Unlimited outbound links; **28-day analytics cap**, Linktree branding, no direct digital sales. | Starter ~$9/mo; Pro ~$17/mo |
| **Link-in-Bio** | **Beacons** | **$0 / forever** | Unlimited links, affiliate quick-add grid, media kit; branding remains; **9% fee on internal store sales** (0% on outbound affiliate links). | Creator $10/mo; Plus $30/mo |
| **AI Image / Local** | **FLUX.1 [schnell]** | **$0** (open weights) | **Apache 2.0** commercial use allowed. VRAM: 8–12 GB (GGUF Q4/NF4), 14–16 GB (FP8), 24–32 GB (FP16/BF16). | Local hardware / cloud GPU |
| **AI Image / Local** | **FLUX.1 [dev]** | **$0** (open weights) | **Non-commercial license** on raw weights/fine-tunes — verify before commercial use. Same VRAM needs as Schnell. | Custom BFL commercial license |
| **Virtual Try-On** | **IDM-VTON (ComfyUI)** | **$0** (open source) | **CC BY-NC-SA 4.0 — non-commercial; private learning only, NOT for monetized affiliate Reels.** Local GPU **≥16 GB VRAM** recommended; heavy model downloads (10–25 min initial setup). | Cloud GPU / `fal.ai` pay-per-run (commercial terms per provider) |
| **Virtual Try-On** | **Fashn.ai** | Small signup trial credits | Ongoing use requires paid top-up; **$0.075/credit** (min 100 credits = **$7.50**), 1–5 credits/image. | Monthly tiers from $19/mo |
| **Virtual Try-On** | **fal.ai (Kolors / VTO)** | Initial dev signup credit | Prepaid serverless consumption (~$0.07/run Kolors v1.5; compute-second billing e.g. ~$0.00111/s on some VTO models). Failed runs not charged. | Pay-as-you-go |
| **AI Video (Non-Flow)** | **Kling AI** | **Free Basic: variable monthly login credits** | No fixed daily allowance listed by Kling as of 21 Dec 2026; independent checks (Nov–Dec 2026) reported 10–66 credits/month, 31-day validity. Outputs **watermarked, non-commercial**, slower peak queues. Old "66 credits/day free" claim is outdated — daily login credits are a subscriber perk. | Standard 660 credits/mo: $6.99 1st month promo, then ~$8.80/mo (list ~$10/mo) |
| **AI Video (Non-Flow)** | **Wan 2.1 / 2.2** | **$0** (Apache 2.0) | Open-source local (720p @ 24fps; 5B runs on RTX 4090 class GPU); web wrappers offer limited trial credits. | Local GPU / wrapper credits |
| **AI Video (Non-Flow)** | **Runway** | **125 credits one-time** | **No monthly refill**, does not expire, watermarked. Gen-4.5 ~12 credits/sec (confirmed on Runway pricing page, 21 Dec 2026). | Standard $15/mo monthly or $12/mo billed annually (625 credits/mo); API $0.01/credit (search snapshot) |
| **AI Video (Non-Flow)** | **Hailuo AI (MiniMax)** | Expiring signup trial | One-time trial credits, watermarked, no monthly refill. *(Unverified search snapshot — confirm on vendor page.)* | Standard ~$10.50–$14.99/mo (1,000 credits); API ~$0.08/s *(snapshot)* |
| **AI Video (Non-Flow)** | **Luma Dream Machine** | Limited web credits | Watermarked / standard queue priority (verify live credit allowance; not re-verified in 21 Dec 2026 audit). | Paid tiers on Luma website |
| **Reel Editing** | **VN Video Editor** | **$0** | No forced watermark (removable outro clip); multi-layer, keyframes, HSL. Pro packs/cloud paid. | Optional VN Pro |
| **Reel Editing** | **Instagram Edits (Meta)** | **$0** (in India) | **No watermark, up to 4K export**, auto-captions, noise reduction, cutouts. Some AI tools roll out regionally. | Free |
| **Reel Editing** | **DaVinci Resolve Free** | **$0** (no watermark) | Capped at **UHD 3840×2160 @ 60fps**, 8-bit codecs; no Magic Mask / AI noise reduction / multi-GPU. | Studio $295 (~₹31,980) one-time |
| **Reel Editing** | **HyperFrames (OSS)** | **$0** (Apache 2.0) | Local Node.js v22+ & FFmpeg + headless Chrome; HTML/CSS/GSAP → deterministic MP4. | Free |
| **Reel Editing** | **CapCut** | **BANNED IN INDIA** | Blocked since July 2020 (Section 69A IT Act); not on Indian app stores. Do not rely on VPNs. | N/A in India |
| **Scheduling** | **Meta Business Suite** | **$0** | Up to **25 posts/Reels per day**, **30 days ahead**; requires IG Professional + FB Page. | Free |
| **Scheduling** | **Buffer** | **$0 / forever** | **10 queued posts/channel** at once, 3 channels max. | Paid tiers per channel |
| **Scheduling** | **Metricool** | **$0 / forever** | **20 posts/month** planner limit, 1 brand (excludes X & LinkedIn). | Starter / Advanced |
| **Copy & Design** | **Canva / Figma** | **$0** | Canva: 5 GB, 1 brand kit (3 colors), ~20 AI uses/mo, no BG remover. Figma Starter: 3 team files, 3 pages/file, 500 AI credits/mo. | Canva Pro $18/mo; Figma Pro $16–$20/mo |
| **Copy / LLM** | **ChatGPT / Gemini** | **$0** | Rate-limited free models (ChatGPT Free ~500MB file lib; Gemini free web + rate-limited AI Studio API where data may train models). | ChatGPT Go $8 / Plus $20; Gemini AI Plus $4.99 / Pro $19.99 |
| **Automation / BI** | **n8n Self-Hosted CE** | **$0** (OSS license) | **Unlimited executions**; internal use only (Sustainable Use License). Google Sheets API cap 60 req/min. | VPS ~$10–$20/mo |

> **Pricing rows re-verified on official vendor pages on 21 Dec 2026:** Zorcha (free unlimited plan; Pro ₹1,199 / ₹899 quarterly / ₹799 annual), SuperProfile (free tier now includes AutoDM on Stories/DMs/Lives with 10 form leads; paid entry is **Basic ₹499/mo**, ₹99 first month, not "Creator"), LinkDM (Free 1,000 DMs/mo; Pro $19/mo, 25,000 DMs, 3 accounts), Runway (125 one-time non-expiring credits; Standard $15/mo or $12/mo annual, 625 credits), Fashn.ai ($0.075/credit, $7.50 minimum = 100 credits; app plans from $19/mo), ManyChat (Free 25 Active Contacts/mo; Essential ~$17/mo, Pro ~$39/mo — via search index; help page bot-blocked). Rows for Hailuo, Luma, ManyChat tiers, Meta Business Suite caps, Buffer, Metricool, Canva, Figma, ChatGPT/Gemini, n8n, VPS, and Fashn/fal.ai per-run rates are **search-summary snapshots not individually re-verified on vendor pages on 21 Dec 2026** — confirm at checkout. Kling AI's free-credit policy was corrected in this audit (see row above and Section 2.7).

---

## 4. Curated YouTube Tutorial & Documentation Reference Library

*Re-verified 21 December 2026: every YouTube video title and creator name below matches the HTTP 200 response from YouTube's public `oembed` API; the channel page returned HTTP 200 with title "Wishlink - YouTube" (`oembed` is not available for channel pages). "Teaches" lines summarise the topic from the title/description — the videos were not watched end-to-end and **no timestamps are claimed**. Creator income/growth claims in titles are flagged **`[UNVERIFIED CREATOR CLAIM]`**.*

### A. Wishlink, Lehlah, EarnKaro & Indian Affiliate Setup
1. **[Wishlink — Official YouTube Channel](https://www.youtube.com/@Wishlink)**
   - Official brand tutorials, creator tips, and Wishlink Engage announcements.
2. **[How to start with Wishlink? A step by step guide | Wishlink Tutorial](https://www.youtube.com/watch?v=RPx6DJWSho0)** — *Wishlink*
   - Teaches: Official creator app signup, linking social handles, creating collections, and getting started with brand partner links.
3. **[Wishlink Engage | Comments & DM ko automatic karein | Game changing feature for 10x earnings](https://www.youtube.com/watch?v=BIXTBezXKWc)** — *Wishlink*
   - Teaches: Configuring Wishlink Engage to auto-DM affiliate links on comment triggers.
   - Caveat: **`[UNVERIFIED CREATOR CLAIM]`** — *"10x earnings"* in title is promotional marketing, not a guaranteed multiplier.
4. **[Complete Wishlink Tutorial 2026: How to Upload Videos, Get Commission Links & Auto DM Setup](https://www.youtube.com/watch?v=O7PWAbmr3DY)** — *Praghya Chaturvedi*
   - Teaches: End-to-end walkthrough of uploading videos, generating commission links, and enabling Auto-DM.
5. **[How to use Wishlink affiliate? Step by Step guide. Earn as a Creator | Stylingtipswithvagisha](https://www.youtube.com/watch?v=kWzjedlRvL0)** — *Styling tips With vagisha*
   - Teaches: Beginner creator onboarding and bio/link workflow.
6. **[Wishlink Se Paisa Kaise Kamaye 2026 | Wishlink Affiliate Program Full Tutorial | Affiliate Earning](https://www.youtube.com/watch?v=ue4I1s7ca8E)** — *Rohit Raj YT*
   - Teaches: Hindi walkthrough of Wishlink affiliate setup and link sharing.
   - Caveat: **`[UNVERIFIED CREATOR CLAIM]`** — Treat any earnings examples as unverified creator claims.
7. **[📈 Wishlink App Tutorial 2026 🚀 | Affiliate Program & Commission कैसे मिलेगा? | Complete Guide](https://www.youtube.com/watch?v=nZ-fSyoEybA)** — *Quicki Twinkle*
   - Teaches: Hindi guide to Wishlink commission dashboard and tracking.
8. **[How to Use Lehlah App for Affiliate Marketing & Enable Auto DM (Step-by-Step Guide)](https://www.youtube.com/watch?v=4Yh6GsQDnes)** — *Praghya Chaturvedi*
   - Teaches: Lehlah storefront setup, link creation, and Auto-DM configuration.
9. **[🔥 Lehlah App से Affiliate Marketing शुरू करें! 💰📱Account कैसे बनाएं और Product Link कैसे Create kare](https://www.youtube.com/watch?v=CEPnU1N415U)** — *Rakhi Shukla*
   - Teaches: Hindi beginner setup for Lehlah accounts and product links.
10. **[EarnKaro App Se Amazon Affiliate Marketing Kaise Kare? | Full Tutorial Hindi](https://www.youtube.com/watch?v=3GEKKbGa9oU)** — *RajeshMauryaTech*
    - Teaches: Hindi EarnKaro signup and generating Amazon/multi-brand affiliate links.

### B. Comment-to-DM Automation (ManyChat, SuperProfile & Alternatives)
11. **[Manychat Tutorial 2026 | Automate Social Media Marketing (Instagram DM on Autopilot)](https://www.youtube.com/watch?v=Kcq44QBUGTo)** — *Stewart Gauld*
    - Teaches: Connecting Instagram to ManyChat and building Comment-to-DM automation flows.
    - Caveat: Check ManyChat's **25 Active Contacts/mo Free Plan cap** (many older tutorials assume legacy 1,000-contact limits).
12. **[ManyChat Tutorial: Instagram Comment-to-DM Automation for Events](https://www.youtube.com/watch?v=nwndBHNNo2E)** — *GSD Solutions*
    - Teaches: Keyword trigger configuration, `"Contains"` typo-proofing, and opening DM design.
13. **[How To Setup Instagram DM Automation 2026 | SuperProfile Auto DM Setup | Affordable DM Tool](https://www.youtube.com/watch?v=wv8-CAeAG7s)** — *ZanVerse*
    - Teaches: Connecting IG Professional account and configuring SuperProfile AutoDM triggers for Indian creators.
14. **[Superprofile Autodm Setup | Instagram Automation | Comment Automation 😍](https://www.youtube.com/watch?v=2SGeHGKIpeQ)** — *Click Ankit*
    - Teaches: Quick Hindi/English setup for Reel comment-to-DM replies on SuperProfile.
15. **[Best ManyChat Alternatives 2026 ($7280 In Bonuses + Discounts)](https://www.youtube.com/watch?v=M67nSWdMQ_k)** — *Vil Vas - Software Reviews*
    - Teaches: Comparing alternative DM automation platforms vs. ManyChat pricing.
    - Caveat: **`[UNVERIFIED CREATOR CLAIM]`** — *"$7280 In Bonuses + Discounts"* is a promotional/affiliate hook.

### C. AI Consistent Influencer, Flux LoRA & Virtual Try-On
16. **[Create CONSISTENT CHARACTERS for your projects with FLUX! (ComfyUI Tutorial)](https://www.youtube.com/watch?v=MbQv8zoNEfY)** — *Mickmumpitz*
    - Teaches: Generating character sheets, training Flux LoRAs (Flux Gym), and keeping consistent identity in ComfyUI.
17. **[AI Influencer LoRA Tutorial in ComfyUI | AI Influencer Part 2 | Quanta AI Labs](https://www.youtube.com/watch?v=OgSh1yN4TMU)** — *Quanta AI Labs*
    - Teaches: Dataset preparation, LoRA training settings, and repeatable social-media influencer shots in ComfyUI.
18. **[ComfyUI Tutorial Series Ep 28: Create Consistent Characters with Flux + Train Loras Online](https://www.youtube.com/watch?v=n_x44pTLpak)** — *pixaroma*
    - Teaches: Consistent characters with FLUX, online LoRA training, ControlNet/OpenPose, and upscalers.
19. **[Ai Influencers with Consistent Faces Made Easy – Fooocus Tutorial](https://www.youtube.com/watch?v=75buuLeT-Q8)** — *AI Voice Tutor*
    - Teaches: Beginner-friendly local face consistency using Fooocus before scaling to LoRA training.
20. **[IDM VTON ComfyUI workflow](https://www.youtube.com/watch?v=2qHoTufvIgU)** — *AIFuzz*
    - Teaches: Running open-source IDM-VTON inside ComfyUI to map garments onto a target model image.
21. **[Make Fashion Come Alive - Fashion Model Video Generator - Kling AI Virtual Try-On](https://www.youtube.com/watch?v=l0kDjteBRVw)** — *Creative AI Show*
    - Teaches: Combining virtual try-on outputs with Kling AI motion generation for fashion clips.

### D. Non-Flow Image-to-Video (Kling AI & Open-Source Wan 2.2)
22. **[Kling AI Tutorial | The Complete Guide (Beginner to Pro)](https://www.youtube.com/watch?v=gpPSYsbSuGU)** — *Jason Gandy*
    - Teaches: Kling AI image-to-video prompts, camera/motion control, and workflow tips.
23. **[How To Use WAN 2.2 in ComfyUI: The BEST FREE AI Video Model](https://www.youtube.com/watch?v=CfdyO2ikv88)** — *MDMZ*
    - Teaches: Setting up Alibaba's Apache 2.0 open-source **Wan 2.2** image-to-video model locally in ComfyUI.

### E. Reel Editing (VN, HyperFrames & Reference Editing)
24. **[VN Video Editor - Complete Tutorial For Beginners!](https://www.youtube.com/watch?v=_5x8Jk6DE24)** — *Justin Brown - Primal Video*
    - Teaches: Core timeline cutting, keyframes, text, audio, and export settings in VN Video Editor.
25. **[Instagram Trending Fashion Reels Editing In Vn App | Viral Fashion Reels Video Kaise Banaye](https://www.youtube.com/watch?v=kNlTz-NUJQ0)** — *Ka Production*
    - Teaches: Fashion Reel beat-sync cuts, speed ramps, and text styling inside VN App (India-safe).
26. **[Dress Change Transition Video Kaise Banate Hai | Dress Change Video Kaise Banaye | VN app](https://www.youtube.com/watch?v=42PKrsenQEc)** — *Jayanta Bhai*
    - Teaches: Outfit-change transition timing in VN App for men's/women's fit-check Reels.
27. **[Hyperframes Animation Agent Ai Tutorial: HeyGen Video Editing Cli Examples and Docs](https://www.youtube.com/watch?v=BvsdfVQJ7X4)** — *Alex Hitt*
    - Teaches: Programmatic HTML-to-MP4 rendering using HeyGen's open-source HyperFrames CLI & agent workflow.
28. **[How To Edit Your Fashion Reels with CapCut | ASHONTAY](https://www.youtube.com/watch?v=eZ4w0xYMNW4)** — *Christian Omeshun*
    - Teaches: Fashion Reel pacing and lookbook assembly concepts (adapt steps inside **VN Video Editor** or **Instagram Edits** because CapCut is banned in India).

### F. Instagram SEO & Meta Business Suite Scheduling
29. **[Instagram SEO 2026 Explained 🔥 Rank Your Posts on Explore & Google ( MY SECRET )](https://www.youtube.com/watch?v=LBGkJuoFtws)** — *Click Ankit*
    - Teaches: Keyword placement in profile/captions, alt text, and search discovery (cross-check hashtag advice against Instagram's 5-tag limit).
30. **[How To Edit & Schedule Instagram Reels on a Desktop Using Meta Business Suite](https://www.youtube.com/watch?v=0ba3MWOB7J0)** — *Wonderful Ida*
    - Teaches: Desktop uploading, trimming, cover selection, captioning, and scheduling Reels in Meta Business Suite.
31. **[How to Schedule Reels on Instagram with Meta Business Suite](https://www.youtube.com/watch?v=FspT5biqG9I)** — *True North VR*
    - Teaches: Centralized calendar planning and scheduled publishing via Meta's free native suite.

### G. Key Official Docs & Open-Source Repositories
*(All links below were re-checked with live HTTP requests on 21 Dec 2026; see Section 6 for per-link results and verification dates.)*
- **Meta Messenger Platform Rate Limiting (750 Private Replies/hr per Instagram Professional account):** https://developers.facebook.com/documentation/business-messaging/messenger-platform/overview/rate-limiting — HTTP 200; page text confirms "750 calls per hour per Instagram Professional account for private replies to comments on Instagram posts and reels."
- **Amazon Associates India Advertising Fee Schedule (1.50% Apparel):** https://affiliate-program.amazon.in/help/node/topic/GRXPHT8U84RAYDXZ — HTTP 200 (canonical target of the former `/help/operating/advertisingfees/` URL, which returns a 302 redirect).
- **Amazon Associates India Linking Requirements:** https://affiliate-program.amazon.in/help/operating/linking — HTTP 200.
- **ASCI Influencer Guidelines PDF (India, includes virtual/material connection disclosures):** https://www.ascionline.in/social/wp-content/uploads/2025/04/ASCI-Influencer-Guidelines.pdf — HTTP 200, served as `application/pdf`.
- **ManyChat Free Plan Help Article (25 Active Contacts limit):** https://help.manychat.com/en/articles/17742189-free-plan — HTTP **403** to scripted clients (bot protection); article confirmed live via search index (updated 29 Oct 2026).
- **LinkDM Pricing:** https://www.linkdm.com/pricing — HTTP 200; confirms Free 1,000 DMs/mo and Pro $19/mo.
- **SuperProfile India Pricing:** https://superprofile.bio/in/pricing — HTTP 200; confirms Free tier, Basic ₹499/mo (₹99 first month), Grow ₹1,999/mo.
- **Metricool Pricing:** https://metricool.com/pricing/ — HTTP 200.
- **Buffer Pricing:** https://buffer.com/pricing — HTTP 200.
- **Zorcha India Pricing:** https://zorcha.com/in/pricing/ — HTTP 200; confirms Free unlimited plan and Pro ₹1,199 / ₹899 quarterly / ₹799 annual.
- **fal.ai Virtual Try-On APIs (Kolors / IDM-VTON / Cat-VTON):** https://fal.ai/explore/virtual-try-on-apis — HTTP 200.
- **Fashn.ai Pricing:** https://fashn.ai/pricing — HTTP 200; confirms $0.075/credit, $7.50 minimum (100 credits), app plans from $19/mo, 10 free trial credits.
- **Kling AI Membership / Pricing:** https://kling.ai/app/membership/membership-planPricing — HTTP 200 (credit/pricing figures are JS-rendered; values in this file come from search-indexed vendor content and Dec 2026 third-party checks — snapshot only).
- **Runway Pricing:** https://runway.com/pricing — HTTP 200; confirms Free 125 one-time credits, Standard $15/mo ($12/mo annual), 625 credits/mo, Gen-4.5 12 credits/sec, free-plan watermark.
- **ComfyUI-IDM-VTON GitHub (`TemryL`):** https://github.com/TemryL/ComfyUI-IDM-VTON — HTTP 200.
- **Wan 2.2 Official Blog:** https://wan.video/blog/wan2.2 — HTTP 200.
- **Black Forest Labs Open Weights Licensing (`FLUX.1`):** https://bfl.ai/open-weights — HTTP 200.
- **HyperFrames Open-Source GitHub (`heygen-com`):** https://github.com/heygen-com/hyperframes — HTTP 200.
- **Instagram Edits (Meta) Product Page:** https://www.instagram.com/edits/ — HTTP 200.
- **DaVinci Resolve Product Page (Blackmagic Design):** https://www.blackmagicdesign.com/products/davinciresolve — HTTP 200.
- **Linktree Pricing:** https://linktr.ee/s/pricing — HTTP 200.
- **Wishlink Official YouTube Channel:** https://www.youtube.com/@Wishlink — HTTP 200 (also listed in Section 4A).

---

## 5. Copyright, Platform Terms & Misrepresentation Risks

| Risk Area | Verified Rule / Exposure | Safe Operating Practice for `fitcheck.diaries` |
| :--- | :--- | :--- |
| **Amazon.in Product Images** | Manual download & re-upload violates copyright and the Operating Agreement. **SiteStripe Image & Text+Image HTML features are deprecated globally.** | Shoot original photos/Reels, obtain brand press kits, or wait until qualifying sales unlock **PA-API** dynamic serving. |
| **Myntra / Ajio Images** | Model photos and studio shots are IP of brands/platforms; raw reposting without permission risks strikes or affiliate bans. | Film original try-on/detail shots, use authorized creator-hub assets (e.g., Myntra Ultimate Glam Clan if accepted), or use native IG product tagging where eligible. |
| **AI Virtual Try-On Accuracy & Returns** | Online fashion returns hover at **30%–40%** (~70% fit/style mismatch). 2D diffusion VTO ignores fabric physics and sizing, risking "magic mirror" misrepresentation. **Returns reverse affiliate commissions** on Amazon.in, Wishlink, EarnKaro, and Lehlah. | Never advertise AI-rendered texture/fit as real worn footage. Add concise real-spec notes (fabric GSM/cotton blend, fit type, review consensus) and compare return-adjusted net profit on AI vs. real Reels. |
| **ASCI India & IT Rules (SGI) Disclosures** | All affiliate links require upfront disclosure in the **first 2 lines of captions**; videos require **verbal disclosure in first 10s + text overlay: ≥3s for Reels ≤15s; ≥1/3 of runtime for 15s–2min; entire product segment for >2min**. Virtual/AI personas **must explicitly disclose they are AI-generated**. Joint brand+creator liability; deceptive ads can attract **₹10 lakh–₹50 lakh** penalties under Consumer Protection / CCPA rules. | Put `#Affiliate` / `(paid link)` on Line 1, add clear AI-generated labels if using virtual models/VTO (aligned with IT Rules on Synthetically Generated Information), and never fabricate personal wearing testimonials for AI visuals. |
| **Amazon Associates India Link & Bio Policy** | No opaque link shorteners or cloaking; bio must carry *"As an Amazon Associate I earn from qualifying purchases."* Apparel rate is **1.50%**. | Use Amazon's native `amzn.to` shortener inside DMs/bios, keep the `-21` tag intact, and add `(ad)` / `#CommissionsEarned` beside links. |
| **Meta API & Spam / DM Limits** | Official limit is **750 Private Replies/hr/account**; rapid duplicate replies or unauthorized scraping bots trigger rate-limit errors (`613`/`80002`) or action blocks. | Use Meta-approved API tools only (Wishlink Engage, Zorcha, SuperProfile, LinkDM, ManyChat), rotate 3–5 public reply variants, and pace viral spikes (~200 DMs/hr safe buffer). |
| **AI Model Licensing & Watermarks** | `FLUX.1 [dev]` weights have a non-commercial license; Kling free Basic tier outputs are watermarked & **non-commercial** (Runway Free outputs are watermarked too, with only a one-time 125-credit allowance). | Use **Apache 2.0** (`FLUX.1 [schnell]`, **Wan 2.2**) or paid commercial tiers (e.g., Kling Standard, Runway Standard) before running monetized affiliate campaigns or brand deals. |
| **CapCut India Ban** | Blocked under Section 69A IT Act since July 2020; unavailable on Indian app stores. | Build team SOPs on **VN Video Editor**, **Instagram Edits**, **DaVinci Resolve Free**, and **HyperFrames**. |

---

## 6. Sources Table

| # | Source / Creator | Type | Topic Covered | URL | Verification (21 Dec 2026) |
| :- | :--- | :--- | :--- | :--- | :--- |
| 1 | Wishlink | YouTube Channel | Official Wishlink & Engage tutorials | https://www.youtube.com/@Wishlink | HTTP 200 — page title "Wishlink - YouTube" (oEmbed N/A for channels) |
| 2 | Wishlink | YouTube Video | Wishlink step-by-step start | https://www.youtube.com/watch?v=RPx6DJWSho0 | oEmbed HTTP 200 — title & creator match |
| 3 | Wishlink | YouTube Video | Wishlink Engage Auto-DM (*claim flagged*) | https://www.youtube.com/watch?v=BIXTBezXKWc | oEmbed HTTP 200 — title & creator match |
| 4 | Praghya Chaturvedi | YouTube Video | Complete Wishlink + Auto-DM | https://www.youtube.com/watch?v=O7PWAbmr3DY | oEmbed HTTP 200 — title & creator match |
| 5 | Styling tips With vagisha | YouTube Video | Wishlink creator affiliate guide | https://www.youtube.com/watch?v=kWzjedlRvL0 | oEmbed HTTP 200 — title & creator match |
| 6 | Rohit Raj YT | YouTube Video | Wishlink Hindi tutorial (*claim flagged*) | https://www.youtube.com/watch?v=ue4I1s7ca8E | oEmbed HTTP 200 — title & creator match |
| 7 | Quicki Twinkle | YouTube Video | Wishlink Hindi commissions guide | https://www.youtube.com/watch?v=nZ-fSyoEybA | oEmbed HTTP 200 — title & creator match |
| 8 | Praghya Chaturvedi | YouTube Video | Lehlah setup & Auto-DM | https://www.youtube.com/watch?v=4Yh6GsQDnes | oEmbed HTTP 200 — title & creator match |
| 9 | Rakhi Shukla | YouTube Video | Lehlah Hindi account/links | https://www.youtube.com/watch?v=CEPnU1N415U | oEmbed HTTP 200 — title & creator match |
| 10 | RajeshMauryaTech | YouTube Video | EarnKaro + Amazon Hindi | https://www.youtube.com/watch?v=3GEKKbGa9oU | oEmbed HTTP 200 — title & creator match |
| 11 | Stewart Gauld | YouTube Video | ManyChat IG DM automation | https://www.youtube.com/watch?v=Kcq44QBUGTo | oEmbed HTTP 200 — title & creator match |
| 12 | GSD Solutions | YouTube Video | ManyChat Comment-to-DM | https://www.youtube.com/watch?v=nwndBHNNo2E | oEmbed HTTP 200 — title & creator match |
| 13 | ZanVerse | YouTube Video | SuperProfile AutoDM setup | https://www.youtube.com/watch?v=wv8-CAeAG7s | oEmbed HTTP 200 — title & creator match |
| 14 | Click Ankit | YouTube Video | SuperProfile AutoDM Hindi/EN | https://www.youtube.com/watch?v=2SGeHGKIpeQ | oEmbed HTTP 200 — title & creator match |
| 15 | Vil Vas - Software Reviews | YouTube Video | ManyChat alternatives (*promo flagged*) | https://www.youtube.com/watch?v=M67nSWdMQ_k | oEmbed HTTP 200 — title & creator match |
| 16 | Mickmumpitz | YouTube Video | FLUX consistent characters + LoRA | https://www.youtube.com/watch?v=MbQv8zoNEfY | oEmbed HTTP 200 — title & creator match |
| 17 | Quanta AI Labs | YouTube Video | AI Influencer LoRA in ComfyUI | https://www.youtube.com/watch?v=OgSh1yN4TMU | oEmbed HTTP 200 — title & creator match |
| 18 | pixaroma | YouTube Video | ComfyUI FLUX + online LoRA | https://www.youtube.com/watch?v=n_x44pTLpak | oEmbed HTTP 200 — title & creator match |
| 19 | AI Voice Tutor | YouTube Video | Fooocus consistent face | https://www.youtube.com/watch?v=75buuLeT-Q8 | oEmbed HTTP 200 — title & creator match |
| 20 | AIFuzz | YouTube Video | IDM-VTON ComfyUI workflow | https://www.youtube.com/watch?v=2qHoTufvIgU | oEmbed HTTP 200 — title & creator match |
| 21 | Creative AI Show | YouTube Video | Kling AI Virtual Try-On video | https://www.youtube.com/watch?v=l0kDjteBRVw | oEmbed HTTP 200 — title & creator match |
| 22 | Jason Gandy | YouTube Video | Kling AI complete I2V guide | https://www.youtube.com/watch?v=gpPSYsbSuGU | oEmbed HTTP 200 — title & creator match |
| 23 | MDMZ | YouTube Video | Wan 2.2 in ComfyUI (free OSS) | https://www.youtube.com/watch?v=CfdyO2ikv88 | oEmbed HTTP 200 — title & creator match |
| 24 | Justin Brown - Primal Video | YouTube Video | VN Video Editor full guide | https://www.youtube.com/watch?v=_5x8Jk6DE24 | oEmbed HTTP 200 — title & creator match |
| 25 | Ka Production | YouTube Video | VN fashion Reels editing | https://www.youtube.com/watch?v=kNlTz-NUJQ0 | oEmbed HTTP 200 — title & creator match |
| 26 | Jayanta Bhai | YouTube Video | VN outfit change transitions | https://www.youtube.com/watch?v=42PKrsenQEc | oEmbed HTTP 200 — title & creator match |
| 27 | Alex Hitt | YouTube Video | HyperFrames CLI tutorial | https://www.youtube.com/watch?v=BvsdfVQJ7X4 | oEmbed HTTP 200 — title & creator match |
| 28 | Christian Omeshun | YouTube Video | CapCut fashion Reels (*India ban note*) | https://www.youtube.com/watch?v=eZ4w0xYMNW4 | oEmbed HTTP 200 — title & creator match |
| 29 | Click Ankit | YouTube Video | Instagram SEO 2026 | https://www.youtube.com/watch?v=LBGkJuoFtws | oEmbed HTTP 200 — title & creator match |
| 30 | Wonderful Ida | YouTube Video | Meta Business Suite Reels desktop | https://www.youtube.com/watch?v=0ba3MWOB7J0 | oEmbed HTTP 200 — title & creator match |
| 31 | True North VR | YouTube Video | Meta Business Suite scheduling | https://www.youtube.com/watch?v=FspT5biqG9I | oEmbed HTTP 200 — title & creator match |
| 32 | Meta for Developers | Official Doc | Private Replies rate limits (750/hr per IG Pro account for post/Reel comments; 100/sec for Live comments) | https://developers.facebook.com/documentation/business-messaging/messenger-platform/overview/rate-limiting | HTTP 200 — "750 calls per hour per Instagram Professional account" text confirmed on page |
| 33 | Amazon Associates India | Official Doc | Fee schedule (1.50% apparel) | https://affiliate-program.amazon.in/help/node/topic/GRXPHT8U84RAYDXZ | HTTP 200 — canonical target (old `/help/operating/advertisingfees/` returns 302 → here) |
| 34 | Amazon Associates India | Official Doc | Linking & shortener requirements | https://affiliate-program.amazon.in/help/operating/linking | HTTP 200 (direct) |
| 35 | ASCI India | Official PDF | Influencer & virtual avatar guidelines | https://www.ascionline.in/social/wp-content/uploads/2025/04/ASCI-Influencer-Guidelines.pdf | HTTP 200 — served as `application/pdf` (%PDF-1.4 header confirmed) |
| 36 | ManyChat Help Center | Official Doc | Free plan (25 Active Contacts cap; 4 live automations; 2 channels; branding) | https://help.manychat.com/en/articles/17742189-free-plan | HTTP 403 to scripted client (bot protection) — live article confirmed via search index (updated 29 Oct 2026); open in a browser |
| 37 | LinkDM | Pricing Page | Free 1,000 DMs/mo; Pro $19/mo (25,000 DMs, 3 accounts) | https://www.linkdm.com/pricing | HTTP 200 (direct) — figures confirmed on page |
| 38 | SuperProfile (India) | Pricing Page | AutoDM India free & paid tiers (Free; Basic ₹499/mo, ₹99 1st month; Grow ₹1,999/mo) | https://superprofile.bio/in/pricing | HTTP 200 (direct) — figures confirmed on page; "Creator" renamed **Basic** |
| 39 | Metricool | Pricing Page | Free plan 20-post planner cap | https://metricool.com/pricing/ | HTTP 200 (direct) |
| 40 | fal.ai | Official Docs | Kolors / IDM-VTON / Cat-VTON serverless APIs | https://fal.ai/explore/virtual-try-on-apis | HTTP 200 (direct) |
| 41 | TemryL / ComfyUI-IDM-VTON | GitHub Repo | Open-source IDM-VTON node | https://github.com/TemryL/ComfyUI-IDM-VTON | HTTP 200 (direct) |
| 42 | Wan Video (Alibaba) | Official Blog | Wan 2.2 open-source MoE video | https://wan.video/blog/wan2.2 | HTTP 200 (direct) |
| 43 | Black Forest Labs | Official Page | FLUX.1 open-weights licensing | https://bfl.ai/open-weights | HTTP 200 (direct) |
| 44 | HeyGen / HyperFrames | GitHub Repo | Open-source HTML-to-video CLI | https://github.com/heygen-com/hyperframes | HTTP 200 (direct) |
| 45 | HeyGen Blog | Pricing Ref | Kling AI credits & pricing | https://www.heygen.com/blog/kling-ai-pricing | HTTP 200 (direct) — third-party blog; snapshot only |
| 46 | u2l.ai | Pricing Ref | Linktree tier comparison | https://u2l.ai/blog/linktree-pricing | HTTP 200 (direct) — third-party blog; snapshot only |
| 47 | Buffer | Pricing Page *(added in audit)* | Free plan (10 queued posts/channel, 3 channels) | https://buffer.com/pricing | HTTP 200 (direct) |
| 48 | Zorcha (India) | Pricing Page *(added in audit)* | Free unlimited automations/DMs/contacts; Pro ₹1,199 / ₹899 quarterly / ₹799 annual; 8% fee on Zorcha-hosted digital-product sales only | https://zorcha.com/in/pricing/ | HTTP 200 (direct) — figures confirmed on page |
| 49 | Fashn.ai | Pricing Page *(added in audit)* | API $0.075/credit, $7.50 minimum (100 credits); app plans from $19/mo; 10 free trial credits | https://fashn.ai/pricing | HTTP 200 (direct) — figures confirmed on page |
| 50 | Kling AI | Membership/Pricing Page *(added in audit)* | Paid Standard 660 credits/mo (~$6.99 1st month, then ~$8.80/mo); free Basic = monthly login credits, watermarked, non-commercial | https://kling.ai/app/membership/membership-planPricing | HTTP 200 (page is JS-rendered; values from search-indexed vendor content + Dec 2026 third-party checks — snapshot) |
| 51 | Runway | Pricing Page *(added in audit)* | Free 125 one-time non-expiring credits (watermarked); Standard $15/mo or $12/mo annual, 625 credits/mo; Gen-4.5 12 credits/sec | https://runway.com/pricing | HTTP 200 (direct) — figures confirmed on page |
| 52 | Instagram / Meta | Product Page *(added in audit)* | Instagram Edits app (free 4K, no-watermark editor referenced in Path A) | https://www.instagram.com/edits/ | HTTP 200 (direct) |
| 53 | Blackmagic Design | Product Page *(added in audit)* | DaVinci Resolve Free vs Studio (referenced in Path B) | https://www.blackmagicdesign.com/products/davinciresolve | HTTP 200 (direct) |
| 54 | Linktree | Pricing Page *(added in audit)* | Free plan (unlimited basic links; analytics cap) | https://linktr.ee/s/pricing | HTTP 200 (direct) |

*Note on additional web-search-verified facts (21 Dec 2026 audit):* Zorcha (`₹0` unlimited tier; Pro ₹1,199/mo), LinkDM (Free 1,000 DMs/mo; Pro $19/mo), SuperProfile (Free tier incl. Stories/DMs/Lives AutoDM + 10 form leads; paid entry **Basic** ₹499/mo, ₹99 first month; Grow ₹1,999/mo), Fashn.ai ($0.075/credit; $7.50 minimum = 100 credits), Runway (125 one-time non-expiring credits; Standard $15/mo or $12/mo annual, 625 credits; Gen-4.5 12 credits/sec), and Buffer pricing now have official URLs in rows 47–54 and were confirmed on the vendor pages. Kling AI's free-tier credit policy was corrected to reflect vendor/third-party Dec 2026 reporting (no fixed daily free allowance; variable monthly login credits, watermarked & non-commercial). Still **search-summary only (no official URL verified in this audit):** EarnKaro (`₹10` min payout, brand slabs), CapCut's India Section 69A ban date, DaVinci Resolve Free technical caps (10-bit/Magic Mask/Studio price), Buffer Free `10` queued posts/channel, Beacons (`9%` internal store fee), Hailuo/MiniMax & Luma trial/pricing, Canva/Figma/ChatGPT/Gemini free tiers and paid tiers, n8n Community Edition license and Google Sheets API cap, Meta Business Suite `25 posts/day, 30 days ahead`, Metricool `20 posts/month`, Linktree `28-day` analytics cap, Instagram's 5-hashtag cap, ASCI penalty ranges, and AI VTO return-rate analysis. Re-verify checkout pages and statutory notices prior to scaling commercial spend.
