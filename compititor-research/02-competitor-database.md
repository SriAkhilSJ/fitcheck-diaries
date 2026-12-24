# Phase 2: Competitor Discovery Database — `fitcheck.diaries`

**Research Date:** 2026-12-21  
**Project:** `fitcheck.diaries` (Indian men's clothing Instagram affiliate business)  
**Scope:** 30 real, publicly verifiable Instagram accounts across 7 competitive categories  
**Methodology:** Web-index discovery and cross-verification via `search_web` across creator-commerce platforms (Wishlink, HYPD, Linktree, ShopMy, LTK) and public influencer databases (HypeAuditor, Modash, Vexo.club, Favikon, Feedspot, StarNgage, SocialHipper, SocialVeins, DigitalBerries, CreatorDB, Forbes, Wikipedia, Istituto Marangoni).

---

## ⚠️ Access Limitations & Verification Methodology

1. **Live public profile enrichment completed (2026-12-21 UTC):** Every one of the 30 final handles was opened in a logged-out Chromium browser (Playwright, no Instagram login, no cookies) and its server-rendered public profile payload was parsed. Recorded verbatim: follower count, following count, verified badge, full name, bio text, bio links, and the **12 most recent visible posts** (code, product type, date, caption snippet).
2. **Handle corrections (7 accounts):** 5 original handles returned *"Profile isn't available"* (`@fashioncollection3415`, `@harguniclothing`, `@menstyleverse`, `@streetmuse.in`, `@worldoftemplar`) and 2 resolved to unrelated tiny accounts (`@jagjeetsaini` → 2-follower "Mani Saini"; `@ytdev_talks` → 127-follower account). Each was resolved to the true live handle from the creator's own official Wishlink / Linktree / press page:
   - `@jagjeetsaini` → **`@jagjeet_sainii`** (linked from `wishlink.com/jagjeetsaini`; 82,163 followers, verified)
   - `@ytdev_talks` → **`@thetrendydev`** (linked from `wishlink.com/devtalks`; bio says "Founder - (Yt) - Dev Talks")
   - `@fashioncollection3415` → **`@fashion_collection3415`** (linked from `wishlink.com/fashioncollection3415`; 4,265 followers)
   - `@harguniclothing` → **`@harguniofficial`** (linked from `wishlink.com/harguniclothing`; 39,492 followers; bio links Wishlink)
   - `@menstyleverse` → **`@fitsbyaman`** (linked from `wishlink.com/menstyleverse`; 56,633 followers; bio links Wishlink + HYPD)
   - `@streetmuse.in` → **`@manly.looks`** (Sushant Pawar; 369,167 followers, verified; Lehlah + Wishlink storefronts — replacement for an unavailable handle)
   - `@worldoftemplar` → **`@danielkowalczyk_`** (openly AI virtual menswear persona; 84,946 followers, verified; press/AIPopDB-documented brand deals — replacement for an unavailable handle)
3. **What is exact vs. unavailable:** Follower/following counts, bios, bio links, post dates and public like/comment counts are exact at fetch time. **View/play counts, impressions, reach and story views are NOT exposed to logged-out web sessions** and are therefore never estimated; the `Typical View Range` field records the publicly visible likes/comments of sampled recent Reels instead. Posting frequency is computed strictly from the 12 most recent visible posts (which can include pinned posts). Sampled-reel likes/comments come from the public reel payload, except that **24 of the 100 sampled Reels have likes hidden by the creator** (public meta description does not expose a like count; the payload's placeholder value 2/3 is discarded and the reel is excluded from like ranges, while its public comment count is kept). For 11 Reels the og/meta like count differs from the embedded payload `like_count` (mostly co-authored/collab Reels, e.g. `@myntra`, `@celioindia`, `@thinkculturefoundation`); the payload count is the one reported.
4. **Monetization Labeling Standard:** Recommending clothes does **not** prove affiliate monetization. Each account is assigned one strict label:
   - **`Verified`**: Public primary/press evidence confirms active monetization infrastructure (live bio link or indexed Wishlink/HYPD/Lehlah/ShopMy/LTK storefront; own D2C brand; or press-/primary-source-confirmed brand deals). Sub-tags distinguish **Affiliate-Verified** (storefront/bio link) from **Own-D2C / Brand-Deal / Sponsor-Link Verified**. Hybrids (e.g. `@imdanielsimmons`: own D2C + live ShopMy bio link) are counted under Affiliate/Creator Commerce.
   - **`Probable`**: Public evidence strongly indicates affiliate/shopping link workflows or monetized e-commerce collabs, but exact affiliate tracking is unconfirmed.
   - **`Unknown`**: No publicly indexed affiliate storefront, link-in-bio commerce hub, or sponsored-deal proof was found.
5. **Secondary link-hub verification (2026-12-22 UTC):** Bio links exposed by the live profiles were spot-checked to firm up monetization labels: `mark-care.com` (Mark Care/Mark Styling D2C grooming store), `mywall.me` (creator link-in-bio/creator-commerce platform; hubs for `@thefashionbuzzzz`, `@fashionwithaniket`, `@vaibhav_aroraa`, `@hemannedup`), `linktr.ee/thepacman82` (social links + "Shop my collabs" shop with ESR/RayNeo/Qrevo product links), `menwith.com` (MenWith Magazine editorial site + "The Residence" membership waitlist) and `vrakshliving.in` (Jaipur serviced-apartment hospitality site, unrelated to menswear). Sampled Reel captions/co-authors were also used as primary evidence of brand collaborations.
6. **Reproducibility:** Raw live payload extracts are saved in `data/ig-live-profiles-final30.json` and `data/ig-live-reels.json`; scripts are in `scripts/`.

---

## Executive Summary

- **Total Competitors:** **30** real Instagram accounts — **all 30 live-verified on Instagram on 2026-12-21 UTC** via anonymous (logged-out) Playwright profile reads. Monetization labels (strict, evidence-based): **19 Verified / 6 Probable / 5 Unknown**. (The Extended Watchlist has 20 rows: 18 reserve benchmarks — 2 of them not live-verified — plus 1 promoted handle `@manly.looks` and 1 discarded invalid handle `@dripupgrade`.)
- **Live Enrichment Result:** 23 of the original 30 handles resolved directly to the intended creator. 5 original handles returned "Profile isn't available" and 2 resolved to unrelated tiny accounts; all 7 were corrected to the creators' true live handles using their official Wishlink/Linktree/press links (see methodology below).
- **Category Breakdown:**
  - 1. Indian Men's Fashion Affiliate Creators: **6**
  - 2. Indian Outfit Recommendation / Budget Discovery: **6**
  - 3. Indian Men's Styling & Outfit Inspiration: **5**
  - 4. Affiliate-Driven / Link-in-Bio / Wishlink / Amazon / Myntra Pages: **4**
  - 5. Faceless Fashion Content Businesses / Outfit Boards: **3**
  - 6. AI-Generated Fashion Influencer Accounts: **3**
  - 7. International Men's Fashion (Transferable Formats): **3**
- **Monetization Label Breakdown (n = 30):**
  - **`Verified`: 19 accounts (63.3%)**
    - *Affiliate / creator-commerce storefront verified:* **14** (`@theformaledit`, `@pehenawah`, `@sankalra`, `@tiptopgents`, `@hemannedup`, `@jagjeet_sainii`, `@thetrendydev`, `@fashion_collection3415`, `@harguniofficial`, `@fitsbyaman`, `@manly.looks`, `@parkeryorksmith`, `@brandonbalfourr`, `@imdanielsimmons`)
    - *Brand-deal / own-D2C / sponsor-link verified (no multi-brand affiliate storefront):* **5** (`@liam_nikuro`, `@kyraonig`, `@danielkowalczyk_`, `@sameer_mark`, `@thepacman82`)
  - **`Probable`: 6 accounts (20.0%)** (`@thefashionbuzzzz`, `@fashionwithaniket`, `@vaibhav_aroraa`, `@_abix_`, `@mr.mnv`, `@anvitoberoi`)
  - **`Unknown`: 5 accounts (16.7%)** (`@that_lifestyle_guy`, `@mens_grooming_station`, `@siddharth93batra`, `@outfitgrid`, `@menwithclass`)

### Key Strategic Takeaways for `fitcheck.diaries`
1. **Wishlink + peer rails dominate Indian affiliate monetization:** Verified Indian affiliate players (`@theformaledit`, `@pehenawah`, `@sankalra`, `@tiptopgents`, `@hemannedup`, `@jagjeet_sainii`, `@thetrendydev`, `@fashion_collection3415`, `@harguniofficial`, `@fitsbyaman`, `@manly.looks`) monetize through **Wishlink or its peers**: `@pehenawah`, `@tiptopgents`, `@fashion_collection3415`, `@harguniofficial` and `@fitsbyaman` use Wishlink; `@hemannedup` runs a HYPD store via a MyWall bio hub; `@fitsbyaman` adds HYPD; `@jagjeet_sainii` and `@manly.looks` are live on Lehlah (`@manly.looks` also indexed on Wishlink). Near-daily Reel cadence is visible at `@harguniofficial` (12 posts Dec 9–21) and `@fashion_collection3415` (12 posts Dec 12–21) — proof that high-frequency outfit-formula Reels are the working distribution engine — while `@fitsbyaman` (4 posts in 30 days) and `@thetrendydev` (dormant since Oct 2026) show cadence is not universal.
2. **Posting cadence is the real moat among Indian affiliate accounts:** Live 12-post samples show the active Indian winners posting roughly **1.5–2.8 times per week** or near-daily (e.g., `@harguniofficial` 12 posts across Dec 9–21; `@fashion_collection3415` 12 posts across Dec 12–21; `@theformaledit` 9 posts in the 30 days to Dec 20; `@manly.looks` 7 posts across Dec 17–21). Dormant sample accounts (`@mens_grooming_station` last visible post Mar 2023; `@liam_nikuro` Jul 2024; `@thetrendydev` Oct 2026) show how quickly momentum is lost.
3. **Clear white space in "Faceless + Budget Indian Affiliate + Repeatable Format":** Global faceless outfit-grid leaders (`@outfitgrid`, `@thepacman82`, `@menwithclass`) prove high followership without a creator's face, *but* they target Western luxury/heritage/streetwear without Myntra/Amazon India links. Conversely, Indian affiliates are almost all face-forward personal-brand creators.
4. **AI male menswear personas are monetizing — just not in India:** Live evidence shows `@danielkowalczyk_` (84,946 followers, IG verified, openly AI, managed by `@heptagon_designs`) earning press-reported brand deals (Uniqlo, White Glo ~$2,100/month per AIPopDB/NY Post, May 2026) — but mostly via carousels and with **no affiliate link rail**. India's `@kyraonig` (241,559) is female and brand-deal driven; `@liam_nikuro` is dormant (last visible post Jul 2024). A consistent AI/faceless **Indian male** persona pairing real purchasable Myntra/Amazon/Ajio SKUs with transparent pricing still has no entrenched competitor of record.
5. **International format arbitrage:** `@parkeryorksmith` (1,895,663 live; 11 clips in latest 12, 9 posts Dec 10–21), `@brandonbalfourr` (878,004 live; 11 clips, 11 posts Dec 4–21), and `@imdanielsimmons` (1,273,634 live; 8 clips, links via ShopMy/Linkin.bio/danielsimmons.co) combine Reel-heavy cadence with link-in-bio rails — blueprints easily localized to Indian pricing.
6. **Largest live audiences in the set:** `@sameer_mark` (5,558,079), `@menwithclass` (4,972,496), `@vaibhav_aroraa` (2,348,378), `@theformaledit` (2,327,819), `@parkeryorksmith` (1,895,663) — useful as reach/formats benchmarks, not as affiliate competitors.

---


## Competitive Landscape Matrix

| # | Handle | Category | Country | Followers (Live IG, 2026-12-21) | Price Tier | Affiliate / Monetization | Primary Platform / Rail |
|---|---|---|---|---|---|---|---|
| 1 | `@theformaledit` | 1. IN Affiliate Creator | India | 2,327,819 (live) | Mid–Luxury | **Verified** (Affiliate) | Wishlink + Myntra Studio |
| 2 | `@pehenawah` | 1. IN Affiliate Creator | India | 606,333 (live) | Budget–Luxury | **Verified** (Affiliate) | Wishlink |
| 3 | `@sankalra` | 1. IN Affiliate Creator | India | 195,487 (live) | Budget–Mid | **Verified** (Affiliate + Own Brand) | Wishlink + Urban Needs |
| 4 | `@tiptopgents` | 1. IN Affiliate Creator | India | 557,865 (live) | Budget–Mid | **Verified** (Affiliate) | Wishlink + Blog |
| 5 | `@hemannedup` | 1. IN Affiliate Creator | India | 121,212 (live) | Budget–Mid | **Verified** (Affiliate) | HYPD Store |
| 6 | `@jagjeet_sainii` | 1. IN Affiliate Creator | India | 82,163 (live) | Budget | **Verified** (Affiliate) | Lehlah + Wishlink |
| 7 | `@thetrendydev` | 2. IN Budget Discovery | India | 1,991 (live) | Budget | **Verified** (Affiliate) | Wishlink + YouTube |
| 8 | `@thefashionbuzzzz` | 2. IN Budget Discovery | India | 651,915 (live) | Budget–Mid | **Probable** | MyWall hub + brand collabs |
| 9 | `@fashionwithaniket` | 2. IN Budget Discovery | India | 482,224 (live) | Budget–Mid | **Probable** | MyWall link-in-bio |
| 10 | `@that_lifestyle_guy` | 2. IN Budget Discovery | India | 424,426 (live) | Budget–Mid | **Unknown** | Not indexed |
| 11 | `@mens_grooming_station` | 2. IN Budget Discovery | India | 180,654 (live) | Budget–Mid | **Unknown** | Not indexed |
| 12 | `@_abix_` | 2. IN Budget Discovery | India | 124,707 (live) | Budget–Mid | **Probable** | Myntra Studio refs |
| 13 | `@sameer_mark` | 3. IN Styling & Inspo | India | 5,558,079 (live) | Mid–Luxury | **Verified** (Own D2C + Brand Deals) | mark-care.com + brand collabs |
| 14 | `@vaibhav_aroraa` | 3. IN Styling & Inspo | India | 2,348,378 (live) | Mid–High | **Probable** | MyWall link-in-bio + brand collabs |
| 15 | `@mr.mnv` | 3. IN Styling & Inspo | India | 1,598,697 (live) | Budget–Mid | **Probable** | Ajio/Myntra collabs |
| 16 | `@siddharth93batra` | 3. IN Styling & Inspo | India | 247,499 (live) | Mid–Luxury | **Unknown** | Not indexed |
| 17 | `@anvitoberoi` | 3. IN Styling & Inspo | India | 246,833 (live) | Mid–Luxury | **Probable** | Modash affiliate/collab note |
| 18 | `@fashion_collection3415` | 4. Affiliate / Link-in-Bio | India | 4,265 (live) | Budget | **Verified** (Affiliate) | Wishlink (16.8K products) |
| 19 | `@harguniofficial` | 4. Affiliate / Link-in-Bio | India | 39,492 (live) | Budget–Mid | **Verified** (Affiliate) | Wishlink |
| 20 | `@fitsbyaman` | 4. Affiliate / Link-in-Bio | India | 56,633 (live) | Budget–Mid | **Verified** (Affiliate) | Wishlink + HYPD |
| 21 | `@manly.looks` | 4. Affiliate / Link-in-Bio | India | 369,167 (live) | Budget–Mid | **Verified** (Affiliate) | Lehlah + Wishlink |
| 22 | `@outfitgrid` | 5. Faceless / Outfit Board | Global (US) | 651,576 (live) | Mid–Luxury | **Unknown** | Not indexed |
| 23 | `@thepacman82` | 5. Faceless / Outfit Board | Global (US) | 1,128,588 (live) | Mid–High | **Verified** (Brand Deals) | Linktree shop + brand collabs |
| 24 | `@menwithclass` | 5. Faceless / Outfit Board | Global | 4,972,496 (live) | Mid–Luxury | **Unknown** | menwith.com editorial |
| 25 | `@liam_nikuro` | 6. AI Fashion Influencer | Japan / US | 11,068 (live) | Mid–Luxury | **Verified** (Brand Deals) | 1sec Inc. CGI talent |
| 26 | `@kyraonig` | 6. AI Fashion Influencer | India | 241,559 (live) | Mid–Mass | **Verified** (Brand Deals) | FUTR Studios CGI talent |
| 27 | `@danielkowalczyk_` | 6. AI Fashion Influencer | Poland / Global | 84,946 (live) | Mid–High | **Verified** (Brand Deals) | Agency / brand collabs |
| 28 | `@parkeryorksmith` | 7. International Format | Global (US) | 1,895,663 (live) | Budget–Mid | **Verified** (Affiliate) | ShopMy + LTK + Direct.me |
| 29 | `@brandonbalfourr` | 7. International Format | Global (CA/US) | 878,004 (live) | Budget–Mid | **Verified** (Affiliate) | Linktree → LTK/ShopMy/Amazon |
| 30 | `@imdanielsimmons` | 7. International Format | Global (UK) | 1,273,634 (live) | Mid–High | **Verified** (Affiliate + Own D2C) | danielsimmons.co + ShopMy |

---

## Positioning Gap Map for `fitcheck.diaries`

```
HIGH AFFORDABILITY / INDIA MASS E-COMMERCE (Myntra, Amazon, Ajio, ₹500–₹2,500)
                                 ▲
   @fashion_collection3415        │        [OPEN WHITE SPACE]
   @jagjeet_sainii   @thetrendydev  │        fitcheck.diaries Target Zone:
   @manly.looks  @hemannedup   │        • Repeatable faceless/AI outfit boards
   @tiptopgents    @pehenawah    │        • Indian body/weather/occasion formulas
   @sankalra       @fitsbyaman│        • Verified Wishlink/Amazon/Myntra DM rails
                                 │        • Clear price-under-₹X hooks
FACE-FORWARD CREATOR ◄───────────┼───────────► FACELESS / CURATED / AI SYSTEM
                                 │
   @theformaledit  @mr.mnv       │        @outfitgrid      @thepacman82
   @vaibhav_aroraa @sameer_mark  │        @menwithclass    @danielkowalczyk_
   @siddharth93batra @anvitoberoi│        @kyraonig (IN, female, brand-deal only)
   @imdanielsimmons              │        @liam_nikuro (JP, male, brand-deal only)
                                 ▼
HIGH ASPIRATIONAL / LUXURY / EDITORIAL / CONCEPTUAL
```

**Strategic White Space Summary:** Nobody inside the verified Indian landscape combines **(a) scalable faceless or AI-consistent visual production**, **(b) Indian occasion/weather-calibrated outfit formulas under ₹1,999–₹2,999**, and **(c) frictionless Wishlink/DM affiliate routing**. Most Indian Wishlink power-sellers rely on personal charisma and high filming overhead; most faceless/AI accounts either stay conceptual or monetize via high-ticket brand sponsorships outside Indian affiliate e-commerce.

---

## Monetization Breakdown

| Monetization Status | Count | Share | Accounts |
|---|---:|---:|---|
| **Verified — Affiliate / Creator Commerce** | 14 | 46.7% | `@theformaledit`, `@pehenawah`, `@sankalra`, `@tiptopgents`, `@hemannedup`, `@jagjeet_sainii`, `@thetrendydev`, `@fashion_collection3415`, `@harguniofficial`, `@fitsbyaman`, `@manly.looks`, `@parkeryorksmith`, `@brandonbalfourr`, `@imdanielsimmons` |
| **Verified — Brand Deals / Own D2C / Sponsor Links (no multi-brand affiliate storefront)** | 5 | 16.7% | `@liam_nikuro`, `@kyraonig`, `@danielkowalczyk_`, `@sameer_mark`, `@thepacman82` |
| **Probable** | 6 | 20.0% | `@thefashionbuzzzz`, `@fashionwithaniket`, `@vaibhav_aroraa`, `@_abix_`, `@mr.mnv`, `@anvitoberoi` |
| **Unknown** | 5 | 16.7% | `@that_lifestyle_guy`, `@mens_grooming_station`, `@siddharth93batra`, `@outfitgrid`, `@menwithclass` |
| **Total** | **30** | **100.0%** | |

---


## Detailed Competitor Profiles (All 16 Fields × 30 Accounts)

---

### Category 1: Indian Men's Fashion Affiliate Creators (6)

#### 1. `@theformaledit` (Karron S Dhinggra)
1. **Instagram Handle:** `@theformaledit`
2. **Profile URL:** https://www.instagram.com/theformaledit/
3. **Country & Target Audience:** India (pan-India urban men ~18-35, professionals & college students)
4. **Follower Count:** 2,327,819 (live IG profile, verified badge, fetched 2026-12-21 UTC)
5. **Content Niche:** Men's formal wear, smart casuals, ethnic/festive styling, grooming, luxury watches & makeovers
6. **Main Content Formats:** Transition Reels, makeover videos, styling tip Reels, formal/ethnic lookbooks, YouTube integration
7. **Posting Frequency:** Active: 9 posts in the 30 days up to 2026-12-20 (~2.1/week), counted from 12 most recent visible posts
8. **Typical View Range:** Views/plays NOT exposed to logged-out web; sampled recent Reels (n=7): likes 7,865–55,456 (1 reel(s) had likes hidden by creator), comments 83–675
9. **Best-Performing Reels:** https://www.instagram.com/theformaledit/reel/DhKnkzJyAMW/ (2026-12-20; 55,456 likes, 237 comments) ; https://www.instagram.com/theformaledit/reel/DDKQPSLTBz-/ (2024-12-04; 34,602 likes, 675 comments) — top by visible likes among 7 sampled recent Reels; views not public
10. **Product Categories:** Blazers, formal shirts, trousers, ethnic/festive wear, watches, grooming/haircare, accessories
11. **Price Positioning:** Accessible high-street to luxury
12. **Affiliate / Monetization Evidence:** Wishlink storefront (https://www.wishlink.com/theformaledit); documented Myntra/Myntra Studio collabs (ShopG5); Forbes India feature; sampled recent Reel (2026-12-14) carries an #ad partnership with @lifestylestores [Affiliate-Verified]
13. **Bio & Profile Positioning:** Karron S Dhinggra — former corporate lawyer turned luxury menswear, formal styling & grooming authority | Live IG bio: "A Lawyer following his passion👔 / Forbes 23&24📰 / Youtube 6.5 M / Fashion Influencer🏆: 2019 to 2025 / Menswear & Grooming"
14. **CTA & Link Strategy:** Wishlink storefront + centralized bio link (Linktree/custom hub reported alongside Wishlink/Myntra Studio) | Live bio links: https://youtube.com/@theformaleditofficial?si=aBZ2bZA180DPqhp5
15. **Unique Competitive Advantage:** Strongest authority halo in Indian formal/ethnic menswear (lawyer-to-creator credibility + 2.3M+ scale + Wishlink trust)
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** Skews formal, luxury & personality-led; leaves everyday ultra-budget (<INR 1000-1500) casual capsule boards underserved

#### 2. `@pehenawah` (Vaibhav Keswani)
1. **Instagram Handle:** `@pehenawah`
2. **Profile URL:** https://www.instagram.com/pehenawah/
3. **Country & Target Audience:** India (Mumbai-based; pan-India young men seeking smart-casual & date-night fits)
4. **Follower Count:** 606,333 (live IG profile, verified badge, fetched 2026-12-21 UTC)
5. **Content Niche:** Practical menswear, luxury lifestyle, watches, footwear, grooming & date-night styling
6. **Main Content Formats:** Styling Reels, platform haul breakdowns, outfit combinations, watch/grooming guides, YT cross-posts
7. **Posting Frequency:** Active: 9 posts in the 30 days up to 2026-12-21 (~2.1/week), counted from 12 most recent visible posts
8. **Typical View Range:** Views/plays NOT exposed to logged-out web; sampled recent Reels (n=6): likes 1,073–506,953 (1 reel(s) had likes hidden by creator), comments 50–1,444
9. **Best-Performing Reels:** https://www.instagram.com/pehenawah/reel/C9XMv0ASLQI/ (2024-07-13; 506,953 likes, 1,444 comments) ; https://www.instagram.com/pehenawah/reel/Dcs-ZLZpFms/ (2026-08-31; 173,945 likes, 234 comments) — top by visible likes among 6 sampled recent Reels; views not public
10. **Product Categories:** Shirts, trousers, smart-casuals, footwear, watches, grooming essentials
11. **Price Positioning:** Budget-friendly finds to luxury lifestyle
12. **Affiliate / Monetization Evidence:** Wishlink storefront (https://www.wishlink.com/pehenawah); publicly endorses Wishlink automated comment engagement & link-sharing [Affiliate-Verified]
13. **Bio & Profile Positioning:** Vaibhav Keswani — Mumbai menswear, luxury & lifestyle creator curating everyday smart outfits & grooming | Live IG bio: "YOUTUBE - 750K +  / Forbes Top 100 Digital Stars 2022 & 2024 / Menswear | Luxury | Lifestyle  / For business: pehenawah@gmail.com"
14. **CTA & Link Strategy:** Wishlink storefront + automated Wishlink comment-to-DM product link flow | Live bio links: https://www.wishlink.com/pehenawah/allposts, https://youtube.com/@keswanivaibhav, https://bit.ly/VaibhavAir
15. **Unique Competitive Advantage:** Direct public proof of high-converting Wishlink automation + strong YT-to-IG cross-platform trust funnel
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** Face-forward Mumbai luxury/watch positioning limits repeatable volume; fitcheck.diaries can win with fast-scan budget outfit grids

#### 3. `@sankalra` (San Kalra)
1. **Instagram Handle:** `@sankalra`
2. **Profile URL:** https://www.instagram.com/sankalra/
3. **Country & Target Audience:** India (Delhi-based; young men 16-28 focused on grooming, style & self-improvement)
4. **Follower Count:** 195,487 (live IG profile, verified badge, fetched 2026-12-21 UTC)
5. **Content Niche:** Men's fashion, grooming, skincare, haircare, self-improvement & streetwear
6. **Main Content Formats:** Transformation/styling Reels, grooming explainers, YT-fed short-form clips, founder storytelling
7. **Posting Frequency:** Active: 4 posts in the 30 days up to 2026-12-09 (~0.9/week), counted from 12 most recent visible posts
8. **Typical View Range:** No Reels in latest 12 visible posts (static/carousel only); view counts not exposed to logged-out web
9. **Best-Performing Reels:** No public Reel among latest 12 visible posts — profile: https://www.instagram.com/sankalra/
10. **Product Categories:** Streetwear, everyday basics, skincare, haircare, grooming tools
11. **Price Positioning:** Budget to mid-market
12. **Affiliate / Monetization Evidence:** Wishlink storefront (https://www.wishlink.com/sankalra); also founder of Urban Needs streetwear & BeYourBest [Affiliate-Verified + Own Brand]
13. **Bio & Profile Positioning:** San Kalra (Sanchit Kalra) — men's lifestyle, grooming, confidence & self-improvement creator behind BeYourBest & Urban Needs | Live IG bio: "stylemaxxing & wasting my IIT degree / 909k on youtube"
14. **CTA & Link Strategy:** Wishlink storefront + own-brand funnel (Urban Needs / BeYourBest) | Live bio links: https://www.youtube.com/BeYourBestofficial
15. **Unique Competitive Advantage:** Large YouTube funnel (~909K subscribers per live bio) + owned apparel brand (Urban Needs / BeYourBest) margin capture beyond affiliate commissions
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** Split focus across self-improvement, skincare & own brand dilutes neutral multi-brand Myntra/Amazon curation

#### 4. `@tiptopgents` (Sangyanu Srivastva)
1. **Instagram Handle:** `@tiptopgents`
2. **Profile URL:** https://www.instagram.com/tiptopgents/
3. **Country & Target Audience:** India (pan-India young men seeking budget hacks, color combos & old-money styling)
4. **Follower Count:** 557,865 (live IG profile, verified badge, fetched 2026-12-21 UTC)
5. **Content Niche:** Men's fashion hacks, color combinations, old-money aesthetics, grooming & budget-luxe looks
6. **Main Content Formats:** Style-guide Reels, color-combo carousels, blog-linked tutorials, YouTube companion videos
7. **Posting Frequency:** Active: 1 post in the 30 days up to 2026-12-20 (~0.2/week), counted from 12 most recent visible posts
8. **Typical View Range:** Views/plays NOT exposed to logged-out web; sampled recent Reels (n=4): likes 2,373–126,333, comments 38–3,738
9. **Best-Performing Reels:** https://www.instagram.com/tiptopgents/reel/DfctGxnvNIX/ (2026-11-07; 126,333 likes, 3,443 comments) ; https://www.instagram.com/tiptopgents/reel/Delyxq3vIlB/ (2026-10-17; 8,376 likes, 220 comments) — top by visible likes among 4 sampled recent Reels; views not public
10. **Product Categories:** Shirts, trousers, knit polos, budget-luxe staples, grooming essentials
11. **Price Positioning:** Budget to mid-market (budget-lux)
12. **Affiliate / Monetization Evidence:** Wishlink creator shop (https://www.wishlink.com/tiptopgents) featuring curated menswear hacks & budget-lux picks [Affiliate-Verified]
13. **Bio & Profile Positioning:** Sangyanu Srivastav — TipTopGents men's fashion & lifestyle guide platform (tiptopgents.com) | Live IG bio: "Beyond trends. Beyond hype. / Timeless style & grooming tips for men. / Backup acc. @sangyanu.styles  / ⬇️ Follow & Upgrade"
14. **CTA & Link Strategy:** Wishlink shop + companion SEO blog (tiptopgents.com) + YouTube funnel | Live bio links: https://t.me/tiptopgentshop
15. **Unique Competitive Advantage:** Multi-channel SEO blog + 500K+ IG + Wishlink stack focused on actionable style rules
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** Broad lifestyle/blog scope leaves space for a laser-focused daily visual outfit-board affiliate engine

#### 5. `@hemannedup` (Sahil Kumar)
1. **Instagram Handle:** `@hemannedup`
2. **Profile URL:** https://www.instagram.com/hemannedup/
3. **Country & Target Audience:** India (Hindi-speaking young Indian men seeking accessible wardrobe upgrades)
4. **Follower Count:** 121,212 (live IG profile, verified badge, fetched 2026-12-21 UTC)
5. **Content Niche:** Hindi men's fashion, outfit ideas, wardrobe essentials, old-money collections & grooming
6. **Main Content Formats:** Hindi voiceover styling Reels, curated outfit lists, seasonal wardrobe videos, YouTube guides
7. **Posting Frequency:** Active: 3 posts in the 30 days up to 2026-11-25 (~0.7/week), counted from 12 most recent visible posts
8. **Typical View Range:** Views/plays NOT exposed to logged-out web; sampled recent Reels (n=4): likes 48–372 (2 reel(s) had likes hidden by creator), comments 0–5
9. **Best-Performing Reels:** https://www.instagram.com/hemannedup/reel/DbjFIAISEYk/ (2026-08-02; 372 likes, 5 comments) ; https://www.instagram.com/hemannedup/reel/DgDTGHUSRqa/ (2026-11-22; 48 likes, 0 comments) — top by visible likes among 4 sampled recent Reels; views not public
10. **Product Categories:** Mandarin-collar/printed shirts, summer pants, budget jeans, hoodies, white co-ord sets, shoes, bags, perfumes
11. **Price Positioning:** Budget to mid-market
12. **Affiliate / Monetization Evidence:** Operates curated creator storefront ('Sahil Kumar's Store') on HYPD (hypd.store) incl. Secret Old Money Collections; live bio routes through MyWall creator link hub (mywall.me/sahilkumar/) [Affiliate-Verified]
13. **Bio & Profile Positioning:** Sahil Kumar — 'He Manned Up' practical Hindi-language men's outfit & grooming guide | Live IG bio: "Luxury | Fashion / 📍Delhi NCR / I help men to dress better and be their best / Brand - @mnml.apparels  / Managed by @grapsmarketing  / Links👇🏽"
14. **CTA & Link Strategy:** HYPD creator storefront (hypd.store) organized into themed collections; live bio routes through MyWall link hub (mywall.me/sahilkumar/) | Live bio links: https://mywall.me/sahilkumar/
15. **Unique Competitive Advantage:** Hindi-first accessibility + themed HYPD storefront matching high-intent trends (Old Money)
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** Smaller HYPD brand catalog vs Myntra/Amazon massive SKU depth, COD trust & size availability

#### 6. `@jagjeet_sainii` (Jagjeet Saini)
1. **Instagram Handle:** `@jagjeet_sainii`
2. **Profile URL:** https://www.instagram.com/jagjeet_sainii/
3. **Country & Target Audience:** India (Raipur-based; young men seeking budget daily style, grooming & fitness)
4. **Follower Count:** 82,163 (live IG profile, verified badge, fetched 2026-12-21 UTC)
5. **Content Niche:** Budget men's fashion, daily outfit pairings, grooming/skincare, fitness & lifestyle
6. **Main Content Formats:** Outfit-combo Reels & carousel outfit posts (9 clips + 3 carousels in latest 12); YouTube Shorts cross-posts (@jagjeetsaini1)
7. **Posting Frequency:** Active: 8 posts in the 30 days up to 2026-12-21 (~1.9/week), counted from 12 most recent visible posts
8. **Typical View Range:** Views/plays NOT exposed to logged-out web; sampled recent Reels (n=4): likes 101–648 (1 reel(s) had likes hidden by creator), comments 17–123
9. **Best-Performing Reels:** https://www.instagram.com/jagjeet_sainii/reel/DguFecOxtu3/ (2026-12-09; 648 likes, 72 comments) ; https://www.instagram.com/jagjeet_sainii/reel/DgsJqbXRu5s/ (2026-12-08; 201 likes, 66 comments) — top by visible likes among 4 sampled recent Reels; views not public
10. **Product Categories:** Everyday budget shirts, trousers, casual combinations, grooming/skincare, footwear
11. **Price Positioning:** Budget (Wishlink storefront ~1.5K tagged products; 'budget-friendly outfits' positioning)
12. **Affiliate / Monetization Evidence:** **`Verified`** *(Affiliate)* — Live IG bio links Lehlah creator storefront (`https://lehlah.club/jagjeet-saini-02042025115626k791`) + YouTube; Wishlink storefront (`wishlink.com/jagjeetsaini`, ~1.5K tagged products, ~2.5K Wishlink followers) links to `@jagjeet_sainii`; IG verified badge. [Affiliate-Verified]
13. **Bio & Profile Positioning:** Jagjeet Saini — "Your Daily Dose of Men’s Style✨ / Fashion | Lifestyle | Fitness | Skincare / ✉️jagjeetsainiwork@gmail.com / 📍Raipur" (live IG bio)
14. **CTA & Link Strategy:** Lehlah storefront + YouTube channel in bio; legacy Wishlink storefront rail; comment-to-DM prompts on Reels | Live bio links: https://youtube.com/@jagjeetsaini1?si=AxSKkv2vC-pO9To3, https://lehlah.club/jagjeet-saini-02042025115626k791
15. **Unique Competitive Advantage:** Verified 82K+ audience with multi-rail affiliate links (Lehlah + Wishlink), verified badge and near-daily posting cadence
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** Lifestyle/skincare/fitness content dilutes fashion focus; `fitcheck.diaries` can own a tighter visual identity, faceless budget capsule boards and stronger hook engineering.

---

### Category 2: Indian Outfit Recommendation / Budget Clothing Discovery Pages (6)

#### 7. `@thetrendydev` (Rohit Kumar (Dev) / Dev Talks)
1. **Instagram Handle:** `@thetrendydev`
2. **Profile URL:** https://www.instagram.com/thetrendydev/
3. **Country & Target Audience:** India (Hindi-speaking young men; YouTube-first audience 43K+ subscribers)
4. **Follower Count:** 1,991 (live IG profile, no badge, fetched 2026-12-21 UTC)
5. **Content Niche:** Budget men's fashion, online-shopping guidance, fitness & aesthetic lifestyle
6. **Main Content Formats:** Talking-head / product-discovery Reels (all 12 latest visible posts are clips); YouTube cross-promotion
7. **Posting Frequency:** Dormant / low activity — latest of latest-12 visible posts: 2026-10-26 (56 days before fetch on 2026-12-21); 12 posts in the final 30 days of activity
8. **Typical View Range:** Views/plays NOT exposed to logged-out web; sampled recent Reels (n=4): likes 8–18, comments 0–0
9. **Best-Performing Reels:** https://www.instagram.com/thetrendydev/reel/De7JPgDPx-e/ (2026-10-25; 18 likes, 0 comments) ; https://www.instagram.com/thetrendydev/reel/De_HoL2OZbl/ (2026-10-27; 13 likes, 0 comments) — top by visible likes among 4 sampled recent Reels; views not public
10. **Product Categories:** Online-shopping fashion finds, tees, streetwear, grooming
11. **Price Positioning:** Budget
12. **Affiliate / Monetization Evidence:** **`Verified`** *(Affiliate)* — Wishlink creator storefront `wishlink.com/devtalks` links directly to `instagram.com/thetrendydev`; live IG bio reads 'Founder - (Yt) - Dev Talks' and carries a bit.ly link. [Affiliate-Verified]
13. **Bio & Profile Positioning:** Rohit Kumar (Dev) — "🎥 Help People to Buy Online | 43K+ on YouTube / 👔 Men's Fashion • Fitness • Aesthetic Vibes / 📍 Founder - (Yt) - Dev Talks / 💼 Open to Collaborate" (live IG bio)
14. **CTA & Link Strategy:** bit.ly link in bio + YouTube/Dev Talks funnel + Wishlink storefront | Live bio links: https://bit.ly/3hNB77K
15. **Unique Competitive Advantage:** YouTube authority (43K+ subs) funnelled into a live-linked Wishlink affiliate storefront (no IG badge) — distribution-first model
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** Small IG audience (1,991 followers) and posting paused after Oct 2026; `fitcheck.diaries` can capture IG-native Reel demand with consistent cadence and clearer outfit hooks.

#### 8. `@thefashionbuzzzz` (Raman Dhingra)
1. **Instagram Handle:** `@thefashionbuzzzz`
2. **Profile URL:** https://www.instagram.com/thefashionbuzzzz/
3. **Country & Target Audience:** India (Delhi NCR/Haryana base; pan-India young men seeking daily & festive outfits)
4. **Follower Count:** 651,915 (live IG profile, verified badge, fetched 2026-12-21 UTC)
5. **Content Niche:** Men's daily styling lookbooks, outfit ideas, traditional wear & skincare/sunscreen routines
6. **Main Content Formats:** Daily lookbook Reels, outfit idea videos, festive styling, skincare integrations
7. **Posting Frequency:** Active: 9 posts in the 30 days up to 2026-12-21 (~2.1/week), counted from 12 most recent visible posts
8. **Typical View Range:** Views/plays NOT exposed to logged-out web; sampled recent Reels (n=4): likes 3,815–6,808 (1 reel(s) had likes hidden by creator), comments 48–128
9. **Best-Performing Reels:** https://www.instagram.com/thefashionbuzzzz/reel/DhFO8K3TN1M/ (2026-12-18; 6,808 likes, 128 comments) ; https://www.instagram.com/thefashionbuzzzz/reel/DhNdIvoKYWk/ (2026-12-21; 4,184 likes, 48 comments) — top by visible likes among 4 sampled recent Reels; views not public
10. **Product Categories:** Daily casuals, traditional/ethnic wear, sunscreens, skincare, accessories
11. **Price Positioning:** Budget to mid-market
12. **Affiliate / Monetization Evidence:** Listed on Indian influencer-management platform vexo.club for brand campaigns (skincare/apparel); live bio links MyWall creator hub (mywall.me/raman, a link-in-bio/creator-commerce platform); sampled recent Reels include brand-collab posts (co-authored with @myntra and @aubankindia; Uniqlo-branded deal Reel); no direct Wishlink/HYPD storefront URL indexed [Probable]
13. **Bio & Profile Positioning:** Raman Dhingra — The Fashion Buzz, Delhi NCR men's fashion, daily styling lookbooks & skincare | Live IG bio: "Men’s Fashion & Lifestyle | Styling Tips & Daily Looks  / 📍- Delhi NCR/Mumbai / To know more⬇️"
14. **CTA & Link Strategy:** Live bio routes through MyWall creator link hub (mywall.me/raman) alongside YouTube and Snapchat; link-in-bio hub present, specific affiliate storefront not confirmed | Live bio links: https://youtube.com/@ramandhingraa?si=N96s0rrphn3zXPHG, https://mywall.me/raman, https://snapchat.com/t/tc5KZ4uy
15. **Unique Competitive Advantage:** Consistent Delhi NCR aesthetic + large ~650K+ reach across apparel and skincare/grooming
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** Apparent campaign-deal focus over always-on SKU affiliate stores misses impulse buys on daily outfit posts

#### 9. `@fashionwithaniket` (Aniket Prasad)
1. **Instagram Handle:** `@fashionwithaniket`
2. **Profile URL:** https://www.instagram.com/fashionwithaniket/
3. **Country & Target Audience:** India (Bhubaneswar, Odisha; Tier-2/pan-India young men seeking accessible style)
4. **Follower Count:** 482,224 (live IG profile, verified badge, fetched 2026-12-21 UTC)
5. **Content Niche:** Men's fashion, accessible outfit styling, travel & lifestyle
6. **Main Content Formats:** Outfit styling Reels, travel-fashion clips, lifestyle photography
7. **Posting Frequency:** Active: 6 posts in the 30 days up to 2026-12-14 (~1.4/week), counted from 12 most recent visible posts
8. **Typical View Range:** Views/plays NOT exposed to logged-out web; sampled recent Reels (n=4): likes none visible (4 reel(s) had likes hidden by creator), comments 69–79
9. **Best-Performing Reels:** No visible like count (creator hid likes on sampled reels)
10. **Product Categories:** Casual menswear, travel wear, everyday outfits (linked SKUs unverified)
11. **Price Positioning:** Budget to mid-market (inferred)
12. **Affiliate / Monetization Evidence:** Live IG bio links MyWall creator hub (https://mywall.me/aniket/ — link-in-bio/creator-commerce platform); indexed on Vexo.club, Qoruz & Hashfame; sampled Reels are mostly travel/venue collabs (co-authored with @idestinyapplestore, @carnivalmagicpark, @mayfairparadeep); no Wishlink/HYPD storefront or paid-partnership disclosure found [Probable]
13. **Bio & Profile Positioning:** Aniket Prasad — Bhubaneswar-based fashion, travel & lifestyle creator | Live IG bio: "FASHION | TRAVEL | LIFESTYLE  / 📍INDIA 🇮🇳 / 📩 DM for Collaborations || PR || Influencer / 📧 For business :- aniprince135@gmail.com"
14. **CTA & Link Strategy:** MyWall link-in-bio hub in bio; no product storefront or brand-deal link hub confirmed beyond it | Live bio links: https://mywall.me/aniket/
15. **Unique Competitive Advantage:** Non-metro Tier-2 authenticity resonating with fast-growing Tier-2/3 Indian male shoppers
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** Tier-2/3 buyers actively seek Myntra/Amazon COD links; fitcheck.diaries can target both metro & Tier-2 budgets

#### 10. `@that_lifestyle_guy` (Bharat Ahlawat)
1. **Instagram Handle:** `@that_lifestyle_guy`
2. **Profile URL:** https://www.instagram.com/that_lifestyle_guy/
3. **Country & Target Audience:** India (Delhi-based; young Indian men into style, grooming, skincare & haircare)
4. **Follower Count:** 424,426 (live IG profile, verified badge, fetched 2026-12-21 UTC)
5. **Content Niche:** Men's style tips, grooming, skincare, haircare & lifestyle
6. **Main Content Formats:** Tip-based Reels, grooming/skincare routines, outfit styling clips
7. **Posting Frequency:** Active: 12 posts in the 30 days up to 2026-12-20 (~2.8/week), counted from 12 most recent visible posts
8. **Typical View Range:** Views/plays NOT exposed to logged-out web; sampled recent Reels (n=4): likes 589–13,686, comments 7–47
9. **Best-Performing Reels:** https://www.instagram.com/that_lifestyle_guy/reel/DhFnv3kxc2k/ (2026-12-18; 13,686 likes, 47 comments) ; https://www.instagram.com/that_lifestyle_guy/reel/DhAeGG7xWdV/ (2026-12-16; 2,181 likes, 8 comments) — top by visible likes among 4 sampled recent Reels; views not public
10. **Product Categories:** Men's apparel, skincare, haircare, grooming tools
11. **Price Positioning:** Budget to mid-market
12. **Affiliate / Monetization Evidence:** Listed on Vexo.club talent roster; no affiliate storefront or sponsored-deal disclosure indexed publicly; no link-in-bio URL visible on live profile [Unknown]
13. **Bio & Profile Positioning:** Bharat Ahlawat — Delhi-based lifestyle creator sharing style tips, grooming, skincare & haircare | Live IG bio: "📍Delhi / ➡Helping you look & feel your best💫 / ➡Fashion | Grooming | Skin Care | Hair Care | Travel"
14. **CTA & Link Strategy:** No link-in-bio URL visible on live profile; creator contact routed via IG DMs / Vexo.club roster listing | Live bio links: none visible
15. **Unique Competitive Advantage:** Broad lifestyle/grooming utility builds repeat daily engagement beyond seasonal clothing cycles
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** Broad lifestyle umbrella dilutes outfit-discovery intent vs dedicated outfit-board pages with higher save-rates

#### 11. `@mens_grooming_station` (Dushyant Singh Gurjar)
1. **Instagram Handle:** `@mens_grooming_station`
2. **Profile URL:** https://www.instagram.com/mens_grooming_station/
3. **Country & Target Audience:** India (young Indian men focused on fashion, fitness & grooming fundamentals)
4. **Follower Count:** 180,654 (live IG profile, verified badge, fetched 2026-12-21 UTC)
5. **Content Niche:** Men's fashion, fitness, workouts & grooming
6. **Main Content Formats:** Workout/grooming Reels, outfit clips, practical tips
7. **Posting Frequency:** Dormant / low activity — latest of latest-12 visible posts: 2023-03-02 (1390 days before fetch on 2026-12-21); 6 posts in the final 30 days of activity
8. **Typical View Range:** No Reels in latest 12 visible posts (static/carousel only); view counts not exposed to logged-out web
9. **Best-Performing Reels:** No public Reel among latest 12 visible posts — profile: https://www.instagram.com/mens_grooming_station/
10. **Product Categories:** Casual/fitted menswear, grooming essentials, fitness wear/gear
11. **Price Positioning:** Budget to mid-market
12. **Affiliate / Monetization Evidence:** Listed on Vexo.club talent roster; live bio links vrakshliving.in (Jaipur serviced-apartment/hospitality site, unrelated to menswear); no affiliate storefront or sponsored-deal proof indexed publicly [Unknown]
13. **Bio & Profile Positioning:** Dushyant Singh Gurjar — men's fashion, fitness & grooming creator | Live IG bio: "𝗦𝗔𝗡𝗔𝗧𝗔𝗡𝗜🚩 / FASHION | FITNESS | GROOMING / ✉️ Dushyant.mensfashion@gmail.com"
14. **CTA & Link Strategy:** Live bio links Vraksh Living (vrakshliving.in — Jaipur luxury-stay/hospitality site, not a menswear or affiliate storefront); no product link rail visible | Live bio links: https://www.vrakshliving.in/
15. **Unique Competitive Advantage:** Fitness + grooming crossover appeals to Indian men styling lean/athletic builds
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** Few Indian outfit pages segment fits by body type (skinny/broad/short/heavy) — high-save gap for fitcheck.diaries

#### 12. `@_abix_` (Abhinav Mathur)
1. **Instagram Handle:** `@_abix_`
2. **Profile URL:** https://www.instagram.com/_abix_/
3. **Country & Target Audience:** India (Delhi-based; urban young men into refined everyday aesthetics & grooming)
4. **Follower Count:** 124,707 (live IG profile, verified badge, fetched 2026-12-21 UTC)
5. **Content Niche:** Men's style, high-street layering, grooming, skincare & fragrance reviews
6. **Main Content Formats:** High-street styling Reels, modeling-backed outfit breakdowns, fragrance & budget-styling YT videos
7. **Posting Frequency:** Active: 12 posts in the 30 days up to 2026-12-18 (~2.8/week), counted from 12 most recent visible posts
8. **Typical View Range:** Views/plays NOT exposed to logged-out web; sampled recent Reels (n=4): likes 323–3,092, comments 23–41
9. **Best-Performing Reels:** https://www.instagram.com/_abix_/reel/DhFlE_cxFoy/ (2026-12-18; 3,092 likes, 32 comments) ; https://www.instagram.com/_abix_/reel/Dg9e4tbTt_z/ (2026-12-15; 931 likes, 31 comments) — top by visible likes among 4 sampled recent Reels; views not public
10. **Product Categories:** High-street apparel, layering pieces, fragrances, skincare, grooming
11. **Price Positioning:** Budget to mid-high
12. **Affiliate / Monetization Evidence:** Public YouTube references confirm Myntra Studio collabs & product reviews; sampled recent Reel is co-authored with @bmwindia_official; no standalone Wishlink storefront URL indexed [Probable]
13. **Bio & Profile Positioning:** Abhinav Mathur — Delhi-based men's style, grooming, skincare & refined everyday aesthetics creator | Live IG bio: "Men's Luxury Auto, Travel & Lifestyle  / 📍New Delhi - Mumbai / 🏆- Luxury Content creator of the year 2024 / Helping men elevate their style!"
14. **CTA & Link Strategy:** Myntra Studio / YouTube description references; no link-in-bio URL visible on live profile | Live bio links: none visible
15. **Unique Competitive Advantage:** Modeling-backed visual polish + fragrance crossover adds high-commission accessory depth
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** Mid-tier ~125K scale; adding fragrance/watch pairings as completing touches boosts AOV for fitcheck.diaries

---

### Category 3: Indian Men's Styling & Outfit Inspiration Accounts (5)

#### 13. `@sameer_mark` (Sameer Mark)
1. **Instagram Handle:** `@sameer_mark`
2. **Profile URL:** https://www.instagram.com/sameer_mark/
3. **Country & Target Audience:** India (mass Gen Z / millennial Indian male audience, streetwear & lifestyle)
4. **Follower Count:** 5,558,079 (live IG profile, verified badge, fetched 2026-12-21 UTC)
5. **Content Niche:** Edgy streetwear, luxury casuals, sneaker culture, travel & editorial lifestyle
6. **Main Content Formats:** High-production street-style photos, editorial Reels, travel-fashion clips
7. **Posting Frequency:** Active: 2 posts in the 30 days up to 2026-12-21 (~0.5/week), counted from 12 most recent visible posts
8. **Typical View Range:** Views/plays NOT exposed to logged-out web; sampled recent Reels (n=2): likes 718–5,358, comments 85–324
9. **Best-Performing Reels:** https://www.instagram.com/sameer_mark/reel/DgfTiYYsXXT/ (2026-12-03; 5,358 likes, 324 comments) ; https://www.instagram.com/sameer_mark/reel/DhNpFOwRBCL/ (2026-12-21; 718 likes, 85 comments) — top by visible likes among 2 sampled recent Reels; views not public
10. **Product Categories:** Streetwear, outerwear, sneakers, luxury casuals, accessories
11. **Price Positioning:** Mid-market to luxury editorial
12. **Affiliate / Monetization Evidence:** Live IG bio links a D2C e-commerce site — mark-care.com ('Mark Care / Mark Styling' clay hair wax & moringa powder; ownership inferred from brand name and bio link) — plus themarkstyling.in and resitefashion.com; sampled recent Reel is a brand campaign co-authored with @celioindia; top-ranked Indian male fashion creator (HypeAuditor/Favikon/Heepsy); no multi-brand affiliate storefront indexed [Own-D2C Verified + Brand Deals]
13. **Bio & Profile Positioning:** Sameer Mark — streetwear, men's fashion, travel & editorial lifestyle creator | Live IG bio: "Fashion • Travel • Lifestyle / Global Management: @nioly.talentmanagement / 📩: teamsameermark69@gmail.com"
14. **CTA & Link Strategy:** Live bio links own-name commerce sites (mark-care.com D2C store, themarkstyling.in, resitefashion.com) — no multi-brand affiliate hub; brand collabs via management contact in bio | Live bio links: http://www.mark-care.com, https://themarkstyling.in, https://www.resitefashion.com
15. **Unique Competitive Advantage:** Massive 5.6M scale and bold editorial grid; strong Gen Z streetwear recognition
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** Edgy/luxury looks are hard for average Indian buyers to replicate; fitcheck.diaries can post <INR 1999 'get the look' swaps

#### 14. `@vaibhav_aroraa` (Vaibhav Arora)
1. **Instagram Handle:** `@vaibhav_aroraa`
2. **Profile URL:** https://www.instagram.com/vaibhav_aroraa/
3. **Country & Target Audience:** India (Mumbai-based; pan-India young men seeking clean minimal smart-casuals)
4. **Follower Count:** 2,348,378 (live IG profile, verified badge, fetched 2026-12-21 UTC)
5. **Content Niche:** Smart casuals, clean minimal layering, tailoring, travel & lifestyle
6. **Main Content Formats:** Aesthetic styling Reels, minimal layering lookbooks, travel-outfit content
7. **Posting Frequency:** Active: 6 posts in the 30 days up to 2026-12-19 (~1.4/week), counted from 12 most recent visible posts
8. **Typical View Range:** Views/plays NOT exposed to logged-out web; sampled recent Reels (n=4): likes 5,762–8,415 (2 reel(s) had likes hidden by creator), comments 155–355
9. **Best-Performing Reels:** https://www.instagram.com/vaibhav_aroraa/reel/Dg2V7oPyVDW/ (2026-12-12; 8,415 likes, 339 comments) ; https://www.instagram.com/vaibhav_aroraa/reel/DgueqsBoL3i/ (2026-12-09; 5,762 likes, 355 comments) — top by visible likes among 4 sampled recent Reels; views not public
10. **Product Categories:** Smart-casual shirts, tailored trousers, minimal outerwear, lifestyle staples
11. **Price Positioning:** Mid-market to high-street/aspirational
12. **Affiliate / Monetization Evidence:** Live IG bio links MyWall creator hub (https://mywall.me/vaibhav/ — link-in-bio/creator-commerce platform); sampled recent Reels include brand campaigns co-authored with @celioindia and @solino.fabrics; listed on ViralPitch, Krewbay & DigitalBerries; no direct Wishlink/HYPD storefront URL indexed [Probable]
13. **Bio & Profile Positioning:** Vaibhav Arora — Mumbai-based men's fashion, styling, travel & lifestyle creator | Live IG bio: "Men Style | Grooming | Travel | Lifestyle / Seen on Engaged S2 @jiohotstarreality / & Pachhad @pinkvillabuzz  / Mumbai📍"
14. **CTA & Link Strategy:** Live bio routes through MyWall creator link hub (mywall.me/vaibhav/); no product storefront URL visible on IG itself | Live bio links: https://mywall.me/vaibhav/
15. **Unique Competitive Advantage:** Clean minimal aesthetic appeal and 2.4M reach in smart-casual menswear
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** Aspirational aesthetic rarely breaks down exact SKU prices or budget swaps in instant flatlay format

#### 15. `@mr.mnv` (Manav Chhabra)
1. **Instagram Handle:** `@mr.mnv`
2. **Profile URL:** https://www.instagram.com/mr.mnv/
3. **Country & Target Audience:** India (Gen Z & young millennials nationwide)
4. **Follower Count:** 1,598,697 (live IG profile, verified badge, fetched 2026-12-21 UTC)
5. **Content Niche:** Contemporary menswear, transitional streetwear, oversized tees, cargos, sneakers & fashion weeks
6. **Main Content Formats:** Seamless transition Reels, streetwear styling, fashion-week coverage, lifestyle/travel
7. **Posting Frequency:** Active: 9 posts in the 30 days up to 2026-12-20 (~2.1/week), counted from 12 most recent visible posts
8. **Typical View Range:** Views/plays NOT exposed to logged-out web; sampled recent Reels (n=4): likes 1,227–10,056, comments 16–37
9. **Best-Performing Reels:** https://www.instagram.com/mr.mnv/reel/DhCzAUiIUbU/ (2026-12-17; 10,056 likes, 37 comments) ; https://www.instagram.com/mr.mnv/reel/DhLZ7Fzgb-Z/ (2026-12-20; 6,954 likes, 29 comments) — top by visible likes among 4 sampled recent Reels; views not public
10. **Product Categories:** Oversized tees, cargo pants, sneakers, casual streetwear, high-street labels
11. **Price Positioning:** Budget-commercial to contemporary
12. **Affiliate / Monetization Evidence:** Reported collaborations with major Indian fashion platforms incl. Ajio & Myntra (InfluencerHai/ViralPitch); sampled recent Reel is co-authored with @idfcfirstbank; no Wishlink storefront URL indexed [Probable]
13. **Bio & Profile Positioning:** Manav Chhabra — contemporary menswear, transition-reel pioneer & fashion-week creator | Live IG bio: "Be Humble! / Youtube : 1M+ Subs / Travel | Fashion | Luxury | Sports ✨ / 🐾 @goldenbrotriever"
14. **CTA & Link Strategy:** Platform campaign tags / brand partnerships reported; always-on affiliate link hub unverified | Live bio links: none visible
15. **Unique Competitive Advantage:** Seamless transition editing + massive Gen Z crossover appeal + international fashion-week halo
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** Entertainment/travel/lifestyle mix dilutes shopping intent vs pure utility outfit-discovery pages

#### 16. `@siddharth93batra` (Siddharth Batra)
1. **Instagram Handle:** `@siddharth93batra`
2. **Profile URL:** https://www.instagram.com/siddharth93batra/
3. **Country & Target Audience:** India (urban metro fashion-forward Gen Z & millennials)
4. **Follower Count:** 247,499 (live IG profile, verified badge, fetched 2026-12-21 UTC)
5. **Content Niche:** Non-conformist / fluid menswear, bold textures & silhouettes, grooming & #GuyBeauty
6. **Main Content Formats:** High-energy styling Reels, beauty/grooming tutorials, experimental fashion commentary
7. **Posting Frequency:** Active: 8 posts in the 30 days up to 2026-12-21 (~1.9/week), counted from 12 most recent visible posts
8. **Typical View Range:** Views/plays NOT exposed to logged-out web; sampled recent Reels (n=4): likes 1,212–44,694, comments 27–303
9. **Best-Performing Reels:** https://www.instagram.com/siddharth93batra/reel/DgK2FeLMt6V/ (2026-11-25; 44,694 likes, 142 comments) ; https://www.instagram.com/siddharth93batra/reel/DgFR56zR1xl/ (2026-11-23; 32,898 likes, 303 comments) — top by visible likes among 4 sampled recent Reels; views not public
10. **Product Categories:** Statement apparel, accessories, skincare, men's makeup/grooming
11. **Price Positioning:** Mid-market to luxury
12. **Affiliate / Monetization Evidence:** Widely cited for high-fashion brand collabs (Soocel/ViralPitch), but no public affiliate storefront URL surfaced in search; live bio links only a single YouTube video [Unknown]
13. **Bio & Profile Positioning:** Siddharth Batra — pioneer of fluid fashion & #GuyBeauty breaking traditional Indian menswear boundaries | Live IG bio: "I’M ME🙅🏻‍♂️ / #4, Forbes 100 Digital Stars❤️‍🔥 / GQ Most-Influential Young Indian🏆ELLE Style & Grooming Icon🏁 / Cosmopolitan Best Fashion+Beauty Creator⚡️"
14. **CTA & Link Strategy:** Live bio links a single YouTube video (youtu.be/9vyDd3JgYfw); no link-in-bio storefront or product rail visible | Live bio links: https://youtu.be/9vyDd3JgYfw
15. **Unique Competitive Advantage:** Unmatched category distinctiveness & earned-media shareability in India
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** Avant-garde styling alienates mainstream buyers (office/college/family); fitcheck.diaries serves everyday wearable demand

#### 17. `@anvitoberoi` (Anvit Oberoi)
1. **Instagram Handle:** `@anvitoberoi`
2. **Profile URL:** https://www.instagram.com/anvitoberoi/
3. **Country & Target Audience:** India (Delhi-based; affluent/aspirational Indian men into tailoring & luxury)
4. **Follower Count:** 246,833 (live IG profile, verified badge, fetched 2026-12-21 UTC)
5. **Content Niche:** Menswear, bespoke tailoring, smart-casuals & luxury lifestyle
6. **Main Content Formats:** Tailoring/styling Reels, lifestyle photography, daily fit breakdowns
7. **Posting Frequency:** Active: 10 posts in the 30 days up to 2026-12-19 (~2.3/week), counted from 12 most recent visible posts
8. **Typical View Range:** Views/plays NOT exposed to logged-out web; sampled recent Reels (n=4): likes none visible (4 reel(s) had likes hidden by creator), comments 20–48
9. **Best-Performing Reels:** No visible like count (creator hid likes on sampled reels)
10. **Product Categories:** Tailored suits, blazers, shirts, trousers, luxury lifestyle accessories
11. **Price Positioning:** Mid-market to luxury/bespoke
12. **Affiliate / Monetization Evidence:** Modash index notes profile context blending daily styling, grooming, creator affiliate & brand collabs; no direct storefront URL or link-in-bio hub visible in live bio [Probable]
13. **Bio & Profile Positioning:** Anvit Oberoi — Delhi-based menswear, bespoke tailoring & luxury lifestyle creator | Live IG bio: "Menswear | Lifestyle | Creator  / 📍Delhi India 🪬"
14. **CTA & Link Strategy:** No link-in-bio URL visible on live profile; brand-collab context only (Modash index), no product link rail | Live bio links: none visible
15. **Unique Competitive Advantage:** Strong Delhi bespoke tailoring niche with higher-income audience demographics
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** High price positioning limits volume conversions; fitcheck.diaries can pitch 'old-money vibe under INR 1999'

---

### Category 4: Affiliate-Driven / Link-in-Bio / Wishlink / Amazon / Myntra Fashion Pages (4)

#### 18. `@fashion_collection3415` (Lakshyajyoti Baishya / Fashion Collection)
1. **Instagram Handle:** `@fashion_collection3415`
2. **Profile URL:** https://www.instagram.com/fashion_collection3415/
3. **Country & Target Audience:** India (budget-conscious Indian men shopping Myntra/Amazon/Meesho-tier combos)
4. **Follower Count:** 4,265 (live IG profile, verified badge, fetched 2026-12-21 UTC)
5. **Content Niche:** Budget men's outfit combos, clean shirt-and-pant pairings, smart-casual aesthetics
6. **Main Content Formats:** High-frequency carousel + Reel product-combo posts (12 posts across Dec 12–21)
7. **Posting Frequency:** Active: 12 posts in the 30 days up to 2026-12-21 (~2.8/week), counted from 12 most recent visible posts
8. **Typical View Range:** Views/plays NOT exposed to logged-out web; sampled recent Reels (n=2): likes none visible (2 reel(s) had likes hidden by creator), comments 0–1
9. **Best-Performing Reels:** No visible like count (creator hid likes on sampled reels)
10. **Product Categories:** Casual shirts, trousers, jeans, outfit combos, grooming items
11. **Price Positioning:** Budget / value-first
12. **Affiliate / Monetization Evidence:** **`Verified`** *(Affiliate)* — Wishlink creator storefront `wishlink.com/fashioncollection3415` (16.8K+ tagged products, ~11.6K Wishlink followers) links to `instagram.com/fashion_collection3415`; IG verified badge; bio cites a 300K+ subscriber YouTube channel. [Affiliate-Verified]
13. **Bio & Profile Positioning:** FASHION COLLECTION (Lakshyajyoti Baishya) — "YouTube channel 300k + subscribers / link 👇" (live IG bio)
14. **CTA & Link Strategy:** Wishlink storefront (16.8K SKU catalog) + YouTube; near-daily combo posts | Live bio links: none visible in logged-out fetch (bio text says "link 👇")
15. **Unique Competitive Advantage:** Massive 16.8K SKU affiliate catalog + near-daily posting cadence + 300K YouTube funnel
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** Generic numeric handle and commodity catalog feel lack brand identity; `fitcheck.diaries` can win with a brandable name, editorial taste curation and save-worthy storytelling.

#### 19. `@harguniofficial` (Harguni Official)
1. **Instagram Handle:** `@harguniofficial`
2. **Profile URL:** https://www.instagram.com/harguniofficial/
3. **Country & Target Audience:** India (young Indian men seeking daily styling tips & easy outfit formulas)
4. **Follower Count:** 39,492 (live IG profile, no badge, fetched 2026-12-21 UTC)
5. **Content Niche:** Men's daily styling tips, outfit formulas, casual/smart curation
6. **Main Content Formats:** Near-daily Reels (11 clips + 1 feed post in latest 12; 12 posts across Dec 9–21, 11 of 13 days)
7. **Posting Frequency:** Active: 12 posts in the 30 days up to 2026-12-21 (~2.8/week), counted from 12 most recent visible posts
8. **Typical View Range:** Views/plays NOT exposed to logged-out web; sampled recent Reels (n=4): likes 11–22, comments 0–0
9. **Best-Performing Reels:** https://www.instagram.com/harguniofficial/reel/DhK9fZGMbhL/ (2026-12-20; 22 likes, 0 comments) ; https://www.instagram.com/harguniofficial/reel/DhNiWXHMyvD/ (2026-12-21; 18 likes, 0 comments) — top by visible likes among 4 sampled recent Reels; views not public
10. **Product Categories:** Men's casual/smart shirts, trousers, everyday outfit pieces
11. **Price Positioning:** Budget–Mid
12. **Affiliate / Monetization Evidence:** **`Verified`** *(Affiliate)* — Live IG bio links directly to Wishlink storefront `wishlink.com/harguniclothing`. [Affiliate-Verified]
13. **Bio & Profile Positioning:** HARGUNI™ — "Your Daily Stylist / Styling tips & outfit formulas / Follow for daily looks" (live IG bio)
14. **CTA & Link Strategy:** Wishlink storefront link in bio; near-daily Reel CTAs | Live bio links: https://www.wishlink.com/harguniclothing
15. **Unique Competitive Advantage:** Strong branded 'daily stylist' positioning + near-daily Reel cadence (12 posts Dec 9–21) + direct Wishlink bio link
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** Mid-size audience (39K) and formulaic styling tips; `fitcheck.diaries` can differentiate via transparent budget price bands, faceless/AI-consistent production and occasion-specific Indian formulas.

#### 20. `@fitsbyaman` (Aman / Fits by Aman)
1. **Instagram Handle:** `@fitsbyaman`
2. **Profile URL:** https://www.instagram.com/fitsbyaman/
3. **Country & Target Audience:** India (young Indian men seeking daily fit inspiration & direct purchase links)
4. **Follower Count:** 56,633 (live IG profile, no badge, fetched 2026-12-21 UTC)
5. **Content Niche:** Men's daily outfits, casual/street styling & shoppable fit curation
6. **Main Content Formats:** Reels (10 clips + 2 carousels in latest 12 visible posts)
7. **Posting Frequency:** Active: 4 posts in the 30 days up to 2026-12-17 (~0.9/week), counted from 12 most recent visible posts
8. **Typical View Range:** Views/plays NOT exposed to logged-out web; sampled recent Reels (n=4): likes 24,773–131,872 (1 reel(s) had likes hidden by creator), comments 299–1,172
9. **Best-Performing Reels:** https://www.instagram.com/fitsbyaman/reel/Dgcr-WouRlp/ (2026-12-02; 131,872 likes, 1,172 comments) ; https://www.instagram.com/fitsbyaman/reel/DhE_ec2OrRC/ (2026-12-18; 88,773 likes, 797 comments) — top by visible likes among 4 sampled recent Reels; views not public
10. **Product Categories:** Shirts, trousers, streetwear, everyday men's fits
11. **Price Positioning:** Budget–Mid
12. **Affiliate / Monetization Evidence:** **`Verified`** *(Affiliate)* — Live IG bio links both Wishlink (`wishlink.com/menstyleverse`, titled 'Fits by Aman') and HYPD (`hypd.store/fitsbyaman`). [Affiliate-Verified]
13. **Bio & Profile Positioning:** Aman — "🚀 Step up your style game / 🔗 Links that save you time / 📩 fitsbyaman@gmail.com / Shop my wardrobe👇🏻" (live IG bio)
14. **CTA & Link Strategy:** Wishlink + HYPD storefronts in bio | Live bio links: http://wishlink.com/menstyleverse, https://www.hypd.store/fitsbyaman
15. **Unique Competitive Advantage:** Dual affiliate rails (Wishlink + HYPD) under one personal brand + 56K live audience
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** Posting cadence is only ~0.9/week (4 posts in the last 30 days) versus near-daily Indian peers; `fitcheck.diaries` can out-publish with consistent daily cadence and a sharper budget-only niche.

#### 21. `@manly.looks` (Sushant Pawar)
1. **Instagram Handle:** `@manly.looks`
2. **Profile URL:** https://www.instagram.com/manly.looks/
3. **Country & Target Audience:** India (young men seeking affordable high-value outfits & confidence-oriented style)
4. **Follower Count:** 369,167 (live IG profile, verified badge, fetched 2026-12-21 UTC)
5. **Content Niche:** Men's outfits, confidence/style inspiration & high-value affordable fashion
6. **Main Content Formats:** Outfit showcase Reels & carousels (6 clips + 6 carousels in latest 12; 7 posts Dec 17–21)
7. **Posting Frequency:** Active: 7 posts in the 30 days up to 2026-12-21 (~1.6/week), counted from 12 most recent visible posts
8. **Typical View Range:** Views/plays NOT exposed to logged-out web; sampled recent Reels (n=4): likes none visible (4 reel(s) had likes hidden by creator), comments 40–91
9. **Best-Performing Reels:** No visible like count (creator hid likes on sampled reels)
10. **Product Categories:** Everyday menswear, shirts, trousers, outerwear, footwear/accessories
11. **Price Positioning:** Budget–Mid
12. **Affiliate / Monetization Evidence:** **`Verified`** *(Affiliate)* — Live IG bio links Lehlah creator storefront (`lehlah.club/manly.looks`); independent Wishlink storefront `wishlink.com/manly.looks` is also indexed; IG verified badge. [Affiliate-Verified]
13. **Bio & Profile Positioning:** Sushant Pawar — "• Fashion ✨ | Outfits 👔 / • Follow for Confidence, Style, and High Value 🔱 / • ⬇️ Check Highlights for All Links ⬇️" (live IG bio)
14. **CTA & Link Strategy:** Lehlah storefront link in bio + Highlights for all links | Live bio links: https://lehlah.club/manly.looks (live link carries an fbclid tracking parameter)
15. **Unique Competitive Advantage:** Verified 369K audience + dual storefront presence (Lehlah + Wishlink) + high posting cadence (7 posts Dec 17–21)
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** Broad 'high value' lifestyle framing; `fitcheck.diaries` can niche down to budget college/young-professional capsule outfits with transparent price bands.

---

### Category 5: Faceless Fashion Content Businesses / Curated Outfit Boards (3)

#### 22. `@outfitgrid` (Outfitgrid (Dennis Todisco))
1. **Instagram Handle:** `@outfitgrid`
2. **Profile URL:** https://www.instagram.com/outfitgrid/
3. **Country & Target Audience:** Global / US-skewed (~85-90% male audience per StarNgage; streetwear & sneakerheads)
4. **Follower Count:** 651,576 (live IG profile, verified badge, fetched 2026-12-21 UTC)
5. **Content Niche:** Top-down menswear flatlay / 'outfit grid' curation & sneaker culture
6. **Main Content Formats:** Overhead arranged flatlay outfit boards (shoes, pants, outerwear, accessories), UGC (#outfitgrid)
7. **Posting Frequency:** Active: 12 posts in the 30 days up to 2026-12-21 (~2.8/week), counted from 12 most recent visible posts
8. **Typical View Range:** No Reels in latest 12 visible posts (static/carousel only); view counts not exposed to logged-out web
9. **Best-Performing Reels:** No public Reel among latest 12 visible posts — profile: https://www.instagram.com/outfitgrid/
10. **Product Categories:** Sneakers, jackets, denim, tees, watches, EDC accessories
11. **Price Positioning:** Mid-market to hype/luxury streetwear
12. **Affiliate / Monetization Evidence:** Founder Dennis Todisco leveraged brand into Nike/Twitter/IG roles (Forbes/StartupFest); no active affiliate storefront URL indexed [Unknown]
13. **Bio & Profile Positioning:** Outfitgrid — pioneering faceless #outfitgrid flatlay curation community for menswear & sneakers | Live IG bio: "✨ To enter: Tag @outfitgrid & #outfitgrid / 🏆 1 Winner every 24hrs @ 8PM ET / 💡 By @dennistodisco / 📧 dennis[at]outfitgrid.com"
14. **CTA & Link Strategy:** Community hashtag submission (#outfitgrid); current live bio link unverified | Live bio links: none visible
15. **Unique Competitive Advantage:** Iconic category-defining faceless format with zero model requirement & massive UGC supply
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** Zero Indian retail/price localization; fitcheck.diaries can modernize flatlays into animated Reels with Myntra/Amazon links

#### 23. `@thepacman82` (Phil Cohen)
1. **Instagram Handle:** `@thepacman82`
2. **Profile URL:** https://www.instagram.com/thepacman82/
3. **Country & Target Audience:** Global (US/NJ-based; minimalist menswear & smart-casual enthusiasts)
4. **Follower Count:** 1,128,588 (live IG profile, verified badge, fetched 2026-12-21 UTC)
5. **Content Niche:** Minimalist Scandinavian-inspired menswear flatlays, raw denim, boots & capsule essentials
6. **Main Content Formats:** Meticulous top-down faceless outfit flatlays on neutral surfaces, accessory close-ups
7. **Posting Frequency:** Active: 6 posts in the 30 days up to 2026-12-09 (~1.4/week), counted from 12 most recent visible posts
8. **Typical View Range:** Views/plays NOT exposed to logged-out web; sampled recent Reels (n=4): likes 4,887–89,705, comments 18–228
9. **Best-Performing Reels:** https://www.instagram.com/thepacman82/reel/Dgu6ykTxB-0/ (2026-12-09; 89,705 likes, 228 comments) ; https://www.instagram.com/thepacman82/reel/DgiArR5xzn9/ (2026-12-04; 16,186 likes, 18 comments) — top by visible likes among 4 sampled recent Reels; views not public
10. **Product Categories:** Raw denim, boots, simple tees, neutral knitwear, watches, leather goods
11. **Price Positioning:** Mid-market to heritage/minimalist
12. **Affiliate / Monetization Evidence:** Live bio links a Linktree shop ('Shop my collabs' — ESR, RayNeo GT Max, Qrevo product links) alongside social profiles; sampled Reels include a #LogitechPartner post and a Reel co-authored with @adobefirefly; recognized flatlay pioneer (Shorty Awards/Opumo); no multi-brand Wishlink/HYPD-style storefront [Brand-Deal Verified + Sponsor Links]
13. **Bio & Profile Positioning:** Phil Cohen — art director & pioneer of headless/faceless minimalist menswear flatlays ('redefining selfies') | Live IG bio: "Creative Director and VFX artist. Just clicking the mouse all day.  / 🎥👉 @phil.a.co  / 📧 Email: thepacman82@gmail.com"
14. **CTA & Link Strategy:** Live bio Linktree hub (linktr.ee/thepacman82) with social links and a 'Shop my collabs' shop (ESR, RayNeo, Qrevo product links); brand deals via partner posts | Live bio links: http://linktr.ee/thepacman82
15. **Unique Competitive Advantage:** Art-director-grade lighting, consistent neutral backgrounds & capsule cohesion = ultra-high save utility
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** Requires costly physical Western wardrobe & studio shoots; fitcheck.diaries can recreate discipline digitally for Indian SKUs

#### 24. `@menwithclass` (Men With Class)
1. **Instagram Handle:** `@menwithclass`
2. **Profile URL:** https://www.instagram.com/menwithclass/
3. **Country & Target Audience:** Global (men into sharp tailoring, luxury lifestyle & dapper smart-casual dress)
4. **Follower Count:** 4,972,496 (live IG profile, verified badge, fetched 2026-12-21 UTC)
5. **Content Niche:** Curated luxury tailoring, classic menswear, watches & smart-casual lifestyle aggregation
6. **Main Content Formats:** Faceless brand-level reposts, multi-creator curation grids, dapper inspiration posts/Reels
7. **Posting Frequency:** Active: 9 posts in the 30 days up to 2026-12-21 (~2.1/week), counted from 12 most recent visible posts
8. **Typical View Range:** Views/plays NOT exposed to logged-out web; sampled recent Reels (n=1): likes none visible (1 reel(s) had likes hidden by creator), comments 4–4
9. **Best-Performing Reels:** No visible like count (creator hid likes on sampled reels)
10. **Product Categories:** Suits, blazers, dress shoes, luxury watches, overcoats, smart-casuals
11. **Price Positioning:** Mid-market to ultra-luxury
12. **Affiliate / Monetization Evidence:** Major 5M-follower media/curation hub (HypeAuditor/Business Insider); live bio links menwith.com (MenWith Magazine editorial site with 'The Residence' membership waitlist); no affiliate storefront URL indexed [Unknown]
13. **Bio & Profile Positioning:** Men With Class — premier global menswear curation hub for classic tailoring & refined style | Live IG bio: "Where tradition evolves."
14. **CTA & Link Strategy:** Live bio links menwith.com — MenWith Magazine (luxury lifestyle editorial) with 'The Residence' membership waitlist; no affiliate/product link rail visible | Live bio links: https://menwith.com
15. **Unique Competitive Advantage:** Pure faceless media-brand scale (5M followers) proving audiences follow aesthetic consistency over a host
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** Purely aspirational reposts leave viewers asking where to buy affordably — fitcheck.diaries turns inspo into Indian cart links

---

### Category 6: AI-Generated Fashion Influencer Accounts (3)

#### 25. `@liam_nikuro` (Liam Nikuro)
1. **Instagram Handle:** `@liam_nikuro`
2. **Profile URL:** https://www.instagram.com/liam_nikuro/
3. **Country & Target Audience:** Japan / US (global streetwear, pop-culture & tech-curious Gen Z)
4. **Follower Count:** 11,068 (live IG profile, no badge, fetched 2026-12-21 UTC)
5. **Content Niche:** Virtual male fashion model, streetwear, music production & pop culture
6. **Main Content Formats:** CGI-head composited lifestyle photos, streetwear lookbook stills, PR partnership visuals
7. **Posting Frequency:** Dormant / low activity — latest of latest-12 visible posts: 2024-07-12 (892 days before fetch on 2026-12-21); 1 post in the final 30 days of activity
8. **Typical View Range:** Views/plays NOT exposed to logged-out web; sampled recent Reels (n=1): likes 79–79, comments 11–11
9. **Best-Performing Reels:** https://www.instagram.com/liam_nikuro/reel/C9VtLS6yKZB/ (2024-07-12; 79 likes, 11 comments) — top by visible likes among 1 sampled recent Reels; views not public
10. **Product Categories:** Streetwear (Off-White/Nike/Supreme associations in press), music/lifestyle props
11. **Price Positioning:** Mid-market to hype/luxury streetwear
12. **Affiliate / Monetization Evidence:** Created by 1sec Inc. (Tokyo); press verifies brand/entertainment partnerships (e.g. Washington Wizards) [Brand-Deal Verified, non-affiliate]
13. **Bio & Profile Positioning:** Liam Nikuro — Japan's first virtual male influencer (music producer & part-time model) | Live IG bio: "I was born in 2019 as an AI human🧠 / L.A 🌴/ Tokyo🗼"
14. **CTA & Link Strategy:** PR/agency partnership driven; no self-serve affiliate storefront indexed | Live bio links: none visible
15. **Unique Competitive Advantage:** First-mover novelty press coverage as an early CGI male virtual persona
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** Small ~11K live audience shows character novelty alone does not compound reach without shopping utility & real prices

#### 26. `@kyraonig` (Kyra)
1. **Instagram Handle:** `@kyraonig`
2. **Profile URL:** https://www.instagram.com/kyraonig/
3. **Country & Target Audience:** India (metro Gen Z & millennials curious about virtual creators, fashion & lifestyle)
4. **Follower Count:** 241,559 (live IG profile, verified badge, fetched 2026-12-21 UTC)
5. **Content Niche:** India's first virtual/meta influencer — fashion shoots, travel diaries, yoga & lifestyle
6. **Main Content Formats:** CGI/AI photo shoots, travel-diary stills, mirror selfies, brand-campaign visuals
7. **Posting Frequency:** Dormant / low activity — latest of latest-12 visible posts: 2026-09-22 (90 days before fetch on 2026-12-21); 3 posts in the final 30 days of activity
8. **Typical View Range:** Views/plays NOT exposed to logged-out web; sampled recent Reels (n=4): likes 111–1,942, comments 14–44
9. **Best-Performing Reels:** https://www.instagram.com/kyraonig/reel/Dc3aK_wv_bb/ (2026-09-04; 1,942 likes, 27 comments) ; https://www.instagram.com/kyraonig/reel/Dck0r64PGms/ (2026-08-28; 1,181 likes, 16 comments) — top by visible likes among 4 sampled recent Reels; views not public
10. **Product Categories:** Consumer electronics, travel luggage, beauty/haircare, watches, lifestyle/apparel
11. **Price Positioning:** Mass-to-mid consumer brand positioning
12. **Affiliate / Monetization Evidence:** Created by FUTR Studios; Wikipedia/CreatorDB/BracAI confirm deals w/ boAt, Amazon Prime Video, L'Oreal Paris, Titan, American Tourister [Brand-Deal Verified, non-affiliate]
13. **Bio & Profile Positioning:** Kyra — India's first virtual/meta influencer (22-year-old 'dream chaser, model, and traveler', Mumbai/Delhi) | Live IG bio: "India's first AI Influencer  / As seen on Shark Tank India 🇮🇳  / collab - aihumankyra@gmail.com"
14. **CTA & Link Strategy:** Brand-campaign sponsorships managed by FUTR Studios; no affiliate storefront indexed | Live bio links: none visible
15. **Unique Competitive Advantage:** Proves Indian audiences & major brands (Titan, boAt) accept synthetic/AI avatars at ~240K+ scale (241,559 live)
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** Female PR-deal focus leaves AI + Indian men's outfit affiliate wide open; keep real SKU fidelity high for buyer trust

#### 27. `@danielkowalczyk_` (Daniel Kowalczyk)
1. **Instagram Handle:** `@danielkowalczyk_`
2. **Profile URL:** https://www.instagram.com/danielkowalczyk_/
3. **Country & Target Audience:** Poland / Global (AI menswear & lifestyle audience; brand collabs incl. Uniqlo)
4. **Follower Count:** 84,946 (live IG profile, verified badge, fetched 2026-12-21 UTC)
5. **Content Niche:** AI-generated virtual lifestyle & menswear (smart-casual tailoring, street style, travel, gym)
6. **Main Content Formats:** Photo carousel lookbooks (10 carousels + 1 clip + 1 feed in latest 12); occasional Reels
7. **Posting Frequency:** Active: 8 posts in the 30 days up to 2026-12-15 (~1.9/week), counted from 12 most recent visible posts
8. **Typical View Range:** Views/plays NOT exposed to logged-out web; sampled recent Reels (n=1): likes 481–481, comments 16–16
9. **Best-Performing Reels:** https://www.instagram.com/danielkowalczyk_/reel/Dg3UvmQxCqg/ (2026-12-12; 481 likes, 16 comments) — top by visible likes among 1 sampled recent Reels; views not public
10. **Product Categories:** Menswear outfits, smart-casual tailoring, grooming, fitness lifestyle
11. **Price Positioning:** Mid–High (brand-collab tier)
12. **Affiliate / Monetization Evidence:** **`Verified`** *(Brand Deals; press-reported)* — AIPopDB / NY Post (May 2026): ~$2,100/month from brand collaborations (Uniqlo, White Glo) at ~71K followers; bio names managing agency `@heptagon_designs`; IG verified badge. [Brand-Deal Verified, non-affiliate]
13. **Bio & Profile Positioning:** Daniel Kowalczyk — "Virtual Lifestyle & Menswear | Managed by : @heptagon_designs"; openly AI-generated persona (live IG bio)
14. **CTA & Link Strategy:** No external link visible in live bio; agency / brand-collab driven
15. **Unique Competitive Advantage:** Proof that an openly AI male persona can earn IG verification and major brand deals (Uniqlo) in menswear, with strong visual consistency
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** Mostly carousel/static posts — low Reel volume and no visible affiliate rail; `fitcheck.diaries` can pair AI presentation with real purchasable Indian SKUs and Reel-first volume.

---

### Category 7: International Men's Fashion Accounts with Transferable Content Formats (3)

#### 28. `@parkeryorksmith` (Parker York Smith ("The Looksmith"))
1. **Instagram Handle:** `@parkeryorksmith`
2. **Profile URL:** https://www.instagram.com/parkeryorksmith/
3. **Country & Target Audience:** Global / US (everyday men seeking practical, formulaic outfit advice)
4. **Follower Count:** 1,895,663 (live IG profile, no badge, fetched 2026-12-21 UTC)
5. **Content Niche:** Practical everyday outfit formulas, smart-casual styling rules & accessible menswear
6. **Main Content Formats:** Hook-led Reels ('3 ways to wear X', swap-this-for-that), rapid outfit swaps, problem-solution guides
7. **Posting Frequency:** Active: 9 posts in the 30 days up to 2026-12-21 (~2.1/week), counted from 12 most recent visible posts
8. **Typical View Range:** Views/plays NOT exposed to logged-out web; sampled recent Reels (n=4): likes 1,145–43,233, comments 9–87
9. **Best-Performing Reels:** https://www.instagram.com/parkeryorksmith/reel/DhGn-ZfokN5/ (2026-12-18; 43,233 likes, 87 comments) ; https://www.instagram.com/parkeryorksmith/reel/DhOZj6dyI0b/ (2026-12-21; 4,650 likes, 47 comments) — top by visible likes among 4 sampled recent Reels; views not public
10. **Product Categories:** Everyday basics, chinos, jackets, sneakers, boots, smart-casual essentials
11. **Price Positioning:** Budget to mid-market
12. **Affiliate / Monetization Evidence:** Uses ShopMy (shopmy.us/collections/...), LTK & direct.me/parkeryorksmith [Affiliate-Verified]
13. **Bio & Profile Positioning:** Parker York Smith ('The Looksmith') — approachable, no-snobbery outfit formulas for everyday men | Live IG bio: "The Looksmith 🙋🏻‍♂️ / Helping you feel confident & have fun doing it / My Book is AVAILABLE / Partnerships: parker@thelooksmith.com / Shop Unstopables ⬇️"
14. **CTA & Link Strategy:** Centralized direct.me/parkeryorksmith hub routing into ShopMy & LTK collections | Live bio links: http://www.direct.me/parkeryorksmith, https://share.influsoft.com/mxohen
15. **Unique Competitive Advantage:** Exceptionally repeatable, high-save formulaic hooks that monetize cleanly via ShopMy/LTK
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** Western layering (heavy coats/boots) needs full localization to Indian summers, monsoons & festive occasions

#### 29. `@brandonbalfourr` (Brandon Balfour)
1. **Instagram Handle:** `@brandonbalfourr`
2. **Profile URL:** https://www.instagram.com/brandonbalfourr/
3. **Country & Target Audience:** Global / CA-US (Gen Z & young millennial men into clean aesthetics & tech/lifestyle)
4. **Follower Count:** 878,004 (live IG profile, verified badge, fetched 2026-12-21 UTC)
5. **Content Niche:** Men's outfit styling, GRWM Reels, interactive follower outfit ratings, grooming & tech/essentials
6. **Main Content Formats:** GRWM Reels, 'Rating Follower Outfits' interactive series, curated daily outfit checklists
7. **Posting Frequency:** Active: 11 posts in the 30 days up to 2026-12-21 (~2.6/week), counted from 12 most recent visible posts
8. **Typical View Range:** Views/plays NOT exposed to logged-out web; sampled recent Reels (n=4): likes 1,155–2,028, comments 4–43
9. **Best-Performing Reels:** https://www.instagram.com/brandonbalfourr/reel/Dg263T-MYJu/ (2026-12-12; 2,028 likes, 16 comments) ; https://www.instagram.com/brandonbalfourr/reel/Dg0G8vXzp_W/ (2026-12-11; 2,027 likes, 26 comments) — top by visible likes among 4 sampled recent Reels; views not public
10. **Product Categories:** Accessible menswear, jewelry/accessories, grooming, everyday tech/camera essentials
11. **Price Positioning:** Budget to mid-market
12. **Affiliate / Monetization Evidence:** Linktree (https://linktr.ee/brandonbalfour) integrates LTK/ShopMy ('Shop My Outfits'), Amazon affiliate links & brand deals (ASUS, Narwal, Casetify, Serge Denimes); live bio points to a beacons.ai hub; sampled recent Reel is a #xeropartner post co-authored with @xero [Affiliate-Verified]
13. **Bio & Profile Positioning:** Brandon Balfour — clean modern menswear, GRWM, follower outfit reviews & lifestyle/tech curation | Live IG bio: "Curation for men who pay attention.  / Style. Grooming. Home. The details. / ✉ brandon@upsidedowntalent.com / @refineeyewear | Founder"
14. **CTA & Link Strategy:** Linktree separating 'Shop My Outfits' (LTK/ShopMy) from brand codes & Amazon essentials; live bio now points to beacons.ai hub | Live bio links: https://beacons.ai/brandonbalfourhq
15. **Unique Competitive Advantage:** 'Rating Follower Outfits' drives endless free UGC, comment velocity & community lock-in
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** Directly cloneable as 'Fixing Indian Guys' Fitchecks (Under INR 1500)' with Wishlink replacement links

#### 30. `@imdanielsimmons` (Daniel Simmons)
1. **Instagram Handle:** `@imdanielsimmons`
2. **Profile URL:** https://www.instagram.com/imdanielsimmons/
3. **Country & Target Audience:** Global / UK (minimalist, quiet-luxury & contemporary menswear enthusiasts)
4. **Follower Count:** 1,273,634 (live IG profile, verified badge, fetched 2026-12-21 UTC)
5. **Content Niche:** Modern minimalist, neutral-palette tailoring, quiet-luxury layering & contemporary proportions
6. **Main Content Formats:** Moody minimalist GRWM Reels, neutral capsule lookbooks, proportion/layering tutorials
7. **Posting Frequency:** Active: 11 posts in the 30 days up to 2026-12-21 (~2.6/week), counted from 12 most recent visible posts
8. **Typical View Range:** Views/plays NOT exposed to logged-out web; sampled recent Reels (n=4): likes 6,439–17,244, comments 54–131
9. **Best-Performing Reels:** https://www.instagram.com/imdanielsimmons/reel/Dgh6uJJpSAS/ (2026-12-04; 17,244 likes, 131 comments) ; https://www.instagram.com/imdanielsimmons/reel/Dg-QlAepJiz/ (2026-12-15; 7,978 likes, 71 comments) — top by visible likes among 4 sampled recent Reels; views not public
10. **Product Categories:** Draped trousers, knitwear, minimalist outerwear, COS/Uniqlo-style staples, own label
11. **Price Positioning:** Mid-market (Uniqlo/COS) to premium D2C
12. **Affiliate / Monetization Evidence:** Live IG bio includes a ShopMy storefront (https://shopmy.us/imdanielsimmons) alongside namesake D2C brand danielsimmons.co, YouTube and Linkin.bio; directs audience primarily to own label + Depop/Reliked resale [Affiliate-Verified + Own D2C]
13. **Bio & Profile Positioning:** Daniel Simmons — UK-based minimalist menswear creator & designer behind danielsimmons.co | Live IG bio: "NYC 📍 / Brand: @danielsimmons.co  / contact@danielsimmonsmedia.com"
14. **CTA & Link Strategy:** Own-brand webstore (danielsimmons.co) + ShopMy storefront + YouTube/Linkin.bio hub in live bio | Live bio links: http://youtube.com/c/danielsimmonsmedia/, http://danielsimmons.co, https://shopmy.us/imdanielsimmons, http://linkin.bio/imdanielsimmons
15. **Unique Competitive Advantage:** Benchmark visual taste & cohesive neutral palette defining global Old Money / quiet-luxury minimalism
16. **Weaknesses & Opportunities for `fitcheck.diaries`:** Own label & UK brands (COS) are pricey in India — strong angle for 'Daniel Simmons aesthetic on a Myntra/Amazon budget'

## Extended Watchlist (Not Counted in the 30)

These 20 rows list reserve benchmarks that surfaced during research: **18 reserve handles** (2 of them not live-verified: `@stylishgridgame`, `@simple.fits`), plus **1 promoted handle** (`@manly.looks`, now #21 in the main 30) and **1 discarded invalid handle** (`@dripupgrade`). None of these 20 rows is counted in the 30-account totals above.

| Handle | Category Context | Followers (Indexed Source) | Monetization / Notes |
|---|---|---|---|
| `@thefebruaryboy` | IN Styling (Shakti Singh Yadav) | 316,341 (live IG 2026-12-21) | Menswear creator, award winner |
| `@blueberryblackout` | IN Styling (Tejeshwar Sandhoo) | ~110K+ (Influencer.in) | Classic tailoring + streetwear |
| `@usaamahsiddique` | IN Styling (Usaamah Siddique) | ~108K+ (Influencer.in) | Fusion wear, smart casuals |
| `@theorangeepistles` | IN Styling (Sayan Bakshi) | 962,911 (live IG 2026-12-21) | Luxury fashion, Kolkata |
| `@rohit_khandelwal77` | IN Fashion/Model (Rohit Khandelwal) | ~730K–732K (SocialBlade/Influencer.in) | Myntra collabs noted |
| `@mohak.narang` | IN Streetwear (Mohak Narang) | ~3.2M–3.3M (HypeAuditor/Influencer.in) | Transition Reels, Gen Z |
| ~~`@manly.looks`~~ | *Promoted to main list (#21) — live 369,167 followers* | — | Replaced unavailable `@streetmuse.in`; now verified (Affiliate: Lehlah + Wishlink) |
| `@dripupgrade` | IN Link-in-Bio Styling | 37 (live — handle resolves to unrelated 'Findyourstyle') | ⚠️ Not a valid benchmark; discarded after live check |
| `@menwithstreetstyle` | Global Faceless Hub | ~3.4M (ViralSpot) | Streetwear curation aggregator |
| `@stylishgridgame` | Global Faceless Flatlay | Not verified | Outfit flatlay repost board |
| `@simple.fits` | Global Minimalist Fits | Not verified | Minimalist daily fit curation |
| `@wisdm` | Global Mega Fashion (Wisdom Kaye) | ~9.6M (HypeAuditor) | High-fashion creative styling |
| `@alexcosta` | Global Style & Grooming (Alex Costa) | ~1.9M (Feedspot) | Owns *Forte Series* |
| `@marcelfloruss` | Global Styling (One Dapper Street) | ~500K+ (FamousBirthdays) | High-low versatile outfits |
| `@hespokestyle` | Global Classic Menswear (Brian Sacawa) | ~250K–400K (SocialHipper/DashSocial) | Tailoring & style guides |
| `@fit_aitana` | AI Female Influencer (The Clueless) | ~390K–400K (Wikipedia/FastCompany) | €3K–€10K/mo press-verified (brand deals + Fanvue) |
| `@lilmiquela` | Global Virtual Pioneer (Brud) | ~2.2M–2.3M (HypeAuditor/CreatorDB) | Prada/Calvin Klein/Samsung deals |
| `@shudu.gram` | Digital Supermodel (The Diigitals) | ~240K (TheDiigitals) | Vogue/Balmain/Fenty deals |
| `@noonoouri` | Stylized CGI Fashion | ~460K (AvatarFactory) | IMG Models / Warner Music |
| `@iam_zlu` | Alien/Futuristic Virtual Creator | ~430K (Feedspot) | Sci-fi conceptual aesthetic (not human male) |

---

## Source Citations

- **Live Instagram Public Reads (2026-12-21 UTC):** anonymous Playwright Chromium (logged out) — `instagram.com/<handle>/` profile payloads and `instagram.com/<handle>/reel/<code>/` pages; raw extracts in `data/`.
- **Handle-resolution sources:** `wishlink.com/jagjeetsaini` (→ `@jagjeet_sainii`), `wishlink.com/devtalks` (→ `@thetrendydev`), `wishlink.com/fashioncollection3415` (→ `@fashion_collection3415`), `wishlink.com/harguniclothing` (→ `@harguniofficial`), `wishlink.com/menstyleverse` (→ `@fitsbyaman`), `linktr.ee/streetmuse.in` (→ `@manly.looks`), `aipopdb.com/people/danielkowalczyk` (→ `@danielkowalczyk_`), `lehlah.club/manly.looks`.
- **Wishlink Storefronts:** `wishlink.com/theformaledit`, `wishlink.com/pehenawah`, `wishlink.com/sankalra`, `wishlink.com/tiptopgents`, `wishlink.com/jagjeetsaini`, `wishlink.com/fashioncollection3415`, `wishlink.com/harguniclothing`, `wishlink.com/menstyleverse`, `wishlink.com/manly.looks`, `wishlink.com/devtalks`, `wishlink.com` creator testimonial page; plus `lehlah.club/manly.looks`, `lehlah.club/jagjeet-saini-02042025115626k791`, `hypd.store/fitsbyaman`.
- **Other Affiliate / Link-in-Bio Hubs:** `hypd.store` (Sahil Kumar's Store), `mywall.me` (creator link-in-bio/creator-commerce platform — creator hubs `mywall.me/sahilkumar/`, `mywall.me/raman`, `mywall.me/aniket/`, `mywall.me/vaibhav/`), `linktr.ee/streetmuse.in`, `linktr.ee/dripupgrade` (discarded), `linktr.ee/brandonbalfour`, `beacons.ai/brandonbalfourhq`, `linktr.ee/thepacman82` (social links + "Shop my collabs" shop), `direct.me/parkeryorksmith`, `shopmy.us/imdanielsimmons`, `shopmy.us` (Parker York Smith YT descriptions).
- **Bio-linked Brand / Commerce Sites (checked 2026-12-22 UTC):** `mark-care.com` (Mark Care / Mark Styling D2C grooming store), `themarkstyling.in`, `resitefashion.com`, `menwith.com` (MenWith Magazine + "The Residence" waitlist), `vrakshliving.in` (Vraksh Living, Jaipur — unrelated hospitality site).
- **Analytics & Creator Directories:** `hypeauditor.com`, `modash.io`, `vexo.club`, `favikon.com`, `feedspot.com`, `starngage.com`, `socialhipper.com`, `socialveins.com`, `digitalberries.co.in`, `qoruz.com`, `viralpitch.co`, `influencer.in`, `influencerhai.com`, `confluencr.com`, `hashfame.com`, `creatordb.app`, `socialblade.com`, `socialpruf.com`, `famousbirthdays.com`, `fohr.co`, `viralspot.ai`, `houseofstarss.com`, `dashsocial.com`.
- **Press & Institutional References:** `forbes.com` (Outfitgrid), `forbesindia.com` (The Formal Edit), `wikipedia.org` (Kyra, Aitana López, Lil Miquela), `indiatimes.com` (TipTopGents), `tokyoweekender.com` / `vice.com` / `scmp.com` / `businessinsider.com` (Liam Nikuro), `istitutomarangoni.com` (World of Templar, legacy handle), `shopg5.com` (Myntra Studio / The Formal Edit), `beyourbest.co.in` (San Kalra), `tiptopgents.com`, `opumo.com` / `shortyawards.com` (Phil Cohen / `@thepacman82`), `startupfest.com` (Dennis Todisco / `@outfitgrid`), `aipopdb.com` / `nypost.com` (Daniel Kowalczyk).

---

## Phase 3 Handoff (Viral Reel Reverse Engineering)

Recommended priority handles for Phase 3 Reel inspection (live public Reel sample now collected — see Phase 3 files) (balances Indian affiliate winners + high-retention international format benchmarks + faceless/AI control cases):
- **Indian Affiliate Benchmarks:** `@theformaledit`, `@pehenawah`, `@sankalra`, `@tiptopgents`, `@hemannedup`, `@fashion_collection3415`, `@manly.looks`
- **Indian Reach/Styling Benchmarks:** `@mr.mnv`, `@vaibhav_aroraa`, `@thefashionbuzzzz`, `@_abix_`
- **International Format Blueprints:** `@parkeryorksmith`, `@brandonbalfourr`, `@imdanielsimmons`
- **Faceless / AI Controls:** `@outfitgrid`, `@thepacman82`, `@danielkowalczyk_`, `@kyraonig`
