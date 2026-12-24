"""FastH3 Trim video client (stdlib only).

Base:  FASTH3_BASE_URL (e.g. https://<tunnel>.lhr.life/v1)
Auth:  Authorization: Bearer <FASTH3_API_KEY>  (or X-API-Key)
Model: FASTH3_MODEL (fasth3-trim)

Endpoints (verified live 2026-12-23):
  GET  {root}/health                 no auth -> status/comfyui_connected/queue_depth
  GET  {base}/models                 -> ["fasth3-trim"]
  POST {base}/videos                 {model, prompt, size, seconds, steps, seed?} -> 202 {id, status}
  GET  {base}/videos/{id}            -> {id, status, ...}   (queued | running | succeeded | failed)
  GET  {base}/videos/{id}/content    -> video/mp4

Server notes: 8 GB GPU -> keep size 832x480 (or smaller), seconds <= 5, steps = 8.
Tunnel (localhost.run) can throttle; HTTP timeouts are generous (60-120 s per request).
Output is AI video with audio: label it, never use it as a fake try-on or product hero.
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

DEFAULT_BASE_URL = "http://127.0.0.1:8000/v1"
DEFAULT_MODEL = "fasth3-trim"
DEFAULT_UNIT_TIMEOUT = 120

SUCCESS_STATES = ("succeeded", "completed", "success")
FAILURE_STATES = ("failed", "error", "cancelled", "canceled")


class FastH3Error(RuntimeError):
    """Raised for a failed FastH3 call. Never contains the API key."""


class FastH3Client:
    def __init__(
        self,
        api_key: str,
        base_url: str = DEFAULT_BASE_URL,
        model: str = DEFAULT_MODEL,
        *,
        timeout: int = DEFAULT_UNIT_TIMEOUT,
        poll_interval: float = 4.0,
    ) -> None:
        if not api_key:
            raise FastH3Error("FASTH3_API_KEY is missing in boss-agent/.env")
        if not base_url:
            raise FastH3Error("FASTH3_BASE_URL is missing in boss-agent/.env")
        self._api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.model = model or DEFAULT_MODEL
        self.timeout = timeout
        self.poll_interval = poll_interval

    @classmethod
    def from_env(cls, env: dict[str, str] | None = None, **kwargs: Any) -> "FastH3Client":
        values = env if env is not None else load_env()
        return cls(
            api_key=values.get("FASTH3_API_KEY", ""),
            base_url=values.get("FASTH3_BASE_URL", DEFAULT_BASE_URL),
            model=values.get("FASTH3_MODEL", DEFAULT_MODEL),
            **kwargs,
        )

    @property
    def root(self) -> str:
        return self.base_url[:-3] if self.base_url.endswith("/v1") else self.base_url

    # ------------------------------------------------------------------ http
    def _redact(self, text: str) -> str:
        return text.replace(self._api_key, "[redacted]") if self._api_key else text

    def _request(
        self,
        method: str,
        url: str,
        payload: dict[str, Any] | None = None,
        *,
        auth: bool = True,
        timeout: int | None = None,
    ) -> dict[str, Any]:
        data = json.dumps(payload).encode("utf-8") if payload is not None else None
        headers = {"Accept": "application/json", "User-Agent": "fitcheck-boss-agent/2.0"}
        if data is not None:
            headers["Content-Type"] = "application/json"
        if auth:
            headers["Authorization"] = f"Bearer {self._api_key}"
        request = urllib.request.Request(url, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(request, timeout=timeout or self.timeout) as response:
                raw = response.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as exc:
            body = ""
            try:
                body = exc.read().decode("utf-8", errors="replace")
            except Exception:  # noqa: BLE001
                pass
            detail = self._short_error(body) or exc.reason
            raise FastH3Error(f"FastH3 {method} {self._path_of(url)} failed: HTTP {exc.code}: {detail}") from exc
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            raise FastH3Error(f"FastH3 {method} {self._path_of(url)} failed: {type(exc).__name__}: {exc}") from exc
        if not raw.strip():
            return {}
        try:
            parsed = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise FastH3Error(f"FastH3 returned non-JSON: {raw[:200]!r}") from exc
        return parsed if isinstance(parsed, dict) else {"data": parsed}

    def _path_of(self, url: str) -> str:
        try:
            return urllib.parse.urlparse(url).path or "/"
        except Exception:  # noqa: BLE001
            return "(url)"

    def _short_error(self, body: str) -> str:
        if not body:
            return ""
        try:
            parsed = json.loads(body)
            if isinstance(parsed, dict):
                err = parsed.get("error") or parsed.get("detail") or parsed.get("message")
                if isinstance(err, dict):
                    return str(err.get("message") or err)[:300]
                if err:
                    return str(err)[:300]
        except json.JSONDecodeError:
            pass
        return self._redact(body)[:300]

    # ------------------------------------------------------------------- api
    def health(self) -> dict[str, Any]:
        return self._request("GET", f"{self.root}/health", auth=False)

    def list_models(self) -> list[str]:
        parsed = self._request("GET", f"{self.base_url}/models")
        rows = parsed.get("data") or parsed.get("models") or []
        ids: list[str] = []
        for row in rows:
            if isinstance(row, str):
                ids.append(row)
            elif isinstance(row, dict) and row.get("id"):
                ids.append(str(row["id"]))
        return ids

    def create_video(
        self,
        prompt: str,
        *,
        size: str = "832x480",
        seconds: int | float = 2,
        steps: int = 8,
        seed: int | None = None,
    ) -> dict[str, Any]:
        if not prompt.strip():
            raise FastH3Error("prompt is required")
        payload: dict[str, Any] = {
            "model": self.model,
            "prompt": prompt,
            "size": size,
            "seconds": seconds,
            "steps": steps,
        }
        if seed is not None:
            payload["seed"] = int(seed)
        parsed = self._request("POST", f"{self.base_url}/videos", payload)
        if not parsed.get("id"):
            raise FastH3Error(f"FastH3 create_video returned no id: {self._short_error(json.dumps(parsed))}")
        return parsed

    def get_video(self, video_id: str) -> dict[str, Any]:
        if not video_id:
            raise FastH3Error("video id is required")
        return self._request("GET", f"{self.base_url}/videos/{urllib.parse.quote(video_id)}")

    def wait(self, video_id: str, *, timeout_s: float = 1800, interval_s: float | None = None) -> dict[str, Any]:
        deadline = time.monotonic() + timeout_s
        interval = self.poll_interval if interval_s is None else interval_s
        last: dict[str, Any] = {}
        while time.monotonic() < deadline:
            last = self.get_video(video_id)
            status = str(last.get("status", "")).lower()
            if status in SUCCESS_STATES:
                return last
            if status in FAILURE_STATES:
                raise FastH3Error(f"FastH3 job {video_id} failed: {self._short_error(json.dumps(last))}")
            time.sleep(max(0.5, interval))
        raise FastH3Error(f"FastH3 job {video_id} timed out after {int(timeout_s)}s (last status: {last.get('status', '?')})")

    def download(self, video_id: str, dest_path: Path | str) -> Path:
        url = f"{self.base_url}/videos/{urllib.parse.quote(video_id)}/content"
        request = urllib.request.Request(
            url,
            headers={"Authorization": f"Bearer {self._api_key}", "User-Agent": "fitcheck-boss-agent/2.0"},
            method="GET",
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                data = response.read()
        except urllib.error.HTTPError as exc:
            body = ""
            try:
                body = exc.read().decode("utf-8", errors="replace")
            except Exception:  # noqa: BLE001
                pass
            raise FastH3Error(f"FastH3 download failed: HTTP {exc.code}: {self._short_error(body) or exc.reason}") from exc
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            raise FastH3Error(f"FastH3 download failed: {type(exc).__name__}: {exc}") from exc
        if not data:
            raise FastH3Error("FastH3 download returned an empty file")
        target = Path(dest_path)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        return target

    def generate(
        self,
        prompt: str,
        dest_path: Path | str,
        *,
        size: str = "832x480",
        seconds: int | float = 2,
        steps: int = 8,
        seed: int | None = None,
        timeout_s: float = 1800,
        on_status: Any = None,
    ) -> dict[str, Any]:
        job = self.create_video(prompt, size=size, seconds=seconds, steps=steps, seed=seed)
        video_id = str(job["id"])
        deadline = time.monotonic() + timeout_s
        last: dict[str, Any] = {"id": video_id, "status": job.get("status", "queued")}
        while time.monotonic() < deadline:
            last = self.get_video(video_id)
            status = str(last.get("status", "")).lower()
            if on_status:
                on_status(video_id, status, last)
            if status in SUCCESS_STATES:
                path = self.download(video_id, dest_path)
                return {"id": video_id, "status": status, "path": str(path), "job": last}
            if status in FAILURE_STATES:
                raise FastH3Error(f"FastH3 job {video_id} failed: {self._short_error(json.dumps(last))}")
            time.sleep(self.poll_interval)
        raise FastH3Error(f"FastH3 job {video_id} timed out after {int(timeout_s)}s (last status: {last.get('status', '?')})")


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
    parser = argparse.ArgumentParser(description="FastH3 Trim video client")
    parser.add_argument("--health", action="store_true")
    parser.add_argument("--models", action="store_true")
    parser.add_argument("--status", default="", help="show one job status")
    parser.add_argument("--generate", default="", help="prompt text -> submit, poll, download")
    parser.add_argument("--out", default="runs/fasth3/video.mp4")
    parser.add_argument("--size", default="832x480")
    parser.add_argument("--seconds", type=float, default=2)
    parser.add_argument("--steps", type=int, default=8)
    parser.add_argument("--seed", type=int, default=None)
    parser.add_argument("--timeout", type=float, default=900, help="max wait seconds")
    args = parser.parse_args(argv)

    try:
        client = FastH3Client.from_env()
    except FastH3Error as exc:
        print(f"config error: {exc}", file=__import__("sys").stderr)
        return 1

    if args.health:
        try:
            print("health:", json.dumps(client.health(), ensure_ascii=False))
        except FastH3Error as exc:
            print(f"health FAILED: {exc}")
            return 1
    if args.models:
        try:
            print("models:", ", ".join(client.list_models()))
        except FastH3Error as exc:
            print(f"models FAILED: {exc}")
            return 1
    if args.status:
        try:
            print(json.dumps(client.get_video(args.status), ensure_ascii=False))
        except FastH3Error as exc:
            print(f"status FAILED: {exc}")
            return 1
    if args.generate:
        def on_status(vid: str, status: str, _job: dict) -> None:
            print(f"[{vid}] {status}", flush=True)

        try:
            res = client.generate(
                args.generate, args.out, size=args.size, seconds=args.seconds, steps=args.steps,
                seed=args.seed, timeout_s=args.timeout, on_status=on_status,
            )
            print(json.dumps(res, ensure_ascii=False))
            print(f"[saved: {res['path']}]")
        except FastH3Error as exc:
            print(f"generate FAILED: {exc}")
            return 1
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
