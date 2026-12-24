"""Push DM message config (links + follow-gate copy) to Supabase dm_config.

The edge function `ig-dm-webhook` reads `dm_config.messages` on every event.
Whenever /link or /pick changes links, the bot calls sync_messages() (best effort)
so the auto-DM uses the latest links. Sync token lives in state/dm_sync_token.txt
(never hardcoded); if the file is missing the sync is skipped.
"""

from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

from . import dm_flow
from .env import load_env

ROOT = Path(__file__).resolve().parents[1]
SYNC_TOKEN_PATH = ROOT / "state" / "dm_sync_token.txt"
def _sync_token() -> str:
    try:
        tok = SYNC_TOKEN_PATH.read_text(encoding="utf-8").strip()
        if tok:
            return tok
    except OSError:
        pass
    return ""


def sync_messages(env: dict[str, str] | None = None, *, timeout: int = 10) -> bool:
    """POST messages config to Supabase RPC update_dm_messages. Returns True on success."""
    values = env if env is not None else load_env()
    base = str(values.get("SUPABASE_URL") or "").rstrip("/")
    key = values.get("SUPABASE_PUBLISHABLE_KEY") or values.get("SUPABASE_ANON_KEY") or ""
    token = _sync_token()
    if not base or not key or not token:
        return False
    payload = dm_flow.cloud_messages()
    req = urllib.request.Request(
        f"{base}/rest/v1/rpc/update_dm_messages",
        data=json.dumps({"p_value": payload, "p_token": token}).encode("utf-8"),
        headers={"apikey": key, "Authorization": f"Bearer {key}", "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return 200 <= resp.status < 300
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, OSError):
        return False


def main() -> int:  # pragma: no cover - CLI helper
    ok = sync_messages()
    print("dm messages synced" if ok else "dm messages sync FAILED")
    return 0 if ok else 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
