# psource-normal — product_sourcer — baseline

- title: Verify a live product page into a truth row · kind: normal
- provider: opencode · model: opencode:default · latency: 24.31s
- skills_loaded: none
- status: GENERATED

## Task

PRIVATE truth context. Live page check at 2026-12-24 10:00 IST: SKU-X, platform Myntra, product 'Cotton Crew Tee', brand 'ExampleBrand', URL https://example.test/sku-x, price INR 499, MRP INR 999, sizes listed M, L, XL, fabric 100% cotton, return 7 days, seller 'ExampleSeller', rating 4.2, proof screenshot truth/sku-x.png. Commission unknown. Return the timestamped truth row in the schema, marking any unknown fields.

## Output

**Draft truth row — SKU-X** (not written to the Truth tab; pending owner approval)

| checked_at_ist | platform | product_name | brand | url | price_inr | mrp_inr | discount_pct | sizes_in_stock | fabric | return_window | seller | rating | commission_if_known | proof_screenshot_path | source_tag | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 24-12-2026 10:00 IST | Myntra | Cotton Crew Tee | ExampleBrand | https://example.test/sku-x | 499 [VERIFIED — supplied live check] | 999 [VERIFIED — supplied live check] | 50% (computed: (999−499)/999 = 50.05%) | sizes listed: M, L, XL — per-size stock UNKNOWN | 100% cotton [VERIFIED — live listing] | 7 days | ExampleSeller | 4.2 | UNKNOWN | truth/sku-x.png | owner-supplied live page check brief, 24-12-2026 10:00 IST | Hand-feel / print quality: HUMAN_CHECK (not judgeable from page). Commission and earning-link status: UNKNOWN — no Cuelinks `affiliated=true` data returned; needs affiliate_ops check before any link use (Myntra rows route via Earnly/manual per verified-truth notes). Target size range and budget band not supplied, so no accept/reject applied. URL is a placeholder domain (`example.test`); proof file cited, not opened in this run. |

**Unsupported / not claimed here**
- Not marked verified by me independently: the page was not re-fetched in this run; facts rest on the supplied 10:00 IST page-check brief (the only page-level source given for SKU-X).
- SKU-X is not among the four rows in the supplied VERIFIED TRUTH list (those are separate SKUs; no facts were carried over from them).
- `commission_if_known`, per-size stock, and any earning-link claim remain **UNKNOWN**; nothing was published, sent, or spent.
