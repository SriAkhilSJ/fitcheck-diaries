# Agent 04 — Affiliate Program Researcher Audit

**File owned/audited:** `04-affiliate-programs-comparison.md` (433 lines)
**Audit date:** 2026-12-21
**Scope:** All 13 programs in the matrix/deep-dives (Amazon Associates, Flipkart Direct, Myntra Glam Clan/FWD, Meesho Creator Club, AJIO Ace, EarnKaro, Cuelinks, Admitad, vCommission, Wishlink, LehLah, HaulPack, HYPD) + D2C brand table + India compliance section, checked against live official pages fetched on 2026-12-21.

## Verdict: PASS WITH FIXES (all critical/major issues fixed in-file)

The file is structurally complete (13 attributes × 13 programs, consistent matrix ↔ deep-dives) and its highest-impact claims are **confirmed** by official sources fetched on 2026-12-21: Amazon India Dec 2026 Table 1 (Apparel **1.50%**, Shoes/Luggage **1.25%**, Watches **1.75%**), Flipkart direct registration closed (no form on `/registerme`), EarnKaro ₹10 threshold, Cuelinks ₹500, LehLah ₹500, Wishlink last-day-of-month payouts, ASCI Reel durations, CCPA penalties, TDS 2% > ₹20,000. Remaining defects were evidence-label inflation (secondary claims tagged `[VERIFIED]`), one contradicted threshold (HaulPack ₹100), and missing binding ToS restrictions for LehLah and Wishlink. All were corrected in-place; unverifiable items are now marked `[UNKNOWN / NOT DISCLOSED]` or `[ESTIMATE]`.

## Findings

| ID | Severity | Issue (before) | Evidence / URL (fetched 2026-12-21) | Fix / Status |
| :--- | :--- | :--- | :--- | :--- |
| A4-01 | Major | Flipkart direct attribution marked `[UNKNOWN]`; threshold cited to secondary source while tagged `[VERIFIED]`; payment method/return hold incomplete | `affiliate.flipkart.com/faq` (session ends at 30 min / order / third-party affiliate click); `/payment-information` (₹25,000 for **both** EFT and Gift Voucher; 30-day return hold; payouts 30–60 days); `/commissions` (Dec 2026: Fashion & Lifestyle 8% new **and** existing; app tracking only via deep links) | Fixed matrix row + 2.2 items 5–8, 12 |
| A4-02 | Major | LehLah deep-dive omitted binding ToS terms; "monthly schedule" payout vague | `lehlah.club/terms-and-conditions/` (updated 28-Oct-2026): IG/YouTube-only distribution (§6.6); earn-by-20th → withdraw on 15th next month with invoice, auto cap ₹1,00,000; TDS + certificate; **perpetual copyright assignment** (Cl. 13); AI-content warning (Cl. 24.2); LehLah Pro paid subscription (§6A); Icon Club approval discretionary | Fixed matrix row + rewrote 2.11 items 1–13 |
| A4-03 | Major | HaulPack "₹100 payout `[VERIFIED]`" rested on secondary tracker `extrape.com`; HaulPack terms snippet ties "Rs.100" to a referral cash-back condition; recommendation offered "explicit ₹100/₹500 visibility" | `haulpack.com` + `extrape.com`; HaulPack terms pages returned empty on fetch; no official threshold found | Downgraded to `[UNKNOWN / NOT DISCLOSED]` (₹100 flagged unverified) in matrix, 2.12, Section 4, sources |
| A4-04 | Major | Admitad payout stated as "\$30 equivalent `[VERIFIED]`" in matrix, 2.8, 2.3, 2.5, Phase 2 | Admitad blog (Flipkart affiliate post) cites \$30 via Earnings Wallet; Admitad help cited by third parties gives currency-specific minimums (~₹1,000 / \$20); 2026 review cites ₹2,000 | Changed to `[ESTIMATE]` + "confirm INR minimum in dashboard" everywhere |
| A4-05 | Major | Wishlink restrictions `[UNKNOWN]`; eligibility vague; attribution not described | `wishlink.com/w/terms-of-service`: 18+ Indian resident; Clause 10 non-interference (no direct brand contact without written consent); §7 attribution varies by brand & can change; §9 commissions discretionary; ASCI compliance is creator's sole responsibility; wishlink.com brand wall + Meta Business Partner badge | Fixed matrix row + 2.10 items 2, 3, 4, 6, 8, 10, 12, 13 |
| A4-06 | Minor | Amazon Influencer Program shown as earning the same 1.75% watches rate without caveat | `affiliate-program.amazon.in/help/operating/advertisingfees` is silent on Influencer accounts; Miles Insights (16–20 Dec 2026) documents a separate lower Onsite table (All Other Categories 0.50%, top ~0.90%) | Added onsite nuance in 2.1 item 5, matrix, Phase 2 item 5 |
| A4-07 | Minor | "Need 8–12× more Amazon orders" contradicted own math (DaMENSCH 10% = 6.7×; Powerlook 9–9.5% = 6–6.3×) | Arithmetic from Section 4 table | Changed to "~6–12×" with breakdown |
| A4-08 | Minor | Unsupported/secondary claims labelled `[VERIFIED]`: "creators overwhelmingly monetize via…"; Snitch Squad pay/followers; HaulPack "50–250+ brands"; Wishlink "covers 5 named brands from Day 1"; Wishlink "Eliminates ~80% drop-off" | Snitch: `snitch.com/join-creator-squad` live but pay not published; HaulPack site says 50+ brands; Wishlink brand wall lists brands but ToS reserves brand/commission changes | Re-labelled `[ESTIMATE]` / softened wording; removed "eliminates ~80%" claim |
| A4-09 | Minor | Cuelinks international threshold written as "higher for international" | `cuelinks.com/publishers` + help desk: ₹500 India, **₹20,000** non-Indian bank accounts | Sharpened matrix + 2.7 item 7 |
| A4-10 | Minor | Myntra Glam Clan rate given as "8%–12%" `[ESTIMATE]` without source basis | Myntra 2026 Affiliate launch coverage & creator posts cite up to **12%**; slab table in-app only | Reworded to "up to 12% at 2026 Affiliate launch" (still `[ESTIMATE]`) |
| A4-11 | Minor | Compliance gaps: ASCI label list missing `Employee`; Meta-partner status implied for LehLah/HaulPack; TDS section not reflecting Income-tax Act 2025 renumbering | ASCI guidelines summaries (labels incl. Employee; 3s / 1/3 / full durations confirmed); Wishlink site shows Meta Business Partner badge only; tax guides: s.194H → s.393(1) for payments from 1 Apr 2026 | Edited Section 5.A, 5.C, 5.E; added stale-rate note (Flipkart legacy page still shows 5% TDS) |
| A4-12 | Minor | Sources table had placeholder path `help/node/topic`, bare domains, and a note claiming only exact URLs were listed | Live fetches listed in updated table | Replaced with exact fetched URLs + "Secondary" rows labelled |
| A4-13 | Info (confirmed) | High-impact claims re-verified OK | Amazon fee page (Dec 2026 table); Amazon help topics GKDG94FQSRXSJCGK / GP8Z3AZ27ZFHTEUL / GA2SESM2ZTDMTJZF (₹1,000 NEFT / ₹2,500 cheque, 180-day/3-sale rule); `earnkaro.com/terms-conditions` (₹10, 90-day validation, paid-ad ban); `vcommission.com/payments` (₹1,000 default); `wishlink.com` FAQ (last-day-of-month payout); AppBrain (Hypd Creators v2.5.7, 11 Sep 2026); CCPA ₹10L/1yr–₹50L/3yr; TDS 2% > ₹20,000, 20% w/o PAN | No change (vCommission legacy ₹5,000 FAQ conflict noted in 2.9) |

## Edits Made (file: `04-affiliate-programs-comparison.md`)

- Header: added audit re-check note to Verification Date.
- Critical Finding: added official URL + "Dec 2026 vs Nov 2026 5.63%" context; Flipkart closure evidence; downgraded "overwhelmingly monetize" to `[ESTIMATE]`.
- Matrix: updated Amazon (Influencer onsite nuance), Flipkart (8%, 30-min session, ₹25,000 EFT/Gift Voucher, 30–60d payouts), Myntra (up to 12%), Cuelinks (₹20,000 international), Admitad (`[ESTIMATE]`), LehLah (ToS date, IG/YT-only, payout mechanics, copyright-assignment watchout), HaulPack (threshold unknown, 50+ brands, payout methods `[ESTIMATE]`).
- Deep-dives: 2.1 (onsite nuance), 2.2 (items 5–8, 12), 2.3 (items 1, 5), 2.7 (item 7), 2.8 (item 7), 2.9 (item 7), 2.10 (rewrote items 2–13), 2.11 (rewrote items 1–13), 2.12 (items 1, 2, 4, 7, 8).
- Brand table: Snitch Creator Squad downgraded to `[ESTIMATE]` with live application URL.
- Section 4: "~6–12×" takeaway; Day-1 Wishlink rationale corrected (no ₹100 claim, brand wall caveat, Meta Business Partner); Phase 2 Snitch, Admitad, Amazon Influencer items corrected.
- Section 5: ASCI labels + language note; Meta API tool guidance; TDS renumbering + legacy-page note.
- Section 6: Sources table rebuilt with exact URLs fetched 2026-12-21 and secondary rows explicitly labelled.

## Remaining Unknowns (kept as `[UNKNOWN / NOT DISCLOSED]` / `[ESTIMATE]`)

- Wishlink: payout threshold, per-brand commission slabs, per-brand attribution windows (ToS confirms these are brand-negotiated and changeable).
- HaulPack: payout threshold, commission rates, attribution, and campaign restrictions (terms pages returned empty; in-app check needed).
- HYPD: commission rates, attribution, payout threshold.
- LehLah: live brand list/commission slabs (published at `web.lehlah.club/brands`, login/app), attribution window, hold length.
- Meesho Creator Club: attribution window and payout threshold (portal FAQ not publicly fetchable; 4%–25% / 0.5% consistent across secondary guides only).
- Myntra Ultimate Glam Clan: in-app commission slab table, payout threshold, hold period.
- AJIO Ace direct: threshold/rates (3.5%–15% remains `[ESTIMATE]`).
- Admitad: INR payout minimum (dashboard confirmation).
- Amazon: whether Influencer onsite content uses the Onsite table at what exact rates post-Dec 2026.
- Not re-verified this pass: EarnKaro/Admitad/Cuelinks social-commerce rate cards (Myntra/AJIO/Flipkart/Bewakoof etc.) — time-sensitive dashboard rates; retain dated snapshot.

## Out of Scope (noted for orchestrator)

- **CapCut ban:** not referenced in file 04; independently spot-checked — multiple Dec 2026 sources confirm CapCut remains unavailable in India (banned June 2020 under IT Act s.69A). Any CapCut references in files 05/06 should be re-checked by their owning agents.
