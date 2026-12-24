"""Affiliate Ops: product shortlist for the owner, decision learning, canary autonomy.

Flow (owner-agreed):
  1. Affiliate Ops builds a shortlist of candidate products (verified truth + images + why + commission facts).
  2. Owner picks / skips from Telegram: /products  /pick <id>  /skip <id>.
  3. Every decision is logged -> preferences learn (categories, merchants, pick rate).
  4. Canary release of autonomy:
       Level 1  agent proposes shortlist, owner picks every product        (start here)
       Level 2  agent picks by approved rules, owner reviews/overrides     (>=5 picks & pick_rate >= 50%)
       Level 3  agent handles all product selection (publish still gated)  (>=15 picks & pick_rate >= 70%)
  5. Selected products -> content pod gets IMAGES + cloth facts (no price); private flows get link/price.
"""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from typing import Any

from . import products

LEVEL_LABELS = {
    1: "Level 1 — agent proposes shortlist, owner picks every product",
    2: "Level 2 — agent picks by approved rules, owner reviews/overrides",
    3: "Level 3 — agent handles all product selection (publish still owner-approved)",
}


class AffiliateOpsError(RuntimeError):
    pass


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _decisions_path():
    return products.PRODUCTS_DIR / "decisions.jsonl"


def _prefs_path():
    return products.PRODUCTS_DIR / "preferences.json"


def _autonomy_path():
    return products.PRODUCTS_DIR / "autonomy.json"


def _load_decisions() -> list[dict[str, Any]]:
    path = _decisions_path()
    if not path.is_file():
        return []
    rows: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return rows


def _append_decision(sku_id: str, decision: str, by: str) -> None:
    path = _decisions_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    entry = {"ts": _now(), "sku_id": sku_id, "decision": decision, "by": by}
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry, ensure_ascii=False) + "\n")


def shortlist(limit: int = 6) -> list[dict[str, Any]]:
    """Candidate products for the owner (owner sees private price too)."""
    selected = set(products.selected_ids())
    rows: list[dict[str, Any]] = []
    for meta in products.CATALOG:
        if meta["id"] in selected:
            continue
        row = dict(meta)
        row["images"] = products.images_for(meta["id"])
        rows.append(row)
        if len(rows) >= limit:
            break
    return rows


def stats() -> dict[str, Any]:
    decisions = _load_decisions()
    picks = [d for d in decisions if d.get("decision") == "pick"]
    skips = [d for d in decisions if d.get("decision") == "skip"]
    total = len(picks) + len(skips)
    known = products.catalog_by_id()
    by_category: dict[str, int] = {}
    by_merchant: dict[str, int] = {}
    for d in picks:
        meta = known.get(str(d.get("sku_id", "")))
        if not meta:
            continue
        by_category[meta["category"]] = by_category.get(meta["category"], 0) + 1
        merchant = str(meta.get("merchant", "")).split(" via ")[0].split(" (")[0]
        by_merchant[merchant] = by_merchant.get(merchant, 0) + 1
    return {
        "picks": len(picks),
        "skips": len(skips),
        "pick_rate": round(len(picks) / total, 2) if total else 0.0,
        "by_category": by_category,
        "by_merchant": by_merchant,
        "selected": products.selected_ids(),
    }


def canary_level(st: dict[str, Any] | None = None) -> int:
    s = st or stats()
    if s["picks"] >= 15 and s["pick_rate"] >= 0.7:
        return 3
    if s["picks"] >= 5 and s["pick_rate"] >= 0.5:
        return 2
    return 1


def autonomy_status() -> dict[str, Any]:
    s = stats()
    level = canary_level(s)
    return {"level": level, "label": LEVEL_LABELS[level], "stats": s}


def owner_decision(sku_id: str, decision: str, by: str = "owner") -> dict[str, Any]:
    """Record owner's pick/skip on a shortlist candidate; updates selected products + learning."""
    sid = (sku_id or "").strip()
    dec = (decision or "").strip().lower()
    known = products.catalog_by_id()
    if sid not in known:
        raise AffiliateOpsError(f"unknown product id '{sid}' — use /products to see ids")
    if dec not in ("pick", "skip"):
        raise AffiliateOpsError("decision must be pick or skip")
    ids = products.selected_ids()
    if dec == "pick" and sid not in ids:
        ids.append(sid)
        products.save_selected(ids)
    if dec == "skip" and sid in ids:
        ids = [x for x in ids if x != sid]
        products.save_selected(ids)
    _append_decision(sid, dec, by)
    s = stats()
    level = canary_level(s)
    pref = {
        "updated": _now(),
        "picks": s["picks"],
        "skips": s["skips"],
        "pick_rate": s["pick_rate"],
        "by_category": s["by_category"],
        "by_merchant": s["by_merchant"],
        "autonomy_level": level,
    }
    path = _prefs_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(pref, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    aut = _autonomy_path()
    aut.parent.mkdir(parents=True, exist_ok=True)
    aut.write_text(
        json.dumps({"level": level, "label": LEVEL_LABELS[level], "updated": _now()}, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    meta = known[sid]
    verb = "✅ Selected" if dec == "pick" else "❌ Skipped"
    return {
        "sku_id": sid,
        "decision": dec,
        "verb": verb,
        "name": meta["name"],
        "selected": products.selected_ids(),
        "stats": s,
        "level": level,
        "level_label": LEVEL_LABELS[level],
        "message": (
            f"{verb}: {meta['name']}\n"
            f"Selected now ({len(products.selected_ids())}): {', '.join(products.selected_ids()) or 'none'}\n"
            f"Autonomy: {LEVEL_LABELS[level]}"
        ),
    }


def shortlist_text(limit: int = 6) -> str:
    rows = shortlist(limit)
    lines = ["🛒 Affiliate Ops — product shortlist (owner picks)"]
    if not rows:
        lines.append("All verified products are already selected. Nothing new to pick right now.")
        lines.append("Selected: " + (", ".join(products.selected_ids()) or "none"))
        return "\n".join(lines)
    for i, row in enumerate(rows, 1):
        price = f"Rs {row['price']} (MRP Rs {row['mrp']}, {row['discount']})"
        rating = f" · rating {row['rating']}" if row.get("rating") else ""
        lines.append(
            f"{i}. {row['id']}\n"
            f"   {row['name']}\n"
            f"   {price} · {row['merchant']}{rating}\n"
            f"   cloth: {row['cloth']}\n"
            f"   why: {row['why']}\n"
            f"   images: {'yes' if row['images'] else 'not saved yet'}"
        )
    sel = products.selected_ids()
    lines.append("")
    lines.append("Selected: " + (", ".join(sel) if sel else "none"))
    lines.append("Reply: /pick <id>  ·  /skip <id>  ·  /autonomy")
    return "\n".join(lines)


def autonomy_text() -> str:
    st = autonomy_status()
    s = st["stats"]
    cats = ", ".join(f"{k}:{v}" for k, v in sorted(s["by_category"].items())) or "none yet"
    merch = ", ".join(f"{k}:{v}" for k, v in sorted(s["by_merchant"].items())) or "none yet"
    return (
        f"🧪 Product-selection autonomy: {st['label']}\n"
        f"Stats: picks {s['picks']} · skips {s['skips']} · pick rate {int(round(s['pick_rate'] * 100))}%\n"
        f"Learned preferences — categories: {cats} · merchants: {merch}\n"
        f"Selected products: {', '.join(s['selected']) or 'none'}\n"
        "Next levels: L2 at ≥5 picks & pick rate ≥50% · L3 at ≥15 picks & pick rate ≥70% (publish still owner-approved)."
    )


def _utf8_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def main(argv: list[str] | None = None) -> int:  # pragma: no cover - CLI helper
    import argparse

    _utf8_stdio()
    parser = argparse.ArgumentParser(description="Affiliate Ops shortlist + owner decisions + canary autonomy")
    parser.add_argument("--shortlist", action="store_true")
    parser.add_argument("--pick", default="")
    parser.add_argument("--skip", default="")
    parser.add_argument("--status", action="store_true")
    args = parser.parse_args(argv)
    try:
        if args.pick:
            print(owner_decision(args.pick, "pick")["message"])
        if args.skip:
            print(owner_decision(args.skip, "skip")["message"])
    except AffiliateOpsError as exc:
        print(f"Affiliate Ops error: {exc}")
        return 1
    if args.shortlist or not (args.pick or args.skip or args.status):
        print(shortlist_text())
    if args.status:
        print(autonomy_text())
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
