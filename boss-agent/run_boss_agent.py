#!/usr/bin/env python
"""Run one weekly boss-agent cycle for @fitcheck.diaries.

Examples:
    python run_boss_agent.py --week 1
    python run_boss_agent.py --week 1 --approve product_truth
    python run_boss_agent.py --list-connectors

Safe by default: no external action happens without an explicit approval
flag, and connectors that are not connected are reported as BLOCKED.
"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from boss_agent.cycle import RunContext, build_week_steps, execute  # noqa: E402
from boss_agent.handlers import HANDLERS  # noqa: E402
from boss_agent.registry import Registry  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="FitCheck boss-agent weekly cycle")
    parser.add_argument("--week", type=int, default=1, choices=range(1, 6), metavar="1-5")
    parser.add_argument("--approve", action="append", default=[], help="approval gate to pass (repeatable)")
    parser.add_argument("--out", default=str(HERE / "runs"), help="runs directory")
    parser.add_argument("--research", default=str(HERE.parent / "compititor-research"), help="research directory")
    parser.add_argument("--list-connectors", action="store_true")
    args = parser.parse_args(argv)

    registry = Registry.load(HERE / "connectors.json")

    if args.list_connectors:
        print(f"{'connector':24} {'kind':12} {'status':12} {'runtime':9} approval")
        for c in registry.all():
            print(f"{c.id:24} {c.kind:12} {c.status:12} {c.runtime:9} {c.approval}")
        print()
        print("summary:", registry.summary())
        return 0

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    run_dir = Path(args.out) / f"week-{args.week}-{stamp}"
    run_dir.mkdir(parents=True, exist_ok=True)

    ctx = RunContext(
        run_dir=run_dir,
        research_dir=Path(args.research),
        registry=registry,
        approvals=set(args.approve),
        week=args.week,
    )
    steps = build_week_steps(args.week)
    execute(ctx, steps, HANDLERS)

    from collections import Counter

    counts = Counter(r.status for r in ctx.results)
    print(f"week {args.week} run: {run_dir}")
    print("status:", dict(counts))
    print("report :", run_dir / "weekly_review.md")
    print("days   :", run_dir / "days")
    print("gates  :", sorted(ctx.approvals) or "none")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
