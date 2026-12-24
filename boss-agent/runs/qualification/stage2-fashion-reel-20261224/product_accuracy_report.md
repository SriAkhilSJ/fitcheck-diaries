# Stage 2 Product Accuracy Report

**Date:** 2026-12-24 · **Scope:** product truth / visual match / affiliate status for the Stage 2 Reel **1 WHITE TEE. 5 WINTER MOODS.**
**Status:** DRAFT for owner review; no link created/activated, no merchant contacted, no publish/DM/spend.

---

## 1. What was verified (from existing runtime truth/ledger, inspected)

| SKU | Merchant | Verified facts | Live/freshness status | Affiliate tracking |
|---|---|---|---|---|
| `levis_white_tee` | Myntra via Earnly | Levi's Men Soft Pure Cotton Round Neck T-Shirt (white); white, soft pure cotton, round neck; prior truth 23 Dec 2026 IST; screenshot proof | Live recheck 2026-12-24 timed out; sizes/stock/fitted fresh confirmation UNKNOWN | Existing link `affiliated=false`, tracking pending (`fc_reel_v02_tee`), **BLOCKED** |
| `beyoung_black_jeans` | Cuelinks / Beyoung | Beyoung Black Regular Fit Mens Jeans; black regular-fit jeans, cotton lycra twill, 7-day returns per prior truth | Live page title matched 2026-12-24; sizes/stock UNKNOWN | Existing link `affiliated=true`, social allowed per prior truth (`fc_reel_v02_jeans`); **not approved/live** |
| `beyoung_white_polo` | Cuelinks / Beyoung | Beyoung Classic White Polo T-Shirt; white polo, poly pique, 7-day returns per prior truth | Live page title matched 2026-12-24; sizes/stock UNKNOWN | Existing link `affiliated=true`, social allowed per prior truth (`fc_reel_v02_polo`); **not approved/live** |

No price is used in public content; full catalog: `product_reference_catalog.csv`.

---

## 2. Visual match audit (actual images inspected)

Visual source: FitCheck-owned v0.2 photoreal **AI concept images** (`runs/lookbook/20261223-v2-formatA/images/`). v0.2 package note says generated via ChatGPT (PC) on 23 Dec 2026; actual source file mtimes are 2026-12-23 20:00 UTC (look-01) and 2026-12-24 06:20-06:28 UTC (look-02 to look-05/flatlay); no prompt/export log preserved. Stage 2 uses bright-graded neck-down/chin-down normalized derivatives + detail crops; no new AI image was generated; no oval blank face mask is shown.

| Reel look | Pieces shown in visual | Product-backed status | Accuracy judgement |
|---|---|---|---|
| 1 College | Brown jacket + white tee + blue straight jeans + white sneakers | White tee = verified selected product concept; other pieces = generic styling props | White tee is visually a white crew-neck tee (reasonable concept match, not exact branded product photo). Blue jeans are **not** the selected black jeans. Brown jacket is generic. |
| 2 Evening | Black puffer + white tee + black jeans + white sneakers | White tee = verified anchor; black jeans = generic styling concept; puffer/sneakers generic | Black jeans visually resemble black straight/regular jeans but are **not an exact image of the Beyoung SKU**; must not be called exact product. |
| 3 Smart Casual | Olive overshirt + white tee + beige chinos + white sneakers | White tee = verified anchor; others generic | No selected polo; chinos/overshirt generic. |
| 4 Cozy | Grey sweater + white tee + charcoal trousers + white sneakers | White tee shown at collar/hem; others generic | Layering concept; no exact product claims. |
| 5 Statement | Camel coat + white tee + dark jeans + brown Chelsea boots | White tee = verified anchor; dark jeans/boots/coat generic | Dark jeans are not verified selected black jeans. |
| CTA flat-lay | Collection of all layers + white tee | White tee central; others generic | Flat-lay shows generic garment shapes, no logos/brand marks; not exact product photos. |

**White polo:** verified product exists in the ledger, but **no owned photoreal image of a white polo is available** and live image generation was unavailable in this run. It is **excluded** from the Reel visuals and public copy; no claim is made that the Reel shows it.

---

## 3. What is honest / what is not claimed

**Honest:**
- All visuals are labelled `AI CONCEPT VISUALS — NOT A REAL TRY-ON` on-screen and in caption.
- Caption says AI concept visuals, not real photos/try-ons.
- Public copy mentions only generic garment types; it does **not** claim exact brands/SKUs in the image.
- Non-selected garments are described as styling pieces, not affiliate products; brand/material/stock UNKNOWN.
- White tee is the only product visually anchored and described as a selected product concept; catalog notes the visual is not exact product photography.
- No prices, no affiliate links, no delivery promises, no fake availability/commission claims.

**Not claimed:**
- That the images are photographs of the actual Levi's/Beyoung products.
- That the black jeans in Look 2 are the exact Beyoung SKU.
- That the white polo appears in the Reel.
- That sizes/stock are available (UNKNOWN; Myntra live check timed out).
- That affiliate links are live/earning.

---

## 4. Product accuracy verdict

- **Product truth / catalog honesty:** PASS for what is claimed (verified facts and limitations are explicit; no fabricated facts).
- **Exact visual product accuracy:** **PARTIAL** — only the white tee is a close concept match; black jeans are a styling approximation, white polo is not shown; no exact selected-SKU images were used.
- **Affiliate eligibility:** existing ledger status only; **no link is live/approved**; Levi's link is `affiliated=false`/pending; Beyoung links `affiliated=true` in ledger but not approved for this Reel.
- **Consequence for scoring:** Product accuracy is capped (4/5, not 5/5) because exact selected-product visual matches for all products are not present. This limitation is explicit in caption, catalog, provenance and quality audit.

## 5. Owner / production next step for product accuracy

If exact product visuals are required before publishing:
1. Obtain written permission/approved asset path for merchant product images or capture owned real photos of the selected SKUs; or
2. Wait until live image generation is accessible and generate exact-product-informed concepts with review; and
3. Resolve Earnly tracking (`affiliated=true`) for Levi's and approve any link use only after a real-comment follow-gate test.

Until then, keep the Reel labelled as **AI concept styling**, not exact product demonstration.
