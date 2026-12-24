from common import call_agent, OUT
import json

opp = (OUT / "opportunity_selection.md").read_text(encoding="utf-8")
CONTEXT = (
    "SELECTED CONCEPT (from opportunity_selection.md):\n" + opp[:3800]
    + "\n\nVERIFIED PRODUCT FACTS (price-free; use only these facts):\n"
    + "- Levi's white tee: white, soft pure cotton, round-neck short/half-sleeve T-shirt; fit/sizes/stock UNKNOWN.\n"
    + "- Beyoung black jeans: black, regular-fit men's jeans; cotton lycra twill and 7-day returns per prior truth snapshot; sizes/stock UNKNOWN.\n"
    + "- Beyoung white polo: white polo T-shirt; poly pique and 7-day returns per prior truth snapshot; fit/sizes/stock UNKNOWN.\n"
    + "Generic owned styling layers (NOT verified affiliate SKUs; brand/material/fit UNKNOWN): beige overshirt, olive overshirt, black overshirt, generic beige chinos, white sneakers, black loafers, brown belt, watch, backpack/tote. Do not state their fabric or brand as fact.\n"
    + "PUBLIC RULES: zero prices/currency/MRP/discount; no cheap/sasta; no body shaming; no fake try-on; faceless flat-lay/illustrative concept visuals; CTA `Follow and comment — TEE`; no delivery promise."
)

TASK = r"""
Act as Outfit Planner. Produce the final `outfit_plan.md` deliverable for the selected 54s, 5-look editorial lookbook: "3 Verified Basics → 5 College-to-Weekend Looks".

Required content:
1. Header: date/status (DRAFT, no publish/spend), concept summary, verified-vs-generic legend.
2. Outfit table with columns: `Look # | Look name | Occasion | Top | Bottom | Outer / layer | Shoes | Accessory | Why it works (fit/proportion/colour/occasion/reuse) | Faceless visual idea`.
3. Garment-by-garment breakdown for all 5 looks (bullet list per look): mark each item `[VERIFIED PRODUCT: sku_id]` or `[GENERIC OWNED PROP — brand/material UNKNOWN; not an affiliate SKU]`.
4. Colour coordination and styling coherence: colour story per look, why pieces pair, proportion notes (straight/regular fit, hem/ankle, layering length, tuck/untuck), respectful language, no body claims/guarantees.
5. Missing garments/accessories checklist: what is needed to shoot/edit each look and what is not verified/available; mark `MISSING` where applicable (e.g., generic props not physically photographed; we will use illustrative concept visuals, not real photos).
6. Constraints check: zero price/currency; zero cheap/sasta; no unverified fabric/brand claims for generic items; all 3 verified products used across the 5 looks; each look uses at least one verified product; no fake try-on/face; CTA non-delivery; all 5 looks distinct enough for 5-look reel.

Make the 5 looks concrete and distinct. Suggested direction (you may refine while keeping all constraints):
1 College Layer; 2 Clean Internship; 3 Evening Date; 4 Weekend Ease; 5 Monochrome Minimal.
Use white tee, black jeans, white polo as anchors; generic layers/accessories add variety. Keep public text price-free.
Output the complete Markdown file only (~900-1,300 words). It will be saved directly as `outfit_plan.md`.
"""
r = call_agent("outfit_planner", "08_outfit_planner", TASK, context_text=CONTEXT, prefetch_tools=[
    ("content_brief", {}, 1600),
    ("product_images", {"sku_id": "levis_white_tee"}, 300),
    ("product_images", {"sku_id": "beyoung_black_jeans"}, 300),
    ("product_images", {"sku_id": "beyoung_white_polo"}, 300),
], max_tokens=3200)
print(json.dumps({k: v for k, v in r.items() if k != "content"}, ensure_ascii=False, indent=2))
print("--- preview ---")
print(r.get("content", "")[:1600])
(OUT / "outfit_plan.md").write_text(r.get("content", "").strip() + "\n", encoding="utf-8")
