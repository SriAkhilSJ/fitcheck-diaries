# Phase 9 — Business Economics & Scenario Model (`fitcheck.diaries`)

> **CRITICAL DISCLAIMER:** Every figure below is an **illustrative scenario model built from explicitly labeled assumptions** — NOT a revenue guarantee, NOT a promise of earnings, and NOT based on unverified influencer income screenshots. Actual affiliate earnings depend heavily on real reach, audience intent, program commission rates (verified separately in `04-affiliate-programs-comparison.md`), stock availability, and Indian fashion return/cancellation rates.

---

## 1. Core Economic Formula

```text
Monthly Views (not unique reach) = Reels Published × Avg Views per Reel
Profile Visits = Monthly Views × Profile Visit Rate                    [diagnostic branch — not a multiplier]
Total Link Clicks = Monthly Views × Combined View-to-Click Rate       [DM auto-reply clicks + bio-link clicks as % of views]
Merchant Visits ≈ Total Link Clicks                                    [assumes every outbound click loads the merchant page; failed app redirects / tracking loss are absorbed into the conversion rate]
Pending Orders = Total Link Clicks × Click-to-Order Conversion Rate
Confirmed Orders = Pending Orders × (1 − Return/Cancellation Rate)
Commission per Order = Avg Order Value (AOV) × Effective Commission Rate
Gross Confirmed Commission = Confirmed Orders × Commission per Order   [pre-TDS, pre-income-tax]
Net Operating Profit = Gross Confirmed Commission − Monthly Operating Cost
```

*(Naming notes: (a) "Effective Commission Rate" is your blended post-platform cut across marketplaces, D2C brands, and networks — not a single headline "up to X%" banner. (b) AOV is the qualifying pre-tax, ex-shipping product value on which the network pays. (c) Top-of-funnel is **views**, not unique **reach**; if your dashboard reports reach, convert reach → views using your measured views-per-reach ratio before applying these rates. (d) Profile visits are tracked because they validate bio-link intent, but DM auto-reply clicks bypass the profile, so clicks are modeled directly off views. The implied clicks per 100 profile visits are shown in the derivation ledger below.)*

---

## 2. Illustrative Monthly Cost Structure (Minimal-Budget Entry)

| Cost Line Item | MVP / Zero-Budget Stage (Month 1–2) | Growth Stage (Month 3–6) | Scaled Stage (Month 6–12) |
|---|---|---|---|
| Domain / Static Link Hub (GitHub Pages / Vercel / Wishlink) | ₹0 | ₹0–₹100 (amortized `.in`/`.com` domain) | ₹100 |
| Video Editing (VN / Instagram Edits / DaVinci Resolve Free / HyperFrames) | ₹0 | ₹0 | ₹0–₹700 (optional) |
| Graphics (Canva Free / Figma Free) | ₹0 | ₹0–₹500 (optional Canva Pro) | ₹500 |
| AI Scripting / Image Tools (Free tiers / open-source; **No Google Flow**) | ₹0 | ₹0–₹800 | ₹1,500 |
| Comment-to-DM Tool (Wishlink Engage / Zorcha Free / SuperProfile / LinkDM Free → paid tier) | ₹0 | ₹0–₹1,250 | ₹1,500 |
| Phone / Internet incremental allocation | ₹500 | ₹500 | ₹500 |
| Sample Product Purchases (optional — NOT required for curation!) | ₹0 | ₹0 | ₹0–₹2,000+ *(optional)* |
| **Total Monthly Cash Cost (excl. optional clothing buys)** | **₹500** | **₹500 – ₹3,150** | **₹600 – ₹4,800** |

*How the totals are built (low = only mandatory lines; high = every optional paid line at its upper bound):*
- *MVP: ₹500 phone/internet allocation; all tools on free tiers → **₹500** (the earlier "₹0 – ₹500" range was wrong because the ₹500 phone allocation is a fixed cost even in Month 1).*
- *Growth: low = ₹500 phone; high = ₹100 domain + ₹500 Canva Pro + ₹800 AI tools + ₹1,250 DM tool + ₹500 phone = **₹3,150** (earlier "₹3,850" did not reconcile to the line items).*
- *Scaled: low = ₹100 domain + ₹500 phone = **₹600**; high = ₹100 + ₹700 editing + ₹500 Canva Pro + ₹1,500 AI tools + ₹1,500 DM tool + ₹500 phone = **₹4,800** (earlier "₹4,300 – ₹6,300" did not reconcile to the line items).*

*(Tool cost figures above are planning estimates `[ESTIMATE]` — verify exact live subscription pricing in `05-workflows-and-youtube-library.md` before paying for anything. The scenario operating costs used in Section 3 — ₹500 / ₹1,200 / ₹4,500 — each sit inside these corrected ranges.)*

---

## 3. Three Monthly Scenario Models (`[ESTIMATE / HYPOTHESIS]`)

> **Important Time Context:** Do NOT expect even the "Conservative" steady-state figures in Week 1. New Instagram accounts typically need consistent testing across 30–90+ days just to discover winning hooks and stabilize distribution.

| Metric | Conservative (Early Traction) | Moderate (Consistent Series + DM Funnel) | Optimistic (Mature Audience / Sale Months) | Evidence Label |
|---|---|---|---|---|
| Reels Published / Month | 30 | 30 | 30 | Operational target |
| Avg Views per Reel | 1,500 | 12,000 | 40,000 | `[HYPOTHESIS]` |
| **Total Monthly Views** | **45,000** | **360,000** | **1,200,000** | Calculated |
| Profile Visit Rate (% of views) | 2.0% | 3.0% | 3.5% | `[ESTIMATE]` |
| Profile Visits | 900 | 10,800 | 42,000 | Calculated |
| Combined Link Click Rate (% of views, DM + Bio) | 0.4% | 0.8% | 1.2% | `[ESTIMATE]` |
| **Total Affiliate Link Clicks** | **180** | **2,880** | **14,400** | Calculated |
| Merchant Conversion Rate (% of clicks → orders) | 2.0% | 2.5% | 3.0% | `[HYPOTHESIS]` |
| Pending Orders | 3.6 | 72.0 | 432.0 | Calculated |
| Return / Cancellation Rate (Indian apparel!) | 30% | 25% | 22% | `[ESTIMATE]` |
| **Confirmed Net Orders** | **2.52** | **54.00** | **336.96** | Calculated |
| Avg Order Value (AOV) | ₹950 | ₹1,150 | ₹1,300 | `[HYPOTHESIS]` |
| Blended Effective Commission Rate | 5.0% | 6.5% | 7.5% | `[HYPOTHESIS — anchored to rates in 04]` |
| Commission per Confirmed Order | ₹47.50 | ₹74.75 | ₹97.50 | Calculated |
| **Gross Confirmed Commission (pre-TDS)** | **₹119.70** | **₹4,036.50** | **₹32,853.60** | Calculated |
| Effective Earnings Per Click (EPC = gross ÷ link clicks) | ₹0.67 | ₹1.40 | ₹2.28 | Calculated |
| RPM (gross ÷ monthly views × 1,000) | ₹2.66 | ₹11.21 | ₹27.38 | Calculated |
| Assumed Monthly Operating Cost | ₹500 | ₹1,200 | ₹4,500 | `[ESTIMATE]` (within Section 2 ranges) |
| **Net Monthly Profit / (Loss), pre-TDS** | **−₹380.30** | **+₹2,836.50** | **+₹28,353.60** | Calculated |
| Payout Timing & Tax Reality | Likely **below** payout thresholds (except EarnKaro ₹10; HaulPack threshold undisclosed) — expect first payout only after validation lag | Clears network thresholds, but paid only after 30–90 day return-validation window | Regular payouts; **TDS u/s 194H: 2% above ₹20,000/FY w/ PAN** (20% w/o PAN) — withheld from payout, creditable against income tax; GST not required below ₹20L turnover | Tax/threshold facts verified in `04`; timing `[ESTIMATE]` |

**How the three scenarios are assumed (explicit, correlated assumptions — `[HYPOTHESIS]`):**
- **Views per Reel are averages (mean, not median):** 1,500 / 12,000 / 40,000. A single viral outlier can pull the mean far above the median, so validate projections against your **median** Reel (Section 6). The Optimistic 40,000 average is an upper-bound case, not a typical first-year outcome. Views are counted per view, not per unique account.
- **Assumptions move together on purpose (not independent):** as the account matures, the model assumes better audience-product fit (click rate 0.4% → 0.8% → 1.2%; click-to-order 2.0% → 2.5% → 3.0%; returns 30% → 25% → 22%) and higher AOV (₹950 → ₹1,150 → ₹1,300 via outfit bundles). Each step is plausible directionally but unproven for this account — treat the Optimistic column as a stretch case, not a forecast.
- **Blended commission rates vs. `04-affiliate-programs-comparison.md`:** 5.0% / 6.5% / 7.5% are deliberately set **below** the "up to / new-user" headline rates (Myntra up to 10% new, 4–5% existing; AJIO up to 11% new, ~5% existing; Flipkart 8–12.6%; Bewakoof 13–18%; DaMENSCH 10%; Powerlook 9–9.5%; Snitch ~4.8–6%; The Souled Store ~6%; Amazon apparel only 1.50%). A realistic mix carries a large share of existing-user marketplace orders at 4–5%, so e.g. a 50/50 mix of 4.5% and 9% ≈ 6.75% ≈ the Moderate 6.5% assumption. The Optimistic 7.5% implies materially more D2C / new-user orders (or higher-commission brands) — verify live rate cards in `04` before relying on it. `[HYPOTHESIS]`
- **Returns:** 22–30% return/cancellation is applied to pending orders before commission; this is consistent with `04`, where networks void commission on returned, cancelled, or refused-COD orders. `[ESTIMATE]`.
- **Taxes:** Gross commission and profit are **pre-TDS and pre-income-tax**. In the Optimistic case (₹32,853.60/month) annual commission would exceed the ₹20,000/FY TDS threshold, so 2% TDS (with PAN) is withheld from payouts; it is creditable when filing, so it affects cash timing, not true net worth.

**Derivation ledger (recomputed independently; all rows reconcile to Section 3):**

| Check | Conservative | Moderate | Optimistic |
|---|---|---|---|
| Views = 30 reels × avg views/reel | 30 × 1,500 = 45,000 | 30 × 12,000 = 360,000 | 30 × 40,000 = 1,200,000 |
| Link clicks = views × combined click rate | 45,000 × 0.4% = 180 | 360,000 × 0.8% = 2,880 | 1,200,000 × 1.2% = 14,400 |
| Implied clicks per 100 profile visits (diagnostic) | 180 ÷ 900 = 20.0 | 2,880 ÷ 10,800 = 26.7 | 14,400 ÷ 42,000 = 34.3 |
| Pending orders = clicks × conversion | 180 × 2.0% = 3.6 | 2,880 × 2.5% = 72.0 | 14,400 × 3.0% = 432.0 |
| Confirmed = pending × (1 − returns) | 3.6 × 70% = 2.52 | 72.0 × 75% = 54.0 | 432.0 × 78% = 336.96 |
| Commission/order = AOV × commission % | ₹950 × 5.0% = ₹47.50 | ₹1,150 × 6.5% = ₹74.75 | ₹1,300 × 7.5% = ₹97.50 |
| Gross = confirmed × commission/order | 2.52 × ₹47.50 = ₹119.70 | 54.0 × ₹74.75 = ₹4,036.50 | 336.96 × ₹97.50 = ₹32,853.60 |
| EPC = gross ÷ link clicks | ₹0.665 (shown ₹0.67) | ₹1.402 (shown ₹1.40) | ₹2.281 (shown ₹2.28) |
| RPM = gross ÷ views × 1,000 | ₹2.66 | ₹11.21 | ₹27.38 |
| Net = gross − monthly operating cost | ₹119.70 − ₹500 = −₹380.30 | ₹4,036.50 − ₹1,200 = +₹2,836.50 | ₹32,853.60 − ₹4,500 = +₹28,353.60 |

---

## 4. What the Math Actually Teaches Beginners

1. **Pure low-ticket fashion affiliate is a VOLUME + TRUST game:** Under the Moderate assumptions, **360,000 monthly views** produces about **₹4,037/month gross (≈ ₹2,837 net after ₹1,200 costs, pre-TDS)** in *pure* affiliate commission — and that is an unproven illustrative scenario, not a baseline you should count on. Anyone promising "₹1 lakh/month in 30 days from beginner fashion affiliates" is almost certainly leaving out huge ad spend, massive existing audience, sponsored brand fees, or fabricating numbers.
2. **Return & Cancellation Drag is real in Indian apparel:** COD refusals, wrong-size returns, and "fabric looked different" returns routinely wipe out 20–35%+ of pending fashion commissions. That is why **honest sizing notes + fabric review checks** directly protect your profit!
3. **Why AOV & Basket Value matter more than chasing ₹299 tees:**
   - ₹299 tee × 5% = **₹14.95/order** (you need 670 confirmed orders just to earn ₹10,000!).
   - ₹1,500 multi-piece outfit bundle or jacket/shoe × 7% = **₹105/order** (95 confirmed orders for ₹10,000).
4. **Why Program Selection Is Make-or-Break (Verified Dec 2026 Rates!):**
   - **Amazon.in Apparel & Accessories is verified at only 1.50%** (Shoes 1.25%, Watches 1.75%) → on a ₹1,000 shirt, that's just **₹15/order**!
   - By contrast, **EarnKaro / Cuelinks / Admitad / D2C** fashion campaigns listed in `04` can yield **~8%–18%** on select/new-user orders (e.g., EarnKaro: Bewakoof 13–14%, DaMENSCH 10%, AJIO up to 11% new, Myntra up to 10% new, Flipkart up to 12%; Cuelinks: Powerlook 9–9.5%, Beyoung 8.5–9.4%; Admitad: Bewakoof 14–18% — *always check live rate cards before posting!*). Existing-user rates are materially lower (Myntra 4–5%, AJIO ~5%, Cuelinks AJIO 4.5–9%). That is why this model uses blended **5.0% / 6.5% / 7.5%** assumptions rather than either Amazon-only rates or new-user headline rates.
5. **The Real Revenue Ladder (Beyond Pure Affiliate):**
   - Stage A (Months 1–3): Build audience, validate hooks, earn first confirmed affiliate orders.
   - Stage B (Months 4–6): Add **higher-commission D2C men's fashion affiliate partnerships** + seasonal sale pushes (EORS, BBD, GIF, festive).
   - Stage C (Months 6–12+): Layer **paid brand collaborations / UGC content services / curated capsule partnerships** (which typically earn far more per 10k views than pure affiliate commission alone!).

---

## 5. Sensitivity Analysis — Which Lever Moves Profit Most?

Starting from the **Moderate** baseline (**₹4,036.50** gross commission/month):

| Lever Improved (Alone) | Change | New Gross Commission | Lift vs Baseline |
|---|---|---|---|
| Views ↑ +50% (stronger hooks/series) | 360k → 540k | ₹6,054.75 | **+50.0%** |
| Link Click Rate ↑ (better DM CTA) | 0.8% → 1.2% | ₹6,054.75 | **+50.0%** |
| Return/Cancel Rate ↓ (honest sizing QA!) | 25% → 15% | ₹4,574.70 | **+13.3%** |
| AOV ↑ (full outfit bundles vs single tees) | ₹1,150 → ₹1,500 | ₹5,265.00 | **+30.4%** |
| Blended Commission ↑ (direct D2C deals) | 6.5% → 9.0% | ₹5,589.00 | **+38.5%** |

*Takeaway:* Improving **hooks (views)** + **CTA friction (click rate)** + **outfit bundling (AOV)** compounds multiplicatively! Note the table shows **gross commission** with operating cost held at ₹1,200 and every other Moderate assumption unchanged (single-lever, `[CALCULATED from HYPOTHESIS inputs]`). Applying all five levers together would give 540,000 × 1.2% × 2.5% × 85% × ₹1,500 × 9.0% = **₹18,589.50/month gross** — an illustration of why they compound, not a forecast.

### Break-even check (each column uses that scenario's own funnel assumptions and monthly cost)

| Step | Conservative | Moderate | Optimistic |
|---|---|---|---|
| Break-even confirmed orders = cost ÷ commission/order | ₹500 ÷ ₹47.50 = 10.5 | ₹1,200 ÷ ₹74.75 = 16.1 | ₹4,500 ÷ ₹97.50 = 46.2 |
| Required pending orders = ÷ (1 − returns) | 15.0 | 21.4 | 59.2 |
| Required link clicks = ÷ conversion rate | 752 | 856 | 1,972 |
| Required monthly views = ÷ click rate | ~187,970 | ~107,023 | ~164,366 |
| Required average views per Reel (30 Reels) | ~6,266 | ~3,567 | ~5,479 |

*Read:* the Conservative scenario (45,000 views) loses money at ₹500/month cost; at Moderate funnel efficiency you need roughly **~107,000 views/month (~3,570 avg views/Reel)** just to cover ₹1,200 of costs. Fixed costs must stay variable-light until confirmed earnings clear them (Section 7). Cash timing caveat: because networks validate for 30–90 days, Month 1–2 costs are paid **before** any confirmed commission arrives — keep a small cash buffer or stay at the ₹500/month MVP cost floor until first payouts land.

---

## 6. Metrics You MUST Measure Before Trusting Any Projection

Do **NOT** upgrade to paid software or build financial projections until you have measured **30 days of real `fitcheck.diaries` data** for these numbers (each one maps directly to a `[HYPOTHESIS]`/`[ESTIMATE]` input above):

1. **Your actual median and mean Reel views** (ignore 1 fluke viral Reel — track the *median* of your last 15 Reels; the model uses mean views, so a gap between mean and median reveals outlier dependence).
2. **Your actual Accounts Reached and Views per Reel** (the model runs on views, not unique reach — record both so you can convert).
3. **Your actual Profile Visit Rate (`profile visits / views`)** and **Link Clicks per Profile Visit** (validate the 2–3.5% and 20–34% implied rates).
4. **Your actual 3-second hold rate & completion %** (determines whether reach scales).
5. **Your actual Save Rate (`saves / reach`)** (best leading indicator of buyer trust).
6. **Your actual Comment Keyword Rate (`keyword comments / views`)** and **DM → Link Click Rate (`link clicks / DMs sent`)**.
7. **Your actual Click-to-Order Conversion Rate** (pending orders ÷ outbound link clicks inside the affiliate dashboard).
8. **Your actual Confirmed vs. Cancelled/Returned Ratio** and **realised AOV** (after the full 30–90 day payout verification lag!) plus **your actual blended commission %** (confirmed commission ÷ confirmed order value).

---

## 7. Simple Cash-Safety Rules (Zero Reckless Spending)

- **Hard cap Month 1 spend:** **≤ ₹500** total. Use free tiers for editing, graphics, links, DMs, and scripting.
- **Reinvest rule:** Only pay for a monthly tool (e.g., ManyChat paid tier (free is capped at 25 active contacts/mo) / AI credits / domain — only after free-cap bottleneck or revenue) when **confirmed earnings** OR **clear DM cap bottleneck** justifies it.
- **Time-ROI awareness:** Track hours spent per Reel. Goal by Day 45: **≤ 45 minutes per Reel** via templates & batching (7 Reels in one 3–4 hour weekend session).
