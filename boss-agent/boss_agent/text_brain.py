"""Text brain: one `chat()` interface with an ordered provider chain.

Providers
---------
copilot   GitHub Copilot CLI, headless. Verified live 2026-12-23 (CLI 1.0.129,
          auth via GH_TOKEN from the logged-in gh CLI). Prompt goes in on stdin,
          `-s --no-ask-user --no-auto-update --deny-tool=shell,write`, runs in an
          empty temp dir. Text only; spends the Copilot plan's AI credits.
opencode  OpenCode CLI (`opencode-cli.exe run`, already installed on this PC).
          Free fallback lane for text. Verified live 2026-12-23.
velona    Existing Velona OpenAI-compatible API. Only used if listed in the
          chain; needs credit on https://velona.in.

Env (boss-agent/.env; process env wins):
  TEXT_PROVIDERS=copilot,opencode     ordered chain (or TEXT_PROVIDER= for one)
  COPILOT_CLI_PATH=                   optional; auto-detected
  COPILOT_MODEL=                      optional `--model`
  COPILOT_TIMEOUT_S=180
  OPENCODE_CLI_PATH=                  optional; auto-detected
  OPENCODE_MODEL=                     optional `--model`
  OPENCODE_TIMEOUT_S=180
  VELONA_*                            existing keys for the velona provider

Drafts only: nothing here publishes, sends or spends on a user account. Usage is
logged with provider/model/latency; token counts only when the provider reports
them (never invented).
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .env import load_env

DEFAULT_PROVIDERS = "copilot,opencode"
DEFAULT_TIMEOUT_S = 180
# High-judgment roles get the strong brain first (Copilot CLI). Everything else
# runs on the free/cheap OpenCode CLI lane first, with Copilot as fallback.
STRONG_AGENTS = frozenset(
    {
        "orchestrator",
        "hook_writer",
        "scriptwriter",
        "storyboarder",
        "outfit_planner",
        "editor_copilot",
        "caption_seo",
        "ai_lookbook_producer",
        "analyst",
        "experiment_designer",
        "compliance_checker",
    }
)
STRONG_CHAIN = ["copilot", "opencode"]
FAST_CHAIN = ["opencode", "copilot"]
# Keep the argument well under Windows' ~32k command-line limit.
OPENCODE_ARG_PROMPT_LIMIT = 28000
ANSI_RE = re.compile(r"\x1b\[[0-9;?]*[ -/]*[@-~]|\x1b\][^\x07]*(?:\x07|\x1b\\)")


class TextBrainError(RuntimeError):
    """All providers in the chain failed. Never contains secrets."""


class ProviderError(RuntimeError):
    """One provider failed; the chain moves to the next."""


@dataclass
class BrainResult:
    content: str
    model: str
    provider: str = ""
    latency_s: float = 0.0
    usage: dict[str, Any] = field(default_factory=dict)
    finish_reason: str = "stop"
    fallback_errors: list[str] = field(default_factory=list)

    def as_dict(self) -> dict[str, Any]:
        return {
            "content": self.content,
            "model": self.model,
            "provider": self.provider,
            "latency_s": self.latency_s,
            "usage": self.usage,
            "finish_reason": self.finish_reason,
            "fallback_errors": self.fallback_errors,
        }


# ----------------------------------------------------------------- helpers
def strip_ansi(text: str) -> str:
    return ANSI_RE.sub("", text or "")


def _clean_output(text: str) -> str:
    return strip_ansi(text).replace("\r\n", "\n").strip()


def _text_of(content: Any) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts: list[str] = []
        for part in content:
            if isinstance(part, dict):
                parts.append(str(part.get("text", "")))
            else:
                parts.append(str(part))
        return "".join(parts)
    return str(content or "")


def flatten_messages(messages: list[dict[str, Any]]) -> str:
    """Turn chat messages into one plain prompt for CLI agents."""
    if len(messages) == 1:
        return _text_of(messages[0].get("content", "")).strip()
    parts: list[str] = []
    for message in messages:
        role = str(message.get("role", "user")).upper()
        label = {
            "SYSTEM": "SYSTEM INSTRUCTIONS",
            "USER": "USER",
            "ASSISTANT": "ASSISTANT",
        }.get(role, role)
        parts.append(f"{label}:\n{_text_of(message.get('content', '')).strip()}")
    return "\n\n".join(parts)


def parse_providers(values: dict[str, str] | None = None) -> list[str]:
    env = values if values is not None else os.environ
    raw = (env.get("TEXT_PROVIDERS") or "").strip() or (env.get("TEXT_PROVIDER") or "").strip() or DEFAULT_PROVIDERS
    seen: list[str] = []
    for item in raw.split(","):
        name = item.strip().lower()
        if name and name not in seen:
            seen.append(name)
    return seen


def _env_int(env: dict[str, str], key: str, default: int) -> int:
    try:
        value = int(str(env.get(key) or "").strip())
        return value if value > 0 else default
    except ValueError:
        return default


def find_copilot_cli(env: dict[str, str] | None = None) -> str:
    """Locate the real GitHub Copilot CLI (not the VS Code `copilot` shim)."""
    values = env or {}
    explicit = (values.get("COPILOT_CLI_PATH") or os.environ.get("COPILOT_CLI_PATH") or "").strip()
    if explicit and Path(explicit).is_file():
        return explicit
    candidates: list[Path] = []
    appdata = os.environ.get("APPDATA") or ""
    if appdata:
        candidates.append(Path(appdata) / "npm" / "copilot.cmd")
        candidates.append(Path(appdata) / "npm" / "copilot.exe")
    which = shutil.which("copilot")
    if which and "copilot-shim" not in which.replace("\\", "/").lower():
        candidates.append(Path(which))
    for candidate in candidates:
        if candidate.is_file():
            return str(candidate)
    return ""


def find_opencode_cli(env: dict[str, str] | None = None) -> str:
    """Locate the OpenCode CLI executable (prefer the desktop app's exe)."""
    values = env or {}
    explicit = (values.get("OPENCODE_CLI_PATH") or os.environ.get("OPENCODE_CLI_PATH") or "").strip()
    if explicit and Path(explicit).is_file():
        return explicit
    candidates: list[Path] = []
    local = os.environ.get("LOCALAPPDATA") or ""
    if local:
        candidates.append(Path(local) / "Programs" / "@opencode-aidesktop" / "opencode-cli.exe")
    which = shutil.which("opencode-cli")
    if which:
        candidates.append(Path(which))
    for candidate in candidates:
        if candidate.is_file():
            return str(candidate)
    return ""


def _gh_auth_token() -> str:
    gh = shutil.which("gh")
    if not gh:
        return ""
    try:
        proc = subprocess.run([gh, "auth", "token"], capture_output=True, text=True, timeout=15)
    except (OSError, subprocess.SubprocessError):
        return ""
    token = (proc.stdout or "").strip()
    return token if proc.returncode == 0 and token else ""


def _subprocess_env() -> dict[str, str]:
    env = os.environ.copy()
    env["COPILOT_AUTO_UPDATE"] = "false"
    if not any(env.get(k) for k in ("COPILOT_GITHUB_TOKEN", "GH_TOKEN", "GITHUB_TOKEN")):
        token = _gh_auth_token()
        if token:
            env["GH_TOKEN"] = token
    return env


def _error_tail(stdout: str, stderr: str, limit: int = 300) -> str:
    text = _clean_output(stderr) or _clean_output(stdout) or "no output"
    return text[-limit:]


def _kill_process_tree(proc: subprocess.Popen) -> None:
    try:
        if os.name == "nt":
            subprocess.run(
                ["taskkill", "/F", "/T", "/PID", str(proc.pid)],
                capture_output=True,
                timeout=15,
            )
        else:
            proc.kill()
    except Exception:  # noqa: BLE001 - best effort kill
        try:
            proc.kill()
        except Exception:  # noqa: BLE001
            pass


def _run_process(
    cmd: list[str],
    *,
    cwd: str,
    timeout: int,
    env: dict[str, str] | None = None,
    input_text: str | None = None,
) -> tuple[int | None, str, str, bool]:
    """Run a CLI process with file-backed output (no pipe-inheritance hangs).

    Returns (returncode, stdout, stderr, timed_out). On timeout the whole
    process tree is killed so the brain can fall back to the next provider.
    """
    out_file = tempfile.NamedTemporaryFile(prefix="fitcheck-out-", delete=False)
    err_file = tempfile.NamedTemporaryFile(prefix="fitcheck-err-", delete=False)
    out_path = Path(out_file.name)
    err_path = Path(err_file.name)
    out_file.close()
    err_file.close()
    proc: subprocess.Popen | None = None
    timed_out = False
    try:
        with open(out_path, "wb") as out_handle, open(err_path, "wb") as err_handle:
            proc = subprocess.Popen(
                cmd,
                stdin=subprocess.PIPE if input_text is not None else subprocess.DEVNULL,
                stdout=out_handle,
                stderr=err_handle,
                cwd=cwd,
                env=env,
            )
            try:
                if input_text is not None and proc.stdin is not None:
                    try:
                        proc.stdin.write(input_text.encode("utf-8", errors="replace"))
                        proc.stdin.close()
                    except (BrokenPipeError, OSError):
                        pass
                proc.wait(timeout=timeout)
            except subprocess.TimeoutExpired:
                timed_out = True
                _kill_process_tree(proc)
                try:
                    proc.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    pass
        stdout = out_path.read_text(encoding="utf-8", errors="replace")
        stderr = err_path.read_text(encoding="utf-8", errors="replace")
        return (proc.returncode if proc is not None else None), stdout, stderr, timed_out
    finally:
        for path in (out_path, err_path):
            try:
                path.unlink()
            except OSError:
                pass


# ---------------------------------------------------------------- runners
def _run_copilot(prompt: str, *, env: dict[str, str], timeout: int, model: str = "") -> BrainResult:
    cli = find_copilot_cli(env)
    if not cli:
        raise ProviderError("GitHub Copilot CLI not found (install: npm install -g @github/copilot)")
    args = ["-s", "--no-ask-user", "--no-auto-update", "--deny-tool=shell,write"]
    if model:
        args += ["--model", model]
    if cli.lower().endswith((".cmd", ".bat")):
        cmd = ["cmd", "/c", cli, *args]
    else:
        cmd = [cli, *args]
    started = time.monotonic()
    tmp = tempfile.mkdtemp(prefix="fitcheck-copilot-")
    try:
        returncode, stdout, stderr, timed_out = _run_process(
            cmd, cwd=tmp, timeout=timeout, input_text=prompt, env=_subprocess_env()
        )
    except OSError as exc:
        raise ProviderError(f"copilot could not start: {type(exc).__name__}: {exc}") from exc
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    latency = round(time.monotonic() - started, 3)
    if timed_out:
        raise ProviderError(f"copilot timed out after {timeout}s")
    content = _clean_output(stdout)
    if returncode != 0:
        raise ProviderError(f"copilot exit {returncode}: {_error_tail(stdout, stderr)}")
    if not content:
        raise ProviderError(f"copilot returned empty output: {_error_tail(stdout, stderr)}")
    return BrainResult(
        content=content,
        model=model or "copilot-default",
        provider="copilot",
        latency_s=latency,
        usage={"prompt_tokens": None, "completion_tokens": None, "total_tokens": None, "prompt_chars": len(prompt)},
    )


def _run_opencode(prompt: str, *, env: dict[str, str], timeout: int, model: str = "") -> BrainResult:
    cli = find_opencode_cli(env)
    if not cli:
        raise ProviderError("OpenCode CLI not found (set OPENCODE_CLI_PATH in boss-agent/.env)")
    if len(prompt) > OPENCODE_ARG_PROMPT_LIMIT:
        raise ProviderError(f"prompt too long for opencode CLI ({len(prompt)} chars)")
    cmd = [cli, "run"]
    if model:
        cmd += ["--model", model]
    cmd.append(prompt)
    started = time.monotonic()
    tmp = tempfile.mkdtemp(prefix="fitcheck-opencode-")
    try:
        returncode, stdout, stderr, timed_out = _run_process(
            cmd, cwd=tmp, timeout=timeout, input_text=None, env=_subprocess_env()
        )
    except OSError as exc:
        raise ProviderError(f"opencode could not start: {type(exc).__name__}: {exc}") from exc
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    latency = round(time.monotonic() - started, 3)
    if timed_out:
        raise ProviderError(f"opencode timed out after {timeout}s")
    content = _clean_output(stdout)
    # Some builds print a small decoration line before the answer.
    content = re.sub(r"^>\s*build\s*·[^\n]*\n+", "", content).strip()
    if returncode != 0:
        raise ProviderError(f"opencode exit {returncode}: {_error_tail(stdout, stderr)}")
    if not content:
        raise ProviderError(f"opencode returned empty output: {_error_tail(stdout, stderr)}")
    return BrainResult(
        content=content,
        model=f"opencode:{model}" if model else "opencode:default",
        provider="opencode",
        latency_s=latency,
        usage={"prompt_tokens": None, "completion_tokens": None, "total_tokens": None, "prompt_chars": len(prompt)},
    )


def _run_velona(messages: list[dict[str, Any]], *, env: dict[str, str], max_tokens: int, temperature: float) -> BrainResult:
    from .velona import VelonaClient, VelonaError

    try:
        res = VelonaClient.from_env(env).chat(messages, max_tokens=max_tokens, temperature=temperature)
    except VelonaError as exc:
        raise ProviderError(str(exc)) from exc
    content = (res.content or "").strip()
    if not content:
        raise ProviderError("velona returned empty content")
    return BrainResult(
        content=content,
        model=res.model,
        provider="velona",
        latency_s=res.latency_s,
        usage=dict(res.usage or {}),
        finish_reason=res.finish_reason or "stop",
    )


# ------------------------------------------------------------------ brain
class TextBrain:
    def __init__(self, providers: list[str], env: dict[str, str] | None = None) -> None:
        self.providers = [p.strip().lower() for p in providers if p and p.strip()]
        self.env = dict(env or {})

    @classmethod
    def from_env(cls, env: dict[str, str] | None = None, **_: Any) -> "TextBrain":
        values = env if env is not None else load_env()
        return cls(parse_providers(values), values)

    @classmethod
    def for_agent(cls, agent_id: str, env: dict[str, str] | None = None) -> "TextBrain":
        """Pick the provider chain for one agent.

        An explicit TEXT_PROVIDERS / TEXT_PROVIDER in the environment wins for
        every agent. Otherwise high-judgment agents try Copilot CLI first and
        the rest try OpenCode CLI first (both fall back to the other lane).
        """
        values = env if env is not None else load_env()
        explicit = (values.get("TEXT_PROVIDERS") or "").strip() or (values.get("TEXT_PROVIDER") or "").strip()
        if explicit:
            return cls(parse_providers(values), values)
        routing = str(values.get("AGENT_BRAIN_ROUTING", "1")).strip().lower()
        if routing in ("0", "off", "false", "no"):
            return cls(list(STRONG_CHAIN), values)
        chain = list(STRONG_CHAIN) if agent_id in STRONG_AGENTS else list(FAST_CHAIN)
        return cls(chain, values)

    def chat(
        self,
        messages: list[dict[str, Any]],
        *,
        max_tokens: int = 2048,
        temperature: float = 0.4,
        model: str = "",
    ) -> BrainResult:
        if not self.providers:
            raise TextBrainError("no text providers configured (TEXT_PROVIDERS is empty)")
        prompt = flatten_messages(messages)
        errors: list[str] = []
        for provider in self.providers:
            try:
                if provider == "copilot":
                    result = _run_copilot(
                        prompt,
                        env=self.env,
                        timeout=_env_int(self.env, "COPILOT_TIMEOUT_S", DEFAULT_TIMEOUT_S),
                        model=model or self.env.get("COPILOT_MODEL", "").strip(),
                    )
                elif provider == "opencode":
                    result = _run_opencode(
                        prompt,
                        env=self.env,
                        timeout=_env_int(self.env, "OPENCODE_TIMEOUT_S", DEFAULT_TIMEOUT_S),
                        model=model or self.env.get("OPENCODE_MODEL", "").strip(),
                    )
                elif provider == "velona":
                    result = _run_velona(messages, env=self.env, max_tokens=max_tokens, temperature=temperature)
                else:
                    raise ProviderError(f"unknown provider '{provider}'")
            except ProviderError as exc:
                errors.append(f"{provider}: {exc}")
                continue
            result.fallback_errors = errors
            return result
        raise TextBrainError("all text providers failed -> " + " | ".join(errors))

    def ask(self, prompt: str, *, system: str = "") -> BrainResult:
        messages: list[dict[str, Any]] = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": prompt})
        return self.chat(messages)


def _utf8_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def main(argv: list[str] | None = None) -> int:  # pragma: no cover - manual smoke helper
    import argparse
    import json

    _utf8_stdio()
    parser = argparse.ArgumentParser(description="Text brain smoke test (provider chain)")
    parser.add_argument("--providers", default="", help="override chain, e.g. copilot,opencode")
    parser.add_argument("--ask", default="Reply with exactly: OK")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    env = load_env()
    if args.providers:
        env["TEXT_PROVIDERS"] = args.providers
    brain = TextBrain.from_env(env)
    try:
        res = brain.ask(args.ask)
    except TextBrainError as exc:
        print(f"FAILED: {exc}")
        return 1
    if args.json:
        print(json.dumps(res.as_dict(), ensure_ascii=False, indent=2))
    else:
        print(res.content)
        print(
            f"\n[provider={res.provider} model={res.model} latency={res.latency_s}s"
            + (" fallbacks=" + "; ".join(res.fallback_errors) if res.fallback_errors else "")
            + "]"
        )
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
