"""Product catalog, owner-selected products, and the price-free CONTENT BRIEF.

Boundary (agreed design):
  * Content pod gets  -> selected product IMAGES + cloth facts (fabric, cut, colour, details)
  * Content pod NEVER gets -> price / MRP / discount / rating claims / tracked links
  * Affiliate Ops + owner + DM/Compliance/Analyst/Finance -> private ledger (price, links)
Prices are shown only by the merchant page after the DM link is clicked.

Files (under runs/products/):
  selected.json      ids of owner-selected products
  <sku_id>/*.jpg     product images for that selected product (reference for content pod)
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
PRODUCTS_DIR = ROOT / "runs" / "products"
IMAGE_SUFFIXES = (".png", ".jpg", ".jpeg", ".webp")

# Verified 23 Dec 2026 IST. `price`/`mrp`/`discount`/`note` are PRIVATE (never sent to content).
CATALOG: list[dict[str, Any]] = [
    {
        "id": "levis_white_tee",
        "name": "Levi's Men Soft Pure Cotton Round Neck T-Shirt (white)",
        "short": "Levi's white tee",
        "category": "tshirt",
        "merchant": "Myntra via Earnly",
        "cloth": "white, soft pure cotton, round neck T-shirt",
        "price": 421,
        "mrp": 649,
        "discount": "35% off",
        "rating": None,
        "note": "tracked link needs affiliated=true check before use",
        "verified": "23 Dec 2026 IST",
        "why": "Verified budget swap for the white tee in 2 winter looks",
    },
    {
        "id": "beyoung_black_jeans",
        "name": "Beyoung Black Regular Fit Mens Jeans",
        "short": "Beyoung black jeans",
        "category": "jeans",
        "merchant": "Cuelinks open campaign (Beyoung, social allowed)",
        "cloth": "black regular-fit jeans, cotton lycra twill, 7-day returns",
        "price": 998,
        "mrp": 2499,
        "discount": "60% off",
        "rating": None,
        "note": "affiliated=true via Cuelinks campaign (Beyoung)",
        "verified": "23 Dec 2026 IST",
        "why": "Verified black jeans for the All Black Winter look",
    },
    {
        "id": "beyoung_white_polo",
        "name": "Beyoung Classic White Polo T-Shirt",
        "short": "Beyoung white polo",
        "category": "polo",
        "merchant": "Cuelinks open campaign (Beyoung, social allowed)",
        "cloth": "white polo T-shirt, poly pique, 7-day returns",
        "price": 599,
        "mrp": 915,
        "discount": "35% off",
        "rating": None,
        "note": "poly pique, 7-day returns",
        "verified": "23 Dec 2026 IST",
        "why": "Verified white polo for the Polo + Shacket look",
    },
    {
        "id": "spectator_white_tee",
        "name": "SPECTATOR Men Solid Round Neck Cotton Blend White T-Shirt",
        "short": "SPECTATOR white tee",
        "category": "tshirt",
        "merchant": "Flipkart via Earnly (manual link only)",
        "cloth": "white solid round-neck T-shirt, cotton blend",
        "price": 100,
        "mrp": 999,
        "discount": "90% off",
        "rating": 3.8,
        "note": "rating 3.8 mixed - mention honestly if referenced; Earnly manual link",
        "verified": "23 Dec 2026 IST",
        "why": "Verified lowest-price white tee swap (rating 3.8 mixed)",
    },
]


def _selected_path() -> Path:
    return PRODUCTS_DIR / "selected.json"


def _load_json(path: Path, default: Any) -> Any:
    if not path.is_file():
        return default
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return default


def _save_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def catalog_by_id() -> dict[str, dict[str, Any]]:
    return {row["id"]: row for row in CATALOG}


def selected_ids() -> list[str]:
    data = _load_json(_selected_path(), [])
    if isinstance(data, dict):
        data = data.get("ids", [])
    return [str(x) for x in data if isinstance(x, str)]


def save_selected(ids: list[str]) -> list[str]:
    known = catalog_by_id()
    clean: list[str] = []
    for sid in ids:
        if sid in known and sid not in clean:
            clean.append(sid)
    _save_json(_selected_path(), {"ids": clean, "updated": _now()})
    return clean


def _now() -> str:
    from datetime import datetime, timezone

    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def images_for(sku_id: str) -> list[str]:
    folder = PRODUCTS_DIR / sku_id
    if not folder.is_dir():
        return []
    out: list[str] = []
    for path in sorted(folder.iterdir()):
        if path.is_file() and path.suffix.lower() in IMAGE_SUFFIXES and path.stat().st_size > 500:
            try:
                out.append(str(path.relative_to(ROOT)))
            except ValueError:
                out.append(str(path))
    return out


def content_brief_block() -> str:
    """Price-free block for content agents: selected product images + cloth facts."""
    ids = selected_ids()
    lines = ["SELECTED PRODUCTS (content brief — use the product images to match cloth; NO PRICES in content):"]
    if not ids:
        lines.append("- none selected yet. Owner picks from /products in Telegram. Do not invent products or prices.")
        return "\n".join(lines)
    known = catalog_by_id()
    for sid in ids:
        meta = known.get(sid)
        if not meta:
            lines.append(f"- {sid} (unknown id — ignore)")
            continue
        imgs = images_for(sid)
        img_txt = ", ".join(imgs) if imgs else f"(no product image saved yet — add to runs/products/{sid}/)"
        lines.append(f"- {meta['name']} [{meta['category']}] | cloth: {meta['cloth']} | images: {img_txt}")
    lines.append("Attach the product images as visual reference only. Never state a price, offer, rating or link.")
    return "\n".join(lines)


def _utf8_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def main(argv: list[str] | None = None) -> int:  # pragma: no cover - CLI helper
    import argparse

    _utf8_stdio()
    parser = argparse.ArgumentParser(description="Product catalog + selected products + content brief")
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--select", default="", help="comma ids to set as selected")
    parser.add_argument("--clear", action="store_true")
    parser.add_argument("--brief", action="store_true")
    parser.add_argument("--images", action="store_true")
    args = parser.parse_args(argv)
    if args.select or args.clear:
        ids = [x.strip() for x in args.select.split(",") if x.strip()] if args.select else []
        print("selected:", save_selected(ids))
    if args.list or not (args.brief or args.images or args.select or args.clear):
        for row in CATALOG:
            print(f"{row['id']:22} {row['name'][:52]:52} Rs {row['price']}  [{row['category']}]")
        print("selected:", selected_ids() or "none")
    if args.brief:
        print(content_brief_block())
    if args.images:
        for sid in selected_ids():
            print(sid, "->", images_for(sid) or "no images yet")
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
