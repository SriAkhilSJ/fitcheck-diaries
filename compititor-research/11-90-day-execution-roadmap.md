# Phase 10 — Complete Execution Blueprint & 90-Day Roadmap (`fitcheck.diaries`)

**Philosophy:** Zero guesswork, minimal expenditure (≤ ₹500 in Month 1), human-verified product accuracy, and semi-automated systems before scaling automation. **No Google Flow and no CapCut** anywhere in this execution plan (CapCut is banned in India under Section 69A since July 2020 — use **VN Video Editor / Instagram Edits / DaVinci Resolve Free / HyperFrames**).

> **Snapshot note (21 Dec 2026):** Tool free-tier caps, API limits and fees in this file are a Dec-2026 snapshot carried from `05`/`12`. Re-verify on vendor pages before paying or scaling. Automation feasibility notes live in `12-automation-architecture.md` §5.
>
> **Calendar math (avoid off-by-one confusion):** Setup takes Days 1–7; publishing starts **Day 8**. Treat "Calendar Day N" (from `07`) as publishing day `Day 7 + N`. At 1 Reel/day: end of Week 2 (Day 14) = **7 Reels live**, end of Week 3 (Day 21) = **14**, end of Week 4 (Day 30) = **23**, and the 30-Reel calendar completes ~**Day 37**. (If setup finishes early, soft-launch Calendar Day 1 on Day 6–7 to reach 25 Reels by Day 30.)

---

## Part A: First 30 Days — Step-by-Step Launch Plan

### Days 1–3: Market, Competitor & Live Reel Validation *(≈4–6 hrs total)*
- [ ] Read `01-market-intelligence.md` and highlight the top 2 sub-niches you enjoy curating (e.g., **College Budget** + **Old Money / Minimalist**).
- [ ] Open Instagram on your phone and manually audit **15–20 handles** from `02-competitor-database.md`.
- [ ] Save **30 real live Reels** into an Instagram Saved Collection called `FitCheck Benchmarks`. Log each into a new `Benchmarks` tab in your Tracking Google Sheet: `url | handle | date_published | views | likes | comments | hook_text | comment_keyword`. Read **views/reach/saves only from your logged-in IG app** — they are not public (the logged-out dataset in `03` §0 carries public likes, comments and captions only; do not copy `NOT PUBLIC` view numbers).
- [ ] Run the **60-Minute Live Instagram Verification Protocol** (`03-viral-reels-reverse-engineering.md` §7) and follow the Ethical Recreation Checklist (`03` §6) — adapt patterns, never copy creative.
- [ ] Note **10 recurring Indian buyer complaints** from real comments (sizing, fabric thickness, color mismatch, shipping, price complaints).
- *Time-poor fallback:* 10 handles + 15 Reels by Day 3, remainder by Day 5 — do not slip publishing.
- **Exit Criteria:** 1 clear target audience, 2 core aesthetics, 30 live benchmark Reels logged (rows may be filled in stages).

### Days 4–5: Account Positioning & Affiliate Setup *(≈3–4 hrs)*
- [ ] Claim/convert `@fitcheck.diaries` to an **Instagram Professional (Creator or Business) account** and link to a clean, complete Facebook Page (required for Meta Business Suite scheduling and Meta Graph API tools). *Fallback if handle unavailable:* pick a close variant once, never rename later.
- [ ] Set SEO Name Field (`FitCheck | Men's Budget India`), 4-line bio, profile photo (clean minimal logo/monogram in black/cream), and 5 Highlight cover placeholders (`START HERE`, `UNDER ₹999`, `OLD MONEY`, `STREETWEAR`, `REVIEWS`).
- [ ] Apply to the **verified Day-1 affiliate stack** (`04-affiliate-programs-comparison.md`):
  - **Wishlink** (primary Auto-DM "Wishlink Engage" + 250+ brands) — *apply Day 4; approval timing is not guaranteed.*
  - **EarnKaro** (₹10 payout, Myntra/AJIO/Flipkart/Bewakoof/DaMENSCH rates — Flipkart direct remains closed; use networks).
  - **Myntra Ultimate Glam Clan** — *apply in parallel, but treat as a Day-15–30 unlock, not a Day-1 generator:* affiliate link generation unlocks only after **3 approved Glam Clan posts** (Myntra-purchased items) `[VERIFIED in 04]`.
  - *Secondary only:* **Amazon Associates India** (Apparel **1.50%** — selective for accessories/grooming/cross-basket; requires 3 qualifying sales in 180 days).
- [ ] Create your **Day 1 Link-in-Bio hub** (free Wishlink / Linktree / GitHub Pages static microsite) with clear affiliate disclosure and a "Reel #XX" fallback structure (so DM delays never lose clicks — `09` §1).
- [ ] Set up your **Tracking Google Sheet** with the 4-layer columns from `09-conversion-funnel.md` (tabs: `Benchmarks`, `Products`, `Reels`, `Links`, `Metrics`, `Orders`, `Tests`).
- **Exit Criteria:** Profile optimized, bio link live with disclosure, at least 1 active affiliate link generator ready (Wishlink or EarnKaro; Glam Clan may still be pending).

### Days 6–7 (Weekend): Content Templates, Pipeline & Batch #1 *(≈6–8 hrs total — split Sat research / Sun production)*
- [ ] Build **3 master Canva / VN / HyperFrames templates** matching `06-content-production-sop.md` (brand fonts; palette Warm Off-White `#F5F2EC`, Charcoal `#1A1A1A`, Olive Accent `#4A553E`; 9:16 safe zones).
- [ ] Research & verify **10 products** using the 6-gate Product Evaluation Scorecard (`06` §3) + **Prompt 1.1 Product Review Red-Flag Auditor** (`08-ai-prompt-library.md`); save `product-meta.json` per item (`06` §9) + price-checked date.
- [ ] Create folders `content/reel-001` through `content/reel-007`.
- [ ] **Batch-produce Reels #1–#7** (Calendar Days 1–7 in `07-30-day-content-calendar.md`) in weekend sessions — do NOT wait to produce on publishing day. *Beginner fallback:* finish #1–#5 now, #6–#7 on Day 8–9.
- [ ] Run the **Product Accuracy + ASCI Disclosure gate** (**Prompt 5.1 Pre-Publish Compliance & Accuracy Auditor**, `08`) on every Reel (`06` §10).
- [ ] Configure a **Meta Graph API–compliant Comment-to-DM tool** (free-tier snapshot from `05`: **Wishlink Engage** native, **Zorcha Free** unlimited per vendor claim, **SuperProfile AutoDM Free** unlimited Reels but 1 IG + **1 keyword/automation**, **LinkDM Free** 1,000 DMs/mo; **ManyChat Free = 25 Active Contacts/mo → test-only**). Map **one unique keyword per Reel** (e.g., Calendar Day 1 "Save this" → use a keyword such as `FIT1`; Days 2–7 use `COLLEGE`, `COMBO`, `DROP1`, `BLACK`). *If the tool allows only 1 keyword, rotate the global keyword weekly or start with LinkDM/Zorcha.* Re-verify caps at signup.
- [ ] Test the comment→DM→link flow end-to-end from a secondary account / friend's phone (check Message Requests, button destination, disclosure line, bio fallback).
- [ ] **Activate the DM rule before/at publish** (rule live = links actually delivered).
- **Exit Criteria:** 7 Reels edited & accuracy-approved (minimum 5), 10 verified products stored, DM flow tested end-to-end, Week 1 Reels scheduled in Meta Business Suite (free, official).

### Week 2 (Days 8–14): Initial Publishing & Signal Gathering
- [ ] Publish **1 Reel/day** — Calendar Days 1–7 (or 5 Reels/week if pacing) during initial IST test windows (`12:30–1:30 PM` vs `7:00–9:00 PM`). Confirm DM keyword is live on each Reel.
- [ ] Spend **15 min/day** replying to every real comment naturally + leaving genuine, non-spammy comments on 10 relevant Indian menswear pages (discovery — no "check my page!" spam). Rotate 3–5 reply variants (`09` §4).
- [ ] Post 1 daily Story (poll or "Missed the DM? Links in bio under Reel #XX" reshare).
- [ ] Batch-produce **Reels #8–#14** (Calendar Days 8–14) over the weekend and schedule them.
- [ ] Log **24h and 72h metrics** for every Reel in `Metrics`. *Note:* 24h figures are provisional (IG insights can lag up to 48 hrs; some affiliate dashboards lag 5 min–72 hrs) — finalize at 72h.
- **Exit Criteria:** First **7 Reels live** (5 if 5-day pacing), initial 3s-hold/skip-rate & save benchmarks captured.

### Week 3 (Days 15–21): Analyze Audience Response & Product Clicks
- [ ] Continue 1 Reel/day (Calendar Days 8–14 → **Reels #8–#14**); batch-produce #15–#21 at the weekend.
- [ ] Run **Prompt 6.1 Weekly Performance Analyst** (`08`) once **10+ Reels** are live (realistically Day 18–21; run on 7 if you're at 5/week pacing).
- [ ] Identify:
  - Top 2 hooks by **avg watch time / 3-second hold (or lowest skip rate)**
  - Top aesthetic by **Saves per Reach** (College vs Old Money vs Streetwear vs Minimalist)
  - Best-performing **comment keyword** & DM→link click-through
- [ ] Fix **1 leaky spot** in the funnel (e.g., unclear CTA, missing stock, slow link page, boring cover frame).
- [ ] Test **1 Hinglish voiceover Reel** vs text-only music Reels (single-variable test).
- [ ] Pin your top 3 Reels to your profile grid.
- **Exit Criteria:** First tracked affiliate link clicks/clicks showing in at least one affiliate dashboard (allow up to 72 hrs reporting lag; if zero clicks by Day 21, audit tracking/sub-IDs and DM destinations first); clear Week 4 hypothesis written.

### Week 4 (Days 22–30): Optimize Winning Formats & Month-1 Audit
- [ ] Publish **Calendar Days 15–23 → Reels #15–#23** (9 days, 1/day) — includes the 2 Remix Reels (Calendar Days 24, 27), 1 Community Request Reel (Day 22), 1 High-Intent Weekend Drop/Sale Reel with live verified prices (Day 29).
- [ ] Check **Instagram Insights → Most Active Times** and lock in your top 2 publishing slots.
- [ ] Complete **Day-30 Audit:** Fill in the Keep / Kill / Scale matrix (`07` §5) using medians (not one viral fluke) and confirm your **first 30-day real funnel baselines** (`10-business-economics-model.md` §6).
- **Exit Criteria:** **23 Reels live by Day 30** at 1/day from Day 8 (25 if soft-launched on Day 6–7; the 30-Reel calendar completes ~Day 35–37); 1–2 proven recurring series; measured real CTR, watch-time and save-rate baselines.

---

## Part B: 90-Day Growth Roadmap

### Phase 1: Days 1–30 — Foundation & Signal Validation ("Find What Stops the Scroll")
- **Target Output:** **23–25 Reels live by Day 30** (30-Reel calendar completes ~Day 35–37 at 1/day), 3 reusable visual templates, clean link-in-bio + tested DM funnel, 100% compliant disclosures.
- **Focus:** Testing aesthetics, hooks, and honest review framing. Zero paid ads. Zero reckless tool spending.
- **Key Milestone:** Identify **2 winning Reel formats** + first genuine DM triggers & tracked affiliate clicks.
- **Cash Spend Cap:** ≤ ₹500.
- **Automation Phase:** **Phase A only** — manual/prompt-assisted research & scripting, Meta Business Suite scheduling, 1 comment-to-DM tool (`12` §4).

### Phase 2: Days 31–60 — Consistency, Series & Conversion Optimization ("Build Habits & EPC")
- **Target Output:** 30–35 Reels (≤ 45 min/Reel via weekly 3–4 hr batch) + optional 2–3 Save-focused Carousels/week (adds ~0.5–1 hr/wk).
- **Core Actions:**
  1. Turn top 2 Month-1 formats into **numbered weekly series** (e.g., `UNDER ₹799 FINDS #05–#12`, `HONEST FABRIC CHECK #01–#08`).
  2. Double down on the **top 2 converting aesthetics** (cut bottom 30% formats).
  3. Expand affiliate stack as you qualify: **Meesho Creator Club**, **Cuelinks** (Powerlook, Beyoung, House of Rare), **Admitad** (Bewakoof; pays out in USD-equivalent ~$30 threshold), and **Snitch Creator Squad *only once you cross 1K followers*** (`04` §Snitch / Creator Squad) `[VERIFIED in 04]`.
  4. Introduce **higher-AOV outfit bundles** (shirt + trouser + watch/shoe combos) to lift Commission/Order (`10`).
  5. Deploy **Phase B Mini–Boss Agent** (`12` §3–§4): WhatsApp Cloud API test number (≤5 verified recipients) + local Python/n8n router with **read/draft-only commands** (`brief`, `audit`, `draft`, `status`, `stats`); publishing stays manual in Meta Business Suite. *Skip if setup time is unavailable — Phase A is already fully operable.*
- **Key Milestone:** First **confirmed (post-return) affiliate orders** logged + measured **Return/Cancel Drag %** and **Effective EPC**. *Reality check:* networks hold commissions 45–90 days for returns (`04`), so pending→confirmed conversions may only land in Month 3–4 — track `pending_orders`, `cancelled/returned` and `confirmed` separately from Day 31.

### Phase 3: Days 61–90 — Scale, Trust Moat & Monetization Expansion ("Build the System")
- **Target Output:** 30+ Reels/month + a weekly analytics brief via the `stats` command (or a scheduled WhatsApp utility-template push at ~₹0.115/msg after 1,000 free service replies/month — Dec-2026 snapshot, verify Meta rate card).
- **Core Actions:**
  1. Prepare dedicated playbooks 2 weeks ahead of the **next major Indian sale window** (EORS / Festive / Wedding / Winter / End-of-Season clearance).
  2. Launch **Adjacent Niche Tests** (grooming essentials, minimalist watches, fragrance decants/deodorants, backpacks) — often lower return rates than sized apparel.
  3. Build a **searchable microsite** (static HTML/GitHub Pages/Cloudflare Pages) organized by height, budget, occasion, and season so viewers bookmark `fitcheck.diaries` (keep it in sync with the link-hub JSON; no secrets in client JS).
  4. Start selective **outreach to small/mid-tier Indian D2C men's brands** with a 1-page Media Kit showing real save rates, demographics, and DM click intent (explore gifted collabs / higher affiliate % / paid UGC reels).
  5. Upgrade automation **only** after Phase B has run 2+ clean weeks: read-only **Instagram Graph API** insights pull (48h data delay, media metrics kept 2 years), then OpenPost/Content Publishing API auto-publish only with a hard per-Reel human approval gate and only for Reels that don't need in-app trending audio.
  6. Upgrade ONLY bottleneck tools paid out of confirmed revenue (e.g., DM tool tier if consistently hitting free-tier cap).
- **Key Milestone:** Repeatable weekly operating system running in **~7.5–9 hrs/week** (8–10 with carousels), clear 90-day P&L, validated path to Month 4–12 growth (affiliates + D2C sponsorships + optional AI/semi-automated pipeline).

---

## Weekly Operator Time Budget (Sustainable Solo Schedule)

| Day | Activity | Est. Time |
|---|---|---|
| **Saturday** | Product research (10 items) + review QA + affiliate links + storyboards | 2–2.5 hrs |
| **Sunday** | Batch-create 7 Reels (VN / Instagram Edits / Canva / HyperFrames) + captions + schedule in Meta Business Suite + set DM keyword | 3–4 hrs |
| **Mon–Fri (Daily)** | Reply to real comments + 1 Story + 10 min genuine engagement + 5 min WhatsApp/sheet check | 20–25 min/day (~2 hrs/wk) |
| **Friday Evening** | Weekly analytics snapshot (finalize last week's 72h numbers, 15 min) + pick next week's 1-variable test (15 min) | 30 min |
| **Optional (Phase 2+)** | 2–3 Save-focused Carousels/week (only if it doesn't cut Reel quality) | +0.5–1 hr/wk |
| **Total** | **Sustainable alongside college or a full-time job** | **~7.5–9 hrs/wk** (8–10 with carousels) |

---

## Automation Graduation Gates (Do Not Skip)
- [ ] **Gate 0 (before any tool):** free tiers only; total Month-1 cash ≤ ₹500; no unofficial bots/scrapers/WhatsApp bridges.
- [ ] **Gate 1 (before Phase B, ~Day 31+):** 20–30 Reels published, 2 winning formats proven, 4-layer tracking sheet in daily use.
- [ ] **Gate 2 (before any auto-publish):** 2+ weeks of zero post-approval QA errors; per-Reel approval + action log working; OpenPost/MCP token scoped `mcp:read` unless drafting; rollback = post manually.
- [ ] **Gate 3 (before paying for anything):** confirmed affiliate revenue OR a measured free-tier cap (e.g., DM limit) blocking growth.
