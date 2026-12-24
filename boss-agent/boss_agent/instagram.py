"""Instagram Graph API client — Unified Login (Business Integration System User token).

Auth:  Authorization: Bearer <IG_ACCESS_TOKEN>   (env: boss-agent/.env)
Host:  https://graph.facebook.com/v27.0          (Unified Login uses graph.facebook.com)
IDs:   IG_USER_ID=17841423960060266 (@fitcheck_.diaries, verified 2026-12-22)
       IG_APP_ID, IG_APP_SECRET (debug_token), IG_CLIENT_BUSINESS_ID

Verified live 2026-12-22:
  - debug_token: valid, type SYSTEM_USER, expires_at 0 (never expires), scopes:
    instagram_basic, instagram_content_publish, instagram_manage_comments,
    instagram_manage_messages, ads_management, ads_read, public_profile
  - account: username fitcheck_.diaries, followers 0, media 0
  - content_publishing_limit: quota_usage 0 / quota_total 100 per 86400 s

Publishing requires a PUBLIC HTTPS URL for the media (Meta fetches it):
  image_url / video_url  ->  POST /{ig-user-id}/media  (container)
  -> poll GET /{container-id}?fields=status_code  ->  POST /{ig-user-id}/media_publish
Set is_ai_generated=true for our AI lookbook visuals (platform AI-content label).
No post is made unless an agent/human explicitly calls publish(); this module is a tool.
"""

from __future__ import annotations

import json
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

from .env import load_env

DEFAULT_GRAPH = "https://graph.facebook.com/v27.0"
DEFAULT_TIMEOUT = 60
PUBLISH_CAP_PER_DAY = 100


class InstagramError(RuntimeError):
    """Raised for a failed Instagram Graph call. Never contains the access token."""


class InstagramClient:
    def __init__(
        self,
        access_token: str,
        ig_user_id: str = "",
        *,
        graph_base: str = DEFAULT_GRAPH,
        app_id: str = "",
        app_secret: str = "",
        timeout: int = DEFAULT_TIMEOUT,
    ) -> None:
        if not access_token:
            raise InstagramError("IG_ACCESS_TOKEN is missing in boss-agent/.env")
        self._token = access_token
        self.ig_user_id = ig_user_id
        self.graph_base = graph_base.rstrip("/")
        self.app_id = app_id
        self.app_secret = app_secret
        self.timeout = timeout

    @classmethod
    def from_env(cls, env: dict[str, str] | None = None, **kwargs: Any) -> "InstagramClient":
        values = env if env is not None else load_env()
        return cls(
            access_token=values.get("IG_ACCESS_TOKEN", ""),
            ig_user_id=values.get("IG_USER_ID", ""),
            graph_base=values.get("IG_GRAPH_BASE_URL", DEFAULT_GRAPH),
            app_id=values.get("IG_APP_ID", ""),
            app_secret=values.get("IG_APP_SECRET", ""),
            **kwargs,
        )

    # ------------------------------------------------------------------ http
    def _redact(self, text: str) -> str:
        return text.replace(self._token, "[redacted]") if self._token else text

    def _error_detail(self, body: str) -> str:
        if not body:
            return ""
        try:
            parsed = json.loads(body)
            err = parsed.get("error") if isinstance(parsed, dict) else None
            if isinstance(err, dict):
                msg = err.get("message") or ""
                code = err.get("code")
                return self._redact(f"{msg} (code {code})")[:300]
        except json.JSONDecodeError:
            pass
        return self._redact(body)[:300]

    def _request(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        body: dict[str, Any] | None = None,
        auth: bool = True,
    ) -> dict[str, Any]:
        url = f"{self.graph_base}/{path.lstrip('/')}"
        if params:
            clean = {k: v for k, v in params.items() if v is not None and v != ""}
            if clean:
                url += "?" + urllib.parse.urlencode(clean)
        data = None
        headers = {"Accept": "application/json", "User-Agent": "fitcheck-boss-agent/2.0"}
        if body is not None:
            data = urllib.parse.urlencode(body).encode("utf-8")
            headers["Content-Type"] = "application/x-www-form-urlencoded"
        if auth:
            headers["Authorization"] = f"Bearer {self._token}"
        request = urllib.request.Request(url, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                raw = response.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as exc:
            err_body = ""
            try:
                err_body = exc.read().decode("utf-8", errors="replace")
            except Exception:  # noqa: BLE001
                pass
            raise InstagramError(f"Instagram {method} {path} failed: HTTP {exc.code}: {self._error_detail(err_body) or exc.reason}") from exc
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            raise InstagramError(f"Instagram {method} {path} failed: {type(exc).__name__}: {exc}") from exc
        if not raw.strip():
            return {}
        try:
            parsed = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise InstagramError(f"Instagram returned non-JSON: {raw[:200]!r}") from exc
        return parsed if isinstance(parsed, dict) else {"data": parsed}

    # --------------------------------------------------------------- identity
    def me(self) -> dict[str, Any]:
        return self._request("GET", "me", params={"fields": "client_business_id,id"})

    def assigned_accounts(self) -> list[dict[str, Any]]:
        parsed = self._request("GET", "me/assigned_instagram_accounts", params={"fields": "id,username"})
        return [r for r in (parsed.get("data") or []) if isinstance(r, dict)]

    def account(self, fields: str = "username,name,followers_count,follows_count,media_count") -> dict[str, Any]:
        self._require_ig_user()
        return self._request("GET", self.ig_user_id, params={"fields": fields})

    def debug_token(self) -> dict[str, Any]:
        if not (self.app_id and self.app_secret):
            raise InstagramError("IG_APP_ID / IG_APP_SECRET are required for debug_token")
        app_token = f"{self.app_id}|{self.app_secret}"
        parsed = self._request(
            "GET", "debug_token", params={"input_token": self._token, "access_token": app_token}, auth=False
        )
        return parsed.get("data") if isinstance(parsed.get("data"), dict) else parsed

    # --------------------------------------------------------------- publishing
    def publishing_limit(self) -> dict[str, Any]:
        self._require_ig_user()
        parsed = self._request(
            "GET", f"{self.ig_user_id}/content_publishing_limit", params={"fields": "quota_usage,config"}
        )
        rows = parsed.get("data") or []
        return rows[0] if rows and isinstance(rows[0], dict) else {}

    def recent_media(self, limit: int = 10, fields: str = "id,caption,media_type,media_product_type,permalink,timestamp,like_count,comments_count") -> list[dict[str, Any]]:
        self._require_ig_user()
        parsed = self._request("GET", f"{self.ig_user_id}/media", params={"fields": fields, "limit": int(limit)})
        return [r for r in (parsed.get("data") or []) if isinstance(r, dict)]

    def media_info(self, media_id: str, fields: str = "id,permalink,media_type,media_product_type,timestamp") -> dict[str, Any]:
        if not media_id:
            raise InstagramError("media_id is required")
        return self._request("GET", str(media_id), params={"fields": fields})

    def create_image_container(self, image_url: str, caption: str = "", *, is_ai_generated: bool = True) -> str:
        self._require_ig_user()
        body = {"image_url": image_url, "caption": caption}
        if is_ai_generated:
            body["is_ai_generated"] = "true"
        parsed = self._request("POST", f"{self.ig_user_id}/media", body=body)
        cid = parsed.get("id")
        if not cid:
            raise InstagramError(f"create_image_container returned no id: {self._error_detail(json.dumps(parsed))}")
        return str(cid)

    def create_reel_container(self, video_url: str, caption: str = "", *, is_ai_generated: bool = True) -> str:
        self._require_ig_user()
        body = {"media_type": "REELS", "video_url": video_url, "caption": caption}
        if is_ai_generated:
            body["is_ai_generated"] = "true"
        parsed = self._request("POST", f"{self.ig_user_id}/media", body=body)
        cid = parsed.get("id")
        if not cid:
            raise InstagramError(f"create_reel_container returned no id: {self._error_detail(json.dumps(parsed))}")
        return str(cid)

    def create_carousel_container(self, children: list[str], caption: str = "", *, is_ai_generated: bool = True) -> str:
        self._require_ig_user()
        if not children or len(children) > 20:
            raise InstagramError("carousel needs 1-20 children")
        body = {"media_type": "CAROUSEL", "children": ",".join(children), "caption": caption}
        if is_ai_generated:
            body["is_ai_generated"] = "true"
        parsed = self._request("POST", f"{self.ig_user_id}/media", body=body)
        cid = parsed.get("id")
        if not cid:
            raise InstagramError(f"create_carousel_container returned no id: {self._error_detail(json.dumps(parsed))}")
        return str(cid)

    def container_status(self, container_id: str) -> str:
        parsed = self._request("GET", container_id, params={"fields": "status_code,status"})
        return str(parsed.get("status_code") or parsed.get("status") or "")

    def publish(self, creation_id: str) -> str:
        """Publish a container. Only call after owner approval + compliance PASS."""
        self._require_ig_user()
        if not creation_id:
            raise InstagramError("creation_id is required")
        parsed = self._request("POST", f"{self.ig_user_id}/media_publish", body={"creation_id": creation_id})
        mid = parsed.get("id")
        if not mid:
            raise InstagramError(f"media_publish returned no id: {self._error_detail(json.dumps(parsed))}")
        return str(mid)

    def wait_and_publish(self, container_id: str, *, timeout_s: float = 600, interval_s: float = 5.0, on_status: Any = None) -> str:
        """Poll container status until FINISHED, then publish. Never called implicitly."""
        deadline = time.monotonic() + timeout_s
        status = ""
        while time.monotonic() < deadline:
            status = self.container_status(container_id)
            if on_status:
                on_status(container_id, status)
            if status == "FINISHED":
                return self.publish(container_id)
            if status in ("ERROR", "EXPIRED"):
                raise InstagramError(f"container {container_id} is {status}")
            if status == "PUBLISHED":
                return container_id
            time.sleep(interval_s)
        raise InstagramError(f"container {container_id} not ready after {int(timeout_s)}s (last status: {status or '?'})")

    # --------------------------------------------------------------- helpers
    def _require_ig_user(self) -> None:
        if not self.ig_user_id:
            raise InstagramError("IG_USER_ID is missing in boss-agent/.env")


def _utf8_stdio() -> None:
    import sys

    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def main(argv: list[str] | None = None) -> int:
    import argparse

    _utf8_stdio()
    parser = argparse.ArgumentParser(description="Instagram Graph API client (Unified Login token)")
    parser.add_argument("--whoami", action="store_true", help="me + assigned accounts + account info")
    parser.add_argument("--debug-token", action="store_true", help="show token type/scopes/expiry")
    parser.add_argument("--quota", action="store_true")
    parser.add_argument("--media", type=int, default=0, help="show N recent media")
    args = parser.parse_args(argv)
    try:
        client = InstagramClient.from_env()
    except InstagramError as exc:
        print(f"config error: {exc}")
        return 1
    if args.debug_token:
        try:
            d = client.debug_token()
            print("debug_token:", json.dumps({k: d.get(k) for k in ("is_valid", "type", "app_id", "scopes", "expires_at")}, ensure_ascii=False))
        except InstagramError as exc:
            print(f"debug_token FAILED: {exc}")
            return 1
    if args.whoami:
        try:
            print("me:", json.dumps(client.me(), ensure_ascii=False))
            print("assigned_accounts:", json.dumps(client.assigned_accounts(), ensure_ascii=False))
            print("account:", json.dumps(client.account(), ensure_ascii=False))
            print("publishing_limit:", json.dumps(client.publishing_limit(), ensure_ascii=False))
        except InstagramError as exc:
            print(f"whoami FAILED: {exc}")
            return 1
    if args.quota:
        try:
            print("publishing_limit:", json.dumps(client.publishing_limit(), ensure_ascii=False))
        except InstagramError as exc:
            print(f"quota FAILED: {exc}")
            return 1
    if args.media:
        try:
            rows = client.recent_media(args.media)
            for r in rows:
                print(f"{r.get('id')} | {r.get('media_type')} | {r.get('timestamp','')} | likes={r.get('like_count','?')} comments={r.get('comments_count','?')} | {(r.get('caption') or '')[:60]!r}")
            print(f"{len(rows)} media")
        except InstagramError as exc:
            print(f"media FAILED: {exc}")
            return 1
    if not (args.whoami or args.debug_token or args.quota or args.media):
        parser.print_help()
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
