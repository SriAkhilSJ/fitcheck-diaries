# Stage 2 Affiliate Funnel Readiness Audit

**Date:** 2026-12-24 · **Status:** DRAFT / READINESS AUDIT ONLY — no publish, comment, DM, link creation/activation, merchant contact or spend.
**Question:** Is the path Content → Interest → CTA → Comment/DM → Product Discovery → Approved Affiliate Link → Merchant Landing Page → Click Tracking → Conversion Measurement → Revenue/Commission actually operational?

## Verdict

**NO — the affiliate business path is NOT operational end-to-end.** The content and planning layers exist; the live distribution, real-comment gate, approved links, conversion measurement and commission reporting are blocked or unverified. No revenue or live funnel is claimed.

## Stage-by-stage status

| Stage | Status | Evidence / what is actually true | Blocker / next owner action |
|---|---|---|---|
| 1. Content production | **IMPLEMENTED / LOCAL** | Stage 2 `final_reel.mp4` (30.0s, 1080×1920, H.264+AAC, music-only), `silent_preview.mp4`, `subtitles.srt`, `script.md`, `caption.md`, `provenance.json` exist and are validated by `creative_pipeline.py`. | Not published; owner audio/export approval pending. |
| 2. Distribution / viewer reach | **NOT LIVE / BLOCKED** | @fitcheck_.diaries has 0 posts; no Reel has been published. `external_publish` gate not approved. | Owner must approve final export + `external_publish`; then publish via owner-gated path. |
| 3. Viewer interest / attention | **UNVERIFIED / NO DATA** | No views/reach/retention/watch-time available; `instagram_manage_insights` not connected. Only public likes/comments would be available after posting. | Connect Insights if available; otherwise measure 72h likes/comments only. |
| 4. Public CTA | **IMPLEMENTED (NON-DELIVERY)** | Caption + video: `Follow and comment — TEE` once; no link/DM/details promise; no extra ask. | Real-comment follow-gate test not passed, so cannot use delivery wording. |
| 5. Comment / keyword capture | **NOT TESTED LIVE** | No real comments exist. Keyword plan/response drafts exist; no auto-reply/auto-DM for public comments beyond existing deployed webhook config. | Requires real post + owner-approved test; do not fabricate comments. |
| 6. DM follow-gate / delivery | **DEPLOYED BACKEND, UNVERIFIED LIVE** | Prior repo docs: Supabase Edge Function `ig-dm-webhook` deployed; GET verify + signed synthetic POST tested; follow-gate (`is_user_follow_business`) + STOP/DELETE/START handling implemented in repo and prior audit. **No real-comment end-to-end PASS** exists; Stage 2 sent no DM. | Owner-approved real-comment follow-gate test after posting; verify link message config; re-audit before enabling delivery wording. |
| 7. Product discovery | **IMPLEMENTED (DRAFT)** | `product_reference_catalog.csv` + caption look list identify white tee anchor and generic pieces; DM draft product details prepared. | Viewer cannot reach product details through a live path until content + real-comment test + approved links exist. |
| 8. Approved affiliate link | **PARTIAL / NOT APPROVED** | Existing `runs/products/links.json`: Beyoung jeans/polo `affiliated=true` (Cuelinks, social allowed per prior truth) but **not approved/live for this Reel**; Levi's white tee link `affiliated=false`, Earnly tracking pending, **BLOCKED**. No link created/converted/activated in Stage 2. | Owner link-use decision; resolve Levi's tracking; no link in public content/caption until DM test + approval. |
| 9. Merchant landing page | **PARTIALLY VERIFIED** | Public Beyoung pages reachable on 2026-12-24 recheck (page titles matched; sizes/stock UNKNOWN); Myntra/Levi's live recheck timed out; prior truth screenshot 23 Dec exists. | Fresh stock/availability/landing page check near posting; resolve Myntra fetch. |
| 10. Click tracking | **SIMULATED/UNVERIFIED LIVE** | Cuelinks links exist for 2 Beyoung SKUs with `affiliated=true` in ledger; no live click has been observed/tested in Stage 2; Levi's pending/unaffiliated. No click counts reported. | Owner approval + real traffic; track clicks/orders only from network reports; no estimates. |
| 11. Conversion measurement | **NOT IMPLEMENTED / UNVERIFIED** | No orders, conversions, AOV, or click-to-order data. Insights missing; network reports absent; only 72h likes/comments would be available after posting. | Use network reports only when available; otherwise mark UNKNOWN. |
| 12. Revenue / commission records | **NO RECEIVED REVENUE** | Finance/Tax prior record: INR 0 income, INR 0 spend, no payout/commission reports; pending commissions UNKNOWN and not counted as received. | Reconcile only from actual payout reports; human accountant for tax. |

## What can be honestly said in the Stage 2 handoff

- The Reel is a **draft content asset** ready for owner review, not a launch-ready affiliate post.
- The funnel is **designed and partially coded** (DM webhook/follow-gate exists in repo from earlier work), but **not live-tested** with a real comment on a published Reel.
- **No** link is approved for this Reel; **no** click/order/commission data exists; **no** public link or DM promise is allowed yet.
- Do **not** claim “affiliate funnel operational”, “links verified for this Reel”, or “revenue/commission” without owner approval and real reports.

## Blocking owner decisions

1. Approve/finalize Reel audio/export and `external_publish`; then publish through owner-gated flow.
2. Approve and run a real-comment follow-gate test on the published Reel; record PASS before any delivery wording.
3. Decide whether Beyoung links can be used for this Reel; resolve Levi's Earnly tracking (`affiliated=true` required before calling earning) and social permission.
4. Connect Insights if available; define how 72h comments/likes and keyword echo are recorded.
5. Confirm no automated link delivery/public link is enabled until test + approvals; no merchant contact/spend.
