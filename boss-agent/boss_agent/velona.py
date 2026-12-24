"""Velona OpenAI-compatible chat client (stdlib only).

Endpoint:  POST {VELONA_BASE_URL}/chat/completions
Model:     VELONA_MODEL from boss-agent/.env (do not guess or substitute)
Auth:      Authorization: Bearer <VELONA_API_KEY>

Notes learned from live checks on 2026-12-22:
* z-ai/glm-5.3-flash returns hidden reasoning tokens before the answer, so
  small max_tokens caps (e.g. 8) produce empty content. Default is generous.
* Usage is logged as tokens/latency only. We do not invent rupee costs.
"""

from __future__ import annotations

import json
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .env import load_env

DEFAULT_BASE_URL = "https://velona.in/v1"
DEFAULT_TIMEOUT = 90
DEFAULT_MAX_TOKENS = 2048
RETRYABLE_HTTP = {408, 409, 425, 429, 500, 502, 503, 504}


class VelonaError(RuntimeError):
    """Raised for any failed Velona call. Never contains the API key."""


@dataclass
class ChatResult:
    content: str
    model: str
    finish_reason: str = ""
    usage: dict[str, Any] = field(default_factory=dict)
    latency_s: float = 0.0
    reasoning_present: bool = False

    def as_dict(self) -> dict[str, Any]:
        return {
            "content": self.content,
            "model": self.model,
            "finish_reason": self.finish_reason,
            "usage": self.usage,
            "latency_s": self.latency_s,
            "reasoning_present": self.reasoning_present,
        }


class VelonaClient:
    def __init__(
        self,
        api_key: str,
        model: str,
        base_url: str = DEFAULT_BASE_URL,
        *,
        timeout: int = DEFAULT_TIMEOUT,
        max_retries: int = 2,
        backoff_s: float = 1.5,
        reasoning_effort: str | None = "low",
    ) -> None:
        if not api_key:
            raise VelonaError("VELONA_API_KEY is missing in boss-agent/.env")
        if not model:
            raise VelonaError("VELONA_MODEL is missing in boss-agent/.env")
        self._api_key = api_key
        self.model = model
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.max_retries = max_retries
        self.backoff_s = backoff_s
        # z-ai/glm-5.3-flash spends hidden reasoning tokens before answering;
        # without this it can burn the whole budget and return empty content.
        self.reasoning_effort = reasoning_effort

    @classmethod
    def from_env(cls, env: dict[str, str] | None = None, **kwargs: Any) -> "VelonaClient":
        values = env if env is not None else load_env()
        effort = values.get("VELONA_REASONING_EFFORT", "low")
        kwargs.setdefault("reasoning_effort", effort or None)
        return cls(
            api_key=values.get("VELONA_API_KEY", ""),
            model=values.get("VELONA_MODEL", ""),
            base_url=values.get("VELONA_BASE_URL", DEFAULT_BASE_URL),
            **kwargs,
        )

    # ------------------------------------------------------------------ http
    def _redact(self, text: str) -> str:
        return text.replace(self._api_key, "[redacted]") if self._api_key else text

    def _request(self, method: str, path: str, payload: dict[str, Any] | None = None) -> dict[str, Any]:
        url = f"{self.base_url}/{path.lstrip('/')}"
        data = json.dumps(payload).encode("utf-8") if payload is not None else None
        headers = {
            "Authorization": f"Bearer {self._api_key}",
            "Accept": "application/json",
            "Content-Type": "application/json",
            "User-Agent": "fitcheck-boss-agent/2.0",
        }
        last_error: str = ""
        for attempt in range(self.max_retries + 1):
            request = urllib.request.Request(url, data=data, headers=headers, method=method)
            try:
                with urllib.request.urlopen(request, timeout=self.timeout) as response:
                    raw = response.read().decode("utf-8", errors="replace")
                try:
                    return json.loads(raw)
                except json.JSONDecodeError as exc:
                    raise VelonaError(f"Velona returned non-JSON: {raw[:200]!r}") from exc
            except urllib.error.HTTPError as exc:
                body = ""
                try:
                    body = exc.read().decode("utf-8", errors="replace")
                except Exception:  # noqa: BLE001
                    pass
                detail = self._short_error(body) or exc.reason
                last_error = f"HTTP {exc.code}: {detail}"
                if exc.code not in RETRYABLE_HTTP or attempt >= self.max_retries:
                    raise VelonaError(f"Velona {method} {path} failed: {last_error}") from exc
            except (urllib.error.URLError, TimeoutError, OSError) as exc:
                last_error = f"{type(exc).__name__}: {exc}"
                if attempt >= self.max_retries:
                    raise VelonaError(f"Velona {method} {path} failed: {last_error}") from exc
            time.sleep(self.backoff_s * (attempt + 1))
        raise VelonaError(f"Velona {method} {path} failed: {last_error}")

    def _short_error(self, body: str) -> str:
        if not body:
            return ""
        try:
            parsed = json.loads(body)
            err = parsed.get("error")
            if isinstance(err, dict):
                return str(err.get("message") or err)[:300]
            if err:
                return str(err)[:300]
        except json.JSONDecodeError:
            pass
        return self._redact(body)[:300]

    # ------------------------------------------------------------------- api
    def list_models(self) -> list[str]:
        parsed = self._request("GET", "/models")
        rows = parsed.get("data") or parsed.get("models") or []
        ids: list[str] = []
        for row in rows:
            if isinstance(row, str):
                ids.append(row)
            elif isinstance(row, dict) and row.get("id"):
                ids.append(str(row["id"]))
        return ids

    def chat(
        self,
        messages: list[dict[str, Any]],
        *,
        max_tokens: int = DEFAULT_MAX_TOKENS,
        temperature: float = 0.4,
        response_format: dict[str, Any] | None = None,
        extra: dict[str, Any] | None = None,
    ) -> ChatResult:
        payload: dict[str, Any] = {
            "model": self.model,
            "messages": messages,
            "max_tokens": max_tokens,
            "temperature": temperature,
        }
        if response_format is not None:
            payload["response_format"] = response_format
        if self.reasoning_effort:
            payload["reasoning_effort"] = self.reasoning_effort
        if extra:
            payload.update(extra)
        started = time.monotonic()
        attempt_cap = max_tokens
        parsed: dict[str, Any] = {}
        choice: dict[str, Any] = {}
        message: dict[str, Any] = {}
        content = ""
        prompt_tokens = completion_tokens = total_tokens = 0
        for attempt in range(3):
            request_payload = dict(payload)
            request_payload["max_tokens"] = attempt_cap
            parsed = self._request("POST", "/chat/completions", request_payload)
            usage = dict(parsed.get("usage") or {})
            prompt_tokens += int(usage.get("prompt_tokens") or 0)
            completion_tokens += int(usage.get("completion_tokens") or 0)
            total_tokens += int(usage.get("total_tokens") or 0)
            choices = parsed.get("choices") or []
            if not choices:
                raise VelonaError(f"Velona returned no choices: {self._short_error(json.dumps(parsed))}")
            choice = choices[0]
            message = choice.get("message") or {}
            content = message.get("content") or ""
            if isinstance(content, list):
                content = "".join(
                    part.get("text", "") if isinstance(part, dict) else str(part) for part in content
                )
            content = str(content)
            finish = str(choice.get("finish_reason") or "")
            # Reasoning-heavy models can spend the whole budget before answering.
            # Retry with a larger cap only when nothing was returned at all.
            if content.strip() or finish != "length" or attempt_cap >= 8192:
                break
            attempt_cap = min(attempt_cap * 2, 8192)
        latency = round(time.monotonic() - started, 3)
        usage_out = {"prompt_tokens": prompt_tokens, "completion_tokens": completion_tokens, "total_tokens": total_tokens}
        return ChatResult(
            content=content,
            model=str(parsed.get("model") or self.model),
            finish_reason=str(choice.get("finish_reason") or ""),
            usage=usage_out,
            latency_s=latency,
            reasoning_present=bool(message.get("reasoning_content")),
        )

    def ask(self, prompt: str, *, system: str = "", max_tokens: int = DEFAULT_MAX_TOKENS, temperature: float = 0.4) -> ChatResult:
        messages: list[dict[str, Any]] = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": prompt})
        return self.chat(messages, max_tokens=max_tokens, temperature=temperature)


# ---------------------------------------------------------------- usage log
def log_usage(path: Path | str, *, agent: str, task: str, result: ChatResult) -> None:
    """Append one JSONL record. Tokens and latency only; no secrets."""
    entry = {
        "ts": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "agent": agent,
        "task": task[:160],
        "model": result.model,
        "prompt_tokens": result.usage.get("prompt_tokens"),
        "completion_tokens": result.usage.get("completion_tokens"),
        "total_tokens": result.usage.get("total_tokens"),
        "latency_s": result.latency_s,
        "finish_reason": result.finish_reason,
    }
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry, ensure_ascii=False) + "\n")


if __name__ == "__main__":  # pragma: no cover - manual smoke helper
    import argparse

    parser = argparse.ArgumentParser(description="Velona client smoke test")
    parser.add_argument("--list-models", action="store_true")
    parser.add_argument("--ask", default="")
    args = parser.parse_args()
    client = VelonaClient.from_env()
    if args.list_models:
        ids = client.list_models()
        print(f"{len(ids)} models; configured={client.model}; present={client.model in ids}")
        print("\n".join(sorted(i for i in ids if "glm" in i.lower())[:20]))
    if args.ask:
        res = client.ask(args.ask, max_tokens=512)
        print(res.content)
        print("usage:", res.usage, "latency:", res.latency_s)
