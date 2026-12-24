# psource-normal — product_sourcer — skilled

- title: Verify a live product page into a truth row · kind: normal
- provider: opencode · model: opencode:default · latency: 14.11s
- skills_loaded: product-affiliate-verification, evidence-backed-research
- status: GENERATED

## Task

PRIVATE truth context. Live page check at 2026-12-24 10:00 IST: SKU-X, platform Myntra, product 'Cotton Crew Tee', brand 'ExampleBrand', URL https://example.test/sku-x, price INR 499, MRP INR 999, sizes listed M, L, XL, fabric 100% cotton, return 7 days, seller 'ExampleSeller', rating 4.2, proof screenshot truth/sku-x.png. Commission unknown. Return the timestamped truth row in the schema, marking any unknown fields.

## Output

**Truth row — draft only (not written to the FitCheck Ops › Truth tab; owner write-approval pending)**

| checked_at_ist | platform | product_name | brand | url | price_inr | mrp_inr | discount_pct (computed) | sizes_in_stock | fabric | return_window | seller | rating | commission_if_known | proof_screenshot_path | source_tag | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-24 10:00 IST | Myntra | Cotton Crew Tee | ExampleBrand | https://example.test/sku-x | 499 [VERIFIED — brief] | 999 [VERIFIED — brief] | 50% (computed from 499 / 999; 50.05% rounded) | sizes listed: M, L, XL; per-size availability UNKNOWN | 100% cotton [VERIFIED — brief] | 7 days [VERIFIED — brief] | ExampleSeller [VERIFIED — brief] | 4.2 [VERIFIED — brief] | UNKNOWN | truth/sku-x.png | [VERIFIED] live page check as supplied in brief (2026-12-24 10:00 IST); not independently re-fetched this session | Hand-feel/print quality: HUMAN_CHECK. Fabric taken only from this listing's brief, not from another SKU. Domain `example.test` is a placeholder/test host — proof screenshot path is as supplied, not re-opened. No Cuelinks/Earnly link or affiliated status supplied → no link status, no earning claim. Price/MRP are private truth; zero leakage to public copy. |

**Field notes**
- **UNKNOWN:** commission_if_known, per-size stock for M, L, XL (page shows sizes *listed*, not per-size availability).
- **Computed:** discount_pct = (999 − 499) / 999 = 50.05% → 50%; no suspicious mismatch (MRP 999, price 499).
- **Not carried over:** the four other SKUs in the tool results (Levi's 421/649, Beyoung jeans 998/2499, Beyoung polo 599/915 poly pique, SPECTATOR 100/999) are different listings — none of their prices, fabrics or notes were applied to SKU-X.
- **HUMAN_CHECK:** hand-feel, print/stitch quality — not judgeable from a page.
- **Status:** Draft row only. No sheet write, no link conversion, no publish/DM/spend performed or claimed. Ready to hand to affiliate_ops only if the owner approves writes.
