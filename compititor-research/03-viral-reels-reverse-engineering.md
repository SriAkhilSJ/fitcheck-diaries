# Phase 3: Viral Content Reverse Engineering — `fitcheck.diaries` (100 Entries)

**Research Date:** 2026-12-21 (live-check pass; raw timestamps `2026-12-22T03:07–03:12Z`)  
**Companion Databases:**
- [`03-live-ig-reels-verified.csv`](03-live-ig-reels-verified.csv) — **100 real live Instagram Reels**: exact URLs, publish dates, public likes/comment counts, captions and a CTA flag (public page metadata fetched via anonymous Playwright; **videos not watched**).
- [`03-viral-reels-database.csv`](03-viral-reels-database.csv) — 100-entry reverse-engineering blueprint (40 oEmbed-verified YouTube URLs + 20 verified storefront/refs + 40 format archetypes) × 23 columns. Every column ending in `_hypothesis` (plus `hypothesized_why_it_may_perform` and `ethical_recreation_blueprint`) holds an **inferred content-design proposal, NOT an observation of the linked video**.

**Scope:** All 30 live-verified competitor handles from Phase 2 (corrected handles after the 2026-12-21 live check) + 40 oEmbed-verified niche YouTube Shorts/video benchmarks + **100 real, live-verified public Instagram Reels** across 10 prioritized men's fashion affiliate format categories.

> **How to read this file — three evidence tiers, never mixed:**
> 1. **Live IG sample (Section 0, 100 rows):** public metadata + caption text only. No reel was played or frame-watched, so hook delivery, visuals, editing, audio, overlays and on-screen CTAs are **not** reported for these 100 reels.
> 2. **Blueprint references (60 rows: 40 `VERIFIED_PUBLIC_VIDEO` + 20 `VERIFIED_STOREFRONT_OR_REF`):** only the URL and its title/channel/subject are verified. The creative breakdown fields are **hypotheses/templates**.
> 3. **Format archetypes (40 rows, `FORMAT_ARCHETYPE`):** no video linked at all; the creator handle is an anchor and every creative field is a **hypothesis**.

---

## ⚠️ Data Transparency & Instagram Access Limitation Notice

**Update 2026-12-21 (live enrichment):** A logged-out Chromium browser (Playwright, no Instagram login, no cookies) was used to read **public competitor profiles and 100 individual public Reel pages**. Every row in [`03-live-ig-reels-verified.csv`](03-live-ig-reels-verified.csv) (Section 0 below) carries an exact reel URL, publish date, public like count, public comment count and caption captured verbatim from Instagram's server-rendered payload.

**What remains unavailable anonymously:** Instagram does **not** expose play/view counts, impressions, reach, saves or shares to logged-out web sessions. View counts are therefore **never invented or estimated** — the `views` column is blank and labelled `NOT PUBLIC`. Hook/editing/audio/text-overlay analysis still requires watching the reel (the live CSV provides the exact URLs + captions to do that quickly).

The original 100-entry reverse-engineering blueprint is retained in [`03-viral-reels-database.csv`](03-viral-reels-database.csv) with three transparent `evidence_type` labels:

| `evidence_type` | Count | Share | What Is Actually Verified | What Is NOT Verified (hypothesis only) |
|---|---:|---:|---|---|
| **`VERIFIED_PUBLIC_VIDEO`** | **40** | **40%** | Unique canonical `youtube.com/shorts/...` or `youtube.com/watch?v=...` URL resolves via `youtube.com/oembed`, confirming exact video title + channel name (re-checked 40/40 in audit). | Video content was **not watched**: `hook_1_3s_hypothesis`, `visual_opening_hypothesis`, `storytelling_structure_hypothesis`, `editing_style_hypothesis`, `transitions_hypothesis`, `audio_type_hypothesis`, `text_overlays_hypothesis`, `product_visibility_hypothesis`, `cta_hypothesis`, `target_audience_hypothesis`, `affiliate_link_path_hypothesis`, `hypothesized_why_it_may_perform` are inferred proposals. Publish date and view/like counts were **not retrieved** and are never stated. |
| **`VERIFIED_STOREFRONT_OR_REF`** | **20** | **20%** | Real canonical creator storefront (`wishlink.com/...`, `linktr.ee/...`, `direct.me/...`), official YouTube channel, or press/editorial reference URL exists for the subject described (prior pass; not re-fetched in audit). | No specific video is linked and nothing about any video was observed. All creative/CTA/performance fields in the row are hypotheses. |
| **`FORMAT_ARCHETYPE`** | **40** | **40%** | Only the anchor: one of the 30 verified handles whose public niche is documented in Phase 2. | **No video evidence at all.** Row = a proposed format idea ("what a reel in this category could look like"). Every creative field is an invented illustrative example and must not be cited as something the creator posted. |
| **Total (blueprint)** | **100** | **100%** | **All 30 verified Phase 2 handles covered (100%). 10 entries × 10 format categories.** | — |
| **Live IG sample (separate CSV, Section 0)** | **100** | — | **Exact IG reel URLs, publish dates, likes (or HIDDEN flag), comments, captions fetched from public pages; views not public; videos not watched.** | Play/view counts, watch-time, saves/shares, and all audiovisual/editing/on-screen observations. |

> **No grounding redirect tokens:** Every `vertexaisearch.cloud.google.com/grounding-api-redirect/...` URL returned during search was resolved server-side to its true canonical destination and verified before inclusion. Unresolvable redirects (17 URLs returning HTTP 404) were discarded.

> **Audit correction (2026-12-21):** Blueprint CSV columns that describe video content were renamed with a `_hypothesis` suffix so no proposal can be mistaken for an observation. `FORMAT_ARCHETYPE` and `VERIFIED_STOREFRONT_OR_REF` rows now carry `Not applicable` in `publish_date` / `views_engagement_metrics` (replacing the old login-wall placeholder text), because no specific reel exists for them.

---

## 0. Live Instagram Reel Sample — 100 Real Public Reels (metadata pass logged 2026-12-21; raw `fetched_at_utc` = 2026-12-22T03:07–03:12Z)

**Companion dataset:** [`03-live-ig-reels-verified.csv`](03-live-ig-reels-verified.csv) — **100 real Instagram Reels** across **27 competitor accounts**, every row opened individually on its public `instagram.com/<handle>/reel/<code>/` page in a logged-out Chromium browser (Playwright, no login, no cookies).

> **No video in this section was watched.** Only the public HTML page (metadata, caption, counts) was read. Hook delivery, spoken/on-screen text, shot composition, editing, transitions, audio and on-screen CTA stickers were **not observed** and no claim about them is made for these 100 reels. Captions are quoted verbatim and are the only creative evidence captured.

**What is recorded verbatim vs. unavailable:**
- **Exact at fetch:** canonical reel URL, publish date (`taken_at`), public like count, public comment count, caption text (complete, not truncated), paid-partnership flag, coauthors, and the creator's live follower count.
- **NOT available anonymously:** play/view counts, impressions, reach, saves/shares. Instagram does not expose view counts on logged-out reel pages; the `views` column is therefore intentionally blank and labelled `NOT PUBLIC`. No view number is estimated.
- **Likes rule:** where the page's `meta_description` starts with a like count, `likes` = the embedded reel payload `like_count` (76 rows, `PUBLIC`). Where it does not, the embedded value is a logged-out placeholder (`2`/`3`) and is discarded → `likes` blank, status `HIDDEN` (24 rows). Never a placeholder value.
- **Likes discrepancy (11 rows):** in 11 of the 76 `PUBLIC` rows the same page's `meta_description` showed a **lower** like count than the embedded payload (e.g., `IGR-079`: og 233 vs payload 16,186; `IGR-047`: 4,157 vs 5,358; `IGR-085`: 70 vs 1,942; full list in `like_count_status`). The CSV reports the embedded payload count and flags the conflict; treat those rows' likes (and any rank/median they affect) as uncertain. `IGR-039` is only rounding (og "14K" vs 13,686).
- **CTA flag rule (`cta_in_caption`):** `Yes` = caption explicitly asks viewers to comment/DM/click a tagged product/shop (including offline "shop/look for at store" brand directives). Pure engagement asks ("tag 3 friends", "repost"), brand mentions without a directive, and words like "buy/order" used non-prescriptively are `No`. Four flags were corrected in audit (`IGR-013`, `IGR-082` → No; `IGR-024`, `IGR-025` → Yes); CTA total stays 22.

- **Sample totals:** 100 reels · 22 captions contain an explicit link/comment/DM/shop CTA · 0 carry a visible paid-partnership label · **24 reels had like counts hidden by the creator** (likes left blank, not reported) · median visible likes **3,791** (n=76), mean **21,654**. (Medians/ranks use the reported payload counts; see the 11-row discrepancy note above.)

### Top 20 Sampled Reels by Public Likes

| Rank | Handle | Publish Date | Likes | Comments | Reel URL | Caption First Line |
|---:|---|---|---:|---:|---|---|
| 1 | `@pehenawah` | 2024-07-13 | 506,953 | 1,444 | [reel](https://www.instagram.com/pehenawah/reel/C9XMv0ASLQI/) | As a kid I made myself a promise that the first car I will buy will be a Luxury car, could’ve bought a regular |
| 2 | `@pehenawah` | 2026-08-31 | 173,945 | 234 | [reel](https://www.instagram.com/pehenawah/reel/Dcs-ZLZpFms/) | Work, Pray, Focus - Winter arc begins! |
| 3 | `@fitsbyaman` | 2026-12-02 | 131,872 | 1,172 | [reel](https://www.instagram.com/fitsbyaman/reel/Dgcr-WouRlp/) | Follow & comment “Link” for caps link🔗 |
| 4 | `@tiptopgents` | 2026-11-07 | 126,333 | 3,443 | [reel](https://www.instagram.com/tiptopgents/reel/DfctGxnvNIX/) | SAVE krlo & SHARE krdo 👆✅ \| Shadi me blazer phenna hai toh important ⚠️ |
| 5 | `@thepacman82` | 2026-12-09 | 89,705 | 228 | [reel](https://www.instagram.com/thepacman82/reel/Dgu6ykTxB-0/) | Try not to ruin Christmas 🎅🏻🎄 #MerryChristmas |
| 6 | `@fitsbyaman` | 2026-12-18 | 88,773 | 797 | [reel](https://www.instagram.com/fitsbyaman/reel/DhE_ec2OrRC/) | Follow & comment “Link” for links🔗 |
| 7 | `@theformaledit` | 2026-12-20 | 55,456 | 237 | [reel](https://www.instagram.com/theformaledit/reel/DhKnkzJyAMW/) | Old Saree❌ Jacket |
| 8 | `@siddharth93batra` | 2026-11-25 | 44,694 | 142 | [reel](https://www.instagram.com/siddharth93batra/reel/DgK2FeLMt6V/) | it’s a love language🎀 |
| 9 | `@parkeryorksmith` | 2026-12-18 | 43,233 | 87 | [reel](https://www.instagram.com/parkeryorksmith/reel/DhGn-ZfokN5/) | New long-form IGTV video up today - I Dressed like 6 Stereotypical Dudes (& Tried to Help) - go check it out! |
| 10 | `@theformaledit` | 2024-12-04 | 34,602 | 675 | [reel](https://www.instagram.com/theformaledit/reel/DDKQPSLTBz-/) | Forbes 📰 |
| 11 | `@siddharth93batra` | 2026-11-23 | 32,898 | 303 | [reel](https://www.instagram.com/siddharth93batra/reel/DgFR56zR1xl/) | proudly in touch with femininity💅 |
| 12 | `@fitsbyaman` | 2026-11-23 | 24,773 | 555 | [reel](https://www.instagram.com/fitsbyaman/reel/DgFzvEnOrMs/) | Follow & comment “Link” for links🔗 |
| 13 | `@theformaledit` | 2026-12-17 | 21,656 | 132 | [reel](https://www.instagram.com/theformaledit/reel/DhCwaMDhuVc/) | Buying My Most Expensive Bag 💼 |
| 14 | `@theformaledit` | 2026-12-12 | 21,039 | 87 | [reel](https://www.instagram.com/theformaledit/reel/Dg2BomZt4E2/) | Best Colours for 2027 |
| 15 | `@theformaledit` | 2026-12-02 | 19,968 | 116 | [reel](https://www.instagram.com/theformaledit/reel/DgcdWwkBFZH/) | Fix Old Leather Jackets! |
| 16 | `@siddharth93batra` | 2026-11-24 | 19,810 | 33 | [reel](https://www.instagram.com/siddharth93batra/reel/DgHYq-PxBBU/) | men will be men💀 |
| 17 | `@imdanielsimmons` | 2026-12-04 | 17,244 | 131 | [reel](https://www.instagram.com/imdanielsimmons/reel/Dgh6uJJpSAS/) | Styling green trousers 🍂 - Would you wear this outfit team? LMK! 👀 |
| 18 | `@thepacman82` | 2026-12-04 | 16,186 | 18 | [reel](https://www.instagram.com/thepacman82/reel/DgiArR5xzn9/) | Outfit changes without the changing room 👖👕🧢 @adobefirefly Edit Image takes virtual shopping to another level  |
| 19 | `@that_lifestyle_guy` | 2026-12-18 | 13,686 | 47 | [reel](https://www.instagram.com/that_lifestyle_guy/reel/DhFnv3kxc2k/) | Get The Perfect Pinterest Pullover Look In Just 5 Mins ✅ |
| 20 | `@mr.mnv` | 2026-12-17 | 10,056 | 37 | [reel](https://www.instagram.com/mr.mnv/reel/DhCzAUiIUbU/) | A very special delivery from @thecometuniverse ,just in time for Avengers Doomsday 💚🫨🚨 |

> **Top-20 caveat:** ranking uses the reported payload `like_count`. Rank 18 (`IGR-079`, `@thepacman82`) is flagged: its page `og:description` showed 233 likes vs 16,186 in the payload (see Section 0 likes note). If the og count is correct, `IGR-079` and #21 `IGR-080` (flagged too) drop out and the next candidates are `IGR-050` (8,415 — itself flagged) and `IGR-016` (8,376). This table is **not** a "most-viewed" ranking; views are unknown.

### Per-Handle Live Sample Summary

| Handle | Live Followers | Reels Sampled | Sample Date Range | Median Visible Likes | Median Comments | Median Visible Likes / Follower | Latest Visible Post |
|---|---:|---:|---|---:|---:|---:|---|
| `@theformaledit` | 2,327,819 | 7 | 2024-12-04 → 2026-12-20 | 21,347 (n=6; 1 hidden) | 116 | 0.92% | 2026-12-20 |
| `@pehenawah` | 606,333 | 6 | 2024-07-13 → 2026-12-21 | 7,722 (n=5; 1 hidden) | 259 | 1.27% | 2026-12-21 |
| `@sankalra` | 195,487 | 0 | — | — | — | — | 2026-12-09 |
| `@tiptopgents` | 557,865 | 4 | 2026-06-03 → 2026-12-21 | 6,071 | 1,831 | 1.09% | 2026-12-20 |
| `@hemannedup` | 121,212 | 4 | 2026-08-02 → 2026-11-25 | 210 (n=2; 2 hidden) | 1 | 0.17% | 2026-11-25 |
| `@jagjeet_sainii` | 82,163 | 4 | 2026-12-08 → 2026-12-21 | 201 (n=3; 1 hidden) | 69 | 0.24% | 2026-12-21 |
| `@thetrendydev` | 1,991 | 4 | 2026-10-25 → 2026-10-27 | 12 | 0 | 0.63% | 2026-10-26 |
| `@thefashionbuzzzz` | 651,915 | 4 | 2026-12-18 → 2026-12-21 | 4,184 (n=3; 1 hidden) | 88 | 0.64% | 2026-12-21 |
| `@fashionwithaniket` | 482,224 | 4 | 2026-11-18 → 2026-12-14 | Hidden on all 4 reels | 72 | — | 2026-12-14 |
| `@that_lifestyle_guy` | 424,426 | 4 | 2026-12-14 → 2026-12-20 | 1,512 | 11 | 0.36% | 2026-12-20 |
| `@mens_grooming_station` | 180,654 | 0 | — | — | — | — | 2023-03-02 |
| `@_abix_` | 124,707 | 4 | 2026-12-13 → 2026-12-18 | 677 | 31 | 0.54% | 2026-12-18 |
| `@sameer_mark` | 5,558,079 | 2 | 2026-12-03 → 2026-12-21 | 3,038 | 204 | 0.05% | 2026-12-21 |
| `@vaibhav_aroraa` | 2,348,378 | 4 | 2026-12-09 → 2026-12-19 | 7,088 (n=2; 2 hidden) | 278 | 0.30% | 2026-12-19 |
| `@mr.mnv` | 1,598,697 | 4 | 2026-12-17 → 2026-12-20 | 6,855 | 26 | 0.43% | 2026-12-20 |
| `@siddharth93batra` | 247,499 | 4 | 2026-11-23 → 2026-12-21 | 26,354 | 87 | 10.65% | 2026-12-21 |
| `@anvitoberoi` | 246,833 | 4 | 2026-12-04 → 2026-12-15 | Hidden on all 4 reels | 26 | — | 2026-12-19 |
| `@fashion_collection3415` | 4,265 | 2 | 2026-12-17 → 2026-12-21 | Hidden on all 2 reels | 0 | — | 2026-12-21 |
| `@harguniofficial` | 39,492 | 4 | 2026-12-18 → 2026-12-21 | 17 | 0 | 0.04% | 2026-12-21 |
| `@fitsbyaman` | 56,633 | 4 | 2026-11-18 → 2026-12-18 | 88,773 (n=3; 1 hidden) | 676 | 156.75% | 2026-12-17 |
| `@manly.looks` | 369,167 | 4 | 2026-12-19 → 2026-12-21 | Hidden on all 4 reels | 61 | — | 2026-12-21 |
| `@outfitgrid` | 651,576 | 0 | — | — | — | — | 2026-12-21 |
| `@thepacman82` | 1,128,588 | 4 | 2026-11-13 → 2026-12-09 | 13,076 | 51 | 1.16% | 2026-12-09 |
| `@menwithclass` | 4,972,496 | 1 | 2026-12-21 → 2026-12-21 | Hidden on all 1 reels | 4 | — | 2026-12-21 |
| `@liam_nikuro` | 11,068 | 1 | 2024-07-12 → 2024-07-12 | 79 | 11 | 0.71% | 2024-07-12 |
| `@kyraonig` | 241,559 | 4 | 2026-08-20 → 2026-09-22 | 1,006 | 21 | 0.42% | 2026-09-22 |
| `@danielkowalczyk_` | 84,946 | 1 | 2026-12-12 → 2026-12-12 | 481 | 16 | 0.57% | 2026-12-15 |
| `@parkeryorksmith` | 1,895,663 | 4 | 2026-12-16 → 2026-12-21 | 3,326 | 39 | 0.18% | 2026-12-21 |
| `@brandonbalfourr` | 878,004 | 4 | 2026-12-11 → 2026-12-21 | 1,898 | 21 | 0.22% | 2026-12-21 |
| `@imdanielsimmons` | 1,273,634 | 4 | 2026-11-28 → 2026-12-15 | 7,306 | 68 | 0.57% | 2026-12-21 |

> **Reading the engagement ratio:** median likes ÷ live followers is shown only as a scale-free comparison across sampled Reels — it is **not** a view rate, reach rate, or conversion rate, and small samples (1–4 reels per account) are directional only; the sample is the latest visible reels per handle, not a random or top-performing sample. Accounts with zero sampled Reels posted only carousels/static images in their latest 12 visible posts (`@sankalra`, `@mens_grooming_station`, `@outfitgrid`) or were replaced/unavailable earlier.
>
> **Like-count discrepancy effect:** five handles have rows flagged in `like_count_status`. If the `og:description` counts are correct instead of the payload counts, median visible likes would change to: `@thepacman82` 2,687 (from 13,076), `@kyraonig` 99 (from 1,006), `@thefashionbuzzzz` 3,799 (from 4,184), `@sameer_mark` 2,411 (from 3,038), `@vaibhav_aroraa` 6,001 (from 7,088). Treat those medians and ratios as uncertain.

**Format observations that are verifiable from the live payloads:**

- **Editorial carousels dominate some large Indian styling accounts:** `@sankalra`'s latest 12 visible posts are 12/12 carousels; `@outfitgrid` is 12/12 static/carousel; `@mens_grooming_station` is 12/12 static and dormant since Mar 2023.
- **Reel-first affiliate operators:** `@harguniofficial` (11/12 clips, daily posting), `@fitsbyaman` (10/12 clips), `@manly.looks` (6 clips + 6 carousels), `@that_lifestyle_guy` (12/12 clips), `@_abix_` (11/12 clips), `@mr.mnv` (11/12 clips), `@brandonbalfourr` (11/12 clips), `@parkeryorksmith` (11/12 clips).
- **International format leaders post near-daily Reels** (`@parkeryorksmith` 11 clips in latest 12 with dates Dec 10–21; `@brandonbalfourr` 11 clips Dec 4–21; `@imdanielsimmons` 8 clips Nov 19–Dec 21) — volume plus strong link-in-bio rails.

---

## 1. Summary Table of Verified Public Video References (40 Canonical YouTube URLs)

All 40 URLs below returned `HTTP 200` from YouTube's official oEmbed endpoint (`youtube.com/oembed`) on 2026-12-21; **re-checked 40/40 live during the audit with matching title + channel**. This verifies the URL, title and channel only — **the videos were not watched**, so `_hypothesis` fields in the CSV are inferred, not observed. Video publish dates and view/like counts are not retrieved.

| Entry ID | Creator / Mapped Handle | Format Category | Verified YouTube Channel | Exact oEmbed-Verified Video Title | Canonical URL |
|---|---|---|---|---|---|
| `VRE-001` | `@pehenawah` | `01_Product_Showcase` | Vaibhav Keswani | Pants can make a huge difference! #mensfashion #mensstyle #fashion #style | [youtube.com/shorts/EUeZPTIZL8Y](https://www.youtube.com/shorts/EUeZPTIZL8Y) |
| `VRE-002` | `@pehenawah` | `01_Product_Showcase` | Vaibhav Keswani | Streetstyle 💯 #fashion #trend #style #menswear #shorts | [youtube.com/shorts/eh9Te_9ouyg](https://www.youtube.com/shorts/eh9Te_9ouyg) |
| `VRE-011` | `@pehenawah` | `02_Outfit_Transformation` | Vaibhav Keswani | Cocktail party ready! 🕺 #style #fashion #shorts #mensfashion #indianfashion #party | [youtube.com/shorts/e7wu45HPANs](https://www.youtube.com/shorts/e7wu45HPANs) |
| `VRE-012` | `@_abix_` | `02_Outfit_Transformation` | Myntra | Layering With Denim Jacket Ft. Abhinav Mathur \| #Shorts - Myntra | [youtube.com/shorts/jCkxEDxggPQ](https://www.youtube.com/shorts/jCkxEDxggPQ) |
| `VRE-013` | `@siddharth93batra` | `02_Outfit_Transformation` | Amazon India | Ethnic with a Twist ft. Siddharth Batra \| Episode 10 Sneak Peak | [youtube.com/watch?v=HM4k0kFV1Aw](https://www.youtube.com/watch?v=HM4k0kFV1Aw) |
| `VRE-014` | `YT:Myntra` | `02_Outfit_Transformation` | Myntra | GRWM For Festivals ft. Silk Kurta Edition \| Diwali Outfit Ideas For Men \| Myntra #shorts | [youtube.com/watch?v=-nspr0TdFnU](https://www.youtube.com/watch?v=-nspr0TdFnU) |
| `VRE-021` | `@sankalra` | `03_Styling_Guides_Rules` | BeYourBest | Old Money Aesthetic Rules \| BeYourBest Fashion By San Kalra | [youtube.com/shorts/xKtcKv1e9MQ](https://www.youtube.com/shorts/xKtcKv1e9MQ) |
| `VRE-022` | `@_abix_` | `03_Styling_Guides_Rules` | Myntra | What to wear to look taller for Indian Men \| Men's Fashion tips to look taller - Myntra Studio | [youtube.com/watch?v=PtvEjUKf05k](https://www.youtube.com/watch?v=PtvEjUKf05k) |
| `VRE-023` | `YT:Aestheticlookism` | `03_Styling_Guides_Rules` | Aesthetic lookism | Short Height? Ye 3 Clothes Kabhi Mat Pehenna ❌ \| Men’s Fashion #shorts | [youtube.com/shorts/ltE6a3Sr3Gk](https://www.youtube.com/shorts/ltE6a3Sr3Gk) |
| `VRE-024` | `@jagjeet_sainii` | `03_Styling_Guides_Rules` | Jagjeet Saini | Best Shirt & Pants Combinations for Men #shorts | [youtube.com/shorts/-3UTAXc3SOU](https://www.youtube.com/shorts/-3UTAXc3SOU) |
| `VRE-025` | `YT:stylewithaadiii` | `03_Styling_Guides_Rules` | stylewithaadiii | rich colour combination for men ⚜️😎 #shorts #explore #fyp #fashion #trending #viral #outfit | [youtube.com/shorts/1j5CbjQY1x4](https://www.youtube.com/shorts/1j5CbjQY1x4) |
| `VRE-026` | `YT:fashionblog` | `03_Styling_Guides_Rules` | fashion blog | 3 Classy Old Money Outfits Every Man Should Try! 🤎 #oldmoney #usafashion #MensStyle #fashionguide | [youtube.com/shorts/Fmo1fMRfyaY](https://www.youtube.com/shorts/Fmo1fMRfyaY) |
| `VRE-027` | `YT:RealMenRealStyle` | `03_Styling_Guides_Rules` | Real Men Real Style | How to Dress Old Money Style (Fall 2026) | [youtube.com/watch?v=LlQhyesMgP8](https://www.youtube.com/watch?v=LlQhyesMgP8) |
| `VRE-031` | `@fashion_collection3415` | `04_Budget_Recommendations` | FASHION COLLECTION | Myntra Haul Under ₹599 😱🔥 \| Budget Fashion Finds for Men #shorts | [youtube.com/shorts/S8ffLfibFds](https://www.youtube.com/shorts/S8ffLfibFds) |
| `VRE-032` | `YT:GENTSTYLES` | `04_Budget_Recommendations` | GENTSTYLES | Myntra Haul Under ₹599 😱🔥 Best Budget Outfits for Men! #shorts Link in Description 👇🔗#youtubeshorts | [youtube.com/shorts/6jqsj9IplZc](https://www.youtube.com/shorts/6jqsj9IplZc) |
| `VRE-033` | `YT:AmazzeIndia` | `04_Budget_Recommendations` | Amazze India | Premium Men’s Outfit Under ₹999 🔥 \| Stylish Look on a Budget #Shorts. #trending  #fyp #viral | [youtube.com/shorts/kiz1EMfFIQE](https://www.youtube.com/shorts/kiz1EMfFIQE) |
| `VRE-034` | `YT:Sam._.finds7` | `04_Budget_Recommendations` | Sam._.finds7 | 5 outfit ideas for men under ₹999 only #menfashion #menoutfit #viralvideo | [youtube.com/watch?v=YtulDg9nOls](https://www.youtube.com/watch?v=YtulDg9nOls) |
| `VRE-035` | `YT:RajveerRupam` | `04_Budget_Recommendations` | Rajveer Rupam | Men Summer Essentials : Best MEN SHORTS Around ₹500 from Myntra \| Decathlon, HRX & More | [youtube.com/watch?v=dGYArIhkphg](https://www.youtube.com/watch?v=dGYArIhkphg) |
| `VRE-036` | `@theformaledit` | `04_Budget_Recommendations` | Myntra | Top 5 #BudgetOutfits For Men Ft. #KarronDhinggra #Shorts - Myntra | [youtube.com/shorts/hbkaH7ESnGA](https://www.youtube.com/shorts/hbkaH7ESnGA) |
| `VRE-041` | `@thetrendydev` | `05_Shopping_Haul_Review` | Dev Talks | Myntra Haul for Men 🔥 \| Baggy Pants, Viral Striped Shirt & Budget T-Shirts \| College & Office Looks | [youtube.com/watch?v=3uwoJTjm1H0](https://www.youtube.com/watch?v=3uwoJTjm1H0) |
| `VRE-042` | `@sankalra` | `05_Shopping_Haul_Review` | BeYourBest | 🔥 AFFORDABLE Summer Outfits \| Mens Fashion \| Summer Fashion Series \| BeYourBest Fashion by San Kalra | [youtube.com/watch?v=6Y6SbJysObk](https://www.youtube.com/watch?v=6Y6SbJysObk) |
| `VRE-043` | `@sankalra` | `05_Shopping_Haul_Review` | BeYourBest | Everyday College Outfit For Men \| Streetstyle Hoodie Styling For Winter \| BeYourBest by San Kalra | [youtube.com/shorts/FYtuV-XDcp0](https://www.youtube.com/shorts/FYtuV-XDcp0) |
| `VRE-044` | `@imdanielsimmons` | `05_Shopping_Haul_Review` | Daniel Simmons | Minimal Menswear \| Top 10 Essentials \| Men's Fashion \| Daniel Simmons | [youtube.com/watch?v=cmaWwVrRRPg](https://www.youtube.com/watch?v=cmaWwVrRRPg) |
| `VRE-045` | `@imdanielsimmons` | `05_Shopping_Haul_Review` | Daniel Simmons | wardrobe essentials \| my ultimate guide for men | [youtube.com/watch?v=F7sXwAzWHCM](https://www.youtube.com/watch?v=F7sXwAzWHCM) |
| `VRE-046` | `@parkeryorksmith` | `05_Shopping_Haul_Review` | Parker York Smith | Best Shorts for Summer 2022 | [youtube.com/watch?v=UvwdSbKhYKI](https://www.youtube.com/watch?v=UvwdSbKhYKI) |
| `VRE-051` | `YT:TrendyAIFashion` | `06_AI_Fashion_Virtual_TryOn` | Trendy AI Fashion | 🔥 This Men's Outfit Is Pure Style! 🖤 \| AI Fashion #Shorts #viral | [youtube.com/shorts/-oDyGmMUdos](https://www.youtube.com/shorts/-oDyGmMUdos) |
| `VRE-052` | `YT:VeloxXR` | `06_AI_Fashion_Virtual_TryOn` | Velox XR | Virtual Try-On, Real people. Real movement. Gen-AI powered fashion visualisation | [youtube.com/shorts/L1tuISZQHmg](https://www.youtube.com/shorts/L1tuISZQHmg) |
| `VRE-053` | `YT:TextronicsDesign` | `06_AI_Fashion_Virtual_TryOn` | Textronics Design Systems (I) Pvt. Ltd. | AI Try-On for Ethnic Wear Businesses✨ #aitryon #fashion #clothing #onlineshopping #ethnicwear | [youtube.com/shorts/2RnI1gMNqBU](https://www.youtube.com/shorts/2RnI1gMNqBU) |
| `VRE-062` | `@thetrendydev` | `07_Comment_to_DM_Funnel` | Dev Talks | Diwali Party Outfit for Men 2026 \| Guess the Cost? #youtubefestivedrop | [youtube.com/shorts/gAZXUJsx0GE](https://www.youtube.com/shorts/gAZXUJsx0GE) |
| `VRE-081` | `@parkeryorksmith` | `09_International_Transferable` | Parker York Smith | How to Style Shorts \| 5 Ways \| Parker York Smith | [youtube.com/watch?v=F0vl81DQcwQ](https://www.youtube.com/watch?v=F0vl81DQcwQ) |
| `VRE-082` | `@brandonbalfourr` | `09_International_Transferable` | Brandon Balfour | Rating My followers Outfits Again... (Brutally Honest) | [youtube.com/watch?v=Y71miKP8yJE](https://www.youtube.com/watch?v=Y71miKP8yJE) |
| `VRE-083` | `@brandonbalfourr` | `09_International_Transferable` | Brandon Balfour | GRWM for Dinner Holiday Outfit | [youtube.com/shorts/RoY65oUiQ6M](https://www.youtube.com/shorts/RoY65oUiQ6M) |
| `VRE-084` | `@brandonbalfourr` | `09_International_Transferable` | Brandon Balfour | Casual Outfit Idea For Spring GRWM! | [youtube.com/shorts/ITizl8Yf1xE](https://www.youtube.com/shorts/ITizl8Yf1xE) |
| `VRE-085` | `@brandonbalfourr` | `09_International_Transferable` | Brandon Balfour | Styling A Summer Fit GRWM! | [youtube.com/shorts/8dLunu8RqjM](https://www.youtube.com/shorts/8dLunu8RqjM) |
| `VRE-086` | `@imdanielsimmons` | `09_International_Transferable` | Elite Men | Daniel Simmons: The Art of Dressing Effortlessly | [youtube.com/watch?v=C7h8nfr0mEo](https://www.youtube.com/watch?v=C7h8nfr0mEo) |
| `VRE-091` | `YT:TheStyleSteal` | `10_Seasonal_Festive_Sale_Drops` | TheStyleSteal | 5 Crazy Myntra EORS Deals (Part 5) \| Top-Rated Jackets, Shirts & Sneakers | [youtube.com/shorts/TK0KW5TcJ7c](https://www.youtube.com/shorts/TK0KW5TcJ7c) |
| `VRE-092` | `YT:SubhojitLifestyle` | `10_Seasonal_Festive_Sale_Drops` | Subhojit Lifestyle | Top 10 joggers for men from the Myntra EORS \| Bottomwear essentials \| Sale recommendations | [youtube.com/watch?v=FqZr6Z6dEus](https://www.youtube.com/watch?v=FqZr6Z6dEus) |
| `VRE-093` | `@sankalra` | `10_Seasonal_Festive_Sale_Drops` | BeYourBest | 600rs Kurta For Diwali 2025 \| Festive Clothes For Mens \| BeYourBest Fashion San Kalra | [youtube.com/shorts/lRWgUbP4PO8](https://www.youtube.com/shorts/lRWgUbP4PO8) |
| `VRE-094` | `YT:Myntra` | `10_Seasonal_Festive_Sale_Drops` | Myntra | Must Have Kurta’s For Festive Season \| Ethnic Wear For Men \| Diwali Outfit Inspo \| Myntra #shorts | [youtube.com/shorts/qrzjyaIZMzw](https://www.youtube.com/shorts/qrzjyaIZMzw) |
| `VRE-095` | `@sankalra` | `10_Seasonal_Festive_Sale_Drops` | BeYourBest | Summer Fashion Trends 2026 (for indian men only) \| San Kalra | [youtube.com/watch?v=Nc3NV-syJaw](https://www.youtube.com/watch?v=Nc3NV-syJaw) |

## 2. Summary Table of Verified Storefront, Channel & Editorial References (20 URLs)

*Scope of evidence: the 20 URLs below are storefronts, channels or editorial pages — **not specific videos**. Each row only documents the reference URL and the subject it represents; hook/creative/CTA fields for these rows in the CSV are hypotheses. URLs were verified in the prior research pass and were not re-fetched during the audit.*

| Entry ID | Handle / Ref | Format Category | Reference Type | Canonical URL | Subject Documented at URL (not a video observation) |
|---|---|---|---|---|---|
| `VRE-003` | `@theformaledit` | `01_Product_Showcase` | Wishlink Storefront | [wishlink.com/theformaledit](https://www.wishlink.com/theformaledit) | Luxury formal shirt & watch product showcase (Wishlink catalog) |
| `VRE-004` | `@harguniofficial` | `01_Product_Showcase` | Wishlink Storefront | [wishlink.com/harguniclothing](https://www.wishlink.com/harguniclothing) | Hero textured shirt showcase (Wishlink catalog) |
| `VRE-005` | `@fitsbyaman` | `01_Product_Showcase` | Wishlink Storefront | [wishlink.com/menstyleverse](https://www.wishlink.com/menstyleverse) | Daily fit-check hero sneaker + trouser showcase |
| `VRE-028` | `@tiptopgents` | `03_Styling_Guides_Rules` | Official YT Channel | [youtube.com/c/tiptopgents/videos](https://www.youtube.com/c/tiptopgents/videos) | Color-matching & Indian skin-tone outfit guide (TipTopGents YT/Blog) |
| `VRE-029` | `@hemannedup` | `03_Styling_Guides_Rules` | Official YT Channel | [youtube.com/c/HeMannedUp/videos](https://www.youtube.com/c/HeMannedUp/videos) | 5 subtle styling mistakes ruining Indian college outfits (He Manned Up) |
| `VRE-037` | `@fashion_collection3415` | `04_Budget_Recommendations` | Wishlink Storefront | [wishlink.com/fashioncollection3415](https://www.wishlink.com/fashioncollection3415) | Sub-₹799 everyday combo catalog (Wishlink 16.8K SKU proof) |
| `VRE-038` | `@manly.looks` | `04_Budget_Recommendations` | Linktree Hub | [linktr.ee/streetmuse.in](https://linktr.ee/streetmuse.in) | Gen Z oversized tee & baggy jean finds under ₹1,299 |
| `VRE-039` | `@jagjeet_sainii` | `04_Budget_Recommendations` | Wishlink Storefront | [wishlink.com/jagjeetsaini](https://www.wishlink.com/jagjeetsaini) | Under ₹1,999 full weekend wardrobe micro-picks (1.5K Wishlink SKUs) |
| `VRE-047` | `@pehenawah` | `05_Shopping_Haul_Review` | Wishlink Storefront | [wishlink.com/pehenawah](https://www.wishlink.com/pehenawah) | Multi-platform unboxing: Myntra vs Amazon vs Ajio haul test |
| `VRE-054` | `@kyraonig` | `06_AI_Fashion_Virtual_TryOn` | Editorial / Press Ref | [bracai.eu/post/kyraonig-virtual-influencer](https://www.bracai.eu/post/kyraonig-virtual-influencer) | Virtual Indian influencer lifestyle + brand lookbook (Kyra / FUTR Studios) |
| `VRE-055` | `@liam_nikuro` | `06_AI_Fashion_Virtual_TryOn` | Editorial / Press Ref | [scmp.com/lifestyle/arts-culture/article/3091979/instagram-influencer-singer-and-model-and-computer-generated](https://www.scmp.com/lifestyle/arts-culture/article/3091979/instagram-influencer-singer-and-model-and-computer-generated) | CGI male virtual model streetwear & PR lookbook (Liam Nikuro) |
| `VRE-056` | `@danielkowalczyk_` | `06_AI_Fashion_Virtual_TryOn` | Editorial / Press Ref | [istitutomarangoni.com/en/maze35/tech/13-ai-designers-you-need-to-follow-on-instagram-now](https://www.istitutomarangoni.com/en/maze35/tech/13-ai-designers-you-need-to-follow-on-instagram-now) | Retro-futuristic generative menswear knit/outerwear showcase |
| `VRE-057` | `REF:MakeAIReel` | `06_AI_Fashion_Virtual_TryOn` | Editorial / Press Ref | [makeaireel.com/blog/ai-clothing-reel-virtual-try-on](https://makeaireel.com/blog/ai-clothing-reel-virtual-try-on) | Automated flat-lay image -> 9:16 AI model outfit reel pipeline |
| `VRE-061` | `@pehenawah` | `07_Comment_to_DM_Funnel` | Wishlink Storefront | [wishlink.com/pehenawah](https://www.wishlink.com/pehenawah) | Automated Wishlink Engage comment-to-DM link funnel |
| `VRE-063` | `@theformaledit` | `07_Comment_to_DM_Funnel` | Wishlink Storefront | [wishlink.com/theformaledit](https://www.wishlink.com/theformaledit) | Single-keyword 'LINK' luxury-to-budget blazer funnel |
| `VRE-064` | `@sankalra` | `07_Comment_to_DM_Funnel` | Wishlink Storefront | [wishlink.com/sankalra](https://www.wishlink.com/sankalra) | Multi-piece numbered outfit DM sheet (1-Shirt, 2-Pant, 3-Shoe) |
| `VRE-065` | `@tiptopgents` | `07_Comment_to_DM_Funnel` | Wishlink Storefront | [wishlink.com/tiptopgents](https://www.wishlink.com/tiptopgents) | Lead-magnet PDF + affiliate link dual DM trigger ('GUIDE') |
| `VRE-071` | `@thepacman82` | `08_Faceless_FlatLay_Outfit_Grid` | Editorial / Press Ref | [opumo.com/magazine/who-were-following-thepacman82/](https://www.opumo.com/magazine/who-were-following-thepacman82/) | Iconic top-down minimalist menswear flat-lay grid |
| `VRE-087` | `@parkeryorksmith` | `09_International_Transferable` | Direct.me Hub | [direct.me/parkeryorksmith](https://direct.me/parkeryorksmith) | POV 'Occasion-Based Outfit Math' link-hub reel |
| `VRE-088` | `@brandonbalfourr` | `09_International_Transferable` | Linktree Hub | [linktr.ee/brandonbalfour](https://linktr.ee/brandonbalfour) | 3-tier price ladder comparison ($300 vs $1000 vs $2000 -> ₹) |

## 3. Competitor Coverage Matrix (30 / 30 Phase 2 Handles Covered)

| Competitor Handle | Total Entries | Verified Public Video | Verified Storefront/Ref | Format Archetype |
|---|---:|---:|---:|---:|
| `@theformaledit` | 5 | 1 | 2 | 2 |
| `@pehenawah` | 5 | 3 | 2 | 0 |
| `@sankalra` | 7 | 5 | 1 | 1 |
| `@tiptopgents` | 4 | 0 | 2 | 2 |
| `@hemannedup` | 2 | 0 | 1 | 1 |
| `@jagjeet_sainii` | 3 | 1 | 1 | 1 |
| `@thetrendydev` | 3 | 2 | 0 | 1 |
| `@thefashionbuzzzz` | 2 | 0 | 0 | 2 |
| `@fashionwithaniket` | 2 | 0 | 0 | 2 |
| `@that_lifestyle_guy` | 1 | 0 | 0 | 1 |
| `@mens_grooming_station` | 1 | 0 | 0 | 1 |
| `@_abix_` | 3 | 2 | 0 | 1 |
| `@sameer_mark` | 2 | 0 | 0 | 2 |
| `@vaibhav_aroraa` | 2 | 0 | 0 | 2 |
| `@mr.mnv` | 1 | 0 | 0 | 1 |
| `@siddharth93batra` | 1 | 1 | 0 | 0 |
| `@anvitoberoi` | 1 | 0 | 0 | 1 |
| `@fashion_collection3415` | 5 | 1 | 1 | 3 |
| `@harguniofficial` | 2 | 0 | 1 | 1 |
| `@fitsbyaman` | 3 | 0 | 1 | 2 |
| `@manly.looks` | 3 | 0 | 1 | 2 |
| `@outfitgrid` | 2 | 0 | 0 | 2 |
| `@thepacman82` | 3 | 0 | 1 | 2 |
| `@menwithclass` | 2 | 0 | 0 | 2 |
| `@liam_nikuro` | 2 | 0 | 1 | 1 |
| `@kyraonig` | 2 | 0 | 1 | 1 |
| `@danielkowalczyk_` | 2 | 0 | 1 | 1 |
| `@parkeryorksmith` | 4 | 2 | 1 | 1 |
| `@brandonbalfourr` | 5 | 4 | 1 | 0 |
| `@imdanielsimmons` | 4 | 3 | 0 | 1 |

*Plus 15 niche benchmark YouTube Shorts/videos and 1 automation reference (`REF:MakeAIReel`) = 100 total entries.*

---

## 4. Inferred Recurring Patterns — Hypotheses, NOT Measured Observations

> **Read this first:** nothing in Section 4 was measured from watched video. Patterns below are **inferred** from (i) oEmbed-verified YouTube titles, (ii) storefront/editorial reference subjects, (iii) the 100 live Instagram *captions* in Section 0, and (iv) general short-form marketing practice. Quoted "hooks" are illustrative wording proposals, not transcripts. Claims about what "wins", "outperforms" or "converts" are untested hypotheses for `fitcheck.diaries` — no performance data (views, watch-time, saves, clicks, conversion) exists in this research.

### A. Inferred 1–3 Second Hook Taxonomy (6 Proposed Indian Affiliate Triggers — illustrative wording, not transcripts)
1. **Price-Cap Shock Anchors (₹499 / ₹599 / ₹600 / ₹999 / ₹1,999):** An explicit INR ceiling in the opening (`VRE-031`, `VRE-033`, `VRE-037`, `VRE-093` titles/topics) is *assumed* to pre-qualify mass Indian buyers better than vague "affordable fashion" framing.
2. **Negative / Loss-Aversion Warnings:** Hinglish & English stop-hooks such as *"Short height? Ye 3 clothes kabhi mat pehenna ❌"* (`VRE-023` title) are *hypothesised* to trigger instant self-audit and outperform generic positive tips.
3. **Instant A/B & Scoreboard Contrast:** Proposed side-by-side splits (*"Same shirt, 3 pants"* `VRE-001`, *"4/10 → 9/10"* `VRE-017`, *"₹1,500 vs ₹4,000 vs ₹10,000"* `VRE-088`, *"Mall ₹2,999 vs Online ₹799"* `VRE-037`) are *assumed* to communicate value quickly—even with audio muted.
4. **Indian Climate / Occasion Hyper-Localization:** Proposed local-angle hooks (*"5 summer trends for Indian men only"* `VRE-095` title, *"20°C Mumbai vs 6°C Delhi"* `VRE-099`, *"Hostel → Shaadi ready"* `VRE-018`, *"Monsoon-proof basics"* `VRE-098`) are *assumed* to win regional affinity over generic Western framing.
5. **Open-Loop / Interactive Hooks:** Proposed curiosity hooks (*"Save #3 for dates!"* `VRE-034`, *"Guess the ₹ total before the end"* `VRE-062`, *"Can you tell which is ₹349 Meesho vs ₹1,299 Myntra?"* `VRE-048`) are *assumed* to hold attention past the 8–12s drop-off zone; retention is unmeasured.
6. **Pattern-Interrupt AI / Sensory Openers (proposed):** Hyper-real macro fabric zooms (`VRE-076`, `VRE-089`), overhead knolling snap-ins (`VRE-071`), and seamless flat-lay-to-moving-model previews (`VRE-052`, `VRE-057`) are *assumed* to stop thumbs without requiring a creator's face.

### B. Visual Opening Anatomy (proposed design principles — not frame observations)
- **Uncluttered hero silhouette or finished board immediately:** Hypothesis: show the *payoff look or a bold ₹ badge in the first frames* instead of slow fade-ins, logo intros, or "Hi guys welcome back" greetings. Not verified against any watched reel.
- **Warm neutral / editorial contrast:** Hypothesis: ₹599–₹999 SKUs read as more expensive against cream/linen/slate canvases (`@thepacman82`, `@imdanielsimmons`, `@menwithclass` are named as style anchors from their documented niches, not from frame inspection) rather than cluttered bedroom walls.
- **Consistent numbering / visual anchor:** Proposed device: floating ① ② ③ bubbles (`VRE-064` concept) or receipt-style running totals (`VRE-033` concept) to give spatial clarity on vertical 9:16 screens.

### C. Proposed Pacing Targets, Cut Cadence & Transitions (design hypotheses — no durations or cuts were measured)
| Format Type | Proposed Duration Target (hypothesis) | Proposed Cut Cadence (hypothesis) | Proposed Transition Ideas (hypothesis) |
|---|---|---|---|
| Budget Product Showcase / Single SKU | 12–18s | 0.9–1.5s | Snap/clap whip-cut, swipe-card color block, wrist-twist |
| Outfit Transformation / Glow-Up | 14–20s | 0.7–1.4s | Jacket-fling occlusion, shoe-stomp jump, fabric-drop wipe |
| Styling Guide / Color-Combo Cheat Sheet | 18–26s | 1.8–3.0s (readable) | Color-swatch slide, vertical split-slider, bracket draw-on |
| Faceless Flat-Lay / 3×3 Matrix | 14–18s | 0.8–1.5s/piece | Stop-motion 90° snap-in, glowing bounding-box highlight |
| AI Virtual Try-On / Skin-Tone Test | 15–22s | 1.5–2.2s | Scanning-bar wipe, synced color-shift morph, seamless loop |
| Mega-Sale Drops (EORS / BBD / GIF) | 15–22s | 0.9–1.5s | Hard flash cut, red MRP strikethrough, logo-punch |

### D. Audio Pairings (hypothesis — no audio was listened to)
- **Assume sound-off-first design:** A commonly cited industry rule of thumb (not measured in this research) is that a large share of feed impressions begin muted, so on-screen text should carry the full hook independently; sound-on can then reward replay.
- **Proposed 4 audio directions:** (1) Clean minimal lo-fi / chill-hop under calm neutral visuals (suits `@imdanielsimmons`, `@thepacman82`-style framing); (2) Crisp Hinglish VO + subtle SFX pops for rules/warnings (`@hemannedup`, `@sankalra`-style); (3) High-energy beat-drop remixes for transitions & EORS deals (`@mr.mnv`, `@pehenawah`-style); (4) Tactile ASMR Foley (cloth rustle, watch clasp, parcel tape rip) for differentiation (`VRE-041`, `VRE-071`, `VRE-089` concepts). None of these pairings was observed.

### E. Text Overlay Anatomy & Safe Zones (proposed guidelines — not measured from frames)
- **Keep the top ~15% & bottom ~25% clear** of Instagram UI chrome (profile handle, caption, audio pill, right-edge buttons).
- **One primary hook banner (≤7 words)** in the opening frames, e.g., `COMPLETE FIT UNDER ₹999` or `SHORT HEIGHT? AVOID THESE 3`.
- **Price + rating micro-pills** (`₹699 • 4.3★` or `MALL ₹2,999 → ₹799`) as a proposed trust device.
- **High-contrast serif for 'Old Money / Luxury', clean bold sans for 'Budget / Drops'** as a proposed brand-consistency rule.

### F. Hypothesized Emotional Triggers (ranked by *assumed* affiliate conversion fit — no conversion data exists)
1. **Smart-Shopper Value Triumph** (*"Looks ₹3,000, costs ₹699"*) — assumed #1 impulse-click driver in India.
2. **Status / Quiet Confidence** (*"Command respect, look polished"*) — assumed to support higher-ticket items (₹1,499–₹2,999).
3. **Loss Aversion / FOMO** (*"Sizes vanishing"*, *"Stop ruining your outfit"*) — assumed to drive comment velocity.
4. **Cognitive Relief** (*"6 pieces = 9 fits"*, *"Color cheat sheet"*) — assumed **Save** driver.
5. **Social Validation & Belonging** (*"Pick A or B"*, *"Rating your fitchecks"*) — assumed **Comment & DM** driver.

### G. CTA Mechanics & Comment-to-DM Keyword Patterns (proposed playbook; only the existence of comment-to-DM rails is documented)
- **Single uppercase keyword (proposed default):** `@pehenawah`'s Wishlink storefront documents a comment-to-DM rail (`VRE-061`, reference URL only). Automated comment-to-DM is *assumed* to reduce friction versus "link in bio"; the size of any lift is unmeasured here.
- **Proposed keyword architecture (hypothesis):**
  - **Direct single-SKU / look keywords:** `FIT`, `SHIRT`, `PANTS`, `POLO`, `BLAZER`, `SHOE`, `WATCH`, `SCENT`
  - **Price-tier branching keywords:** `500`, `1000`, `2000` (`VRE-070`) or `999`, `599`
  - **Binary style/quiz triggers:** `A` / `B` (`VRE-067`), `1`–`4` (`VRE-015`, `VRE-077`), `MUMBAI` / `DELHI` (`VRE-099`)
  - **Seasonal / Drop keywords:** `DIWALI`, `SHAADI`, `EORS`, `SALE`, `RAIN`, `DROP`, `GOA`
  - **Value/Lead-magnet keywords:** `GUIDE`, `CAPSULE`, `MATRIX` (`VRE-065`, `VRE-074`)
- **Numbered DM pairing:** Always match on-screen bubbles (`① ② ③`) to the exact order inside the auto-DM / Wishlink collection sheet so buyers find their item in 1 tap.

---

## 5. 12 Reusable Content Formulas — Inferred Templates (Hypotheses, NOT Validated Patterns)

> **Status: inferred, untested.** These 12 fill-in-the-blank templates are **synthesised proposals** built from verified titles/topics and assumed short-form best practice. They were **not** derived from watched videos, and none has been tested on `fitcheck.diaries` or any account. The `VRE-xxx` tags point to blueprint rows whose creative fields are themselves hypotheses (see Section 4 caveat). Treat every quoted line as illustrative draft copy, and validate with small live tests.

Designed for **faceless / AI-consistent Indian men's clothing affiliate production** (no physical shoots required when paired with verified Myntra/Amazon/Ajio SKUs + transparent AI preview badges):

### 1. The Complete Outfit Receipt *(`VRE-033, VRE-039`)*
Hook: `"Can you build a [OCCASION] fit under ₹[BUDGET]? Watch the receipt."` → Beat 1–3: Drop in Shirt (`₹X`), Pant (`₹Y`), Shoe/Watch (`₹Z`) with running corner counter → Final hold: Total `₹[X+Y+Z]` + `Comment '[KEYWORD]' for all links.`

### 2. Mall vs. Online Dupe Split *(`VRE-037, VRE-088`)*
Hook: `"STOP paying ₹[HIGH_MRP] at [MALL BRAND] — exact style vibe for ₹[LOW_PRICE]."` → Vertical split-screen comparing silhouette, texture & real buyer star rating (`4.2★+`) → CTA: `Comment 'DUPE' for direct Wishlink sheet.`

### 3. Same Base, 3 Ways *(`VRE-001, VRE-081`)*
Hook: `"1 ₹[PRICE] [ITEM] → 3 completely different outfits."` → Lock anchor garment at center → Cycle Vibe 1 (College), Vibe 2 (Office), Vibe 3 (Date/Evening) with occasion pills → CTA: `Comment '1', '2', or '3' for that exact fit.`

### 4. 3×3 Capsule Matrix *(`VRE-074`)*
Hook: `"[N] budget pieces = [M] outfits (SAVE this cheat sheet!)."` → Animated 3×3 grid highlighting Row × Column combos every 1.4s with clean total cart ₹ → CTA: `Comment 'MATRIX' for all [N] verified links.`

### 5. Stop Wearing X → Try This ₹Y *(`VRE-020, VRE-090`)*
Hook: `"Still wearing [OUTDATED ITEM] in 2026? Make this ₹[PRICE] swap."` → Red-to-green vertical wipe across 3 quick pairs (`❌` vs `✅`) → CTA: `Save before shopping • Comment 'SWAP'.`

### 6. Body-Type / Height Matrix *(`VRE-010, VRE-022, VRE-023`)*
Hook: `"[Short / Skinny / Athletic / Heavy] build? Ye 3 [CATEGORY] kabhi mat pehenna ❌."` → 3 quick mistake silhouettes with line-break diagrams → 3 flattering Myntra/Ajio swaps w/ fit specs → CTA: `Comment 'FIT' for size-matched picks.`

### 7. Skin-Tone Color Calibration *(`VRE-028, VRE-060`)*
Hook: `"Same ₹[PRICE] [COLOR] shirt on Fair, Wheatish & Dusky skin tones."` → 3-column AI skin-tone preview (`AI Preview` badge clearly labeled) preserving exact real SKU hue across 3 shades → CTA: `Comment 'SHADE' for winning color links.`

### 8. Honest Spec / Review Scoreboard *(`VRE-035, VRE-041, VRE-049`)*
Hook: `"We filtered [30–50] [PLATFORM] [CATEGORY] → only [3–4] passed."` → Rapid cards scoring Fabric GSM, Rating (`4.0★+`), Wash/Return Notes & `KEEP ✅ / SKIP ❌` → CTA: `Comment 'TESTED' for winners only.`

### 9. A vs. B Style Showdown *(`VRE-067`)*
Hook: `"Which vibe wins: [STYLE A] (A) or [STYLE B] (B)?"` → 50/50 split board under identical ₹ budget with clean piece callouts → CTA: `Comment 'A' or 'B' — auto-DM sends only YOUR style.`

### 10. Guess The Total ₹ Cost *(`VRE-048, VRE-062`)*
Hook: `"Diwali / Date / Office fit — GUESS the total ₹ before the end! 👇"` → Show 4 crisp styled pieces with prices blurred/hidden → Reveal running total at 14s → CTA: `Comment your guess + 'LINK' for instant DM breakdown.`

### 11. Budget-Tier Selector (500 / 1000 / 2000) *(`VRE-070`)*
Hook: `"What's your budget for [OCCASION]? Pick ₹500, ₹1,000, or ₹2,000."` → 3 stacked horizontal tier boards unlocking one by one → CTA: `Comment '500', '1000', or '2000' for your exact links.`

### 12. Climate & Sale Drop Sprint *(`VRE-091, VRE-092, VRE-098, VRE-099`)*
Hook: `"[EORS / BBD / Diwali / Monsoon / 40°C Summer] — top 5 steals checked live!"` → Rapid numbered 5-item countdown with MRP strikethrough, live ₹ price, check timestamp & stock alert → CTA: `Comment '[EVENT]' fast before sizes vanish.`

---

## 6. Ethical Recreation vs. Plagiarism Checklist

| ✅ Ethical Recreation (DO) | ❌ Plagiarism / Policy Risk (NEVER) |
|---|---|
| Emulate **hook structure, pacing, cut rhythm, and layout logic** (e.g., 3×3 matrix, A/B split, numbered bubbles). | Never download, repost, screen-record, or watermark-strip any competitor's Reel/Short or try-on video. |
| Curate **real, in-stock, verified Myntra/Amazon/Ajio SKUs** with real buyer ratings and accurate live pricing. | Never generate **imaginary AI clothing** and link an unrelated product (`@danielkowalczyk_` lesson). |
| Clearly label **`AI Preview / Styled Digitally`** in caption/corner badge when showing virtual try-on models. | Never impersonate a real human creator's face, voice, LoRA likeness, or fake "I wore this for 30 days" claims. |
| Write original **Hinglish/English scripts, hex-swatch boards, and copy** tailored to `fitcheck.diaries` brand identity. | Never lift a competitor's exact text script, caption word-for-word, or DM funnel PDF template. |
| Disclose **affiliate links transparently** (ASCI India compliance: `#ad` / `#affiliate` / "affiliate links"). | Never publish fake MRP slashes, expired sale prices, or spam misleading "DM sent!" bot loops. |
| Use **commercial-safe royalty-free SFX/tracks** or Instagram's licensed in-app audio library. | Never scrape copyrighted Pinterest/IG celebrity portraits to build uncredited collage assets. |

---

## 7. 60-Minute Live Instagram Verification Protocol (Days 1–3)

> **Status 2026-12-21:** The automated anonymous Playwright pass already collected live follower counts, posting cadence, and 100 live Reel metrics (Section 0). The manual protocol below remains useful for watching the top Reels by likes and logging hook/editing/audio observations that metadata alone cannot show.

**What the anonymous pass could not get:** individual Reel URLs, publish dates, likes and comments for the sampled handles are already in [`03-live-ig-reels-verified.csv`](03-live-ig-reels-verified.csv), but **play/view counts, watch-time, saves, shares and the actual audio-visual content** are still not available to a logged-out session (views require the logged-in app; hook/editing/audio require watching). Execute this focused **60-minute sprint** (20 min/day across Days 1–3) inside your logged-in Instagram app to watch the highest-like Reels from Section 0 and, optionally, log real observations against the blueprint rows of [`03-viral-reels-database.csv`](file:///c:/Users/Administrator/Downloads/Affiliate-Marketting/compititor-research/03-viral-reels-database.csv):

### Day 1 — High-Priority Indian Affiliate Creators (20 Minutes)
1. Open **10 handles** in order: `@theformaledit`, `@pehenawah`, `@sankalra`, `@tiptopgents`, `@hemannedup`, `@jagjeet_sainii`, `@fashion_collection3415`, `@harguniofficial`, `@fitsbyaman`, `@manly.looks` (2 min per account).
2. Tap the **Reels tab** on each profile and scan the **most recent 30 Reels** (note pinned Reels separately).
3. Record the **top 2 highest-view Reels per handle** (copy exact Reel URL via Share → Copy link, note exact visible view count, likes, comments, publish date, and exact comment-DM keyword in caption).
4. Paste them into the matching `FORMAT_ARCHETYPE` / `VERIFIED_STOREFRONT_OR_REF` rows in `03-viral-reels-database.csv`, updating `live_ig_check_status` to `Verified Live YYYY-MM-DD`.

### Day 2 — Budget Discovery & Styling Inspiration Leaders (20 Minutes)
1. Audit **11 handles**: `@thetrendydev`, `@thefashionbuzzzz`, `@fashionwithaniket`, `@that_lifestyle_guy`, `@mens_grooming_station`, `@_abix_`, `@sameer_mark`, `@vaibhav_aroraa`, `@mr.mnv`, `@siddharth93batra`, `@anvitoberoi` (~1.8 min each).
2. Capture **1–2 breakout Reels** (any Reel ≥3× the account's median visible view count). Note the *exact opening frame* and whether a Wishlink/HYPD/Amazon auto-DM keyword is pinned in the comments.
3. Also save 5 winning **trending Hindi/English audio tracks** (<30K uses = rising early) directly into a `fitcheck.diaries` Audio Saved Folder.

### Day 3 — Faceless, AI & International Format Benchmarks (20 Minutes)
1. Audit remaining **9 handles**: `@outfitgrid`, `@thepacman82`, `@menwithclass`, `@liam_nikuro`, `@kyraonig`, `@danielkowalczyk_`, `@parkeryorksmith`, `@brandonbalfourr`, `@imdanielsimmons` (~2 min each).
2. Save **1 layout benchmark per handle** into a `Format Swipe` collection (note aspect spacing, text safe zones, transition speed, and average length in seconds).
3. **Final 2-minute check:** Filter `03-viral-reels-database.csv` by `live_ig_check_status`, spot any dead Wishlink/Linktree links, and pick your **first 7 launch Reels** using the 12 Formulas in Section 5.

> **Data Hygiene Rule:** Mark any row where a Reel was deleted or private as `No longer live (checked YYYY-MM-DD)` rather than leaving stale placeholders. Never round or fabricate missing likes/saves/views when creators hide them (leave `likes` blank and flag `HIDDEN`). A `_hypothesis` field may only be replaced with a real observation after watching the specific video, with date + observer noted; never back-fill it with a guess.

---

## 8. Complete 100-Entry Blueprint Table (Grouped by Format Category)

> **⚠️ Every "Hook" and "CTA / Keyword" below is a hypothetical proposal, NOT an observed hook or the creator's real CTA.** Only `URL`, `Format Category`, `Handle` and `Topic` carry any evidence (`Topic` is grounded in the oEmbed title for `VERIFIED_PUBLIC_VIDEO`, the reference-page subject for `VERIFIED_STOREFRONT_OR_REF`, or is a concept label for `FORMAT_ARCHETYPE`). The CSV stores these illustrative fields as `hook_1_3s_hypothesis`, `cta_hypothesis`, `affiliate_link_path_hypothesis`, etc. `VERIFIED_PUBLIC_VIDEO` rows link to YouTube videos (never watched); `VERIFIED_STOREFRONT_OR_REF` rows link to a storefront/channel/article, not a reel; `FORMAT_ARCHETYPE` rows link only to a creator profile.

Cross-references all 23 fields stored in [`03-viral-reels-database.csv`](file:///c:/Users/Administrator/Downloads/Affiliate-Marketting/compititor-research/03-viral-reels-database.csv).

### Category 1: High-Performing Product Showcase Reels (10)

| ID | Evidence | Handle | Topic | Illustrative 1–3s Hook (hypothesis) | Illustrative CTA / Keyword (hypothesis) | Proposed Affiliate Path (hypothesis) |
|---|---|---|---|---|---|---|
| `VRE-001` | `VERIFIED_PUBLIC_VIDEO` | `@pehenawah` | Trouser silhouette comparison — 'Pants can make a huge difference!' | Same shirt, 3 different pants — watch which one makes you look 2x richer | Comment 'PANTS' for direct Myntra/Wishlink links | Wishlink auto-DM -> curated trouser collection |
| `VRE-002` | `VERIFIED_PUBLIC_VIDEO` | `@pehenawah` | Streetstyle hero piece showcase | This one streetwear layer turns basic jeans into a head-turner | Comment 'STREET' for exact fit links | Wishlink storefront -> Wishlink Engage auto-DM |
| `VRE-003` | `VERIFIED_STOREFRONT_OR_REF` | `@theformaledit` | Luxury formal shirt & watch product showcase (Wishlink catalog) | Stop wearing stiff office shirts — this crisp textured weave looks custom-tailored | Comment 'FORMAL' — link in DM / Wishlink store | Wishlink storefront (wishlink.com/theformaledit) + Myntra/brand tags |
| `VRE-004` | `VERIFIED_STOREFRONT_OR_REF` | `@harguniofficial` | Hero textured shirt showcase (Wishlink catalog) | The ₹799 textured shirt everyone will ask you about | Comment 'SHIRT' for Wishlink product sheet | Wishlink storefront (wishlink.com/harguniclothing) |
| `VRE-005` | `VERIFIED_STOREFRONT_OR_REF` | `@fitsbyaman` | Daily fit-check hero sneaker + trouser showcase | One white sneaker, zero outfits ruined — here is the budget version | Comment 'SHOE' for direct shopping link | Wishlink storefront (wishlink.com/menstyleverse — Fits by Aman) |
| `VRE-006` | `FORMAT_ARCHETYPE` | `@thefashionbuzzzz` | Crisp linen summer shirt showcase (NCR heat-ready) | Sweating in polyester? Switch to this breathable linen-blend shirt | Save this for summer + comment 'LINEN' for links | Brand collab tag / Wishlink-ready comment-DM path |
| `VRE-007` | `FORMAT_ARCHETYPE` | `@that_lifestyle_guy` | Budget analog watch + shirt cuff pairing showcase | Your ₹500 shirt looks like ₹3,000 the second you add this watch | Comment 'WATCH' to get all 3 Amazon/Myntra links | Amazon India / Wishlink affiliate accessories hub |
| `VRE-008` | `FORMAT_ARCHETYPE` | `@_abix_` | Signature fragrance + date-night outfit pairing showcase | Wear this outfit + this scent if you want people to remember you | Comment 'SCENT' for dupe/budget link | Myntra Studio / Amazon India beauty-affiliate path |
| `VRE-009` | `FORMAT_ARCHETYPE` | `@fashionwithaniket` | Wrinkle-free travel polo & chino showcase | One airport/train outfit that still looks fresh after 8 hours | Save for your next trip • Comment 'TRAVEL' for links | Wishlink / Amazon travel capsule link sheet |
| `VRE-010` | `FORMAT_ARCHETYPE` | `@mens_grooming_station` | Slim-athletic fit knit polo showcase | If you work out, stop hiding your build in baggy tees — try this cut | Comment 'POLO' for size chart + direct link | Wishlink / Myntra affiliate link with size recommendation note |

### Category 2: Outfit Transformation Reels (10)

| ID | Evidence | Handle | Topic | Illustrative 1–3s Hook (hypothesis) | Illustrative CTA / Keyword (hypothesis) | Proposed Affiliate Path (hypothesis) |
|---|---|---|---|---|---|---|
| `VRE-011` | `VERIFIED_PUBLIC_VIDEO` | `@pehenawah` | Casual to cocktail-party outfit transformation | Watch this basic base turn cocktail-party ready in 10 seconds | Save for the next party • Comment 'PARTY' for full look | Wishlink storefront curated eveningwear collection |
| `VRE-012` | `VERIFIED_PUBLIC_VIDEO` | `@_abix_` | Plain tee to layered denim jacket transformation (Myntra Shorts) | Boring white tee? Add ONE denim jacket and fix the whole fit | Tap product tag / comment 'DENIM' for links | Myntra affiliate / Myntra Studio product tag flow |
| `VRE-013` | `VERIFIED_PUBLIC_VIDEO` | `@siddharth93batra` | Traditional ethnic-with-a-twist transformation (Amazon India) | Forget boring plain kurtas — watch this twist | Shop curated Amazon festive edit / comment 'TWIST' | Amazon India Influencer storefront / creator episode link |
| `VRE-014` | `VERIFIED_PUBLIC_VIDEO` | `YT:Myntra` | GRWM silk kurta festive transformation (Myntra #shorts) | Plain pyjama to silk-kurta glow-up in 15 seconds | Shop the festive edit / comment 'SILK' for direct link | Myntra festive affiliate link / Wishlink Diwali sheet |
| `VRE-015` | `FORMAT_ARCHETYPE` | `@mr.mnv` | Seamless 4-outfit street-to-evening transition reel | 1 clap, 4 fits — which one wins? (Comment 1-4) | Comment 1, 2, 3 or 4 — I'll DM that exact outfit link | ManyChat/Wishlink keyword trigger per outfit number (1/2/3/4) |
| `VRE-016` | `FORMAT_ARCHETYPE` | `@sameer_mark` | Home pyjamas to luxury-editorial streetwear transformation | POV: You stopped dressing safe in 2026 | Comment 'LOOK' for affordable Myntra alternatives | Wishlink 'Get The Look Under ₹2,499' dupe board |
| `VRE-017` | `FORMAT_ARCHETYPE` | `@vaibhav_aroraa` | Sloppy office shirt to clean minimal smart-casual fix | 3 tiny fixes that took this outfit from 4/10 to 9/10 | Save this checklist • Comment 'FIX' for the trousers & loafers | Wishlink smart-casual capsule collection |
| `VRE-018` | `FORMAT_ARCHETYPE` | `@theformaledit` | College-kid hoodie to sharp blazer wedding-guest glow-up | From hostel hoodie to best-dressed guest in 12 seconds | Comment 'SHAADI' for Wishlink blazer & trouser links | Wishlink wedding-guest collection auto-DM |
| `VRE-019` | `FORMAT_ARCHETYPE` | `@anvitoberoi` | Ill-fitted suit vs tailored drape transformation | Stop buying expensive suits that fit like a tent | Save before visiting your tailor • Comment 'SUIT' for links | Wishlink / brand blazer + tailoring guide PDF |
| `VRE-020` | `FORMAT_ARCHETYPE` | `@sankalra` | 2020 skinny-jeans look vs 2026 clean relaxed fit makeover | Still dressing like 2019? Make these 3 swaps immediately | Comment '2026' for all 3 budget replacement links | Wishlink storefront (wishlink.com/sankalra) + Urban Needs basics |

### Category 3: Styling Guides & Rule Breakdowns (10)

| ID | Evidence | Handle | Topic | Illustrative 1–3s Hook (hypothesis) | Illustrative CTA / Keyword (hypothesis) | Proposed Affiliate Path (hypothesis) |
|---|---|---|---|---|---|---|
| `VRE-021` | `VERIFIED_PUBLIC_VIDEO` | `@sankalra` | Old Money Aesthetic Rules (BeYourBest by San Kalra) | 3 rules to look Old Money even on a student budget | Save this • Comment 'OLDMONEY' for budget links | Wishlink storefront (wishlink.com/sankalra) collection |
| `VRE-022` | `VERIFIED_PUBLIC_VIDEO` | `@_abix_` | What to wear to look taller for Indian men (Myntra Studio) | Stop shortening your legs — do these 3 monochrome styling tricks | Shop Myntra Studio picks / comment 'TALL' for links | Myntra Studio / Wishlink height-hack collection |
| `VRE-023` | `VERIFIED_PUBLIC_VIDEO` | `YT:Aestheticlookism` | Short height? 3 clothes to NEVER wear (Hindi-English hook) | Short height? Ye 3 clothes kabhi mat pehenna ❌ | Send to a friend + comment 'SWAP' for right fits | Wishlink / Amazon curated short-guy essentials sheet |
| `VRE-024` | `VERIFIED_PUBLIC_VIDEO` | `@jagjeet_sainii` | Best shirt & pants color combinations for men | Confused what pant goes with what shirt? Cheat sheet below | SAVE this cheat sheet • Comment 'COLOR' for links | Wishlink storefront (wishlink.com/jagjeetsaini) paired SKUs |
| `VRE-025` | `VERIFIED_PUBLIC_VIDEO` | `YT:stylewithaadiii` | Rich color combinations for men (luxury aesthetic) | Want to look rich instantly? Only wear these 4 color combos | Comment 'LINK' to get all 4 affordable Myntra combos | Comment-to-DM Wishlink automation ('LINK' keyword) |
| `VRE-026` | `VERIFIED_PUBLIC_VIDEO` | `YT:fashionblog` | 3 classy Old Money outfits every man should try | 3 classy outfits that never go out of style | Save for weekend inspo • Follow for daily clean fits | Transferable to Wishlink 'Old Money Under ₹1,999' storefront tab |
| `VRE-027` | `VERIFIED_PUBLIC_VIDEO` | `YT:RealMenRealStyle` | How to dress Old Money style (structured breakdown) | Old money isn't about price tags — it's these 5 fabric & fit rules | Comment 'CAPSULE' for our Indian starter checklist | Lead-magnet checklist / Wishlink starter capsule |
| `VRE-028` | `VERIFIED_STOREFRONT_OR_REF` | `@tiptopgents` | Color-matching & Indian skin-tone outfit guide (TipTopGents YT/Blog) | Dusky or wheatish skin? Stop wearing colors that wash you out | Save + comment 'SKIN' for matching shirt links | Wishlink shop (wishlink.com/tiptopgents) + blog SEO funnel |
| `VRE-029` | `VERIFIED_STOREFRONT_OR_REF` | `@hemannedup` | 5 subtle styling mistakes ruining Indian college outfits (He Manned Up) | 5 chhoti galtiyan jo aapka pura outfit sasta dikhati hain | Comment 'UPGRADE' for all 5 budget fixes | HYPD store (hypd.store) / Wishlink themed basics list |
| `VRE-030` | `FORMAT_ARCHETYPE` | `@tiptopgents` | Rule of 3rds & sandwich dressing method explained in 20s | Why your outfit looks 'off' even with good clothes (Sandwich Rule) | Save this rule • Comment 'GUIDE' for starter links | Wishlink storefront (wishlink.com/tiptopgents) starter packs |

### Category 4: Budget Fashion Recommendations (₹499 / ₹999 / ₹1,999) (10)

| ID | Evidence | Handle | Topic | Illustrative 1–3s Hook (hypothesis) | Illustrative CTA / Keyword (hypothesis) | Proposed Affiliate Path (hypothesis) |
|---|---|---|---|---|---|---|
| `VRE-031` | `VERIFIED_PUBLIC_VIDEO` | `@fashion_collection3415` | Myntra Haul Under ₹599 — budget fashion finds for men | Best Myntra men's finds under ₹599 that don't look cheap 😱 | Comment '599' / check Wishlink for exact product links | Wishlink storefront (wishlink.com/fashioncollection3415 — 16.8K SKUs) |
| `VRE-032` | `VERIFIED_PUBLIC_VIDEO` | `YT:GENTSTYLES` | Myntra Under ₹599 budget outfits showcase | Stylish Myntra outfits under ₹599 — links inside! | Tap link in bio/description or comment 'LINK' | Direct Myntra affiliate / EarnKaro / Wishlink sheet |
| `VRE-033` | `VERIFIED_PUBLIC_VIDEO` | `YT:AmazzeIndia` | Complete 'premium' men's outfit under ₹999 | Can you build a PREMIUM outfit under ₹999? Watch this | Comment '999' for both Myntra/Meesho/Amazon links | Wishlink / EarnKaro paired bundle link |
| `VRE-034` | `VERIFIED_PUBLIC_VIDEO` | `YT:Sam._.finds7` | 5 outfit ideas for men under ₹999 only | 5 complete budget outfits under ₹999 — save #3 for dates! | Save all 5 • Comment '5FITS' for direct shopping sheet | Wishlink curated collection link (1 link -> 5 outfits) |
| `VRE-035` | `VERIFIED_PUBLIC_VIDEO` | `YT:RajveerRupam` | Best men's shorts around ₹500 from Myntra (HRX, Decathlon, Roadster) | Don't buy cheap ₹500 shorts until you see this brand test | Check pinned links / comment 'SHORTS' for best pick | Myntra / Amazon affiliate comparison sheet |
| `VRE-036` | `VERIFIED_PUBLIC_VIDEO` | `@theformaledit` | Top 5 budget outfits for men ft. Karron Dhinggra (Myntra #Shorts) | Top 5 budget outfits every guy needs in his closet right now | Tap View Products / Myntra link in bio | Myntra affiliate / Wishlink Top-5 collection |
| `VRE-037` | `VERIFIED_STOREFRONT_OR_REF` | `@fashion_collection3415` | Sub-₹799 everyday combo catalog (Wishlink 16.8K SKU proof) | Stop paying ₹2,500 for this combo — exact ₹799 dupe found | Comment 'DUPE' for exact Wishlink sheet | Wishlink storefront (wishlink.com/fashioncollection3415) |
| `VRE-038` | `VERIFIED_STOREFRONT_OR_REF` | `@manly.looks` | Gen Z oversized tee & baggy jean finds under ₹1,299 | Best Amazon India streetwear drops under ₹1,299 this week | Comment 'DROP' (or link in bio Linktree) | Linktree (linktr.ee/streetmuse.in) upgraded to Wishlink/auto-DM |
| `VRE-039` | `VERIFIED_STOREFRONT_OR_REF` | `@jagjeet_sainii` | Under ₹1,999 full weekend wardrobe micro-picks (1.5K Wishlink SKUs) | 3 budget shirt-pant combos under ₹1,999 you can wear anywhere | Save for payday • Comment 'COMBO' for Wishlink | Wishlink storefront (wishlink.com/jagjeetsaini) |
| `VRE-040` | `FORMAT_ARCHETYPE` | `@hemannedup` | Best budget jeans under ₹999 (straight, relaxed & bootcut) | ₹999 ke andar 3 best jeans — skinny jeans ab mat kharidna | Comment 'JEANS' for direct links & fit advice | HYPD store / Wishlink Myntra denim sheet |

### Category 5: Shopping Haul & Review Formats (10)

| ID | Evidence | Handle | Topic | Illustrative 1–3s Hook (hypothesis) | Illustrative CTA / Keyword (hypothesis) | Proposed Affiliate Path (hypothesis) |
|---|---|---|---|---|---|---|
| `VRE-041` | `VERIFIED_PUBLIC_VIDEO` | `@thetrendydev` | Myntra Haul: baggy pants, viral striped shirt & budget tees | Testing VIRAL Instagram shirts & baggy pants from Myntra — worth it? | Comment 'HAUL' for all honest winning links | YouTube desc / Wishlink / Amazon haul list |
| `VRE-042` | `VERIFIED_PUBLIC_VIDEO` | `@sankalra` | Affordable summer outfits haul & try-on (BeYourBest) | I tested 10 affordable summer outfits — here are the best ones | Grab the exact links via Wishlink / comment 'SUMMER' | Wishlink storefront (wishlink.com/sankalra) summer tab |
| `VRE-043` | `VERIFIED_PUBLIC_VIDEO` | `@sankalra` | Everyday college hoodie streetstyle haul & review | Stop buying thin ₹400 hoodies that pill in 1 wash — try this | Comment 'HOODIE' for exact product link | Wishlink storefront + Urban Needs / Myntra picks |
| `VRE-044` | `VERIFIED_PUBLIC_VIDEO` | `@imdanielsimmons` | Minimal menswear top-10 essentials haul breakdown | If I lost my entire wardrobe, these 10 pieces are all I'd rebuy | Save your capsule checklist • comment 'ESSENTIALS' | Adaptable to Myntra/Uniqlo-style Wishlink starter capsule |
| `VRE-045` | `VERIFIED_PUBLIC_VIDEO` | `@imdanielsimmons` | Ultimate wardrobe essentials review & investment ranking | Where to SAVE vs where to SPEND in men's fashion | Save this before your next haul • link in bio | Tiered Wishlink collection (Under ₹599 vs Worth-It ₹1,999+) |
| `VRE-046` | `VERIFIED_PUBLIC_VIDEO` | `@parkeryorksmith` | Best shorts for summer — category haul & verdict | Not all shorts are equal — here's the exact 1 for every occasion | Shop exact styles in bio link (ShopMy/LTK) | Direct.me/ShopMy/LTK pattern -> localized to Wishlink tabs |
| `VRE-047` | `VERIFIED_STOREFRONT_OR_REF` | `@pehenawah` | Multi-platform unboxing: Myntra vs Amazon vs Ajio haul test | Same ₹1,000 budget — Myntra vs Amazon vs Ajio, who wins? | Vote winner in comments & comment 'TEST' for all 3 links | Wishlink storefront unifying Myntra + Amazon + Ajio links in 1 sheet |
| `VRE-048` | `FORMAT_ARCHETYPE` | `@thetrendydev` | ₹1,500 Meesho vs Myntra blind quality test review | Can you tell which shirt is ₹349 Meesho vs ₹1,299 Myntra? | Comment 'A' or 'B' if you guessed right — link in DM | Wishlink / EarnKaro dual-link DM depending on budget |
| `VRE-049` | `FORMAT_ARCHETYPE` | `@fashion_collection3415` | 30-day after-wash reality check review | Don't buy budget cotton until you see it AFTER 5 washes | Save before sales • comment 'DURABLE' for passed SKUs | Wishlink evergreen 'Wash-Tested Winners' collection |
| `VRE-050` | `FORMAT_ARCHETYPE` | `@tiptopgents` | What I ordered vs What I got (honest Indian e-comm review) | Website photo vs real-life delivery — 100% honest check | Comment 'REAL' for only the 9/10+ matched links | Wishlink 'Expectation-Matched' verified links sheet |

### Category 6: AI-Generated Fashion / Virtual Try-On Reels (10)

| ID | Evidence | Handle | Topic | Illustrative 1–3s Hook (hypothesis) | Illustrative CTA / Keyword (hypothesis) | Proposed Affiliate Path (hypothesis) |
|---|---|---|---|---|---|---|
| `VRE-051` | `VERIFIED_PUBLIC_VIDEO` | `YT:TrendyAIFashion` | AI-generated hyper-real men's streetwear loop reel | This outfit isn't even real — wait until you see the drape | Would you wear this? Comment 'YES/NO' + AI fit inspo | Bridge to REAL shoppable look-alikes on Wishlink/Myntra (crucial!) |
| `VRE-052` | `VERIFIED_PUBLIC_VIDEO` | `YT:VeloxXR` | Video-to-video virtual try-on preserving real walking motion | One garment photo -> full walking runway video in seconds | Comment 'FIT' for exact shoppable product link | Wishlink/Amazon real SKU link + transparent 'AI Try-On Preview' label |
| `VRE-053` | `VERIFIED_PUBLIC_VIDEO` | `YT:TextronicsDesign` | AI virtual try-on for Indian ethnic wear (kurta/sherwani) | Try 5 festive kurtas on one model without stepping into a store | Comment 'KURTA' for all real festive links | Wishlink Diwali/wedding ethnic collection |
| `VRE-054` | `VERIFIED_STOREFRONT_OR_REF` | `@kyraonig` | Virtual Indian influencer lifestyle + brand lookbook (Kyra / FUTR Studios) | Wait — India's virtual influencer styled this whole look?! | Follow for daily styled fits • links in bio | Brand-deal showcase (proof Indians trust synthetic avatars at ~250K scale) |
| `VRE-055` | `VERIFIED_STOREFRONT_OR_REF` | `@liam_nikuro` | CGI male virtual model streetwear & PR lookbook (Liam Nikuro) | Digital streetwear model testing clean everyday fits | Comment 'RATE' 1-10 for this fit | Lesson: pure PR novelty caps at ~15K followers without shopping links! |
| `VRE-056` | `VERIFIED_STOREFRONT_OR_REF` | `@danielkowalczyk_` | Retro-futuristic generative menswear knit/outerwear showcase | 90s skiwear meets 2026 — AI fashion prototype drop | Save for design inspo • Which one should be real? | Non-retail portfolio -> convert via 'Shop Closest Real Myntra Knit' bridge! |
| `VRE-057` | `VERIFIED_STOREFRONT_OR_REF` | `REF:MakeAIReel` | Automated flat-lay image -> 9:16 AI model outfit reel pipeline | Flat-lay photo to full 9:16 try-on reel — same shirt, zero shoot | Comment 'LOOK' to grab the exact Myntra link | Direct Wishlink/Amazon product link + AI transparency disclosure |
| `VRE-058` | `FORMAT_ARCHETYPE` | `@kyraonig` | 1 consistent AI Indian male persona wearing 5 college outfits | Styling the same Indian guy for Mon-Fri college (Under ₹1,500 each) | Comment your favorite day ('MON'-'FRI') for links | Wishlink multi-day collection ('MON-FRI' auto-DM) |
| `VRE-059` | `FORMAT_ARCHETYPE` | `@danielkowalczyk_` | AI 'Expectation vs Real Budget Match' silhouette reel | We turned this viral Pinterest fit into a real ₹1,899 Myntra cart | Comment 'CART' for all 4 real shopping links | Wishlink unified cart sheet (no fake items sold!) |
| `VRE-060` | `FORMAT_ARCHETYPE` | `@liam_nikuro` | AI lighting & skin-tone dress test (same shirt on 3 Indian skin tones) | Same ₹699 olive shirt on Fair, Wheatish & Dusky skin tones | Save for online shopping • Comment 'SHIRT' for color links | Wishlink storefront organized by winning skin-tone shades |

### Category 7: Comment-to-DM Sales Funnels (10)

| ID | Evidence | Handle | Topic | Illustrative 1–3s Hook (hypothesis) | Illustrative CTA / Keyword (hypothesis) | Proposed Affiliate Path (hypothesis) |
|---|---|---|---|---|---|---|
| `VRE-061` | `VERIFIED_STOREFRONT_OR_REF` | `@pehenawah` | Automated Wishlink Engage comment-to-DM link funnel | Don't waste time searching — comment 'FIT' and I'll DM all links | Comment 'FIT' (Wishlink auto-replies & DMs product sheet) | Wishlink Engage auto-DM -> Wishlink storefront -> Myntra/Amazon checkout |
| `VRE-062` | `VERIFIED_PUBLIC_VIDEO` | `@thetrendydev` | Guess-the-cost interactive comment trigger (Diwali party outfit) | Diwali party outfit — GUESS the total cost before the end! 👇 | Comment your guess + 'LINK' to get the outfit sheet | Wishlink/Amazon Diwali collection auto-DM |
| `VRE-063` | `VERIFIED_STOREFRONT_OR_REF` | `@theformaledit` | Single-keyword 'LINK' luxury-to-budget blazer funnel | Comment 'BLAZER' — sending the exact link straight to your DM | Comment 'BLAZER' for instant DM link | Wishlink auto-DM -> tagged Myntra/brand blazer + matching trousers |
| `VRE-064` | `VERIFIED_STOREFRONT_OR_REF` | `@sankalra` | Multi-piece numbered outfit DM sheet (1-Shirt, 2-Pant, 3-Shoe) | Need 1 item or all 3? Comment 'LOOK' for the numbered sheet | Comment 'LOOK' — auto-DM contains numbered links 1, 2 & 3 | Wishlink collection auto-DM (increases multi-item basket AOV) |
| `VRE-065` | `VERIFIED_STOREFRONT_OR_REF` | `@tiptopgents` | Lead-magnet PDF + affiliate link dual DM trigger ('GUIDE') | Comment 'GUIDE' — sending my free 10-combo cheat sheet + links | Comment 'GUIDE' (Make sure you follow so DM delivers!) | ManyChat/SuperProfile DM -> free PDF guide + embedded Wishlink affiliate links |
| `VRE-066` | `FORMAT_ARCHETYPE` | `@fashion_collection3415` | Urgent 'Price Drop / Flash Deal' keyword DM funnel | 🚨 ₹1,999 shirt dropped to ₹549 — comment 'DEAL' FAST | Comment 'DEAL' right now before sizes sell out | Wishlink/EarnKaro direct deal URL auto-DM (auto-pause when deal ends) |
| `VRE-067` | `FORMAT_ARCHETYPE` | `@fitsbyaman` | Two-option 'Pick A or B' segmented DM trigger | Which vibe fits you better: Quiet Money (A) or Street (B)? | Comment 'A' or 'B' — get only YOUR style's links in DM | ManyChat/SuperProfile branching DM (sends tailored Wishlink tab A vs B) |
| `VRE-068` | `FORMAT_ARCHETYPE` | `@harguniofficial` | Follow-gate + DM auto-delivery micro-funnel ('FOLLOW + LINK') | Follow + Comment 'PP' so Instagram doesn't hide your links in requests! | Follow + Comment 'PP' for instant auto-DM links | SuperProfile/ManyChat follower-check -> Wishlink storefront sheet |
| `VRE-069` | `FORMAT_ARCHETYPE` | `@manly.looks` | Weekly Drop Broadcast Channel + Comment-DM double funnel | Comment 'DROP' for today's links — or join the Drop Room for early alerts | Comment 'DROP' for today's links + Broadcast invite | Auto-DM sends Wishlink sheet + IG Broadcast Channel join link |
| `VRE-070` | `FORMAT_ARCHETYPE` | `@jagjeet_sainii` | Budget-tier DM selector ('500' vs '1000' vs '2000') | What's your budget right now? Comment 500, 1000, or 2000 👇 | Comment '500', '1000', or '2000' for your exact links | Branched auto-DM routing to 3 separate Wishlink budget collections |

### Category 8: Faceless Flat-Lay / Outfit Grid Boards (10)

| ID | Evidence | Handle | Topic | Illustrative 1–3s Hook (hypothesis) | Illustrative CTA / Keyword (hypothesis) | Proposed Affiliate Path (hypothesis) |
|---|---|---|---|---|---|---|
| `VRE-071` | `VERIFIED_STOREFRONT_OR_REF` | `@thepacman82` | Iconic top-down minimalist menswear flat-lay grid | Wait till the last piece drops into place — instant weekend uniform | Save this outfit • Comment 'GRID' for Myntra budget links | Transferable white-space opportunity -> Wishlink Indian outfit grid board |
| `VRE-072` | `FORMAT_ARCHETYPE` | `@outfitgrid` | Streetwear sneaker-anchored outfit grid board (overhead) | Building an entire ₹2,999 fit around ONE crisp sneaker | Comment 'SNEAKER' for links to all 5 items | Wishlink sneaker-centered Indian streetwear board |
| `VRE-073` | `FORMAT_ARCHETYPE` | `@menwithclass` | Luxury-inspired dapper smart-casual curation board | 5 timeless pieces that command respect in any room | Save + comment 'CLASS' for Myntra versions under ₹3,499 | Wishlink smart-casual curated board |
| `VRE-074` | `FORMAT_ARCHETYPE` | `@thepacman82` | 3x3 capsule wardrobe mix-and-match flat-lay matrix | 6 budget pieces = 9 completely different outfits (Save this!) | SAVE for shopping • Comment 'MATRIX' for all 6 links | Wishlink 6-SKU capsule page (high multi-item commission upside) |
| `VRE-075` | `FORMAT_ARCHETYPE` | `@outfitgrid` | EDC + Outfit Grid ('What's in your pockets & on your body') | Upgrade your everyday carry + fit under ₹2,999 total | Comment 'EDC' for all outfit + accessory links | Combined Amazon India (accessories/watch/scent) + Myntra (apparel) |
| `VRE-076` | `FORMAT_ARCHETYPE` | `@thepacman82` | Monochrome beige/cream texture flat-lay zoom reel | All-beige doesn't look boring when you mix THESE 4 textures | Comment 'BEIGE' for breathable Indian links | Wishlink 'Neutral Capsule' storefront section |
| `VRE-077` | `FORMAT_ARCHETYPE` | `@fashion_collection3415` | Fast-scan budget outfit price-tag collage reel (4 boards in 12s) | 4 clean college fits under ₹1,299 each — pause to screenshot! | Pause on your favorite • Comment 1-4 for links | Wishlink auto-DM matched by board number 1-4 |
| `VRE-078` | `FORMAT_ARCHETYPE` | `@fitsbyaman` | Day-to-Night outfit board swap (Office -> Dinner) | Change just 2 pieces: Desk fit -> Date fit in 3 seconds | Save for Friday • Comment 'FRIDAY' for all 5 links | Wishlink 'Desk-to-Dinner' capsule board |
| `VRE-079` | `FORMAT_ARCHETYPE` | `@manly.looks` | Pinterest-style moodboard collage -> real SKU flat-lay | That viral Pinterest streetwear vibe — mapped to real Amazon finds | Comment 'PINTEREST' for exact shopping links | Wishlink/Amazon storefront moodboard collection |
| `VRE-080` | `FORMAT_ARCHETYPE` | `@menwithclass` | 3-color-rule watch & leather matching flat-lay board | Rule every stylish man follows: Match your leathers (visual guide) | Save for weddings • Comment 'LEATHER' for sets | Wishlink/Amazon budget shoe-belt-watch matching bundles |

### Category 9: International Transferable Formats (10)

| ID | Evidence | Handle | Topic | Illustrative 1–3s Hook (hypothesis) | Illustrative CTA / Keyword (hypothesis) | Proposed Affiliate Path (hypothesis) |
|---|---|---|---|---|---|---|
| `VRE-081` | `VERIFIED_PUBLIC_VIDEO` | `@parkeryorksmith` | '1 Piece, 5 Ways' formulaic styling breakdown (Parker York Smith) | Don't know how to style shorts? Here are 5 easy ways | Shop all looks via ShopMy/LTK link in bio | Direct.me/parkeryorksmith -> ShopMy/LTK (localize to Wishlink!) |
| `VRE-082` | `VERIFIED_PUBLIC_VIDEO` | `@brandonbalfourr` | Interactive 'Rating My Followers' Outfits' UGC critique series | Rating my followers' outfits (BRUTALLY honest — 1 to 10) | DM your fitcheck to be featured next • shop fix links in bio | Linktree -> LTK/ShopMy/Amazon (localize as Wishlink 'Fix This Fit' links) |
| `VRE-083` | `VERIFIED_PUBLIC_VIDEO` | `@brandonbalfourr` | POV Dinner/Holiday GRWM pacing & shot-list template | GRWM for dinner — clean simple neutral formula | Links to every piece in bio ('Shop My Outfits') | Linktree -> LTK/ShopMy/Amazon affiliate hub |
| `VRE-084` | `VERIFIED_PUBLIC_VIDEO` | `@brandonbalfourr` | Casual Spring/Pleasant-Weather GRWM micro-loop | Simple casual fit you can copy tomorrow morning | Comment 'CASUAL' or tap bio link for exact pieces | Linktree -> LTK/ShopMy (localize to Wishlink auto-DM) |
| `VRE-085` | `VERIFIED_PUBLIC_VIDEO` | `@brandonbalfourr` | Summer Fit GRWM with accessory layering focus | How to keep summer outfits interesting WITHOUT overheating | Shop my summer pieces via link in bio | Linktree -> Amazon/LTK (localize to Indian Myntra linen + Amazon shades) |
| `VRE-086` | `VERIFIED_PUBLIC_VIDEO` | `@imdanielsimmons` | Quiet-luxury moody texture close-up & proportion showcase | The secret to effortless style isn't color — it's proportion | Save for aesthetic inspo • full links on store | Own D2C brand (danielsimmons.co) -> localize as 'Daniel Simmons Vibe on Myntra' |
| `VRE-087` | `VERIFIED_STOREFRONT_OR_REF` | `@parkeryorksmith` | POV 'Occasion-Based Outfit Math' link-hub reel | POV: Your girlfriend says 'wear something nice' in 10 mins | Save for emergencies • Comment 'DATE' for exact links | Direct.me/ShopMy hub pattern -> Wishlink 'Date Night Emergency' tab |
| `VRE-088` | `VERIFIED_STOREFRONT_OR_REF` | `@brandonbalfourr` | 3-tier price ladder comparison ($300 vs $1000 vs $2000 -> ₹) | ₹1,500 vs ₹4,000 vs ₹10,000 outfit — can you spot the difference? | Which wins? Comment 1/2/3 — DM links for the ₹1,500 fit | Linktree/Wishlink segmented by budget tier (highest clicks go to Tier 1) |
| `VRE-089` | `FORMAT_ARCHETYPE` | `@imdanielsimmons` | ASMR fabric-texture & garment-prep sensory reel (no VO) | Pure sound on: crisp cotton, leather snap, watch click ✨ | Comment 'LINK' for quiet-luxury budget links | Wishlink minimalist picks sheet |
| `VRE-090` | `FORMAT_ARCHETYPE` | `@parkeryorksmith` | 'Swap This For That' micro-elevation international format | Stop doing THIS ❌ -> Do THIS instead ✅ (3 quick swaps) | Save for your next shopping trip • Comment 'SWAP' | Wishlink 'Smart Upgrade Swaps' sheet |

### Category 10: Seasonal / Festive / Sale Drops (10)

| ID | Evidence | Handle | Topic | Illustrative 1–3s Hook (hypothesis) | Illustrative CTA / Keyword (hypothesis) | Proposed Affiliate Path (hypothesis) |
|---|---|---|---|---|---|---|
| `VRE-091` | `VERIFIED_PUBLIC_VIDEO` | `YT:TheStyleSteal` | Myntra EORS (End of Reason Sale) top-5 crazy deals | 5 crazy Myntra EORS deals selling out RIGHT NOW (50-70% off) | Comment 'EORS' fast before popular sizes vanish! | Wishlink/EarnKaro Myntra EORS collection (peak Q2/Q4 revenue window) |
| `VRE-092` | `VERIFIED_PUBLIC_VIDEO` | `YT:SubhojitLifestyle` | Top 10 bottomwear / joggers to grab in Myntra EORS | Don't waste your EORS budget — grab these top 10 joggers/bottoms | Save wishlist BEFORE midnight • links in description/DM | Myntra/EarnKaro EORS bottomwear wishlist link |
| `VRE-093` | `VERIFIED_PUBLIC_VIDEO` | `@sankalra` | ₹600 kurta for Diwali — festive budget steal (BeYourBest) | A ₹600 Diwali kurta that looks like ₹3,000?! Watch this | Comment 'DIWALI' for direct kurta link before stock ends | Wishlink storefront (wishlink.com/sankalra) festive tab |
| `VRE-094` | `VERIFIED_PUBLIC_VIDEO` | `YT:Myntra` | Must-have kurtas for Indian festive season (Myntra #shorts) | 3 must-have festive kurtas every Indian guy should own | Shop Myntra Festive Edit / comment 'FESTIVE' | Myntra festive affiliate link / Wishlink wedding sheet |
| `VRE-095` | `VERIFIED_PUBLIC_VIDEO` | `@sankalra` | Summer fashion trends 2026 — for Indian men only | 5 summer 2026 trends built specifically for INDIAN heat | Save for summer • Comment 'TREND' for budget links | Wishlink 2026 Summer Trends collection |
| `VRE-096` | `FORMAT_ARCHETYPE` | `@thefashionbuzzzz` | Amazon Great Indian / Flipkart BBD mega-sale cheat sheet | BBD vs Great Indian Festival — best men's steals under ₹999! | Comment 'SALE' for BOTH Amazon & Flipkart deal sheets | EarnKaro (Flipkart/Myntra) + Amazon Associates India dual sheet |
| `VRE-097` | `FORMAT_ARCHETYPE` | `@theformaledit` | Complete Indian Wedding Guest Capsule (Haldi -> Sangeet -> Reception) | 3 weddings, 1 smart budget — Haldi, Sangeet & Reception solved! | Save for shaadi season • Comment 'WEDDING' for all 3 links | Wishlink wedding-guest multi-event collection (high AOV!) |
| `VRE-098` | `FORMAT_ARCHETYPE` | `@fashionwithaniket` | Monsoon-proof Indian men's outfit survival guide | Rain ruining your fits? 4 monsoon-proof basics under ₹999 | Save before it pours • Comment 'RAIN' for budget links | Amazon India + Myntra monsoon essentials sheet |
| `VRE-099` | `FORMAT_ARCHETYPE` | `@vaibhav_aroraa` | Smart winter layering for Indian weather (mild vs North cold) | One winter guide for BOTH 20°C Mumbai & 6°C Delhi | Comment 'MUMBAI' or 'DELHI' for climate-matched links | Branched Wishlink auto-DM (mild layers vs heavy jackets) |
| `VRE-100` | `FORMAT_ARCHETYPE` | `@sameer_mark` | New Year's Eve / Goa vacation party outfit drop | 3 sharp NYE & Goa-trip fits so you don't end up in a boring tee | Comment 'GOA' or 'NYE' for full shopping links | Wishlink December trip/party collection |

---

## 9. Known Limitations (Audit, 2026-12-21)

1. **Video viewing is partial.** The 100 live IG reels in this file have metadata + captions only; the 40 YouTube references have URL/title/channel only; the 20 storefront/refs are not videos; the 40 archetypes have no video at all. A later pass frame-watched the **10 most-liked Reels** from the live sample (keyframes, not full playback; see `15` Part 11 and `data/watchlog-top10.csv`), so hook/pacing/audio observations exist for those 10 only. No CTA-sticker or product-tag observation exists anywhere.
2. **View counts are unknown for every reel.** `views` is blank / `NOT PUBLIC` in all 100 live rows. Rankings and ratios use public likes only and must never be read as reach or virality.
3. **Like-count source conflict (11 live rows):** page `og:description` showed a lower like count than the embedded payload used in the CSV; rows are flagged in `like_count_status`. Medians/ratios for `@thepacman82`, `@kyraonig`, `@thefashionbuzzzz`, `@sameer_mark`, `@vaibhav_aroraa` and ranks 18+ shift if the og counts are correct. Global effect recomputed: median visible likes is **3,791** with payload counts, **2,732.5** if all og counts are right, and **3,092** if the 11 conflicted rows are excluded; the Top-10 ordering is unchanged under all three treatments.
4. **Non-random, small sample:** up to 4 latest visible reels per handle (max 7 for `@theformaledit`); 3 of 30 handles had 0 reels in their latest posts. Not representative of each account's full catalogue or top performers.
5. **Point-in-time counts:** likes/comments are a single snapshot (`fetched_at_utc` 2026-12-22T03:07–03:12Z; labelled the 2026-12-21 pass) and will drift; the live status string keeps the 2026-12-21 local date.
6. **References not re-checked live:** the 20 storefront/ref URLs were verified in an earlier pass and not re-fetched in this audit; only the 40 YouTube oEmbed URLs were re-verified (40/40 live). Wishlink SKU counts quoted from the earlier pass (e.g., "16.8K SKUs") were not re-verified.
7. **Patterns and formulas are hypotheses:** Sections 4 and 5 are inferred proposals, untested on `fitcheck.diaries`; no A/B test, retention, click or conversion data exists.
8. **Audit scope:** counts, handles, URL shapes, dates, captions, comments, CTA flags and table/CSV consistency were machine-checked; creative quality of the proposed templates was not evaluated.

### User-Fillable Watch-Log Template (for the manual video pass)

Copy this header into a blank spreadsheet (e.g., the `Benchmarks` tab in `11-90-day-execution-roadmap.md`) and fill one row per reel while watching:

`reel_url | handle | format_category | observed_hook_text | hook_seconds_0_3 | cuts_or_transitions | audio_type | on_screen_text_overlay | product_visibility | cta_text | disclosure_present | watched_date | notes`

Use the exact URLs from `03-live-ig-reels-verified.csv` (Section 0); never mark a reel "watched" until you have actually viewed it. `FORMAT_ARCHETYPE` rows in the blueprint have no linked video and cannot be watched — use them only as hypotheses to test.
