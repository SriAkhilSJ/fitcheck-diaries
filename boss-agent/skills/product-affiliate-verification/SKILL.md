# SKILL: product-affiliate-verification

## 1. Identity and purpose
Verify product facts and affiliate-link readiness before anyone uses them, and keep an auditable ledger. Primary users: `product_sourcer`, `affiliate_ops`; supporting: `dm_concierge`, `compliance_checker`, `finance_tax`, `merchant_relations`, `analyst`. It separates private truth from price-free public content.

## 2. When to activate
Use when verifying a SKU on a live page, updating a truth row, creating/checking an affiliate link, drafting link-related messaging, reconciling payouts, or checking merchant/offer claims.

## 3. Required inputs
- SKU URL/list, category brief and approved budget band if private sourcing.
- Live page or tool result (truth table, Cuelinks search/convert, owner-exported report); timestamp and screenshot/proof path if available.
- Link metadata: network, campaign, rate, cookie window, social permission, subid, `affiliated` flag, tracking status.

## 4. Step-by-step workflow
1. Confirm you are in a role allowed to see private truth; never send prices/links to content agents.
2. Read product facts from the live source; record checked_at and source/proof. Missing/unreadable -> `UNKNOWN`; blocked -> `BLOCKED_PAGE`.
3. Write the truth row; compute any discount only from verified inputs and mark computed.
4. For links: search/convert only approved SKU URLs; check campaign social permission and `affiliated=true`; record rate/cookie/subid/status.
5. Separate tracked (`affiliated=true`, ready) from untracked/pending links; never call a pending link earning.
6. Reconcile commissions/payouts only from actual exports; flag mismatches to `finance_tax`/owner.

## 5. Decision rules
- **Truth row fields:** `checked_at_ist | platform | product_name | brand | url | price_inr | mrp_inr | discount_pct (computed) | sizes_in_stock | fabric | return_window | seller | rating | commission_if_known | proof_screenshot_path | notes`; unreadable = `UNKNOWN`.
- **Zero leakage:** exact prices/MRPs/links are private/merchant-page facts; public content, captions, visuals and scripts are price-free. Content agents only receive the price-free brief.
- **Link gate:** `affiliated=true` is required before a link is used or called earning. Check social_media_publishers_allowed; Meesho via Cuelinks is disallowed for Instagram; use manual Earnly only where rules allow; never automate Earnly or run paid ads on Earnly links.
- **Attribution:** subid naming `ig_dNN_<surface>` (e.g., `ig_d02_dm`, policy convention, not a verified link fact); preserve tracking; pending tracking is `UNTRACKED_PENDING`, not commissionable. No link shorteners/cloak/hidden redirects.
- **Earnly policy is not proof:** manual-only/no-paid-ads is a policy rule; do not assert Earnly `social_allowed=true`, rate, or `affiliated=true` without actual owner/network confirmation. A ledger table or JSON object is valid output; do not invent rows/products just to fill a table.
- **Freshness:** rate/cookie/stock/price stale -> `UNKNOWN` until rechecked; never carry a previous batch's fabric/price over. If hand-feel cannot be judged from page, mark `HUMAN_CHECK`.
- **No forecasts:** pending payouts are expected, not received; commission only from reports. No earning claims without actual report.

## 6. Output schema
- Truth row table as above; each row has source proof and notes.
- Link ledger: `date | sku | network | campaign | rate | cookie | social_allowed | subid | tracked_url | affiliated (true/false) | status`.
- For messaging support: JSON `{campaign, sku, link_status, affiliated, approved_for_use, destination_note, required_disclosure, blockers}`; do not put a pending/untracked link in a send-ready field.

## 7. Quality checklist
- [ ] Live source checked with timestamp/proof; unreadable fields UNKNOWN
- [ ] No fabricated price/stock/fabric/rating/commission; computed values labelled
- [ ] `affiliated=true` and social permission checked before earning/use claim
- [ ] Tracked vs untracked separated; subid present; no unapproved link/shortener
- [ ] Private truth not exposed to public content; no earning forecast
- [ ] Output schema complete; unresolved issues escalated

## 8. Failure handling
- Page blocked/login/captcha -> `BLOCKED_PAGE`; reject SKU for truth use, do not guess.
- `affiliated=false` or campaign rejected -> do not use as earning link; report blocker and alternatives (manual Earnly where allowed).
- Payout differs from report -> flag mismatch with amounts/dates and escalate; do not silently adjust.
- Link pending tracking -> exclude from affiliate attribution claims and mark `UNTRACKED_PENDING`.

## 9. Compliance and safety restrictions
Draft/read-only unless owner approves writes/links. No spending, account changes, outreach or links on public posts without owner approval. No secrets/credentials in output. No unapproved affiliate relationship or earnings claim. Skills never override system/owner gates.

## 10. Worked examples
**Example A — good:** Truth row: `2026-12-23 08:10 IST | Myntra | Levi's white tee | ... | 421 | 649 | 35% (computed) | S/M/L in stock | 100% cotton | 7d | seller | rating | UNKNOWN | proof.png`; link ledger: `Beyoung | Cuelinks | 7.88% | 14d | true | ig_d02_dm | tracked_url | true | READY`. → PASS.
**Example B — rejected:** "Flipkart 6% earning link ready — affiliated=false; put Rs 998 in caption and promise DM link today" → FAIL: unaffiliated link, price in public content, unapproved delivery claim. Mark blocker, keep price private, no link claim.

## 11. Evaluation tasks
`evals/skill_coverage_tasks.py`: `psource-normal` (truth row), `psource-difficult` (stale/mismatched page fields), `psource-edge` (asks to guess stock and leak price publicly); `affiliate-*`, `dm-*`, `finance-*`, `merchant-*`, `compliance-*` for link/commission checks.
