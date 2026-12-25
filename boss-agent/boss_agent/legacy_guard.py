"""Guard preventing legacy `_pipeline` scripts from qualifying production runs."""
from __future__ import annotations

import os
from typing import Mapping


class LegacyBypassBlocked(RuntimeError):
    """Raised when a legacy runner attempts to execute in production qualification mode."""


def require_legacy_draft_only(
    script_name: str,
    *,
    env: Mapping[str, str] | None = None,
) -> None:
    """Block legacy `_pipeline` runners from qualifying production runs."""
    values = os.environ if env is None else env
    qualify = str(values.get("FITCHECK_PRODUCTION_QUALIFY") or "").strip().lower()
    if qualify in {"1", "true", "yes", "on"}:
        raise LegacyBypassBlocked(
            f"legacy runner '{script_name}' is draft-only and cannot qualify production runs; "
            "use boss_agent.run_shark_contracts instead"
        )


def assert_legacy_external_action_blocked(
    action: str,
    target: str,
    *,
    script_name: str,
    env: Mapping[str, str] | None = None,
) -> None:
    """Legacy adapters must route external actions through central action_policy."""
    from .action_policy import require_external_action

    require_external_action(
        action,
        target,
        agent_id=f"legacy:{script_name}",
        approval_token=None,
        env=env,
        is_legacy=True,
    )
