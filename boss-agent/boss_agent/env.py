"""Minimal .env loader for the FitCheck boss agent (stdlib only).

Reads KEY=VALUE lines from boss-agent/.env, ignoring blank lines and
comments. Values are never logged by this module.
"""

from __future__ import annotations

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ENV_PATH = ROOT / ".env"


def parse_env_text(text: str) -> dict[str, str]:
    values: dict[str, str] = {}
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[len("export ") :].strip()
        if "=" not in line:
            continue
        name, _, value = line.partition("=")
        name = name.strip()
        if not name or not name.replace("_", "").isalnum():
            continue
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
            value = value[1:-1]
        values[name] = value
    return values


def load_env(path: Path | str | None = None, *, include_process: bool = True) -> dict[str, str]:
    """Return .env values, optionally overlaid with real process env vars.

    Process environment wins so a shell override can be used for testing,
    but an empty process variable does not erase a saved value in .env.
    """
    env_path = Path(path) if path is not None else ENV_PATH
    values: dict[str, str] = {}
    if env_path.exists():
        values.update(parse_env_text(env_path.read_text(encoding="utf-8-sig")))
    if include_process:
        for key, value in os.environ.items():
            if value:
                values[key] = value
    return values


def get(name: str, default: str = "", env_path: Path | str | None = None) -> str:
    return load_env(env_path).get(name, default)


def set_env_value(key: str, value: str, path: Path | str | None = None) -> None:
    """Update or append KEY=value in .env, preserving all other lines."""
    env_path = Path(path) if path is not None else ENV_PATH
    lines = env_path.read_text(encoding="utf-8-sig").splitlines() if env_path.exists() else []
    replaced = False
    out: list[str] = []
    for line in lines:
        if line.strip().startswith(f"{key}=") or line.strip().startswith(f"{key} ="):
            out.append(f"{key}={value}")
            replaced = True
        else:
            out.append(line)
    if not replaced:
        out.append(f"{key}={value}")
    env_path.write_text("\n".join(out) + "\n", encoding="utf-8")
