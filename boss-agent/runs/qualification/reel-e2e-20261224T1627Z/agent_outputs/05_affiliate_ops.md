<!-- agent_id=affiliate_ops label=05_affiliate_ops generated_at=2026-12-24T16:40:00+00:00 provider=copilot model=copilot-default latency_s=24.562 -->
<!-- skills_loaded=product-affiliate-verification,financial-reconciliation,compliance-gate-playbook -->
<!-- tool_calls=[{"tool": "read_truth", "args": {}, "ok": true, "error": ""}, {"tool": "list_selected_products", "args": {}, "ok": true, "error": ""}, {"tool": "product_images", "args": {"sku_id": "levis_white_tee"}, "ok": true, "error": ""}, {"tool": "product_images", "args": {"sku_id": "beyoung_black_jeans"}, "ok": true, "error": ""}, {"tool": "product_images", "args": {"sku_id": "beyoung_white_polo"}, "ok": true, "error": ""}] -->
<!-- guardrail_errors=[] -->
## 1. Link ledger

| sku_id | network/campaign | social-media permission (as verified) | existing tracked URL present? | subid | affiliated true/false | status | blocker |
|---|---|---|---|---|---|---|---|
| levis_white_tee | Earnly / Myntra — Levi's white tee | UNKNOWN; owner/network confirmation pending | yes, but tracking remains pending | fc_reel_v02_tee | false | BLOCKED | Pending Earnly tracking; no affiliated=true confirmation; manual, organic-only Earnly link creation; owner link-use approval required |
| beyoung_black_jeans | Cuelinks / Beyoung | true — social allowed | yes | fc_reel_v02_jeans | true | READY for approved use | Owner link-use approval and real-comment follow-gate test still required; not live until approved |
| beyoung_white_polo | Cuelinks / Beyoung | true — social allowed | yes | fc_reel_v02_polo | true | READY for approved use | Owner link-use approval and real-comment follow-gate test still required; not live until approved |

No ledger row should be considered earning-ready unless it has `affiliated=true`, social-media permission verification, and owner approval for use. `READY for approved use` means linkage has been confirmed in the ledger/runtime for Cuelinks; it does not mean the link is approved for this Reel or currently live.

## 2. What can and cannot be claimed

Only the Beyoung jeans and Beyoung polo entries can be described, in private planning, as links associated with `affiliated=true`. Neither can be called an earning link merely because it is present in the ledger; public use, DM use, or any earning claim requires owner approval plus the required campaign and social checks already recorded.

The Levi's white tee link must not be called earning or tracked. It is an untracked/pending link in this Reel package. Any public or DM reference to Levi's tracking remains blocked until Earnly tracking is confirmed, the link is shown as `affiliated=true`, and owner approval is recorded.

No earnings, payout, commission, conversion, click, or order forecast may be claimed. Commission rates, cookies, and payout timing are UNKNOWN until rechecked in the network/report environment. No click, sale, or revenue has been verified by this draft.

No link is live in public content or DMs for this Reel. Until the owner approves link use and the real-comment follow-gate test passes, all link surfaces remain inactive.

## 3. Recommended product discovery and placement plan for this Reel ONLY

Discovery should begin with the selected SKU set: Levi's white tee, Beyoung black jeans, and Beyoung classic white polo. Each product should be placed as a visual or featured style concept without publishing an affiliate link.

The public CTA should remain non-delivery: `Follow and comment — TEE`. This CTA does not promise that a link or details will be delivered.

For this Reel, do not place a URL in the caption, bio, public comment, title card, text overlay, or any delivery promise. Do not place a link in a private DM until owner approval and a passed real-comment follow-gate test are evidenced.

If future approval allows a DM path, the existing subids should be preserved without modification:

- Levi's: `fc_reel_v02_tee`, only after Earnly tracking and affiliated status are confirmed.
- Beyoung jeans: `fc_reel_v02_jeans`, subject to owner approval for this Reel.
- Beyoung polo: `fc_reel_v02_polo`, subject to owner approval for this Reel.

The existing subids are legacy identifiers and must not be confused with the required `ig_dNN_<bio|dm|comment>` convention. No new subid creation or conversion is authorized here. Existing identifiers may be preserved only as ledger continuity; they must not be silently treated as newly approved DM links.

No URL shorteners, cloaking, hidden redirects, or paid-ad usage are authorized. Earnly links, if later activated manually by the owner, are organic-only and must not be used in paid ads or automated workflows.

The Reel must retain:
- ASCI disclosure in the first caption line if tracked-link or brand material appears.
- On-screen affiliate disclosure for at least one-third of runtime.
- Faceless presentation where applicable.
- Any AI visual clearly marked “AI concept” on-screen for at least one-third of runtime and in the caption.
- Price-free public copy and visuals, including no currency symbols, codes, MRP, discount, or rupee amounts.

## 4. Tracking/measurement plan

The only valid leading measurement at draft stage is the count of keyword comments for `TEE`. No keyword comment count is yet verified.

DM state events should be introduced only after a live, approved DM flow exists. If activated later, log only the agreed state transitions, such as opt-in received, eligibility checked, link sent, and opt-out. A DM event must not be represented as a click or sale.

For 72 hours after future publication, measure likes and comments only. Any network click, order, conversion, or commission metric remains UNKNOWN until actual network reports or payout exports are available.

No screenshots, estimates, previous-batch figures, or inferred attributions may be used to fill missing report fields.

## 5. Blockers/owner decisions

Owner decisions required before any link use:
1. Complete a real-comment follow-gate test and record PASS; only then may an approved DM path be planned.
2. Approve whether the Reel can route to DM for the affiliate-linked SKUs.
3. Resolve Levi's Earnly tracking pending status and affiliated=false flag before any Levi's link use.
4. Approve use of the existing Beyoung links for this specific Reel.
5. Confirm that no URL shorteners or paid ads will be used.

No new link creation, conversion, subid creation, merchant contact, public publishing, DM sending, or account change is authorized.
