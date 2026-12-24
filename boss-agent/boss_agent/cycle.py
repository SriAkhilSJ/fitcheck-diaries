"""Task graph and executor for one weekly boss-agent cycle.

The executor is deliberately conservative:

* a step whose connector is missing/needs auth is BLOCKED, never skipped;
* a step behind an approval gate is BLOCKED until the gate is passed;
* a step that needs the boss agent's own tools is queued as AGENT_READY;
* only local (filesystem) steps execute inside this Python runtime.

That keeps the run honest: the report shows exactly what was done, what the
agent can do next, and what a human must unblock.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

from .registry import Registry

DONE = "DONE"
AGENT_READY = "AGENT_READY"
BLOCKED_CONNECTOR = "BLOCKED_CONNECTOR"
BLOCKED_APPROVAL = "BLOCKED_APPROVAL"
BLOCKED_INPUT = "BLOCKED_INPUT"
EXCLUDED = "EXCLUDED"
FAILED = "FAILED"

BLOCKING_STATUSES = (BLOCKED_CONNECTOR, BLOCKED_APPROVAL, BLOCKED_INPUT, EXCLUDED, FAILED)


@dataclass(frozen=True)
class Step:
    id: str
    day: int | None
    agent: str
    title: str
    connector: str
    gate: str | None
    handler: str


@dataclass
class StepResult:
    step: Step
    status: str
    detail: str = ""
    artifacts: list[str] = field(default_factory=list)

    @property
    def blocked(self) -> bool:
        return self.status in BLOCKING_STATUSES


@dataclass
class RunContext:
    run_dir: Path
    research_dir: Path
    registry: Registry
    approvals: set[str]
    week: int
    results: list[StepResult] = field(default_factory=list)
    calendar: dict[int, dict] = field(default_factory=dict)
    cards: dict[int, list[str]] = field(default_factory=dict)
    shared: dict = field(default_factory=dict)

    def approved(self, gate: str | None) -> bool:
        return gate is None or gate in self.approvals

    def record(self, result: StepResult) -> StepResult:
        self.results.append(result)
        return result

    def card(self, day: int) -> list[str]:
        return self.cards.setdefault(day, [])


def build_week_steps(week: int) -> list[Step]:
    days = range((week - 1) * 7 + 1, week * 7 + 1)
    steps: list[Step] = [
        Step("week-setup", None, "Orchestrator", "Load calendar and connector registry", "fs_local", None, "week_setup"),
        Step("week-research", None, "Scout", "Compute format evidence from the live Reel sample", "fs_local", None, "week_research"),
        Step("week-plan", None, "Orchestrator", "Write the weekly plan", "fs_local", None, "week_plan"),
    ]
    for day in days:
        steps.extend(
            [
                Step(f"d{day}-brief", day, "Orchestrator", "Day brief", "fs_local", None, "day_brief"),
                Step(f"d{day}-truth", day, "Product Sourcer", "Product truth block", "playwright_browser", "product_truth", "truth_block"),
                Step(f"d{day}-hooks", day, "Hook Writer", "5 hook variants", "fs_local", None, "hooks"),
                Step(f"d{day}-script", day, "Scriptwriter", "Script skeleton", "fs_local", None, "script"),
                Step(f"d{day}-caption", day, "Caption/SEO", "Caption and hashtags", "fs_local", None, "caption"),
                Step(f"d{day}-dm", day, "DM Concierge", "DM keyword and draft", "fs_local", None, "dm"),
                Step(f"d{day}-qa", day, "Compliance", "Compliance QA", "fs_local", None, "qa"),
                Step(f"d{day}-media", day, "Outfit Planner", "Visual asset brief", "media_image", "media_generation", "media_brief"),
                Step(f"d{day}-edit", day, "Editor Copilot", "Edit decision list", "hyperframes", "edit_export", "edit_brief"),
                Step(f"d{day}-publish", day, "Orchestrator", "Publish Reel", "instagram_publish", "external_publish", "publish"),
                Step(f"d{day}-measure", day, "Analyst", "Pull Reel metrics", "instagram_insights", None, "measure"),
                Step(f"d{day}-card", day, "Orchestrator", "Write the day card", "fs_local", None, "day_card"),
            ]
        )
    steps.append(Step("week-review", None, "Analyst", "Weekly review and report", "fs_local", None, "week_review"))
    return steps


def execute(ctx: RunContext, steps: list[Step], handlers: dict[str, Callable[[RunContext, Step], StepResult]]) -> None:
    for step in steps:
        connector = ctx.registry.get(step.connector)

        if connector.excluded:
            ctx.record(StepResult(step, EXCLUDED, f"{connector.id} is excluded by project policy"))
            continue

        if not connector.available:
            ctx.record(
                StepResult(
                    step,
                    BLOCKED_CONNECTOR,
                    f"{connector.id} is {connector.status}: {connector.notes}",
                )
            )
            continue

        if not ctx.approved(step.gate):
            ctx.record(
                StepResult(
                    step,
                    BLOCKED_APPROVAL,
                    f"approval gate '{step.gate}' not passed (run with --approve {step.gate})",
                )
            )
            continue

        handler = handlers.get(step.handler)
        if connector.runtime != "python" and handler is None:
            ctx.record(
                StepResult(
                    step,
                    AGENT_READY,
                    f"queued for the boss agent via {connector.id}",
                )
            )
            continue

        if handler is None:
            ctx.record(StepResult(step, FAILED, f"no handler named {step.handler}"))
            continue

        try:
            ctx.record(handler(ctx, step))
        except Exception as exc:  # noqa: BLE001 - a failed step must not kill the run
            ctx.record(StepResult(step, FAILED, f"{type(exc).__name__}: {exc}"))
