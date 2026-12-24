## 0. Live Instagram Reel Sample — 100 Real Public Reels (Fetched 2026-12-21 UTC)

**Companion dataset:** [`03-live-ig-reels-verified.csv`](03-live-ig-reels-verified.csv) — **100 real Instagram Reels** across **27 competitor accounts**, every row opened individually on its public `instagram.com/<handle>/reel/<code>/` page in a logged-out Chromium browser (Playwright, no login, no cookies).

**What is recorded verbatim vs. unavailable:**
- **Exact at fetch:** canonical reel URL, publish date (`taken_at`), public like count, public comment count, caption text, paid-partnership flag, coauthors, and the creator's live follower count.
- **NOT available anonymously:** play/view counts, impressions, reach, saves/shares. Instagram does not expose view counts on logged-out reel pages; the `views` column is therefore intentionally blank and labelled `NOT PUBLIC`. No view number is estimated.

- **Sample totals:** 100 reels · 22 captions contain an explicit link/comment/DM/shop CTA · 0 carry a visible paid-partnership label · **24 reels had like counts hidden by the creator** (likes left blank, not reported) · median visible likes **3,791** (n=76), mean **21,654**.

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

> **Reading the engagement ratio:** median likes ÷ live followers is shown only as a scale-free comparison across sampled Reels — it is **not** a view rate, reach rate, or conversion rate, and small samples (1–4 reels per account) are directional only. Accounts with zero sampled Reels posted only carousels/static images in their latest 12 visible posts (`@sankalra`, `@mens_grooming_station`, `@outfitgrid`) or were replaced/unavailable earlier.

**Format observations that are verifiable from the live payloads:**

- **Editorial carousels dominate some large Indian styling accounts:** `@sankalra`'s latest 12 visible posts are 12/12 carousels; `@outfitgrid` is 12/12 static/carousel; `@mens_grooming_station` is 12/12 static and dormant since Mar 2023.
- **Reel-first affiliate operators:** `@harguniofficial` (11/12 clips, daily posting), `@fitsbyaman` (10/12 clips), `@manly.looks` (6 clips + 6 carousels), `@that_lifestyle_guy` (12/12 clips), `@_abix_` (11/12 clips), `@mr.mnv` (11/12 clips), `@brandonbalfourr` (11/12 clips), `@parkeryorksmith` (11/12 clips).
- **International format leaders post near-daily Reels** (`@parkeryorksmith` 11 clips in latest 12 with dates Dec 10–21; `@brandonbalfourr` 11 clips Dec 4–21; `@imdanielsimmons` 8 clips Nov 19–Dec 21) — volume plus strong link-in-bio rails.
