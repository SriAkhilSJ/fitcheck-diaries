"""DM flow: private link store + follow-gate messages for comment→DM automation.

Links live privately in runs/products/links.json (never given to content agents).
Cloud copy for the auto-DM webhook is pushed into Supabase `dm_config` by
boss_agent.dm_cloud.sync_messages() (messages + link list, no prices).
"""

from __future__ import annotations

import json
import re
import sys
from datetime import datetime, timezone
from typing import Any

from . import products

URL_RE = re.compile(r"^https?://\S+$", re.I)

FOLLOW_PROMPT = (
    "Bhai pehle @fitcheck_.diaries ko follow karo, phir DONE likh ke bhejo — uske baad link bhej dunga.\nReply STOP to opt-out"
)
NOT_FOLLOWING = "If not following, DONE simply does nothing (no reply)."
LINKS_INTRO = (
    "Yeh rahe aapke looks ke links 👇\n"
    "Price aur size merchant page pe dikhega.\n"
    "Disclosure: Affiliate links may earn a commission."
)


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _links_path():
    return products.PRODUCTS_DIR / "links.json"


def load_links() -> dict[str, dict[str, Any]]:
    path = _links_path()
    if not path.is_file():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}
    return data if isinstance(data, dict) else {}


def save_link(
    sku_id: str,
    url: str,
    *,
    source: str = "",
    subid: str = "",
    affiliated: bool | None = None,
) -> dict[str, Any]:
    sid = (sku_id or "").strip()
    known = products.catalog_by_id()
    if sid not in known:
        raise ValueError(f"unknown product id '{sid}' — use /products to see ids")
    link = (url or "").strip()
    if not URL_RE.match(link):
        raise ValueError("link must start with http:// or https://")
    data = load_links()
    entry = {
        "url": link,
        "source": source or known[sid].get("merchant", ""),
        "subid": subid,
        "affiliated": affiliated,
        "updated": _now(),
    }
    data[sid] = entry
    path = _links_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return entry


def selected_links() -> list[dict[str, Any]]:
    links = load_links()
    known = products.catalog_by_id()
    out: list[dict[str, Any]] = []
    for sid in products.selected_ids():
        row = links.get(sid)
        meta = known.get(sid)
        if row and meta:
            out.append({"sku_id": sid, "name": meta["short"], "url": row["url"], "source": row.get("source", "")})
    return out


def links_message() -> str:
    links = selected_links()
    lines = [LINKS_INTRO, ""]
    if not links:
        lines.append("Abhi selected products ke links ready nahi hain — thodi der me bhejte hain.")
        return "\n".join(lines)
    for i, row in enumerate(links, 1):
        lines.append(f"{i}. {row['name']} — {row['url']}")
    return "\n".join(lines)


def dm_pack_text() -> str:
    lines = [
        "📩 DM pack (manual copy/paste)",
        "",
        "— When someone comments (private reply with 1 button: DONE):",
        FOLLOW_PROMPT,
        "",
        "— If not following yet:",
        "DONE does nothing (no reply). No conversation.",
        "",
        "— Links message (only after follow is confirmed):",
        links_message(),
    ]
    return "\n".join(lines)


def cloud_messages() -> dict[str, Any]:
    """Config pushed to Supabase dm_config for the auto-DM edge function."""
    return {
        "follow_prompt": FOLLOW_PROMPT,
        "links_intro": LINKS_INTRO,
        "links": [{"name": row["name"], "url": row["url"]} for row in selected_links()],
        "updated": _now(),
    }


def _utf8_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def main(argv: list[str] | None = None) -> int:  # pragma: no cover - CLI helper
    import argparse

    _utf8_stdio()
    parser = argparse.ArgumentParser(description="DM link pack")
    parser.add_argument("--pack", action="store_true")
    parser.add_argument("--links", action="store_true")
    parser.add_argument("--link", nargs=2, metavar=("SKU_ID", "URL"))
    args = parser.parse_args(argv)
    try:
        if args.link:
            save_link(args.link[0], args.link[1], source="owner")
            print("saved link for", args.link[0])
    except ValueError as exc:
        print("error:", exc)
        return 1
    if args.links or not (args.pack or args.link):
        print(json.dumps(load_links(), ensure_ascii=False, indent=2))
    if args.pack:
        print(dm_pack_text())
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
