from pathlib import Path
import csv, json, sys

OUT = Path(__file__).resolve().parents[1]
raw = (OUT / "agent_outputs" / "04_product_sourcer.md").read_text(encoding="utf-8")
body = "\n".join(l for l in raw.splitlines() if not l.startswith("<!--")).strip()
data = json.loads(body)
(OUT / "workflow_logs" / "product_sourcer.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

# Product Sourcer marked jeans material UNKNOWN because read_truth text omitted the cloth fact.
# The repository's verified products.CATALOG (23 Dec 2026 IST) supplies: "black regular-fit jeans, cotton lycra twill, 7-day returns".
# Apply that source-backed fact and label its provenance; do not change anything else.
material_override = {
    "beyoung_black_jeans": "cotton lycra twill (verified products.CATALOG 23 Dec 2026 IST; not re-read live 24 Dec)",
}
spec_override = {
    "beyoung_black_jeans": "Black; regular fit per product name; cotton lycra twill and 7-day returns per prior verified catalog; closure, rise, sizes, and size-level stock UNKNOWN",
}

cols = [
    "sku_id", "brand", "exact_product_name", "product_page_url", "verified_image_source",
    "colour", "style", "material_if_verified", "fit_if_verified", "relevant_specifications",
    "availability_evidence", "affiliate_program_status", "affiliate_link_status",
    "verification_timestamp", "source_evidence", "live_recheck_2026_12_24", "limitations_or_unknowns",
]
rows = []
for p in data["products"]:
    sid = p["sku_id"]
    mat = material_override.get(sid, p.get("material_verified", "UNKNOWN"))
    spec = spec_override.get(sid, p.get("relevant_specifications", ""))
    rows.append({
        "sku_id": sid,
        "brand": p.get("brand", ""),
        "exact_product_name": p.get("exact_product_name", ""),
        "product_page_url": p.get("product_page_url", ""),
        "verified_image_source": p.get("verified_image_source", ""),
        "colour": p.get("colour", ""),
        "style": p.get("style_category", ""),
        "material_if_verified": mat,
        "fit_if_verified": p.get("fit_verified", "UNKNOWN"),
        "relevant_specifications": spec,
        "availability_evidence": p.get("availability_evidence", ""),
        "affiliate_program_status": p.get("affiliate_program_status", ""),
        "affiliate_link_status": p.get("affiliate_link_status", ""),
        "verification_timestamp": p.get("verification_timestamp", ""),
        "source_evidence": p.get("source_evidence", ""),
        "live_recheck_2026_12_24": p.get("live_recheck_2026_12_24", ""),
        "limitations_or_unknowns": p.get("limitations_or_unknowns", ""),
    })

csv_path = OUT / "verified_product_catalog.csv"
with csv_path.open("w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    w.writerows(rows)
print("wrote", csv_path, len(rows), "rows")
for r in rows:
    print(r["sku_id"], "|", r["material_if_verified"], "|", r["fit_if_verified"], "|", r["affiliate_link_status"])
