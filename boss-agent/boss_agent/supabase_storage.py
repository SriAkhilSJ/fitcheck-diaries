"""Supabase Storage uploader for public Instagram media (bucket: ig-media).

Env (boss-agent/.env):
  SUPABASE_URL               https://xqvyonmuzodxxktsrplx.supabase.co
  SUPABASE_PUBLISHABLE_KEY   sb_publishable_...   (public key, safe to be in client)
  SUPABASE_MEDIA_BUCKET      optional, default "ig-media"

Bucket `ig-media` is public with RLS: insert allowed for anon/authenticated,
select for anon/authenticated (set up 2026-12-22 via Supabase MCP exec SQL).
Public URL form:  {SUPABASE_URL}/storage/v1/object/public/ig-media/<name>

Used to give Instagram Graph API a public HTTPS image_url / video_url
(Meta cURLs the media itself). Nothing is posted to Instagram by this module.
"""

from __future__ import annotations

import mimetypes
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .env import load_env

DEFAULT_BUCKET = "ig-media"
DEFAULT_TIMEOUT = 120
ALLOWED_MIME = ("image/jpeg", "image/png", "video/mp4")


class StorageError(RuntimeError):
    """Raised for failed Supabase Storage calls. Never contains the key."""


class SupabaseStorage:
    def __init__(self, url: str, api_key: str, bucket: str = DEFAULT_BUCKET, *, timeout: int = DEFAULT_TIMEOUT) -> None:
        if not url:
            raise StorageError("SUPABASE_URL is missing in boss-agent/.env")
        if not api_key:
            raise StorageError("SUPABASE_PUBLISHABLE_KEY is missing in boss-agent/.env")
        self.url = url.rstrip("/")
        self._key = api_key
        self.bucket = bucket or DEFAULT_BUCKET
        self.timeout = timeout

    @classmethod
    def from_env(cls, env: dict[str, str] | None = None, **kwargs: Any) -> "SupabaseStorage":
        values = env if env is not None else load_env()
        return cls(
            url=values.get("SUPABASE_URL", ""),
            api_key=values.get("SUPABASE_PUBLISHABLE_KEY", "") or values.get("SUPABASE_ANON_KEY", ""),
            bucket=values.get("SUPABASE_MEDIA_BUCKET", DEFAULT_BUCKET),
            **kwargs,
        )

    def _redact(self, text: str) -> str:
        return text.replace(self._key, "[redacted]") if self._key else text

    def _error_detail(self, body: str) -> str:
        if not body:
            return ""
        return self._redact(body)[:300]

    # ------------------------------------------------------------------ api
    def upload(self, local_path: Path | str, name: str | None = None, *, content_type: str | None = None, upsert: bool = True) -> dict[str, str]:
        path = Path(local_path)
        if not path.is_file():
            raise StorageError(f"file not found: {path}")
        if not name:
            stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
            name = f"fitcheck/{stamp}-{path.stem}{path.suffix.lower()}"
        name = name.lstrip("/")
        ctype = content_type or mimetypes.guess_type(name.lower())[0] or "application/octet-stream"
        if ctype not in ALLOWED_MIME:
            raise StorageError(f"content type {ctype} not allowed (allowed: {', '.join(ALLOWED_MIME)})")
        data = path.read_bytes()
        headers = {
            "apikey": self._key,
            "Authorization": f"Bearer {self._key}",
            "Content-Type": ctype,
            "cache-control": "3600",
        }
        if upsert:
            headers["x-upsert"] = "true"
        url = f"{self.url}/storage/v1/object/{self.bucket}/{urllib.parse.quote(name)}"
        request = urllib.request.Request(url, data=data, headers=headers, method="POST")
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                response.read()
        except urllib.error.HTTPError as exc:
            body = ""
            try:
                body = exc.read().decode("utf-8", errors="replace")
            except Exception:  # noqa: BLE001
                pass
            raise StorageError(f"Supabase upload failed: HTTP {exc.code}: {self._error_detail(body) or exc.reason}") from exc
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            raise StorageError(f"Supabase upload failed: {type(exc).__name__}: {exc}") from exc
        return {"key": f"{self.bucket}/{name}", "public_url": self.public_url(name), "content_type": ctype, "bytes": str(len(data))}

    def public_url(self, name: str) -> str:
        return f"{self.url}/storage/v1/object/public/{self.bucket}/{urllib.parse.quote(name.lstrip('/'))}"


def _utf8_stdio() -> None:
    import sys

    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def main(argv: list[str] | None = None, *, env: dict[str, str] | None = None) -> int:
    import argparse
    import hashlib
    import json

    from .action_policy import ExternalActionDenied, load_approval_token_file, require_external_action

    _utf8_stdio()
    parser = argparse.ArgumentParser(description="Upload media to Supabase public bucket for Instagram")
    parser.add_argument("--upload", required=True, help="local file (.jpg/.png/.mp4)")
    parser.add_argument("--name", default="", help="optional object name/path inside the bucket")
    parser.add_argument("--approval-token", default="", help="path to owner-signed approval token JSON")
    args = parser.parse_args(argv)
    try:
        local_path = Path(args.upload)
        if not local_path.is_file():
            raise StorageError(f"file not found: {local_path}")
        digest = hashlib.sha256(local_path.read_bytes()).hexdigest()
        target = f"{local_path.name}:{digest}"
        tok = load_approval_token_file(args.approval_token or None)
        require_external_action(
            "media_upload",
            target,
            agent_id="cli:supabase_storage",
            approval_token=tok,
            env=env,
        )
        storage = SupabaseStorage.from_env(env)
        res = storage.upload(local_path, args.name or None)
        print(json.dumps(res, ensure_ascii=False))
    except (StorageError, ExternalActionDenied) as exc:
        print(f"storage FAILED: {exc}")
        return 1
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
