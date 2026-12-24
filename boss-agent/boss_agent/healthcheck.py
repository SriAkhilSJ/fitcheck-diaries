"""FitCheck system health check / monitor.

One command to see what is live, what is pending and what is broken.

Usage:
    python -m boss_agent.healthcheck
    python -m boss_agent.healthcheck --json

Checks are read-only. No secrets are printed.
"""

from __future__ import annotations

import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

from .env import load_env

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "state"
REVIEW = STATE / "meta_app_review"

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/131 Safari/537.36"
WEBSITE = "https://fitcheck.crusor.in"


def _get(url: str, timeout: int = 20) -> tuple[int, bytes, str]:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read(), r.headers.get("Content-Type", "")
    except urllib.error.HTTPError as e:
        return e.code, e.read()[:500], ""
    except Exception as e:  # noqa: BLE001 - health check must never crash
        return 0, str(e).encode("utf-8", "replace"), ""


def check_env(env: dict[str, str]) -> dict[str, Any]:
    needed = ["TELEGRAM_BOT_TOKEN", "TELEGRAM_OWNER_CHAT_ID", "SUPABASE_URL", "IG_ACCESS_TOKEN", "IG_USER_ID"]
    missing = [k for k in needed if not env.get(k)]
    return {"name": "env", "ok": not missing, "detail": "all keys present" if not missing else f"missing: {', '.join(missing)}"}


def check_telegram(env: dict[str, str]) -> dict[str, Any]:
    tok = env.get("TELEGRAM_BOT_TOKEN", "")
    if not tok:
        return {"name": "telegram_bot", "ok": False, "detail": "no token"}
    status, body, _ = _get(f"https://api.telegram.org/bot{tok}/getMe", timeout=15)
    try:
        j = json.loads(body)
    except json.JSONDecodeError:
        j = {}
    ok = status == 200 and j.get("ok") is True
    user = (j.get("result") or {}).get("username", "")
    return {"name": "telegram_bot", "ok": ok, "detail": f"@{user}" if ok else f"http {status}"}


def check_dm_webhook(env: dict[str, str]) -> dict[str, Any]:
    base = env.get("SUPABASE_URL", "").rstrip("/")
    token_file = STATE / "dm_verify_token.txt"
    token = token_file.read_text(encoding="utf-8").strip() if token_file.is_file() else ""
    if not base or not token:
        return {"name": "dm_webhook", "ok": False, "detail": "missing url or verify token"}
    q = urllib.parse.urlencode({"hub.mode": "subscribe", "hub.verify_token": token, "hub.challenge": "healthcheck"})
    status, body, _ = _get(f"{base}/functions/v1/ig-dm-webhook?{q}")
    ok = status == 200 and body.decode("utf-8", "replace").strip() == "healthcheck"
    return {"name": "dm_webhook", "ok": ok, "detail": "verify ok" if ok else f"http {status}"}


def check_website() -> dict[str, Any]:
    parts = []
    ok = True
    for path in ("/", "/privacy", "/data-deletion"):
        status, body, ctype = _get(WEBSITE + path)
        good = status == 200 and "html" in ctype.lower() and b"fitcheck" in body.lower()
        ok = ok and good
        parts.append(f"{path} {status}")
    return {"name": "website", "ok": ok, "detail": ", ".join(parts)}


def check_instagram(env: dict[str, str]) -> dict[str, Any]:
    tok = env.get("IG_ACCESS_TOKEN", "")
    ig_id = env.get("IG_USER_ID", "")
    if not tok or not ig_id:
        return {"name": "instagram_api", "ok": False, "detail": "missing token/id"}
    fields = urllib.parse.quote("id,username,followers_count,media_count")
    status, body, _ = _get(f"https://graph.facebook.com/v27.0/{ig_id}?fields={fields}&access_token={urllib.parse.quote(tok)}")
    try:
        j = json.loads(body)
    except json.JSONDecodeError:
        j = {}
    ok = status == 200 and j.get("id") == ig_id
    if ok:
        detail = f"@{j.get('username', '?')} followers={j.get('followers_count', '?')} posts={j.get('media_count', '?')}"
    else:
        detail = f"http {status}"
    return {"name": "instagram_api", "ok": ok, "detail": detail}


def check_local() -> list[dict[str, Any]]:
    from . import agent_specs, dm_flow, products, skills

    out: list[dict[str, Any]] = []
    try:
        out.append({"name": "agents", "ok": len(agent_specs.AGENTS) >= 19, "detail": f"{len(agent_specs.AGENTS)} agents"})
    except Exception as e:  # noqa: BLE001
        out.append({"name": "agents", "ok": False, "detail": str(e)[:80]})
    try:
        n = len(skills.all_skills())
        out.append({"name": "skills", "ok": n >= 8, "detail": f"{n} skill packs"})
    except Exception as e:  # noqa: BLE001
        out.append({"name": "skills", "ok": False, "detail": str(e)[:80]})
    try:
        sel = products.selected_ids()
        out.append({"name": "selected_products", "ok": True, "detail": f"{len(sel)} selected" + ("" if sel else " (owner pick pending)")})
    except Exception as e:  # noqa: BLE001
        out.append({"name": "selected_products", "ok": False, "detail": str(e)[:80]})
    try:
        links = dm_flow.load_links()
        out.append({"name": "dm_links", "ok": True, "detail": f"{len(links)} links saved" + ("" if links else " (DM will say links not ready)")})
    except Exception as e:  # noqa: BLE001
        out.append({"name": "dm_links", "ok": False, "detail": str(e)[:80]})
    pdf = REVIEW / "udyam-fitcheck-diaries.pdf"
    out.append({"name": "udyam_pdf", "ok": pdf.is_file(), "detail": "saved" if pdf.is_file() else "missing"})
    return out


def run_checks() -> list[dict[str, Any]]:
    env = load_env()
    results: list[dict[str, Any]] = [check_env(env), check_telegram(env), check_dm_webhook(env), check_website(), check_instagram(env)]
    results.extend(check_local())
    return results


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    as_json = "--json" in (argv if argv is not None else sys.argv[1:])
    results = run_checks()
    if as_json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        for r in results:
            mark = "OK  " if r["ok"] else "FAIL"
            print(f"[{mark}] {r['name']:16} {r['detail']}")
        ok = sum(1 for r in results if r["ok"])
        print(f"\n{ok}/{len(results)} checks OK")
    return 0 if all(r["ok"] for r in results) else 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
