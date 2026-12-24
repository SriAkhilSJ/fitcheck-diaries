from common import call_agent, OUT
import json
from pathlib import Path

recheck_path = OUT / "workflow_logs" / "product_live_recheck.json"
recheck = json.loads(recheck_path.read_text(encoding="utf-8")) if recheck_path.is_file() else {}
links = json.loads(Path(r"C:\Users\Administrator\Downloads\Affiliate-Marketting\boss-agent\runs\products\links.json").read_text(encoding="utf-8"))
selected = json.loads(Path(r"C:\Users\Administrator\Downloads\Affiliate-Marketting\boss-agent\runs\products\selected.json").read_text(encoding="utf-8"))

CONTEXT = (
    "SELECTED PRODUCT IDS: " + json.dumps(selected, ensure_ascii=False) + "\n\n"
    + "EXISTING LINK LEDGER (runs/products/links.json; do not change or create links):\n"
    + json.dumps(links, ensure_ascii=False, indent=2)
    + "\n\nLIVE PUBLIC-PAGE RECHECK (2026-12-24 UTC via runtime read-only web_search_fetch; raw fetch excerpts saved in workflow_logs/product_live_recheck.json; Beyoung 2 pages ok; Myntra may fail/timeout):\n"
    + json.dumps({k: {kk: vv for kk, vv in v.items() if kk != "excerpt"} for k, v in recheck.items()}, ensure_ascii=False, indent=2)
    + "\n\nPRIOR VERIFIED SNAPSHOT EVIDENCE: truth screenshots under boss-agent/runs/truth/ (2026-12-22): "
    + "2026-12-22_myntra_levis-soft-cotton-tee.png, 2026-12-22_beyoung_black-regular-fit-jeans.png, 2026-12-22_beyoung_classic-white-polo.png. "
    + "The verified truth table (tool read_truth) is the authoritative private record for 23 Dec 2026 IST; the screenshots show product pages, prices, ratings and product imagery."
)

TASK = r"""
Act as Product Sourcer / Product Truth Verifier. Verify the three owner-selected products using the supplied runtime tools and evidence. Do NOT create affiliate links, do not contact merchants, do not change truth files, and do not invent any URL, stock, size, fabric, rating or availability.

Return ONLY a valid JSON object with this exact shape:
{
  "verification_date_utc": "2026-12-24",
  "products": [
    {
      "sku_id": "...",
      "brand": "...",
      "exact_product_name": "...",
      "product_page_url": "...",
      "verified_image_source": "local screenshot path + description",
      "colour": "...",
      "style_category": "...",
      "material_verified": "... or UNKNOWN",
      "fit_verified": "... or UNKNOWN",
      "relevant_specifications": "...",
      "availability_evidence": "prior truth snapshot date + screenshot, plus live recheck result if any",
      "live_recheck_2026_12_24": "CONFIRMED_MATCH | BLOCKED/TIMEOUT | NOT_RECHECKED",
      "affiliate_program_status": "... from links.json/catalog; do not activate",
      "affiliate_link_status": "TRACKED_AFFILIATED_TRUE | UNTRACKED_PENDING_AFFILIATED_FALSE",
      "verification_timestamp": "...",
      "source_evidence": "...",
      "limitations_or_unknowns": "..."
    }
  ],
  "excluded_products": [
    {"sku_id": "spectator_white_tee", "reason": "not owner-selected; mixed rating 3.8 from prior truth; not used"}
  ],
  "notes": ["no price is included in public content", "do not claim live stock/size verification beyond inspected evidence", ...]
}

Rules:
- Include all 3 selected products. Mark unknown fields UNKNOWN, not guessed.
- Only say live recheck CONFIRMED_MATCH if the supplied live recheck ok=true and its excerpt matches the truth fields; if Myntra fetch failed/timed out, mark BLOCKED/TIMEOUT and rely on the prior verified snapshot, explicitly noting the freshness limit.
- Product page URLs must come from links.json or verified truth; never construct a new URL.
- Do not include prices/MRPs/discounts in the JSON (this catalog is used across the workflow and must stay price-free).
- Keep exact product names and cloth facts consistent with the runtime truth/brief.

Output JSON only.
"""
r = call_agent("product_sourcer", "04_product_sourcer", TASK, context_text=CONTEXT, prefetch_tools=[
    ("read_truth", {}, 2500),
    ("list_selected_products", {}, 500),
    ("verify_price", {"query": "levis white tee"}, 900),
    ("verify_price", {"query": "beyoung black jeans"}, 900),
    ("verify_price", {"query": "beyoung white polo"}, 900),
    ("product_images", {"sku_id": "levis_white_tee"}, 500),
    ("product_images", {"sku_id": "beyoung_black_jeans"}, 500),
    ("product_images", {"sku_id": "beyoung_white_polo"}, 500),
], max_tokens=3000)
print(json.dumps({k: v for k, v in r.items() if k != "content"}, ensure_ascii=False, indent=2))
print("--- preview ---")
print(r.get("content", "")[:2200])
