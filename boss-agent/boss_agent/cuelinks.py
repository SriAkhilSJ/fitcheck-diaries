"""Cuelinks publisher API v3 client (stdlib only).

Base: https://developers.cuelinks.com/pub_api/v3
Auth: Authorization: Token <CUELINKS_API_KEY>

Live-verified on 2026-12-22 with the account key:
* GET  /ping                      (documented health check + key scopes)
* GET  /campaigns?q=...&per_page= (campaign search; filters applied locally)
* POST /links/convert             (returns data.tracking_url + data.affiliated)

IMPORTANT: convert returns affiliated=false until the campaign application is
approved. Never present an unaffiliated link as an earning link.
"""

from __future__ import annotations

import json
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

from .env import load_env

DEFAULT_BASE_URL = "https://developers.cuelinks.com/pub_api/v3"
DEFAULT_TIMEOUT = 45


class CuelinksError(RuntimeError):
    """Raised for failed Cuelinks calls. Never contains the API key."""


class CuelinksClient:
    def __init__(
        self,
        api_key: str,
        base_url: str = DEFAULT_BASE_URL,
        *,
        timeout: int = DEFAULT_TIMEOUT,
    ) -> None:
        if not api_key:
            raise CuelinksError("CUELINKS_API_KEY is missing in boss-agent/.env")
        self._api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    @classmethod
    def from_env(cls, env: dict[str, str] | None = None, **kwargs: Any) -> "CuelinksClient":
        values = env if env is not None else load_env()
        base = values.get("CUELINKS_BASE_URL") or DEFAULT_BASE_URL
        return cls(api_key=values.get("CUELINKS_API_KEY", ""), base_url=base, **kwargs)

    def _redact(self, text: str) -> str:
        return text.replace(self._api_key, "[redacted]") if self._api_key else text

    def _request(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        payload: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        url = f"{self.base_url}/{path.lstrip('/')}"
        if params:
            clean = {k: v for k, v in params.items() if v is not None and v != ""}
            if clean:
                url += "?" + urllib.parse.urlencode(clean)
        data = json.dumps(payload).encode("utf-8") if payload is not None else None
        headers = {
            "Authorization": f"Token {self._api_key}",
            "Accept": "application/json",
            "Content-Type": "application/json",
            "User-Agent": "fitcheck-boss-agent/2.0",
        }
        request = urllib.request.Request(url, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                raw = response.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as exc:
            body = ""
            try:
                body = exc.read().decode("utf-8", errors="replace")
            except Exception:  # noqa: BLE001
                pass
            detail = self._error_detail(body) or exc.reason
            raise CuelinksError(f"Cuelinks {method} {path} failed: HTTP {exc.code}: {detail}") from exc
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            raise CuelinksError(f"Cuelinks {method} {path} failed: {type(exc).__name__}: {exc}") from exc
        if not raw.strip():
            return {}
        try:
            parsed = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise CuelinksError(f"Cuelinks returned non-JSON: {raw[:200]!r}") from exc
        return parsed if isinstance(parsed, dict) else {"data": parsed}

    def _error_detail(self, body: str) -> str:
        if not body:
            return ""
        try:
            parsed = json.loads(body)
            if isinstance(parsed, dict):
                err = parsed.get("error") or parsed.get("message")
                if isinstance(err, dict):
                    return str(err.get("message") or err)[:300]
                if err:
                    return str(err)[:300]
        except json.JSONDecodeError:
            pass
        return self._redact(body)[:300]

    # ---------------------------------------------------------------- health
    def ping(self) -> dict[str, Any]:
        """Validate the key and return publisher + key metadata (currency, scopes)."""
        return self._request("GET", "/ping")

    def scopes(self) -> list[str]:
        parsed = self.ping()
        return list((parsed.get("api_key") or {}).get("scopes") or [])

    # ------------------------------------------------------------- campaigns
    def campaigns_page(self, *, query: str | None = None, page: int = 1, per_page: int = 50) -> tuple[list[dict], dict]:
        parsed = self._request("GET", "/campaigns", params={"q": query, "page": page, "per_page": per_page})
        rows = parsed.get("data") or []
        meta = parsed.get("meta") or {}
        return [r for r in rows if isinstance(r, dict)], meta if isinstance(meta, dict) else {}

    @staticmethod
    def _campaign_countries(row: dict) -> set[str]:
        iso = set()
        for country in row.get("countries") or []:
            if isinstance(country, dict) and country.get("iso"):
                iso.add(str(country["iso"]).upper())
        return iso

    def search_campaigns(
        self,
        query: str = "",
        *,
        country: str = "IN",
        social_only: bool = False,
        access_status: str | None = None,
        per_page: int = 100,
        max_pages: int = 2,
    ) -> list[dict[str, Any]]:
        """Search campaigns and filter locally.

        query is matched case-insensitively on the campaign name (the upstream
        q search is fuzzy and case-sensitive, so we always filter again here).
        """
        needle = query.strip().lower()
        seen: dict[Any, dict[str, Any]] = {}
        for page in range(1, max_pages + 1):
            rows, meta = self.campaigns_page(query=query or None, page=page, per_page=per_page)
            if not rows:
                break
            for row in rows:
                if needle and needle not in str(row.get("name", "")).lower():
                    continue
                if country and country.upper() not in self._campaign_countries(row):
                    continue
                if social_only and not row.get("social_media_publishers_allowed"):
                    continue
                if access_status and str(row.get("access_status")) != access_status:
                    continue
                seen[row.get("id", row.get("name"))] = self._trim_campaign(row)
            total_pages = int(meta.get("total_pages") or 1)
            if page >= total_pages:
                break
        return list(seen.values())

    @staticmethod
    def _trim_campaign(row: dict[str, Any]) -> dict[str, Any]:
        return {
            "id": row.get("id"),
            "name": row.get("name"),
            "url": row.get("url"),
            "domain": row.get("domain"),
            "payout_type": row.get("payout_type"),
            "payout": row.get("payout"),
            "payout_currency": row.get("payout_currency"),
            "access_status": row.get("access_status"),
            "social_media_publishers_allowed": bool(row.get("social_media_publishers_allowed")),
            "deeplink_allowed": bool(row.get("deeplink_allowed")),
            "cookie_duration": row.get("cookie_duration"),
            "countries": sorted(CuelinksClient._campaign_countries(row)),
            "categories": [c.get("name") for c in (row.get("categories") or []) if isinstance(c, dict)],
        }

    # ------------------------------------------------------- campaign access
    def request_access(self, campaign_id: int, *, promotion_details: str = "", channel_id: int | None = None) -> dict[str, Any]:
        """Submit an access request for a private campaign (access_status=not_applied).

        Documented: POST /campaigns/:id/request_access (read:campaigns scope).
        Rejected campaigns have a 3-month cooldown; open campaigns need no request.
        """
        payload: dict[str, Any] = {}
        if promotion_details:
            payload["promotion_details"] = promotion_details
        if channel_id is not None:
            payload["channel_id"] = int(channel_id)
        parsed = self._request("POST", f"/campaigns/{int(campaign_id)}/request_access", payload=payload)
        data = parsed.get("data")
        return data if isinstance(data, dict) else parsed

    # ---------------------------------------------------------------- links
    def convert_link(self, url: str, *, subid: str = "", shorten: bool = False) -> dict[str, Any]:
        """Convert a product URL into a tracked link.

        Returns the `data` object: tracking_url, original_url, affiliated,
        campaign, affiliate_url. `affiliated` must be checked before claiming
        the link can earn.
        """
        payload: dict[str, Any] = {"url": url, "shorten": bool(shorten)}
        if subid:
            payload["subid"] = subid
        parsed = self._request("POST", "/links/convert", payload=payload)
        data = parsed.get("data")
        if not isinstance(data, dict):
            raise CuelinksError(f"Cuelinks convert returned no data object: {self._short(parsed)}")
        return data

    def convert_affiliated(self, url: str, *, subid: str = "", shorten: bool = False) -> dict[str, Any]:
        """Like convert_link, but raises if Cuelinks says the campaign is not approved."""
        data = self.convert_link(url, subid=subid, shorten=shorten)
        if not data.get("affiliated"):
            campaign = (data.get("campaign") or {}).get("name") or "unknown campaign"
            raise CuelinksError(
                f"Link is NOT affiliated (campaign={campaign}). Apply/join the campaign in Cuelinks first."
            )
        return data

    @staticmethod
    def _short(parsed: Any) -> str:
        text = json.dumps(parsed, ensure_ascii=False) if not isinstance(parsed, str) else parsed
        return text[:300]


def main(argv: list[str] | None = None, *, env: dict[str, str] | None = None) -> int:  # pragma: no cover - CLI helper
    import argparse

    from .action_policy import ExternalActionDenied, load_approval_token_file, require_external_action

    parser = argparse.ArgumentParser(description="Cuelinks client smoke test")
    parser.add_argument("--ping", action="store_true")
    parser.add_argument("--search", default="")
    parser.add_argument("--social-only", action="store_true")
    parser.add_argument("--convert", default="")
    parser.add_argument("--subid", default="")
    parser.add_argument("--approval-token", default="", help="path to owner-signed approval token JSON (required for --convert)")
    args = parser.parse_args(argv)
    if args.convert:
        try:
            tok = load_approval_token_file(args.approval_token or None)
            require_external_action(
                "link_activate",
                args.convert,
                agent_id="cli:cuelinks",
                approval_token=tok,
                env=env,
            )
        except ExternalActionDenied as exc:
            print(f"cuelinks FAILED: {exc}")
            return 1
    client = CuelinksClient.from_env(env)
    if args.ping:
        p = client.ping()
        pub = p.get("publisher") or {}
        key = p.get("api_key") or {}
        print("status:", p.get("status"), "| publisher currency:", pub.get("currency"), "| scopes:", key.get("scopes"))
    if args.search:
        rows = client.search_campaigns(args.search, social_only=args.social_only)
        for r in rows:
            print(f"{r['name']} | {r['payout_type']} {r['payout']} {r['payout_currency']} | access={r['access_status']} | social={r['social_media_publishers_allowed']} | cookie={r['cookie_duration']}")
        print("matches:", len(rows))
    if args.convert:
        data = client.convert_link(args.convert, subid=args.subid)
        print("affiliated:", data.get("affiliated"), "| campaign:", (data.get("campaign") or {}).get("name"), "| tracking_url_present:", bool(data.get("tracking_url")))
    return 0


if __name__ == "__main__":  # pragma: no cover - manual smoke helper
    raise SystemExit(main())
