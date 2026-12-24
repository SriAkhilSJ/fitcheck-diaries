# RESEARCH GAPS — Known Limitations, Unknowns & Audit Resolutions

**Last updated:** 2026-12-21 (post-independent QA; see `14-final-independent-qa-report.md` and `16-research-quality-scorecard.md`)  
**Rule:** Gaps are documented, not hidden. Nothing is upgraded to `[VERIFIED]` without traceable evidence.

---

## A. Hard Platform Limitations (accepted; cannot be solved without an authenticated session the user chooses to provide)

| ID | Gap | Impact | Current handling | Status |
|---|---|---|---|---|
| G-01 | **Instagram Reel play/view counts, reach, impressions, saves/shares** not exposed to logged-out web | Cannot report live "typical view range" | Blank / labelled `NOT PUBLIC`; public likes, comments & dates recorded | Accepted limitation |
| G-02 | **24 of 100 sampled Reels have like counts hidden by the creator** | Like range/median unavailable for those | Blank likes + `like_count_status = HIDDEN`; median on visible likes only (n=76) | Accepted limitation |
| G-03 | **Only latest 12 visible posts per profile** parsed | Posting frequency is a lower-bound estimate; pinned posts can appear | Method disclosed in `02` methodology | Accepted limitation |
| G-04 | **No frame-level viewing of all 100 live Reels** | Hook/editing/audio/text-overlay fields not observed for 90 of 100; blueprint archetypes are hypotheses | Live CSV is metadata/captions only; blueprint columns renamed `_hypothesis`; **10 most-liked Reels frame-watched** (keyframes only) in `data/watchlog-top10.csv` + `15` Part 11; watch-log template provided for the rest | Partially addressed (10/100) |
| G-05 | **Story views, audience demographics, follower quality** | Cannot validate audience gender/age/location directly | Persona inference labelled estimate | Accepted limitation |
| G-06 | **Private competitor workflows (exact tools, deal terms, DM flows)** | Workflows inferred from public output | `[DEMONSTRATED]` vs `[INFERRED]` labels in `05` | Accepted limitation |
| G-07 | **11 live Reel rows: og:description like count lower than embedded payload value** | Rankings/medians for ranks 18+ and some accounts may shift if og counts are right | Values kept (payload) and flagged in `like_count_status`; median sensitivity quantified (**3,791 payload / 2,732.5 og / 3,092 strict; Top-10 unchanged**) in `03` §9 | Accepted limitation |
| G-08 | **Only 3 of 30 handles had 0 Reels; sample is up to 4 latest visible Reels per handle (max 7 for @theformaledit), non-random** | Not representative of full catalogue/top performers | Disclosed in `03`; per-handle ratios labelled directional | Accepted limitation |

---

## B. Affiliate / Compliance / Source Verification Gaps

| ID | Gap | Handling | Status |
|---|---|---|---|
| G-09 | Dashboard/application-only program terms (Wishlink, LehLah, HaulPack, HYPD, Myntra Glam Clan threshold/slabs, many D2C) | Flagged `[UNKNOWN / NOT DISCLOSED]`; verify in dashboard before scaling | Open limitation |
| G-10 | HaulPack payout threshold unconfirmed (secondary ₹100 tracker contradicted by own terms snippet) | Downgraded to `[UNKNOWN]`; removed from Day-1 recommendation | Resolved as limitation |
| G-11 | Commission rates/tool free tiers change (Dec 2026 snapshot) | Snapshot dated; re-verify official pages; high-impact rates re-checked live by Agent 4/5 | Open limitation |
| G-12 | Meta/WhatsApp API rules & INR rate card may change; exact INR WhatsApp rates from secondary sources citing Meta 1 Oct 2026 card | Labeled snapshot; verify Meta rate card + GST | Open limitation |
| G-13 | Market-size figures from Redseer/Ken/IMARC/GVR/ClickPost/EY/BCQ/Qoruz etc. not all primary-verified | Labeled `[ESTIMATE]`; 6 high-impact figures spot-checked by Agent 1; ~20 in-text sources unregistered in legacy register now flagged | Open limitation |
| G-14 | YouTube videos were oEmbed title/creator-verified, **not watched end-to-end**; no timestamps claimed | Honest labels in `05`; workflows labeled `[DEMONSTRATED]` vs `[INFERRED]` | Accepted limitation |
| G-15 | Extended Watchlist follower counts mostly third-party snapshots (only a few live-checked) | Separated from main 30 and labeled | Accepted limitation |
| G-16 | No `.xlsx` workbook/formulas | CSV deliverables + tracking/economics formulas documented as text | Accepted limitation |
| G-17 | No live account/DM-flow/API/webhook tests (no credentials/spend authorized) | Documentation-based feasibility; phased MVP-first plan | Accepted limitation |
| G-18 | OpenPost connection/pricing, Cuelinks/Admitad publisher APIs dashboard-gated; Zorcha/SuperProfile/LinkDM caps vendor snapshots | Flagged in `12`/`09`/`05`; do not depend on unverified APIs in Phase A/B | Accepted limitation |

---

## C. Audit-Discovered Issues — RESOLVED (details in `audit/agent-*.md` and `14-final-independent-qa-report.md`)

| Area | Issue found | Resolution |
|---|---|---|
| 01 Market | Amazon India rate wrongly stated ~4% `[VERIFIED]`; Bain edition wrong; Trent/Zudio misread; unregistered sources; year 2025/2026 data | Corrected to 1.50% etc. from Dec 2026 official table; edition/figures fixed; canonical URLs + §12 assumptions added |
| 02 Competitors | 10 empty CTA fields; 5 monetization labels conflicted with live bio links; duplicated citations; cadence errors; paraphrased bios | CTAs filled; reclassified (final 19 Verified / 6 Probable / 5 Unknown); bios verbatim; citations deduped; summary/matrix synced |
| 03 Reels | Blueprint presented invented hooks/timings as observed; 4 CTA flag errors; stale "login wall" claim; like discrepancy on 11 rows | `_hypothesis` column rename + MD retitles; flags fixed; disclosure fixed; discrepancies flagged; watch-log added |
| 04 Affiliate | Flipkart attribution/payout marked unknown; LehLah ToS missing; HaulPack ₹100 over-verified; Admitad $30 over-verified; Wishlink restrictions missing | Corrected/downgraded with official sources; ToS summary added; matrix/deep-dives aligned |
| 05 Workflows | Kling "66 credits/day" outdated; SuperProfile pricing outdated; Amazon fee redirect; missing links; non-commercial licence warnings | Corrected, official links added, 54/54 valid, licence warnings added to IDM-VTON/FLUX dev |
| 06/08 Production | IDM-VTON non-commercial licence recommended for monetized Reels; Meta wording; prompt count gaps | IDM-VTON/FLUX dev blocked for monetized content; 21 prompts; licensing/disclosure gates strengthened |
| 07/09 Growth | Pillar mix didn't reconcile; series/keyword contradictions; bio over 150 chars; name field too long; Meta private-reply rules wrong | All fixed (pillar counts 8/8/6/5+3; name 29 chars; bio 134 chars; private reply rules corrected) |
| 10 Economics | Cost-table totals wrong; missing merchant-visit step; blend rationale missing; pre-TDS not labelled; no break-even | Totals corrected (₹500 / ₹500–3,150 / ₹600–4,800); ledger, break-even & pre-TDS added; math independently verified |
| 11/12 Automation | Day-30 Reel math wrong; time budget understated; WhatsApp post-Oct 2026 costs; impossible publish-later automation; unsafe scraping/monitoring | Calendar math fixed (23 by Day 30), time budget 7.5–9 hr/wk, costs updated, unsafe automations removed, 12-component matrix rebuilt |

---

## D. Independent QA Findings (resolved)

See `audit/qa-independent-audit.md` and `14-final-independent-qa-report.md` for details.

| ID | Severity | Finding | Status |
|---|---|---|---|
| QA-01 | Minor | 11 live Reels: og:description like count lower than embedded payload value | DOCUMENTED LIMITATION (values flagged in `like_count_status`) |
| QA-02 | Info | 03 blueprint `creator_handle` mixes 30 IG handles with 15 `YT:`/`REF:` labels | ACCEPTED BY DESIGN (self-describing; 30/30 IG coverage verified) |
| QA-03 | Minor | 01 legacy register URLs are expiring search-redirect links; ~20 in-text sources unregistered | DOCUMENTED (canonical URLs added for 12 spot-checked sources) |
| QA-04 | Minor | ManyChat help page HTTP 403 to scripted clients | DOCUMENTED (bot protection; content verified via search index) |
| QA-05 | Minor | Reel fetch raw timestamps 2026-12-22T03:07–03:12Z UTC vs 2026-12-21 local research date | DOCUMENTED (disclosed in `03` and `00`) |
| QA-06 | Minor | Views/reach not public; no frame-level watch of all 100 Reels | ACCEPTED PLATFORM LIMITATION |
| QA-07 | Info | Independent audit executed by orchestrator, not a separate agent (usage limit) | DOCUMENTED in `14` |

---

## E. Re-Verification Register (time-sensitive facts)

All commission rates, tool caps, platform rules and prices here are a **2026-12-21 snapshot**. The full register with re-check triggers is in [`16-research-quality-scorecard.md`](16-research-quality-scorecard.md) §6. Highest-priority expiry items:

| Fact | Re-check before | Where used |
|---|---|---|
| Amazon Associates India fee table (Apparel 1.50%, Shoes 1.25%, Watches 1.75%) | First Amazon link; quarterly | `04`, `10` |
| Wishlink / EarnKaro / Cuelinks / Admitad / LehLah / HaulPack terms & payout thresholds | Sign-up and each payout | `04`, `09` |
| Meta private-reply rules + comment-to-DM tool free caps | Scaling DM volume | `09`, `12` |
| ASCI disclosure rules & on-screen durations | Every sponsored/affiliate post | `05`, `06`, `15` |
| AI tool licences (IDM-VTON, FLUX.1 [dev], free Kling tier) | Monetizing any AI visual | `05`, `06`, `08` |
| WhatsApp Cloud API INR rate card | Any WhatsApp automation | `12` |

**Final gate:** READY WITH LIMITATIONS.
