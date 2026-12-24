# Phase 5: Affiliate Program Intelligence — `fitcheck.diaries`

**Account Context:** `fitcheck.diaries` | Beginner men's fashion Instagram account | India market | Funnel: Instagram Reels + Link-in-bio + Comment-to-DM automation  
**Verification Date:** `2026-12-21` (independent audit re-check `2026-12-21`; see `audit/agent-04-affiliate.md`)  
**Evidence Labels Used:**
- `[VERIFIED]` — Confirmed from official program pages, help docs, regulatory docs, or consistent current platform listings retrieved on `2026-12-21`.
- `[ESTIMATE]` — Illustrative earnings math, industry range synthesis, or secondary-source operational detail where official public documentation varies by tier/campaign.
- `[UNKNOWN / NOT DISCLOSED]` — Hidden behind login/application/dashboard, or not publicly specified in official documentation.

> [!IMPORTANT]
> **Critical Finding for December 2026:** Amazon Associates India's **Apparel & Accessories** fixed advertising fee rate is now **1.50%** (and **Shoes & Luggage: 1.25%**, **Watches: 1.75%**) per Table 1 of the December 2026 `affiliate-program.amazon.in` schedule revision `[VERIFIED]` — re-checked `2026-12-21` at `https://affiliate-program.amazon.in/help/operating/advertisingfees` (page headed "Advertising Rates (Dec 2026)"; the Nov 2026 table still paid **5.63%** on Apparel) and drastically lower than the outdated `9%` figure still circulated on older blogs. Meanwhile, **Flipkart's direct self-serve affiliate registration remains closed** to new individual sign-ups `[VERIFIED]` (re-checked `2026-12-21`: `https://affiliate.flipkart.com/registerme` loads only the navigation menu and footer, with no sign-up form), and Indian men's fashion creators largely monetize via **Myntra/AJIO/Flipkart/D2C routed through Creator-Commerce platforms (Wishlink, LehLah, HaulPack)** and **affiliate aggregators (EarnKaro, Cuelinks, Admitad)** `[ESTIMATE]` (synthesis of platform positioning; no market-share survey cited).

---

## 1. Quick Comparison Matrix

| Program / Platform | Current Status (`2026-12-21`) | Instagram Traffic Allowed? | Commission Range (Men's Fashion) | Cookie / Attribution | Payout Threshold | Payment Methods | Link Generation | Beginner Friendliness |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Amazon Associates India** (+ Influencer Program) | Active `[VERIFIED]` | Yes — Bio, Stories, opt-in DMs; register IG profile `[VERIFIED]` | **1.50%** Apparel & Accessories; **1.25%** Shoes/Luggage; **1.75%** Watches (Associates Table 1) `[VERIFIED]`; Influencer onsite content pays separate, lower Onsite rates `[ESTIMATE]` | **24 hr** click window (89–90 days if added to cart within 24h) `[VERIFIED]` | **₹1,000** (NEFT) / **₹2,500** (Cheque) `[VERIFIED]` | NEFT / Bank Transfer, Cheque (Net ~60 days) `[VERIFIED]` | SiteStripe (`amzn.to` / full Special Link) `[VERIFIED]` | **Medium** (3 qualifying sales in 180 days; low apparel payout) |
| **Flipkart Affiliate (Direct)** | **Closed to new direct sign-ups** (legacy accounts only) `[VERIFIED]` — official `/registerme` shows no sign-up form (checked 2026-12-21) | Legacy only; use networks instead `[VERIFIED]` | **8%** Fashion & Lifestyle — new **and** existing customers (Dec 2026 payout table) `[VERIFIED]` | **30-minute** single-session window (ends on 30 min, order placed, or third-party affiliate-link click) `[VERIFIED]` — official FAQ; app tracking only via deep links | **₹25,000** for both EFT and Gift Voucher (official Payment Information page) `[VERIFIED]` | Legacy EFT or Gift Voucher; payouts 30–60 days after order `[VERIFIED]` | Use EarnKaro / Admitad / Cuelinks / Wishlink instead `[VERIFIED]` | **N/A (Closed)** — access via networks |
| **Myntra (Ultimate Glam Clan + Affiliate)** | Active (in-app creator flow) `[VERIFIED]` | Yes — Reels, Stories, Collections `[VERIFIED]` | Up to **12%** at 2026 Affiliate launch (tier/category slabs in-app) `[ESTIMATE]` | **24 hr** (1 day), Last-Click (via standard Myntra tracking) `[VERIFIED]` | `[UNKNOWN / NOT DISCLOSED]` — in-app dashboard after KYC `[UNKNOWN / NOT DISCLOSED]` | Bank Transfer via Myntra dashboard after PAN/KYC `[VERIFIED]` | In-app Glam Clan link/storefront (unlocked after 3 approved posts) `[VERIFIED]` | **High** (no strict follower minimum) |
| **Myntra FWD / Style Squad** | Active (campaign/cohort-based) `[VERIFIED]` | Yes `[VERIFIED]` | Campaign/cohort-specific `[UNKNOWN / NOT DISCLOSED]` | `[UNKNOWN / NOT DISCLOSED]` | `[UNKNOWN / NOT DISCLOSED]` | Campaign-based `[UNKNOWN / NOT DISCLOSED]` | Curated/scouting/Glam Clan calls `[VERIFIED]` | **Low–Medium** (invite/cohort dependent) |
| **Meesho Creator Club** (`affiliate.meesho.com`) | Active `[VERIFIED]` | Yes — public IG Reels/bio/Stories `[VERIFIED]` | **4%–25%** catalogued items; ~**0.5%** non-catalogued `[VERIFIED]` | `[UNKNOWN / NOT DISCLOSED]` | `[UNKNOWN / NOT DISCLOSED]` (verify in creator dashboard) | Weekly automated Bank Transfer / UPI after KYC `[VERIFIED]` | Creator Club dashboard links `[VERIFIED]` | **High** (no strict follower minimum; budget audience) |
| **AJIO Ace (Direct)** | Active (direct landing page + network distribution) `[VERIFIED]` | Yes `[VERIFIED]` | **3.5%–15%** depending on campaign/new vs existing user `[ESTIMATE]` | **1–15 days** (network-dependent) `[ESTIMATE]` | Depends on network/portal `[UNKNOWN / NOT DISCLOSED]` | Network/portal payout `[UNKNOWN / NOT DISCLOSED]` | AJIO Ace / network deep-links `[VERIFIED]` | **Medium** (often easier via EarnKaro/Wishlink) |
| **EarnKaro** | Active `[VERIFIED]` | Yes — Bio, Stories, opt-in DMs (no paid ads!) `[VERIFIED]` | Brand-dependent: e.g., Myntra up to **10%** new / **4–5%** existing; AJIO up to **11%** new / **5%** existing; Flipkart up to **12%** `[VERIFIED]` | Brand-dependent (often session to **30 days** on select D2C) `[VERIFIED]` | **₹10** confirmed profit `[VERIFIED]` | NEFT / Bank Transfer (6–8 working days); UPI `[VERIFIED]` | "Make Link" tool (paste product URL) `[VERIFIED]` | **Very High** (lowest barrier, ₹10 payout) |
| **Cuelinks** (`cue.to`) | Active `[VERIFIED]` | Yes (if approved per campaign) `[VERIFIED]` | Brand-dependent: e.g., AJIO **4.5%–9%**, Flipkart **8%–12%**, Powerlook **9%–9.5%**, Beyoung **8.5%–9.4%**, Snitch **5.04%** `[VERIFIED]` | Campaign-specific (typically session to 30 days) `[VERIFIED]` | **₹500** INR (₹20,000 for non-Indian bank accounts) `[VERIFIED]` | Bank Transfer (NEFT/RTGS/IMPS); UPI `[VERIFIED]` (Net-60 typical) | Dashboard / Chrome ext / JS snippet / `cue.to` `[VERIFIED]` | **Medium–High** (better for blogs + link hubs) |
| **Admitad India** | Active `[VERIFIED]` | Yes (verify each campaign; some ban Telegram/incentive) `[VERIFIED]` | Brand-dependent: e.g., Flipkart up to **12.6%**, Bewakoof **14%–18%**, AJIO ~**6.72%**, Snitch **4.8%–6%** `[VERIFIED]` | Campaign-specific (e.g., Snitch **30 days**) `[VERIFIED]` | **\$30** via Earnings Wallet per Admitad blog; currency-specific minimums (~₹1,000 / \$20) cited by third parties — confirm in dashboard `[ESTIMATE]` | Bank / Wire Transfer (INR settlement) `[VERIFIED]` | Admitad deep-link generator / S2S `[VERIFIED]` | **Medium** (higher payout threshold & approvals) |
| **vCommission** | Active `[VERIFIED]` | Yes (subject to campaign approval) `[VERIFIED]` | Campaign-specific `[UNKNOWN / NOT DISCLOSED]` | Campaign-specific (**24 hr – 30 days**) `[ESTIMATE]` | **₹1,000** INR (`\$100` global) `[VERIFIED]` | NEFT / RTGS (India, Net-30 ~10th of month) `[VERIFIED]` | Network dashboard tracking links `[VERIFIED]` | **Low–Medium** (more performance-marketer oriented) |
| **Wishlink** | Active `[VERIFIED]` | **Yes — built for IG Reels + native Auto-DM ("Wishlink Engage")** `[VERIFIED]` | Not publicly disclosed — requires application/dashboard `[UNKNOWN / NOT DISCLOSED]` | `[UNKNOWN / NOT DISCLOSED]` (brand-dependent) | Not publicly disclosed — requires application/dashboard `[UNKNOWN / NOT DISCLOSED]` | Direct Bank Transfer (last day of month for brand-confirmed orders) `[VERIFIED]` | App/dashboard product links, collections & Auto-DM `[VERIFIED]` | **Very High** (best Day-1 IG fashion workflow) |
| **LehLah** (`lehlah.club`) | Active; ToS updated **28-Oct-2026** `[VERIFIED]` | **IG + YouTube content only** (Telegram/WhatsApp distribution excluded by ToS) `[VERIFIED]`; Auto-DM + storefront `[VERIFIED]` | Brand-specific % of net sales published in-app — exact slabs `[UNKNOWN / NOT DISCLOSED]` | `[UNKNOWN / NOT DISCLOSED]` (paid only after partner return window) | **₹500** INR wallet minimum `[VERIFIED]` | Bank Transfer (earned by 20th → withdraw on 15th of next month with invoice; auto cap ₹1,00,000) `[VERIFIED]` | App storefront / link-in-bio + Auto-DM `[VERIFIED]` | **High** (₹500 threshold + Auto-DM) — but note perpetual copyright assignment in ToS |
| **HaulPack** | Active `[VERIFIED]` | **Yes — built for IG + Auto-DM ("HaulPack Connect")** `[VERIFIED]` | Not publicly disclosed — requires application/dashboard `[UNKNOWN / NOT DISCLOSED]` | `[UNKNOWN / NOT DISCLOSED]` | `[UNKNOWN / NOT DISCLOSED]` — no official public threshold found; secondary tracker cites ₹100 (unverified) | Bank Transfer post-KYC per privacy policy; UPI `[ESTIMATE]` | App collections + Auto-DM `[VERIFIED]` | **High** (50+ brands incl. Myntra/Flipkart/Meesho/AJIO per HaulPack site/blogs; activation approval required) |
| **HYPD** (`hypd.store`) | Active (NOT shut down; verified operational) `[VERIFIED]` | **Yes — storefront + Auto-DM** `[VERIFIED]` | Not publicly disclosed — requires application/dashboard `[UNKNOWN / NOT DISCLOSED]` | `[UNKNOWN / NOT DISCLOSED]` | Not publicly disclosed — requires application/dashboard `[UNKNOWN / NOT DISCLOSED]` | INR payout via integrated bank/UPI `[VERIFIED]` | Creator Storefront + Spotlight/Collections + Auto-DM `[VERIFIED]` | **Medium–High** |

---

## 2. Detailed Program Deep-Dives (All 13 Required Attributes)

### 2.1 Amazon Associates India (`affiliate-program.amazon.in`)
1. **Current availability & verification date:** Active as of `2026-12-21`. Also operates the **Amazon Influencer Program** (custom storefront `amazon.in/shop/yourhandle`) as an extension of Associates `[VERIFIED]`.
2. **Eligibility requirements:** Active public website, mobile app, or approved social media account (Instagram Business/Creator account recommended for Influencer Program). Provisional acceptance requires **3 qualifying sales within 180 days** (personal orders do not count) before formal account review; failing closes the application `[VERIFIED]`.
3. **Instagram traffic eligibility (Bio/DM restrictions):** Allowed if your Instagram profile is registered and approved in Associates Central `[VERIFIED]`. Links are permitted in bio, Story Link stickers, and **Direct Messages ONLY when the recipient explicitly requested/opted in** (e.g., user comments `LINK` to trigger an automated reply). Cold/unsolicited bulk DMs are prohibited `[VERIFIED]`.
4. **Product catalog (men's fashion relevance):** Broad mass-market coverage across budget shirts, basic tees, denim, innerwear, footwear, watches, sunglasses, grooming, and luggage — high buyer trust in Tier 2/3 India, but weaker streetwear/trend curation than Myntra/Snitch/AJIO `[ESTIMATE]`.
5. **Commission structure:** Per official Table 1 (**December 2026 Advertising Fee Schedule** on `affiliate-program.amazon.in`):
   - **Apparel & Accessories** (grouped with Toys): **1.50%** `[VERIFIED]`
   - **Shoes & Luggage** (grouped with Home & Home Improvement): **1.25%** `[VERIFIED]`
   - **Watches** (grouped with Beauty & Luxury Beauty): **1.75%** `[VERIFIED]`
   - Calculated on qualifying revenue excluding shipping, taxes, gift-wrapping, rebates, and returns `[VERIFIED]`.
   - *Note:* Older blogs cite `9%` or intermediate `5.63%` (the Nov 2026 table paid 5.63% on Apparel) — verify your live Associates Central fee table at signup, as Amazon updates rates periodically `[VERIFIED]`.
   - **Influencer / onsite nuance:** Table 1 is the Associates standard schedule and does not mention Influencer accounts. Third-party trackers (Miles Insights, 16–20 Dec 2026) report that storefront/shared offsite links follow the standard table while content Amazon displays on its own pages pays per a separate, lower **Onsite Associates Commission Income Statement** (e.g., "All Other Categories" 0.50%, top rows ~0.90%) — confirm the applicable table in Associates Central before relying on 1.75% `[ESTIMATE]`.
6. **Cookie or attribution rules:** **24-hour** session/click window from click. If a user adds any eligible item to cart within 24 hours, that specific item remains tracked for **89–90 days** if checked out before cart expiry. Window ends early if user places an order or clicks another associate's link `[VERIFIED]`.
7. **Payout threshold:** **₹1,000** for NEFT bank transfer; **₹2,500** for physical cheque (unless customized higher) `[VERIFIED]`.
8. **Payment methods & tax notes:** **NEFT / Bank Transfer** (strongly recommended) or Cheque. Paid monthly **~60 days after end of month** earned; sub-threshold balances roll over `[VERIFIED]`. PAN submission required; **TDS deducted** per Indian income tax law (Section 194H: **2%** above ₹20,000/FY with valid PAN; **20%** without PAN) `[VERIFIED]`.
9. **Tracking system:** Amazon Associates Central proprietary reporting using Tracking IDs / Associate IDs embedded in Special Links `[VERIFIED]`.
10. **Restrictions:**
    - **Link shorteners (e.g., `bit.ly`):** You **must not** use a link-shortening service in a way that makes it unclear you are linking to an Amazon site; avoid cloaking/obscuring destinations `[VERIFIED]`. Use native SiteStripe short links (`amzn.to`) or full URLs `[VERIFIED]`.
    - **Paid ads / Boosted posts:** Operating agreement rules restrict running paid/boosted ads to earn commissions on Amazon affiliate links — do NOT boost Reels containing Amazon links `[VERIFIED]`.
    - **Trademark bidding / Self-orders:** Personal/self-purchases via own links do not qualify and violate policy; trademark/brand bidding prohibited `[VERIFIED]`.
    - **Unsolicited DMs / Closed groups:** Prohibited unless user-requested/opted-in `[VERIFIED]`.
11. **Product link generation workflow:** Log into Amazon.in → use **SiteStripe** toolbar at the top of any product page → click Text / Short Link to generate your Special Link containing your Tracking ID `[VERIFIED]`.
12. **Returns and cancellation impact:** Orders cancelled, refunded, or returned are deducted from qualifying revenue / commission payouts `[VERIFIED]`.
13. **Affiliate disclosure requirements:** Contractually requires account-level statement: **"As an Amazon Associate I earn from qualifying purchases."** (e.g., in Instagram bio) PLUS clear post/link-level disclosures (`#ad`, `#CommissionsEarned`, `(Paid Link)`, or Paid Partnership label) and full **ASCI / CCPA** compliance `[VERIFIED]`.

---

### 2.2 Flipkart Affiliate Program (`affiliate.flipkart.com`)
1. **Current availability & verification date:** **Direct self-serve new registrations remain CLOSED** as of `2026-12-21` (portal only serves existing/legacy approved accounts) `[VERIFIED]`. Active access for newcomers is **only via authorized third-party networks** (EarnKaro, Admitad, Cuelinks, HaulPack) `[VERIFIED]`.
2. **Eligibility requirements:** Direct: closed `[VERIFIED]`. Via networks: free signup with public Instagram/social handle `[VERIFIED]`.
3. **Instagram traffic eligibility:** Direct: N/A for new accounts. Via networks (EarnKaro/Admitad/Cuelinks/HaulPack): Yes, Instagram Bio/Stories/opt-in DMs allowed subject to each network's rules `[VERIFIED]`.
4. **Product catalog (men's fashion relevance):** Large budget/mass men's fashion & footwear catalog (strong during Big Billion Days and Tier 2/3 India price points) `[ESTIMATE]`.
5. **Commission structure:**
   - Legacy direct schedule (official Commissions page, "Referral payouts for orders in December 2026"): **8%** for Fashion & Lifestyle — same rate for new and existing customers, web and app (app tracking only via deep links) `[VERIFIED]`.
   - Via **EarnKaro**: up to **12%** (tiered profit-sharing slabs; baseline starts lower ~up to 8%) `[VERIFIED]`.
   - Via **Admitad**: up to **12.6%** per sale on influencer partnership CPS slabs `[VERIFIED]`.
   - Via **Cuelinks**: **8%–12%** depending on seasonal rate cards & tier `[VERIFIED]`.
6. **Cookie or attribution rules:** **Direct (official FAQ, checked 2026-12-21):** single-session window beginning at click-through and ending at the first of — **30 minutes** elapse, the customer places an order, or the customer follows a third-party affiliate-tagged link `[VERIFIED]`. Mobile-app tracking works **only via Deep-link Affiliate URLs** (official Commissions page note) `[VERIFIED]`. Network-level windows are set in each network's campaign terms `[UNKNOWN / NOT DISCLOSED]`.
7. **Payout threshold:** Legacy direct — **₹25,000** for both EFT and Gift Voucher per the official Payment Information page (an older FAQ page on the same site still lists ₹2,500 eGift / ₹5,000 EFT) `[VERIFIED]`. Via networks: **₹10** (EarnKaro), **₹500** (Cuelinks), Admitad `[ESTIMATE]` (see 2.8).
8. **Payment methods & tax notes:** Direct legacy: EFT or eGift Voucher; payouts made 30–60 days after order (30-day return hold) `[VERIFIED]`. Via networks: governed by the intermediary (NEFT/Bank Transfer/UPI; TDS 2% > ₹20k/FY with PAN). Flipkart's legacy page still cites 5% TDS under s.194H; the statutory rate is now 2% `[VERIFIED]`.
9. **Tracking system:** Network tracking (EarnKaro/Admitad/Cuelinks). Note: Flipkart deep links are important for mobile/app tracking; plain non-deep links may fail attribution `[VERIFIED]`.
10. **Restrictions:** Network-dependent — paid ads/brand bidding prohibited on EarnKaro and standard CPS terms; certain Admitad Flipkart influencer campaigns explicitly ban unauthorized Telegram channels `[VERIFIED]`.
11. **Product link generation workflow:** Copy Flipkart product URL → paste into EarnKaro "Make Link", Cuelinks/Admitad deep-link tool, or HaulPack app `[VERIFIED]`.
12. **Returns and cancellation impact:** Returns, cancellations, and COD refusals reverse pending commissions; direct legacy orders stay "Pending" for the 30-day return period and are paid only if not returned (official FAQ; payouts 30–60 days after order) `[VERIFIED]`.
13. **Affiliate disclosure requirements:** Must comply with **ASCI**, **CCPA**, and Instagram Paid Partnership label requirements `[VERIFIED]`.

---

### 2.3 Myntra Creator / Affiliate Ecosystem (Ultimate Glam Clan, FWD / Style Squad & Networks)
1. **Current availability & verification date:** Active as of `2026-12-21` via **(a)** in-app **Myntra Ultimate Glam Clan (UGC) + Affiliate feature** (Affiliate feature launched by Myntra in 2026; unlocks after 3 UGC posts), **(b)** **Myntra FWD / Style Squad** (campaign/cohort-based), and **(c)** **third-party affiliate networks** (EarnKaro, Cuelinks, Admitad, Wishlink, HaulPack) `[VERIFIED]`.
2. **Eligibility requirements:**
   - **Ultimate Glam Clan:** Active Myntra account + smartphone; **no strict minimum follower count**; must submit styling/review posts of items purchased from Myntra. **Affiliate link generation unlocks after 3 approved Ultimate Glam Clan posts** `[VERIFIED]`.
   - **FWD / Style Squad:** Curated/cohort-based via Myntra Studio, scouting agencies, or periodic open calls `[VERIFIED]`.
   - **Networks:** Free publisher signup with public IG account `[VERIFIED]`.
3. **Instagram traffic eligibility:** Yes — Reels, Stories, Bio collections, and opt-in DMs allowed `[VERIFIED]`.
4. **Product catalog (men's fashion relevance):** **Tier-1 relevance for Indian men's fashion** — hosts Roadster, HRX, Mast & Harbour, Highlanders, Wrogn, H&M, Zara-adjacent fast fashion, Snitch, Damensch, Powerlook, sneakers, watches, and Myntra FWD Gen-Z drops `[VERIFIED]`.
5. **Commission structure:**
   - **Ultimate Glam Clan:** Up to **12%** at the 2026 Affiliate launch (creator posts and Myntra blog coverage, May–Aug 2026); actual rate depends on creator tier and category `[ESTIMATE]`. *(Exact live slab table is inside app — verify in dashboard.)*
   - **EarnKaro:** Up to **10%** (new user) / **4%–5%** (existing user) depending on category/event `[VERIFIED]`.
   - **Admitad / Cuelinks / Wishlink:** Variable by campaign & new vs existing user `[UNKNOWN / NOT DISCLOSED]` for exact fixed Wishlink slabs.
6. **Cookie or attribution rules:** Standard Myntra tracking: **24 hours (1 day)**, **Last-Click attribution** `[VERIFIED]`. On EarnKaro, tracking appears within ~72 hours `[VERIFIED]`.
7. **Payout threshold:**
   - **Ultimate Glam Clan (in-app):** Not publicly disclosed — requires application/dashboard `[UNKNOWN / NOT DISCLOSED]`.
   - **Networks:** ₹10 (EarnKaro) / ₹500 (Cuelinks) `[VERIFIED]` / Admitad (see 2.8 — threshold `[ESTIMATE]`).
8. **Payment methods & tax notes:** In-app Glam Clan pays via bank transfer after PAN/KYC verification on a monthly cycle `[VERIFIED]`. Networks use NEFT/UPI/bank transfer with TDS compliance (2% > ₹20k/FY with PAN) `[VERIFIED]`.
9. **Tracking system:** Myntra native creator tracking (in-app) or network S2S/click-out tracking. Note: App redirects can occasionally break web-only aggregator links — check each platform's app-tracking note before scaling `[VERIFIED]`.
10. **Restrictions:** No trademark bidding, no unauthorized paid ads pointing to affiliate links (EarnKaro), no unauthorized coupon codes; exact Glam Clan terms live inside the Myntra app `[VERIFIED]`.
11. **Product link generation workflow:** In-app: Open Myntra App → Profile → Glam Clan/Studio → publish 3 approved posts → unlock Affiliate link/collection generator `[VERIFIED]`. Via EarnKaro/Wishlink: Paste Myntra product URL to generate shareable link `[VERIFIED]`.
12. **Returns and cancellation impact:** Pending hold typically **45–90 days** (~75 days on EarnKaro) to cover Myntra's return/exchange window; returned/cancelled orders void commission `[VERIFIED]`.
13. **Affiliate disclosure requirements:** Full **ASCI**, **CCPA**, and Instagram Paid Partnership label compliance `[VERIFIED]`.

---

### 2.4 Meesho Creator Club (`affiliate.meesho.com`)
1. **Current availability & verification date:** Active as of `2026-12-21` via official portal `affiliate.meesho.com` and in-app creator section `[VERIFIED]`.
2. **Eligibility requirements:** Indian resident, **18+ years old**, active **public** social media profile (Instagram/YouTube), **no strict minimum follower count**. Mandatory **PAN card** and bank account in own name matching PAN `[VERIFIED]`.
3. **Instagram traffic eligibility:** Yes — Reels, Shorts, Stories, Bio links, WhatsApp/Facebook `[VERIFIED]`.
4. **Product catalog (men's fashion relevance):** Ultra-budget/value men's fashion (oversized tees, shirts under ₹399–₹599, cargos, basics) — appeals to price-sensitive / Tier 2–3 audiences; quality consistency varies by seller, which can raise returns `[ESTIMATE]`.
5. **Commission structure:** **4%–25%** on catalogued products depending on category (fashion/beauty/home pay higher); **~0.5%** on non-catalogued items `[VERIFIED]`. Third-party networks like EarnKaro/Cuelinks occasionally carry Meesho campaigns up to ~15%–25% promotional terms `[ESTIMATE]`.
6. **Cookie or attribution rules:** `[UNKNOWN / NOT DISCLOSED]` — exact click window not publicly published outside portal terms.
7. **Payout threshold:** `[UNKNOWN / NOT DISCLOSED]` — not publicly confirmed on an official public FAQ page; verify inside `affiliate.meesho.com` dashboard `[UNKNOWN / NOT DISCLOSED]`.
8. **Payment methods & tax notes:** **Weekly automated payout cycle** directly to registered Indian bank account (matching PAN) after KYC verification. TDS deducted per Indian law when crossing thresholds `[VERIFIED]`.
9. **Tracking system:** Meesho Creator Club dashboard tracking links/tags `[VERIFIED]`.
10. **Restrictions:** Public profile required; exact paid-ad/brand-bidding rules inside portal terms `[UNKNOWN / NOT DISCLOSED]`.
11. **Product link generation workflow:** Log into Meesho Creator Club dashboard → pick high-converting catalog items → generate tracking link → share in IG Story/bio/DM `[VERIFIED]`.
12. **Returns and cancellation impact:** Commissions remain pending until **delivered AND return/exchange window closes**. High return rates in budget fashion directly reduce commissions to ₹0 per returned order `[VERIFIED]`.
13. **Affiliate disclosure requirements:** Must comply with **ASCI**, **CCPA**, and Instagram Paid Partnership label rules `[VERIFIED]`.

---

### 2.5 AJIO Ace Affiliate Program (`ajio.com` + Networks)
1. **Current availability & verification date:** Active as of `2026-12-21`, both via **AJIO Ace** direct partner landing page and major networks (**EarnKaro, Cuelinks, Admitad, Wishlink, HaulPack**) `[VERIFIED]`.
2. **Eligibility requirements:** Live public digital platform, social media channel (Instagram/YouTube), blog, or community; free registration `[VERIFIED]`.
3. **Instagram traffic eligibility:** Yes — fashion Reels, Stories, bio links, curated style lists `[VERIFIED]`.
4. **Product catalog (men's fashion relevance):** **Very high relevance** — 3M+ styles including DNMX, Netplay, Superdry, Jack & Jones, Levi's, Puma, Nike, Adidas, Marks & Spencer, and strong streetwear/athleisure `[VERIFIED]`.
5. **Commission structure:**
   - **EarnKaro:** Up to **11%** (new user) / up to **5%** (existing user) `[VERIFIED]`.
   - **Cuelinks:** **4.5%–9%** (new vs existing) `[VERIFIED]`.
   - **Admitad (`Ajio [CPS] IN`):** Averages up to **~6.72%** depending on tier/category `[VERIFIED]`.
   - **Direct AJIO Ace / other networks:** Range cited **3.5%–15%** depending on campaign `[ESTIMATE]` — verify exact live rate card in dashboard.
6. **Cookie or attribution rules:** Typically **1–15 days** depending on network infrastructure; Last-Click attribution `[ESTIMATE]`.
7. **Payout threshold:** Direct AJIO Ace: Not publicly disclosed — requires application/dashboard `[UNKNOWN / NOT DISCLOSED]`. Via networks: ₹10 (EarnKaro), ₹500 (Cuelinks) `[VERIFIED]`, Admitad (see 2.8 — threshold `[ESTIMATE]`).
8. **Payment methods & tax notes:** Network-dependent (NEFT/Bank/UPI; TDS 2% > ₹20k/FY with PAN) `[VERIFIED]`.
9. **Tracking system:** AJIO Ace or network CPS tracking (fast click tracking — ~5 min on EarnKaro) `[VERIFIED]`.
10. **Restrictions:** Trademark/PPC brand bidding prohibited; unauthorized coupon/cashback traffic restricted; misleading claims prohibited `[VERIFIED]`.
11. **Product link generation workflow:** Paste AJIO product URL into EarnKaro, Cuelinks, Admitad, or Wishlink/HaulPack `[VERIFIED]`.
12. **Returns and cancellation impact:** Long hold/validation window: **~45 days** from following month (Cuelinks), **~60 days** (EarnKaro), **~76 days average** (Admitad) to absorb AJIO's return/exchange cycle `[VERIFIED]`.
13. **Affiliate disclosure requirements:** Full **ASCI**, **CCPA**, and Instagram Paid Partnership compliance `[VERIFIED]`.

---

### 2.6 EarnKaro (`earnkaro.com`)
1. **Current availability & verification date:** Active as of `2026-12-21` `[VERIFIED]`.
2. **Eligibility requirements:** Free signup, no website/GST required upfront; ideal for beginners, students, and social creators `[VERIFIED]`.
3. **Instagram traffic eligibility:** Yes — Stories, Bio link tools, opt-in DMs allowed `[VERIFIED]`. Anti-spam rules prohibit unsolicited mass messaging `[VERIFIED]`.
4. **Product catalog (men's fashion relevance):** Multi-brand aggregator covering **Myntra, Flipkart, AJIO, The Souled Store, Bewakoof, Snitch, DaMENSCH, XYXX**, and more `[VERIFIED]`.
5. **Commission structure ("Profit Rates"):** Variable per retailer — examples retrieved `2026-12-21`:
   - Myntra: up to **10%** (new) / **4%–5%** (existing) `[VERIFIED]`
   - AJIO: up to **11%** (new) / **5%** (existing) `[VERIFIED]`
   - Flipkart Fashion: up to **12%** (tiered) `[VERIFIED]`
   - Bewakoof: **13%–14%** `[VERIFIED]`
   - DaMENSCH: flat **10%** (e.g., orders > ₹1,500) `[VERIFIED]`
   - Snitch: up to **6%** (new) / **~4.80%** (existing) `[VERIFIED]`
   - The Souled Store: ~**6%** `[VERIFIED]`
6. **Cookie or attribution rules:** Brand-dependent (often same-session up to **30 days** for select D2C like Bewakoof/The Souled Store). **Critical caveat:** Many retailers require purchases on **mobile web / desktop browser** rather than opening the native shopping app, or tracking can fail `[VERIFIED]`.
7. **Payout threshold:** **₹10** confirmed profit (lowest in India) `[VERIFIED]`.
8. **Payment methods & tax notes:** **NEFT / Bank Transfer** (6–8 working days after request) and UPI support cited `[VERIFIED]`. PAN required when crossing TDS threshold (2% > ₹20k/FY under Sec 194H; 20% without PAN) `[VERIFIED]`.
9. **Tracking system:** EarnKaro dashboard ("Pending" appears within minutes to 72 hours depending on brand) `[VERIFIED]`.
10. **Restrictions:** **Zero tolerance for paid ads** (Meta/Google/Instagram Ads pointing directly or indirectly to EarnKaro links); **strict ban on trademark/brand bidding**; no fake/unauthorized coupons; avoid unauthorized third-party link shorteners that break tracking/cloak destinations; anti-spam policy bans unsolicited bulk DMs `[VERIFIED]`.
11. **Product link generation workflow:** Copy product URL from retailer → open EarnKaro app/web "Make Link" → paste → share generated Profit Link `[VERIFIED]`.
12. **Returns and cancellation impact:** **30–90 days** validation window (e.g., AJIO ~60 days, DaMENSCH ~65 days, Myntra ~75 days); cancellations/returns cancel profit `[VERIFIED]`.
13. **Affiliate disclosure requirements:** Full **ASCI**, **CCPA**, and Instagram Paid Partnership compliance `[VERIFIED]`.

---

### 2.7 Cuelinks (`cuelinks.com` / `cue.to`)
1. **Current availability & verification date:** Active as of `2026-12-21` `[VERIFIED]`.
2. **Eligibility requirements:** Open to bloggers, content creators, influencers, deal/coupon sites, and media owners; individual merchant campaigns may require separate approval `[VERIFIED]`.
3. **Instagram traffic eligibility:** Yes, when approved for social media promotion on the specific merchant campaign `[VERIFIED]`.
4. **Product catalog (men's fashion relevance):** Covers **AJIO, Flipkart, Myntra, Snitch, Powerlook, Bewakoof, DaMENSCH, Beyoung, Bonkers Corner (intermittent), The House of Rare (Rare Rabbit)** `[VERIFIED]`.
5. **Commission structure:** Campaign-specific CPS rates (examples retrieved `2026-12-21`):
   - Flipkart Fashion: **8%–12%** `[VERIFIED]`
   - AJIO: **4.5%–9%** `[VERIFIED]`
   - Bewakoof: up to **~13.86%** `[VERIFIED]`
   - Powerlook: **9%–9.5%** `[VERIFIED]`
   - Beyoung: **~8.5%–9.4%** `[VERIFIED]`
   - Snitch: **~5.04%** `[VERIFIED]`
   - The House of Rare (Rare Rabbit): **~3.60%** `[VERIFIED]`
   - Bonkers Corner: **~3.5%–5.4%** (check live dashboard — status fluctuates) `[VERIFIED]`
6. **Cookie or attribution rules:** Defined per merchant campaign (commonly short session/1-day for marketplaces, up to 30 days on select D2C) `[VERIFIED]`.
7. **Payout threshold:** **₹500 INR** for Indian bank accounts; **₹20,000** for bank accounts outside India (official Cuelinks publishers page / help desk) `[VERIFIED]`.
8. **Payment methods & tax notes:** **Bank Transfer (NEFT/RTGS/IMPS)** (and UPI cited in publisher guides), typically **Net-60** cycle after merchant validation & collection `[VERIFIED]`. **TDS deducted** per Income Tax Act; publishers raise invoices; **GST (18%)** required only if turnover exceeds ₹20L/year (or applicable interstate rules) `[VERIFIED]`.
9. **Tracking system:** Cuelinks dashboard, JavaScript auto-link converter, Chrome extension, `cue.to` shortener `[VERIFIED]`.
10. **Restrictions:** Campaign-specific rules on PPC/brand bidding, coupons (only Cuelinks-listed/official coupons allowed), cashback/incentive restrictions, bulk/reselling bans `[VERIFIED]`.
11. **Product link generation workflow:** Paste product URL into Cuelinks Link Generator or use Chrome extension / JS snippet (for link-in-bio microsites/blogs) `[VERIFIED]`.
12. **Returns and cancellation impact:** Pending until merchant validates post-return window (e.g., ~45 days+ from following month) `[VERIFIED]`.
13. **Affiliate disclosure requirements:** Full **ASCI**, **CCPA**, and Instagram Paid Partnership compliance `[VERIFIED]`.

---

### 2.8 Admitad India (`admitad.com`)
1. **Current availability & verification date:** Active as of `2026-12-21` `[VERIFIED]`.
2. **Eligibility requirements:** Free publisher signup; must submit legitimate traffic sources (website/IG/YT) and get approved per advertiser campaign. Adult/hate/black-hat/MLM rejected `[VERIFIED]`.
3. **Instagram traffic eligibility:** Yes — submit IG handle; verify allowed traffic types per campaign (some explicitly ban Telegram or unauthorized channels) `[VERIFIED]`.
4. **Product catalog (men's fashion relevance):** Strong CPS catalog: **Flipkart, Myntra, AJIO, Bewakoof, The Souled Store, Snitch, Powerlook, Beyoung, Urban Monkey** `[VERIFIED]`.
5. **Commission structure:** Examples retrieved `2026-12-21`:
   - Bewakoof: **14%–18%** `[VERIFIED]`
   - Flipkart (Influencer CPS): up to **12.6%** `[VERIFIED]`
   - The Souled Store: **5%–10%** (varies by tier/new vs existing) `[ESTIMATE]`
   - AJIO `[CPS] IN`: up to **~6.72%** avg `[VERIFIED]`
   - Snitch: **4.8%–6%** `[VERIFIED]`
6. **Cookie or attribution rules:** Campaign-specific (e.g., Snitch **30 days**; Bewakoof uses S2S/web+app tracking) `[VERIFIED]`.
7. **Payout threshold:** **\$30** via Admitad Earnings Wallet per Admitad's own blog; however Admitad help cited by third parties lists currency-specific minimums (e.g., **₹1,000 / \$20**) and one 2026 review cites ₹2,000 — treat as `[ESTIMATE]` and confirm the INR minimum in the dashboard.
8. **Payment methods & tax notes:** Direct **Bank / Wire Transfer (INR)**; Express/Instant payout options available (subject to small processing fees) `[VERIFIED]`. **No GST mandatory** to join below ₹20L threshold; **PAN required** to avoid 20% TDS (standard **2%** under updated Sec 194H above ₹20k/FY; older Admitad pages still mention legacy 5%) `[VERIFIED]`.
9. **Tracking system:** Enterprise-grade dashboard with EPC metrics, deeplinking, SubIDs, and S2S postbacks `[VERIFIED]`.
10. **Restrictions:** Strict brand/trademark bidding bans, unauthorized coupon code restrictions, channel bans per campaign (e.g., forfeiting earnings for unauthorized Telegram use) `[VERIFIED]`.
11. **Product link generation workflow:** Apply to brand campaign → once approved, use Admitad Deeplink Generator or browser extension `[VERIFIED]`.
12. **Returns and cancellation impact:** Long hold periods (e.g., AJIO avg **~76 days** on Admitad) to validate against returns/cancellations `[VERIFIED]`.
13. **Affiliate disclosure requirements:** Full **ASCI**, **CCPA**, and Instagram Paid Partnership compliance `[VERIFIED]`.

---

### 2.9 vCommission (`vcommission.com`)
1. **Current availability & verification date:** Active as of `2026-12-21` `[VERIFIED]`.
2. **Eligibility requirements:** Publisher signup with valid traffic source submission and campaign approval `[VERIFIED]`.
3. **Instagram traffic eligibility:** Yes, subject to individual advertiser campaign rules `[VERIFIED]`.
4. **Product catalog (men's fashion relevance):** Hosts Flipkart and rotating e-commerce/fashion campaigns (Myntra/AJIO availability fluctuates by live contracts) `[VERIFIED]`.
5. **Commission structure:** Not publicly disclosed — requires application/dashboard (campaign-specific CPS rates) `[UNKNOWN / NOT DISCLOSED]`.
6. **Cookie or attribution rules:** Campaign-specific, typically **24 hours to 30 days**, Last-Click `[ESTIMATE]`.
7. **Payout threshold:** **₹1,000 INR** default approved-commission threshold (official Payments page; `\$100` for international affiliates) `[VERIFIED]` — one legacy FAQ page on the same site still lists ₹5,000, so confirm at signup.
8. **Payment methods & tax notes:** **NEFT / RTGS** (India), **Net-30** cycle processed around **10th of the month** (e.g., Jan validated earnings paid early March) `[VERIFIED]`. Global paid via wire/Tipalti `[VERIFIED]`. PAN/TDS applies (2% > ₹20k/FY with PAN; 20% without); GST (18%) only if turnover > ₹20L `[VERIFIED]`.
9. **Tracking system:** vCommission affiliate dashboard (SubIDs, postbacks, campaign metrics) `[VERIFIED]`.
10. **Restrictions:** Prohibits incentivized traffic (unless allowed), unauthorized coupons, trademark PPC bidding `[VERIFIED]`.
11. **Product link generation workflow:** Log into dashboard → apply to campaign → copy tracking link `[VERIFIED]`.
12. **Returns and cancellation impact:** Returns, cancellations, and COD refusals lead to commission reversal during advertiser validation `[VERIFIED]`.
13. **Affiliate disclosure requirements:** Full **ASCI**, **CCPA**, and Instagram Paid Partnership compliance `[VERIFIED]`.

---

### 2.10 Wishlink (`wishlink.com`)
1. **Current availability & verification date:** Active as of `2026-12-21` (Creatormon Pvt. Ltd.) `[VERIFIED]`.
2. **Eligibility requirements:** **18+**, **Indian resident**, and at least one linked social account (Instagram, YouTube or Facebook); Wishlink says it works with "creators big and small". Designed to allow creators to monetize from **Day 1** without high follower thresholds; specific brand collabs may have stricter criteria `[VERIFIED]` (wishlink.com; ToS eligibility clause).
3. **Instagram traffic eligibility:** **Built specifically for Instagram Reels + Auto-DM** via native **"Wishlink Engage"** tool (includes keyword comment triggers; "Follow First" option is widely reported in creator guides `[ESTIMATE]`). Wishlink displays a **Meta Business Partner** badge on its site `[VERIFIED]`.
4. **Product catalog (men's fashion relevance):** **250+ Indian retail & D2C brands**; public brand wall (checked `2026-12-21`) includes **Myntra, H&M, AJIO, Flipkart, Meesho, Snitch, Powerlook, Urbanic, Libas, Nykaa** `[VERIFIED]`. Brand onboarding/delisting is at Wishlink's discretion `[VERIFIED]`.
5. **Commission structure:** Not publicly disclosed — set per brand (varies by brand, category, and delivered order; plus rewards/bonuses). ToS §9: Wishlink may change commission structures for any brand without prior notice `[UNKNOWN / NOT DISCLOSED]`.
6. **Cookie or attribution rules:** **Varies by brand, set by agreement between Wishlink and each brand, and may change without prior notice** (ToS §7); Wishlink says its tracking infrastructure is designed to capture >95% of orders. Per-brand windows are `[UNKNOWN / NOT DISCLOSED]`.
7. **Payout threshold:** Not publicly disclosed — requires application/dashboard `[UNKNOWN / NOT DISCLOSED]`.
8. **Payment methods & tax notes:** Payments are processed on the **last day of each month** for commissions that brands confirm in that month (plus rewards/referrals), sent to the registered Indian bank account shortly after (wishlink.com FAQ) `[VERIFIED]`. Statutory **TDS applies** (s.194H: 2% > ₹20k/FY with PAN; **Form 16A**/26AS credit per law) — Wishlink-specific certificate mechanics are `[UNKNOWN / NOT DISCLOSED]`.
9. **Tracking system:** Wishlink Creator App dashboard (clicks, orders, brand confirmations, Engage DM analytics) `[VERIFIED]`.
10. **Restrictions (from creator ToS):** **Non-interference** — creators must not directly contact or engage Wishlink brands without Wishlink's prior written consent (Clause 10; breach may mean termination or withheld fees) `[VERIFIED]`; ASCI compliance is the creator's sole responsibility `[VERIFIED]`; qualifying purchases exclude returns/cancellations; paid-ad/coupon rules are not separately published `[UNKNOWN / NOT DISCLOSED]`.
11. **Product link generation workflow:** Paste brand product URLs into Wishlink app → create single links or curated collections → attach to Reels via **Wishlink Engage** keyword Auto-DM or bio storefront `[VERIFIED]`.
12. **Returns and cancellation impact:** Payouts only include **brand-confirmed orders net of returns/cancellations** (ToS); hold length varies by brand's confirmation cycle (~30–45 days typical) `[ESTIMATE]`.
13. **Affiliate disclosure requirements:** Full **ASCI**, **CCPA**, and Instagram Paid Partnership compliance — ToS puts ASCI compliance and indemnity on the creator `[VERIFIED]`.

---

### 2.11 LehLah (`lehlah.club`)
1. **Current availability & verification date:** Active as of `2026-12-21`; **Terms of Use updated 28-Oct-2026** (`https://lehlah.club/terms-and-conditions/`), operated by LehLah Styling Pvt. Ltd. Also runs a paid annual creator subscription (**LehLah Pro**, ToS §6A) for applying to paid/barter brand collaborations — distinct from free Icon Club affiliate membership `[VERIFIED]`.
2. **Eligibility requirements:** Creator account on Instagram/YouTube; **18+**; affiliate commission requires **Icon Club** approval — LehLah retains sole discretion to approve or deny an application, and separate Icon Club terms apply on acceptance (ToS §6) `[VERIFIED]`.
3. **Instagram traffic eligibility:** **Yes — but only content posted directly on Instagram and YouTube earns commission; distribution via Telegram, WhatsApp or other platforms is excluded** (ToS §6.6) `[VERIFIED]`. Native Auto-DM automation + custom creator storefront / link-in-bio `[VERIFIED]`.
4. **Product catalog (men's fashion relevance):** Partner brands and per-brand commission rates are published in-app and at `web.lehlah.club/brands` (ToS §6.2). Earlier secondary lists (Myntra, Flipkart, Nykaa, HUL) were not re-verified on that page during this audit — check live brand list `[ESTIMATE]`.
5. **Commission structure:** Brand-specific **% of net sales** (net of returns, taxes, other commissions and adjustments), published in-app/brand page; LehLah may modify rates at its discretion with notice to Icon Club members. Exact slabs require login `[UNKNOWN / NOT DISCLOSED]`.
6. **Cookie or attribution rules:** Attribution/cookie window not published in the ToS `[UNKNOWN / NOT DISCLOSED]`; commissions are computed on net sales via your affiliate links per calendar month and paid only after the partner return/refund period ends and the partner confirms final sales (ToS §6.3) `[VERIFIED]`.
7. **Payout threshold:** **₹500 INR** minimum wallet balance for withdrawal (ToS §6.4) `[VERIFIED]`. Commissions earned until the **20th** of a month become withdrawable on the **15th of the following month**, provided you raise an invoice before the withdrawal date; dashboard auto-withdrawal is capped at **₹1,00,000** (above that: manual request to support@lehlah.club) `[VERIFIED]`.
8. **Payment methods & tax notes:** Credited to the bank account registered in LehLah; **TDS deducted at payment** with a TDS certificate provided by LehLah (ToS §6.8) `[VERIFIED]`.
9. **Tracking system:** LehLah app dashboard (clicks, orders, commissions; AI brief tools "Ask LehLah") `[VERIFIED]`.
10. **Restrictions (from ToS):** IG/YouTube-only distribution (no Telegram/WhatsApp) `[VERIFIED]`; **creators irrevocably assign copyright in all uploaded content to LehLah in perpetuity** (Clause 13 — material if you want to reuse Reels on other platforms) `[VERIFIED]`; **AI-generated/modified content must be disclosed with an AI warning** (Clause 24.2) `[VERIFIED]`. Exact brand-bidding/coupon rules are `[UNKNOWN / NOT DISCLOSED]`.
11. **Product link generation workflow:** Generate product/storefront links in LehLah app → configure Auto-DM keyword trigger on Reel/post → publish on Instagram/YouTube `[VERIFIED]`.
12. **Returns and cancellation impact:** Returns/refunds/cancellations reduce net sales; commissions unlock only after the partner return/refund period ends and can be withheld or reversed (ToS §6.3) `[VERIFIED]`. Typical hold length is not published `[UNKNOWN / NOT DISCLOSED]`.
13. **Affiliate disclosure requirements:** Full **ASCI**, **CCPA**, and Instagram Paid Partnership compliance `[VERIFIED]`.

---

### 2.12 HaulPack (`haulpack.com`)
1. **Current availability & verification date:** Active as of `2026-12-21` (`haulpack.com` live, blog updated 2026; **HaulPack Connect** Auto-DM promoted on site) `[VERIFIED]`. Note: HaulPack's `/terms-and-conditions` and `/terms-conditions` pages returned no content when fetched on `2026-12-21`, so contractual terms below rely on site/blog content and secondary sources.
2. **Eligibility requirements:** Free signup; accommodates nano, micro, and macro creators. Full activation (before "HaulPack Connect" can be switched on) & certain brand campaigns require platform approval based on eligibility criteria `[VERIFIED]`.
3. **Instagram traffic eligibility:** **Yes — built-in Instagram Auto-DM ("HaulPack Connect")** for Reels, posts, and Stories `[VERIFIED]`.
4. **Product catalog (men's fashion relevance):** **50+ partner stores/brands** (HaulPack site); HaulPack blog posts cite collections from **Myntra, Flipkart, Meesho/Shopsy, AJIO, Amazon** `[VERIFIED]`.
5. **Commission structure:** Not publicly disclosed — requires application/dashboard (plus monthly incentive/bonus campaigns) `[UNKNOWN / NOT DISCLOSED]`.
6. **Cookie or attribution rules:** Not publicly disclosed — requires application/dashboard `[UNKNOWN / NOT DISCLOSED]`.
7. **Payout threshold:** `[UNKNOWN / NOT DISCLOSED]` — no official public threshold located. A secondary tracker (`extrape.com`) cites **₹100**, but HaulPack's own terms snippet attaches "Rs.100" to a **referral cash-back condition**, not a creator payout minimum — treat ₹100 as **unverified (removed)** and check wallet settings in-app.
8. **Payment methods & tax notes:** Privacy policy refers to wire transfer/payouts using bank account details (IFSC, account number) collected at payout; UPI is `[ESTIMATE]`. TDS per Indian law `[ESTIMATE]`.
9. **Tracking system:** HaulPack app dashboard `[VERIFIED]`.
10. **Restrictions:** Exact campaign-specific restrictions inside app T&Cs `[UNKNOWN / NOT DISCLOSED]`.
11. **Product link generation workflow:** Create curated collection/product link → Settings → Auto DM → select Reel/post → attach link + custom message → turn ON `[VERIFIED]`.
12. **Returns and cancellation impact:** Only confirmed delivered orders after brand return window payout `[ESTIMATE]`.
13. **Affiliate disclosure requirements:** Full **ASCI**, **CCPA**, and Instagram Paid Partnership compliance `[VERIFIED]`.

---

### 2.13 HYPD (`hypd.store`)
1. **Current availability & verification date:** **Active and operational** as of `2026-12-21` (Hypd Marketing Technologies Pvt. Ltd. — **has NOT shut down and has NOT been acquired**; apps & site actively updated) `[VERIFIED]`.
2. **Eligibility requirements:** Creator signup via HYPD Creator app + Instagram account connection `[VERIFIED]`.
3. **Instagram traffic eligibility:** Yes — custom multi-brand creator storefront + built-in Instagram **Auto-DM** keyword triggers `[VERIFIED]`.
4. **Product catalog (men's fashion relevance):** Multi-brand D2C/fashion/lifestyle/beauty aggregator via *Spotlight* and *Collections* `[VERIFIED]`.
5. **Commission structure:** Not publicly disclosed — requires application/dashboard `[UNKNOWN / NOT DISCLOSED]`.
6. **Cookie or attribution rules:** Not publicly disclosed — requires application/dashboard `[UNKNOWN / NOT DISCLOSED]`.
7. **Payout threshold:** Not publicly disclosed — requires application/dashboard `[UNKNOWN / NOT DISCLOSED]`.
8. **Payment methods & tax notes:** Paid in INR via integrated bank/UPI infrastructure post-KYC `[VERIFIED]`. TDS applies per Indian law `[ESTIMATE]`.
9. **Tracking system:** HYPD Creator app dashboard `[VERIFIED]`.
10. **Restrictions:** Manage Auto-DM keyword limits carefully (app updates occasionally note keyword config quirks) `[VERIFIED]`.
11. **Product link generation workflow:** Install HYPD Creator app → connect Instagram → curate items into Collections → configure Auto-DM trigger keywords `[VERIFIED]`.
12. **Returns and cancellation impact:** Pending **~30–60 days** pending brand validation against returns/cancellations `[ESTIMATE]`.
13. **Affiliate disclosure requirements:** Full **ASCI**, **CCPA**, and Instagram Paid Partnership compliance `[VERIFIED]`.

---

## 3. Direct D2C Indian Men's Fashion Brand Programs & Creator Platforms

Most Indian men's fashion D2C brands **do NOT run prominent self-hosted open direct affiliate portals** — instead, they distribute CPS affiliate links through **EarnKaro, Cuelinks, Admitad, and Wishlink**, while occasionally operating separate direct **creator/PR/gig squads** `[VERIFIED]`.

| Brand | Direct Public Affiliate Portal? | Best Active Affiliate Access | Verified Commission Rate | Cookie / Validation Notes | Direct Creator / Collab Program | Restrictions / Watchouts |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **The Souled Store** | No prominent self-hosted portal `[VERIFIED]` | **EarnKaro**, **Admitad** `[VERIFIED]` | **~6%** (EarnKaro) `[VERIFIED]`; **5%–10%** tiered (Admitad) `[ESTIMATE]` | **30-day** cookie typical on EarnKaro; tracks 24–48h `[VERIFIED]` | Case-by-case PR/influencer collabs `[ESTIMATE]` | Verify live Cuelinks status before linking `[VERIFIED]` |
| **Bewakoof** | No prominent self-hosted portal `[VERIFIED]` | **Admitad**, **EarnKaro**, **Cuelinks** `[VERIFIED]` | **14%–18%** (Admitad); **13%–14%** (EarnKaro); **~13.86%** (Cuelinks) `[VERIFIED]` | **30-day** cookie typical (EarnKaro); empty cart rule; Web+App S2S on Admitad `[VERIFIED]` | Case-by-case `[ESTIMATE]` | Strongest D2C commission % among major youth apparel brands |
| **Snitch** (`snitch.co.in`) | Direct GoAffPro portal **frequently paused** `[VERIFIED]` | **Wishlink**, **EarnKaro**, **Cuelinks**, **Admitad** `[VERIFIED]` | **Up to 6%** new / **~4.80%** returning (EarnKaro); **~5.04%** (Cuelinks); **4.8%–6%** (Admitad) `[VERIFIED]` | **30-day** cookie (Admitad); **Web/mWeb only** on most networks `[VERIFIED]` | **Snitch Creator Squad** (`snitch.com/join-creator-squad`, application page live) — secondary reports cite **1,000+ IG followers** and up to ~₹50,000/month; pay not published on the page `[ESTIMATE]` | Official coupons only; zero brand-keyword PPC bidding `[VERIFIED]` |
| **DaMENSCH** | No prominent self-hosted portal `[VERIFIED]` | **EarnKaro** (Cuelinks intermittent) `[VERIFIED]` | **Flat 10%** on orders (e.g., > ₹1,500 on EarnKaro) `[VERIFIED]` | Tracks ~1 hr; confirmation **~65 days** `[VERIFIED]` | Case-by-case `[ESTIMATE]` | Always verify live dashboard status — D2C campaigns pause/rotate `[VERIFIED]` |
| **Powerlook** (`powerlook.in`) | Network/creator-managed `[VERIFIED]` | **Cuelinks**, **Admitad**, **Wishlink** `[VERIFIED]` | **9%–9.5%** CPS (Cuelinks) `[VERIFIED]`; Wishlink dashboard `[UNKNOWN / NOT DISCLOSED]` | `[UNKNOWN / NOT DISCLOSED]` | Works actively with IG creators via **Wishlink** `[VERIFIED]` | No brand-keyword SEM, pop-ups, or unauthorized cashback `[VERIFIED]` |
| **Bonkers Corner** (`bonkerscorner.com`) | No open self-serve affiliate portal `[VERIFIED]` | **Cuelinks / Indoleads** (availability fluctuates) `[VERIFIED]` | **~3.5%–5.4%** CPS when live `[VERIFIED]` | Validated via backend (e.g., Unicommerce) `[VERIFIED]` | Direct barter/paid/custom-code collabs via `business@bonkerscorner.com` / `info@bonkerscorner.com` `[VERIFIED]` | Public network campaigns frequently paused; no brand bidding `[VERIFIED]` |
| **Rare Rabbit (The House of Rare)** | No prominent self-hosted portal `[VERIFIED]` | **Cuelinks** `[VERIFIED]` | **~3.60%** CPS (Cuelinks) `[VERIFIED]` | Standard web session tracking (no ad-blockers) `[VERIFIED]` | Direct influencer collabs `[ESTIMATE]` | **Do NOT confuse with *R for Rabbit* (baby brand)!** Generic/listed coupons only; no bulk/reselling/brand bidding `[VERIFIED]` |
| **XYXX** *(Bonus)* | Network-managed `[VERIFIED]` | **EarnKaro**, Admitad, Cuelinks `[VERIFIED]` | Historically up to **~30%** promo tiers on EarnKaro `[VERIFIED]` *(verify live slab)* | `[UNKNOWN / NOT DISCLOSED]` | Case-by-case `[ESTIMATE]` | High-margin men's innerwear/loungewear niche fit |
| **Beyoung** *(Bonus)* | Network-managed `[VERIFIED]` | **Cuelinks**, Admitad `[VERIFIED]` | **~8.5%–9.4%** CPS (Cuelinks) `[VERIFIED]` | `[UNKNOWN / NOT DISCLOSED]` | Case-by-case `[ESTIMATE]` | Network-listed coupons only; no bulk/reselling `[VERIFIED]` |
| **Urban Monkey** *(Bonus)* | Network-managed `[VERIFIED]` | **Admitad** / direct influencer outreach `[VERIFIED]` | Not publicly disclosed — requires application/dashboard `[UNKNOWN / NOT DISCLOSED]` | `[UNKNOWN / NOT DISCLOSED]` | Direct streetwear collabs `[ESTIMATE]` | Strong accessory fit (caps, eyewear, streetwear) |

---

## 4. Recommended Beginner Stack for `fitcheck.diaries`

### Why Commission Math Matters (Illustrative Example — ₹1,500 Men's Apparel Order)
*Zero returns assumed; rates are `[VERIFIED]` where cited, net payouts before 2% TDS if annual commission > ₹20,000.*

| Platform / Brand | Verified Rate | Gross Commission on ₹1,500 Order | Effective After ~30% Returns `[ESTIMATE]` |
| :--- | :--- | :--- | :--- |
| **Amazon Associates India** (Apparel & Accessories) | **1.50%** `[VERIFIED]` | ₹22.50 | ~₹15.75 |
| **Myntra** (Existing User via EarnKaro) | **4%–5%** `[VERIFIED]` | ₹60–₹75 | ~₹42–₹52.50 |
| **Myntra** (New User via EarnKaro) | **10%** `[VERIFIED]` | ₹150 | ~₹105 |
| **AJIO** (New User via EarnKaro) | **11%** `[VERIFIED]` | ₹165 | ~₹115.50 |
| **Flipkart Fashion** (via networks) | **8%–12.6%** `[VERIFIED]` | ₹120–₹189 | ~₹84–₹132.30 |
| **Powerlook** (via Cuelinks) | **9%–9.5%** `[VERIFIED]` | ₹135–₹142.50 | ~₹94.50–₹99.75 |
| **DaMENSCH** (orders > ₹1,500 via EarnKaro) | **10%** `[VERIFIED]` | ₹150 | ~₹105 |
| **Bewakoof** (via Admitad / EarnKaro) | **13%–18%** `[VERIFIED]` | ₹195–₹270 | ~₹136.50–₹189 |

> [!TIP]
> **Key Takeaway:** At a 1.50% apparel rate you need **~6–12× more Amazon apparel orders** to equal ONE **Bewakoof / DaMENSCH / Powerlook** order (DaMENSCH 10% = 6.7×; Powerlook 9–9.5% = 6–6.3×; Bewakoof 13–18% = 8.7–12×). Only use Amazon for **high-intent accessories/essentials/watches** (or as a backup when a product is Amazon-exclusive).

### Day 1 Beginner Stack (0–1,000 followers — Zero Friction, Auto-DM First)
1. **Primary Creator Hub + Auto-DM: Wishlink** *(test alongside **LehLah**, which publishes a ₹500 minimum payout in its ToS, or **HaulPack**; Wishlink's own payout threshold is not published, and HaulPack's is also undisclosed)*
   - *Why:* Reduces link-in-bio drop-off `[ESTIMATE]` by firing instant **"Comment LINK → Auto-DM"** replies on Reels using **Wishlink Engage** (Wishlink is a Meta Business Partner; the "Follow First" growth gate is reported by creator guides `[ESTIMATE]`). Wishlink's public brand wall (checked `2026-12-21`) includes Myntra, H&M, AJIO, Flipkart, Meesho, Snitch and Powerlook among 250+ brands; live per-brand availability and commission are set by Wishlink/brand and can change without notice `[VERIFIED]`.
2. **Backup Multi-Brand Cashflow: EarnKaro**
   - *Why:* **₹10 minimum payout** `[VERIFIED]` lets you verify your first real commission payout fast. Unlocks **Bewakoof (13%–14%), DaMENSCH (10%), AJIO (up to 11% new), Myntra (up to 10% new), Flipkart Fashion (up to 12%), The Souled Store (~6%), Snitch (up to 6%)**, and **XYXX** without waiting for high thresholds. *Important:* Never boost/run paid ads on posts containing EarnKaro links `[VERIFIED]`.
3. **In-App Creator Ownership: Myntra Ultimate Glam Clan**
   - *Why:* Publish 3 review posts of outfits you *already own* from Myntra to unlock Myntra's native affiliate feature `[VERIFIED]` — builds platform credibility and positions `fitcheck.diaries` for future **Myntra FWD / Style Squad** cohorts.
4. **Skip on Day 1 (or deprioritize):**
   - **Flipkart Direct** (closed) `[VERIFIED]`.
   - **Amazon Associates India** as primary apparel engine (**1.50%** apparel rate is terrible value per click + risks 180-day closure if you don't hit 3 qualifying sales) `[VERIFIED]`.
   - **vCommission** (more suited to paid media buyers/performance pros).

### Phase 2 Expansion Stack (1,000–10,000+ followers — Higher Payouts & Paid Gigs)
1. **Snitch Creator Squad** (`snitch.com/join-creator-squad`) — paid per-post gigs; secondary reports cite **1,000+ IG followers** and up to ~₹50,000/month, but rates are not on the public page — confirm in the application `[ESTIMATE]`.
2. **Cuelinks** — Add for **Powerlook (9%–9.5%), Beyoung (8.5%–9.4%), Rare Rabbit / House of Rare (3.6%), Bonkers Corner (when live)**, and a clean link-in-bio microsite/blog `[VERIFIED]`.
3. **Admitad India** — Upgrade **Bewakoof** links to **14%–18%** and unlock S2S/EPC tracking once your monthly confirmed earnings justify Admitad's payout threshold (**\$30** via Earnings Wallet per Admitad blog; confirm the INR minimum in-dashboard) `[ESTIMATE]`.
4. **Direct D2C Outreach** — Pitch barter/paid/custom-code deals to **Bonkers Corner** (`business@bonkerscorner.com`), **Powerlook**, **Urban Monkey**, and **XYXX** using your Reels save-rate & Auto-DM CTR screenshots.
5. **Amazon Influencer Program** *(optional)* — Apply once engagement is strong *specifically* for watches (`1.75%` standard table), grooming, budget basics, and storefront searchability — NOT primary apparel. Caveat: content Amazon places on its own product pages pays separate, lower **Onsite** rates `[ESTIMATE]`; the 1.75% applies to standard-table offsite links.

---

## 5. Compliance & Disclosure Checklist (India)

### A. ASCI (Advertising Standards Council of India) Influencer Rules `[VERIFIED]`
- [ ] **Material connection disclosure required** on EVERY Reel, Story, Carousel, or DM containing affiliate links, promo codes, gifted clothes, barter deals, or paid fees.
- [ ] **Use approved upfront labels:** `Advertisement` / `Ad` / `Sponsored` / `Collaboration` / `Partnership` / `Employee` / `Free gift` / `Affiliate` + Instagram's native `Paid partnership` label. Use English or the language of the post.
- [ ] **On-screen text overlay duration on Instagram Reels** (must be visible even with sound off):
  - Reels **≤ 15 seconds:** Label visible for **minimum 3 seconds**.
  - Reels **15 seconds to 2 minutes:** Label visible for **at least 1/3rd of the video length**.
  - Reels **> 2 minutes:** Label visible for the **entire duration** the product/brand is discussed.
- [ ] **Caption placement:** Put `#Ad` or `#Affiliate` **at the very beginning (first line)** — NEVER bury behind "Read more", at the end of captions, or inside hashtag blocks.
- [ ] **Bio-only disclosure is NOT enough** for individual Reels or Stories.

### B. CCPA India ("Endorsements Know-hows!" & Consumer Protection Act, 2019) `[VERIFIED]`
- [ ] **Due diligence:** Do not make unverified claims about fabric quality, sizing, durability, or discounts.
- [ ] **Statutory penalties (Section 21):**
  - **1st offense:** Fine up to **₹10,00,000 (₹10 Lakh)** + endorsement ban up to **1 year**.
  - **Repeat offense:** Fine up to **₹50,00,000 (₹50 Lakh)** + endorsement ban up to **3 years**.

### C. Instagram / Meta Policies & Auto-DM Rules `[VERIFIED]`
- [ ] Convert `fitcheck.diaries` to a **Professional (Creator or Business) Account** to access Paid Partnership tools.
- [ ] Turn on **"Paid partnership with"** label for posts containing affiliate links (business partner tag not strictly required for generic multi-brand affiliate links, but the disclosure label itself IS required).
- [ ] For Comment-to-DM automation use **only** tools that send DMs through Meta's official messaging APIs — e.g., **Wishlink Engage** (Wishlink displays a Meta Business Partner badge on its site `[VERIFIED]`) or ManyChat; confirm LehLah / HaulPack Connect operate on official API access before connecting an account — **never** unauthorized scraping/auto-clicker bots.
- [ ] Only trigger DMs via **user opt-in** (e.g., user comments `LINK` / `FIT`); never cold-spam DMs or send identical rapid-fire links without natural pacing.

### D. Amazon Associates India Operating Agreement Pitfalls `[VERIFIED]`
- [ ] Register `instagram.com/fitcheck.diaries` inside Associates Central **before** posting links.
- [ ] Add exact profile statement: **`As an Amazon Associate I earn from qualifying purchases.`** in your IG bio (or bio hub).
- [ ] **NO deceptive link shorteners** (do not cloak Amazon URLs behind `bit.ly` where the Amazon destination is unclear; use SiteStripe `amzn.to` or full links).
- [ ] **NO boosting / paid ads** on Reels or Stories containing Amazon affiliate links.
- [ ] **NO personal/self-orders** using your own affiliate links.
- [ ] Hit **3 qualifying sales within 180 days** or account will be closed.

### E. India Tax & Compliance Notes (TDS / GST) `[VERIFIED]`
- [ ] Submit valid **PAN** matching your bank account name on every platform/network.
- [ ] **TDS on commission (s.194H; renumbered s.393(1) under the Income-tax Act, 2025 for payments from 1 Apr 2026):** **2%** on aggregate commission exceeding **₹20,000 per financial year** per deductor (rate cut from 5% effective Oct 1, 2024; threshold raised from ₹15,000 effective Apr 1, 2025). **Without valid PAN, TDS jumps to 20%** (Section 206AA). Note some legacy platform pages (e.g., Flipkart's affiliate FAQ) still show the old 5% rate.
- [ ] Collect **Form 16A** quarterly/annually and reconcile with **Form 26AS / AIS** when filing ITR.
- [ ] **GST:** **NOT required to start.** Registration (and 18% GST invoicing on networks like Cuelinks/vCommission) is mandatory once aggregate annual turnover exceeds **₹20 lakh** (₹10 lakh in special category states; verify with a CA if earning interstate/foreign income).

---

## 6. Sources Table

*Note: Official rows list the exact pages fetched or re-checked on `2026-12-21` (audit re-verification). Rows marked Secondary are third-party guides/trackers used only where official pages are silent or login-gated; claims resting on them are labelled `[ESTIMATE]` or `[UNKNOWN / NOT DISCLOSED]` in the body.*

| Source / Entity | Type | Official Domain / Verified URL | Key Claims Verified |
| :--- | :--- | :--- | :--- |
| Amazon Associates India | Official | `https://affiliate-program.amazon.in/help/operating/advertisingfees` (mirror: `/help/node/topic/GRXPHT8U84RAYDXZ`) | Re-checked 2026-12-21: Table 1 "Advertising Rates (Dec 2026)" — **1.50%** Apparel & Accessories, **1.25%** Shoes/Luggage, **1.75%** Watches; no "All Other Categories" row; 24h cookie / 89–90d cart, ₹1,000 NEFT / ₹2,500 cheque, 180d/3-sale rule, link shortener & disclosure rules (help topics `GKDG94FQSRXSJCGK`, `GP8Z3AZ27ZFHTEUL`, `GA2SESM2ZTDMTJZF`) |
| Amazon Onsite / Influencer rates | Secondary tracker | `https://milesinsights.com/amazon-associates-india-commission-rates` (20 Dec 2026) | Nov 2026 → Dec 2026 rate cut (Apparel 5.63% → 1.50%); separate lower **Onsite** table (All Other Categories 0.50%, top rows 0.90%); fee page is silent on Influencer accounts |
| Flipkart Affiliate | Official | `https://affiliate.flipkart.com/registerme`, `/commissions`, `/faq`, `/faqs`, `/payment-information` | Re-checked 2026-12-21: `/registerme` has no sign-up form (new direct sign-ups closed); Dec 2026 commissions: Fashion & Lifestyle **8%** (new & existing, web + app deep links); **30-minute** session cookie; **₹25,000** EFT/Gift-Voucher threshold; 30-day return hold, payouts 30–60 days; legacy page cites 5% TDS |
| Myntra (Glam Clan / FWD) | Official + coverage | `myntra.com`; `blog.myntra.com` (2026 Affiliate launch release) | Ultimate Glam Clan Affiliate feature unlocks after 3 UGC posts; up to 12% reported at launch; FWD Gen-Z ecosystem |
| Meesho Creator Club | Official | `https://affiliate.meesho.com` | Official creator portal ("Promote Meesho products & Earn commission", 10K+ creators); 4%–25% / ~0.5% non-catalog bands consistently reported by secondary guides |
| AJIO Ace | Official | `ajio.com` | Direct AJIO Ace partner program landing page (3M+ styles) |
| EarnKaro | Official | `https://earnkaro.com/terms-conditions` | Re-checked 2026-12-21: **₹10** min profit threshold, bank transfer/UPI, validation up to 90 days or more, 18+, zero-tolerance paid-ads & brand-bidding ban, anti-spam; Myntra/AJIO/Flipkart/Bewakoof/DaMENSCH/Snitch/TSS rates from dashboard listings |
| Cuelinks | Official | `https://cuelinks.com/publishers`, `https://cuelinks.com/terms`, `https://cue.to` | **₹500** INR payout (**₹20,000** non-Indian bank accounts), Net-60, GST/TDS policy, AJIO/Flipkart/Snitch/Powerlook/Beyoung/Bonkers/House of Rare CPS rates |
| Admitad India | Official | `https://www.admitad.com/terms-for-publishers-india-entities`; `admitad.com/blog/flipkart-affiliate-program/` | Publisher ToS (18+, TDS, GST invoices); blog cites **\$30** Earnings Wallet minimum; third-party help citations give currency-specific minimums (~₹1,000 / \$20) — verify in dashboard |
| vCommission | Official | `https://vcommission.com/payments`, `https://vcommission.com/faq` | Default threshold **₹1,000** approved commissions, NEFT/RTGS only for Indian affiliates; legacy `/faqs` page still lists ₹5,000 — confirm at signup |
| Wishlink | Official | `https://wishlink.com`, `https://wishlink.com/w/terms-of-service` | 18+ Indian residents; 250+ brands (Myntra, H&M, AJIO, Flipkart, Meesho, Snitch, Powerlook on brand wall); last-day-of-month payouts after brand confirmation; Wishlink Engage Auto-DM; Meta Business Partner badge; ToS: brand-specific attribution, non-interference clause, discretionary commissions |
| LehLah | Official | `https://lehlah.club/terms-and-conditions/` (updated 28-Oct-2026) | Icon Club approval at LehLah's discretion; **₹500** wallet minimum; earned-by-20th → withdraw 15th next month with invoice; auto cap ₹1,00,000; IG/YouTube-only distribution; TDS + certificate; perpetual copyright assignment (Cl. 13); AI-content disclosure; LehLah Pro paid subscription |
| HaulPack | Official | `https://haulpack.com` (terms pages `/terms-and-conditions`, `/terms-conditions` returned empty 2026-12-21) | 50+ partner stores/brands, HaulPack Connect Auto-DM, activation approval; privacy policy cites wire/bank payouts; payout threshold not publicly confirmed |
| HYPD | Official | `https://hypd.store` | Active status (not shut down/acquired) — Hypd Creators app v2.5.7 updated 11 Sep 2026 (AppBrain); INR creator storefront + Auto-DM |
| Snitch / Creator Squad | Official + secondary | `https://snitch.com/join-creator-squad` | Application page live; GoAffPro direct portal frequently paused; 1,000+ follower threshold and ~₹50K/month pay reported by secondary sources only |
| Powerlook | Official | `powerlook.in` | Brand storefront; network-managed via Cuelinks/Admitad/Wishlink |
| Bonkers Corner | Official | `https://www.bonkerscorner.com` | Direct collab emails (`business@bonkerscorner.com`, `info@bonkerscorner.com`) |
| The House of Rare (Rare Rabbit) | Official | `thehouseofrare.com` | Parent company of Rare Rabbit (distinct from *R for Rabbit*) |
| ASCI India | Regulatory / Official | `ascionline.in` | Influencer guidelines, approved labels, Reel on-screen durations (3s / 1/3rd / full) |
| Dept. of Consumer Affairs / CCPA | Regulatory / Official | `consumeraffairs.gov.in` / `pib.gov.in` | *Endorsements Know-hows!* (Jan 2023), CPA 2019 Sec 21 penalties (₹10L/1yr; ₹50L/3yr) |
| Meta / Instagram Help Center | Platform / Official | `facebook.com` | Branded Content / Paid Partnership label requirement for affiliate links |
| India Tax Guidance (commission TDS) | Secondary / Legal | `taxguru.in`, `taxclue.in`, `coraa.ai` (re-checked 2026-12-21) | TDS rate **2%** (eff. Oct 1, 2024), threshold **₹20,000/FY** (eff. Apr 1, 2025), 20% w/o PAN; s.194H renumbered s.393(1) under the Income-tax Act, 2025 for payments from 1 Apr 2026 |
| HaulPack payout tracker (unverified) | Secondary | `extrape.com` | Cites ₹100 — **not** confirmed by HaulPack; HaulPack terms snippet ties "Rs.100" to a referral cash-back condition → treated as `[UNKNOWN / NOT DISCLOSED]` |
| Amazon / Flipkart / Myntra / Meesho Guides | Secondary | `amawp.com`, `affiblocks.com`, `ecomvanshika.com`, `fitlinks.in`, `tadlo.ai`, `getmerank.com`, `octaadsmedia.com`, `trendweave.com`, `realcash.in`, `grabcash.in` | Cross-verification of historical vs current status, hold windows, and app onboarding flows |
