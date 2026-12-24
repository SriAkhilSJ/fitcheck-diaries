"""Connector registry for the FitCheck boss agent.

The registry is the single source of truth for what the boss agent can
actually reach. A step may only run if its connector is available and any
approval gate has been cleared; everything else is reported as blocked
instead of being silently skipped.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

STATUS_AVAILABLE = "available"
STATUS_NEEDS_AUTH = "needs_auth"
STATUS_NEEDS_SETUP = "needs_setup"
STATUS_UNAVAILABLE = "unavailable"
STATUS_MISSING = "missing"
STATUS_EXCLUDED = "excluded"

RUNTIME_PYTHON = "python"
RUNTIME_AGENT = "agent"
RUNTIME_EXTERNAL = "external"


@dataclass(frozen=True)
class Connector:
    id: str
    kind: str
    status: str
    runtime: str
    capabilities: tuple[str, ...]
    approval: str
    notes: str = ""

    @property
    def available(self) -> bool:
        return self.status == STATUS_AVAILABLE

    @property
    def excluded(self) -> bool:
        return self.status == STATUS_EXCLUDED


class Registry:
    def __init__(self, connectors: list[Connector]):
        self._by_id = {c.id: c for c in connectors}

    @classmethod
    def load(cls, path: Path) -> "Registry":
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        rows = []
        for raw in data["connectors"]:
            row = dict(raw)
            row["capabilities"] = tuple(row.get("capabilities", ()))
            rows.append(Connector(**row))
        return cls(rows)

    def get(self, connector_id: str) -> Connector:
        try:
            return self._by_id[connector_id]
        except KeyError as exc:
            raise KeyError(f"unknown connector: {connector_id}") from exc

    def all(self) -> list[Connector]:
        return list(self._by_id.values())

    def by_status(self, status: str) -> list[Connector]:
        return [c for c in self._by_id.values() if c.status == status]

    def summary(self) -> dict[str, int]:
        out: dict[str, int] = {}
        for connector in self._by_id.values():
            out[connector.status] = out.get(connector.status, 0) + 1
        return out

    def table(self) -> list[dict[str, str]]:
        return [
            {
                "id": c.id,
                "kind": c.kind,
                "status": c.status,
                "runtime": c.runtime,
                "approval": c.approval,
            }
            for c in self._by_id.values()
        ]
