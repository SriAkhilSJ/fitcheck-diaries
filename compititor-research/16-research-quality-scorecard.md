# 16 — Research Quality Scorecard & Improvement Log

**Purpose:** an evidence-based rating of this research package, the justification behind each score, and the improvements applied after the rating.
**Assessed:** 2026-12-21 · **Assessor:** the agent that built the package (self-assessment — see §5 for the independence caveat) · **Scope:** `00`–`15`, the three CSV databases, `data/` raw extracts and `audit/`.

> **What this rating is:** a judgment of the package as a *planning and execution input* for a solo Indian men's-fashion affiliate account. It is **not** a forecast, a guarantee, or academic peer review. Where I say "verified", I mean re-checked against the file or raw data, not against the live world (Instagram and merchant pages change continuously).

---

## 1. Overall Rating

# **8.7 / 10** (A−) — "Strong, decision-grade for planning; not yet decision-grade for spending or forecasting"

One-line justification: the package rarely claims more than it can prove (all metrics are labelled, inaccessible data is left blank, 23 files pass a structural validator, and the economics math reconciles), but it is necessarily thin on *account-specific* and *video-level* evidence because no authenticated Instagram session, published account or paid tools were available.

---

## 2. Rubric, Scores and Justification

Weights reflect what matters for someone who will act on this: truthfulness first, then usefulness.

| # | Dimension | Weight | Score | Evidence for the score | What would make it a 10 |
|---|---|---:|---:|---|---|
| 1 | **Evidence discipline / anti-fabrication** | 20% | **9.5** | `views` blank on 100/100 live rows and labelled `NOT PUBLIC`; 24 hidden-like rows left blank; blueprint inference columns renamed `*_hypothesis`; every claim tagged `[VERIFIED]` / `[ESTIMATE]` / `[HYPOTHESIS]`; `RESEARCH_GAPS.md` documents 18 gap types instead of hiding them; no earnings promises in `10`. | Nothing achievable anonymously. A 10 would need an authenticated session or a second independent auditor who finds no unlabelled claim. |
| 2 | **Source quality & verification** | 15% | **8.5** | Amazon Associates India fee table re-fetched from the official page (Apparel 1.50%, Shoes 1.25%, Watches 1.75%); 54/54 links in `05` live-checked (40 YouTube via oEmbed); 30/30 competitor profiles opened live; 7 wrong handles corrected to real live handles; Flipkart direct affiliate closure confirmed. | Primary market-size data instead of Redseer/Ken/IMARC secondary figures; dashboard screenshots for the `[UNKNOWN]` affiliate terms; every source re-checked, not spot-checked. |
| 3 | **Live data & competitor coverage** | 15% | **8.0** | 30 live-verified profiles with exact follower/bio/link/post data; 100 real Reels with 100 unique URLs, captions, likes/comments; raw JSON kept in `data/`; 19 Verified / 6 Probable / 5 Unknown honestly split. | Views/reach/saves (needs login); a larger or category-stratified competitor set; 24 hidden-like and 11 conflicting-like rows resolved; 5 Unknown accounts confirmed. |
| 4 | **Creative / Reel-format insight** | 15% | **7.5** | Two-lane reach-vs-conversion model derived from the sample; 10 top Reels frame-watched (keyframes) with hooks, pacing, text style, audio and CTA logged in `data/watchlog-top10.csv`; 12 reusable formulas. | Frame-watch all 100 Reels with OCR and human-checked transcripts; A/B tested hooks on the real account; Hindi/vernacular audio transcribed properly. |
| 5 | **Economics & math rigor** | 10% | **9.0** | Every scenario row carries a formula; the derivation ledger reconciles (recomputed: 360k × 0.8% × 2.5% × 75% × ₹1,150 × 6.5% = ₹4,036.50); sensitivity and break-even tables recomputed correctly; pre-TDS and payout-lag stated; costs reconciled to line items. | Replace hypothesis inputs with measured 30-day account data; model COD refusal separately from returns; add a cash-flow timeline. |
| 6 | **Actionability / execution readiness** | 10% | **9.0** | 14-step SOP, 10 templates, 50 ideas, 20 hooks, 30-day calendar, funnel with tracking schema, 90-day roadmap, 7-day launch checklist, and a complete first-Reel walkthrough with QA gate and measurement loop. | A published test Reel with real 24h/72h data; templates validated on the account. |
| 7 | **Compliance & legal care** | 10% | **9.0** | ASCI disclosure timing (≥1/3 runtime; ≥3s for ≤15s), CCPA penalty range, TDS 194H and GST thresholds, IT-Rules AI labelling, non-commercial licences (IDM-VTON, FLUX.1 [dev]) blocked for monetized content. | A lawyer's review; live ASCI/Meta policy checks at publish time. |
| 8 | **Reproducibility & data hygiene** | 5% | **9.0** | Raw JSON extracts, Playwright scripts, RFC-4180 CSVs, a validator (`scripts/validate_deliverables.py` → `VALIDATION: OK`), audit trail in `audit/`. | Versioned raw snapshots with hashes; a machine-readable assumptions file; no hand-edited summary numbers. |

**Weighted total:** 9.5×0.20 + 8.5×0.15 + 8.0×0.15 + 7.5×0.15 + 9.0×0.10 + 9.0×0.10 + 9.0×0.10 + 9.0×0.05 = **8.65 → 8.7 / 10**.

---

## 3. Independent Spot-Checks Run for This Rating

These were re-run from the files, not trusted from earlier reports:

| Check | Method | Result |
|---|---|---|
| Structural integrity | `scripts/validate_deliverables.py` | **VALIDATION: OK** (23 files; 02 = 30×37; 03 blueprint = 100×23; 03 live = 100×19; 24 blank likes; 0 fabricated views) |
| Reel sample identity | count unique URLs in `03-live-ig-reels-verified.csv` | **100 unique of 100** |
| Median likes | recompute from the CSV | **3,791** (n=76) — matches the headline |
| Competitor labels | count `monetization_status` in `02-competitor-database.csv` | **19 Verified / 6 Probable / 5 Unknown** — matches `00`, `13`, `14` |
| Blueprint evidence mix | count `evidence_type` | **40 verified video / 40 archetype / 20 storefront-ref** — matches the documented 40/20/40 |
| Economics | recompute Moderate, all 5 sensitivity levers and all 3 break-even columns | **All reconcile** (e.g., Moderate ₹4,036.50; +50% views → ₹6,054.75; break-even ~107,023 views) |
| Like-source sensitivity | recompute median if `og:description` counts are right / if conflicted rows are dropped | **3,791 → 2,732.5 (og) or 3,092 (strict)**; Top-10 unchanged — now documented in `03` §9 |

---

## 4. Honest Weaknesses (why it is not a 10)

1. **No account-specific data.** `@fitcheck.diaries` has published nothing yet, so every creative and economic number is a hypothesis about this account, not a measurement of it.
2. **No authenticated Instagram metrics.** Views, reach, impressions, saves, shares and story views are unavailable anonymously and were never estimated. This caps dimensions 3 and 4.
3. **Video-level evidence is partial.** 10 of 100 Reels were frame-watched; OCR was unavailable and ASR is unreliable over Hindi/music, so on-screen text and audio observations are best-effort.
4. **Affiliate terms are partly unknown.** Wishlink, LehLah, HaulPack, HYPD, Myntra thresholds and many D2C terms live behind dashboards and are labelled `[UNKNOWN / NOT DISCLOSED]`.
5. **Market sizing is secondary.** Most India menswear market figures come from research firms and were only spot-checked.
6. **It is a snapshot.** Commission rates, tool free tiers, Meta rules and prices can change; the package is dated 2026-12-21 and must be re-verified before spending.
7. **Like-count source conflict.** For 11 Reels the page meta and embedded payload disagree. Both are kept/flagged, but the true value cannot be arbitrated anonymously.
8. **Volume.** 23 files and ~1 MB of text is thorough but heavy for a beginner; the index (`00`) mitigates this but does not remove it.
9. **Self-assessment.** This scorecard was written by the same agent that produced the package. The earlier attempt at a separate auditor failed on an account usage limit (QA-07), so independence is limited.

---

## 5. Improvements Applied With This Rating

| # | Improvement | Files changed |
|---|---|---|
| 1 | Added this scorecard (rating, rubric, justification, re-verification register) | `16` (new) |
| 2 | Quantified the like-source conflict: global median 3,791 → 2,732.5 if `og` counts are right, 3,092 if conflicted rows are excluded; Top-10 order unchanged | `03` §9, `RESEARCH_GAPS.md` G-07 |
| 3 | Corrected the claim "6 of the 10 most-liked Reels are entertainment/aspiration" to the exact classification from the watch-log: **5 pure entertainment/aspiration/relationship, 2 styling advice, 3 product showcases** | `15` Part 11 |
| 4 | Updated the stale "no video was watched" limitation to record the 10-Reel frame pass (keyframes only) | `03` §9, `RESEARCH_GAPS.md` G-04 |
| 5 | Fixed the stale "independent QA pending" header | `RESEARCH_GAPS.md` |
| 6 | Recorded the 10-Reel frame pass in the QA limitations list | `14` §5 |
| 7 | Linked this scorecard from the master index | `00` |

---

## 6. Re-Verification Register (what expires, and when to re-check)

| Fact | Snapshot | Re-check trigger | Consequence if stale |
|---|---|---|---|
| Amazon Associates India fee table (Apparel 1.50%, Shoes 1.25%, Watches 1.75%) | 2026-12-21 | Before the first Amazon link; quarterly | Earnings per order change materially |
| Flipkart direct affiliate sign-up status | 2026-12-21 | Before applying anywhere | Wasted application time |
| Wishlink / EarnKaro / Cuelinks / Admitad / LehLah / HaulPack terms & payout thresholds | 2026-12-21 | At sign-up and before each payout | Payout timing and commission % |
| Comment-to-DM tool free caps (ManyChat 25, LinkDM 1,000, etc.) | 2026-12-21 | When a free cap is hit | Tool choice |
| Meta private-reply rules (1 reply/comment, 7 days, 750/hr) | 2026-12-21 | Before scaling DM volume | Policy violations |
| WhatsApp Cloud API INR rate card | 2026-12-21 | Before any WhatsApp automation | Costs |
| ASCI disclosure rules & durations | 2026-12-21 | Before each sponsored/affiliate post | Compliance / penalties |
| AI tool licences (IDM-VTON, FLUX.1 [dev], Kling free tier) | 2026-12-21 | Before monetizing any AI visual | Licence breach |
| Tool pricing / free tiers (VN, IG Edits, DaVinci, Canva, DM tools) | 2026-12-21 | Monthly | Budget drift |
| Competitor follower counts / handles | 2026-12-21 | Monthly | Benchmark drift |
| Instagram UI and organic-growth mechanics | 2026-12-21 | Whenever reach drops or UI changes | Strategy relevance |

---

## 7. Bottom Line

The package is trustworthy as a **map**: it tells you where the money flows, what the free stack is, what to post, and what not to believe. It is not a **measurement** of your account. The fastest way to raise the score from 8.7 toward 9.5 is real data: publish Reel #01, fill the measurement table, and replace hypothesis inputs with your own views, saves, DM clicks and confirmed commissions.
