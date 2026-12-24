#!/usr/bin/env python
"""Validate Phase 1 integrity/consistency without modifying any research file.

Usage:
    python scripts/validate_phase1.py
    python scripts/validate_phase1.py --json
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
WORKSPACE = HERE.parents[3]
BOSS_AGENT = WORKSPACE / "boss-agent"
if str(BOSS_AGENT) not in sys.path:
    sys.path.insert(0, str(BOSS_AGENT))

from boss_agent.phase1_validation import DEFAULT_RESEARCH_ROOT, validate_phase1  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description="Read-only Phase 1 evidence/inventory/coverage validator")
    ap.add_argument("--root", default=str(HERE.parents[1]))
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    res = validate_phase1(args.root)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        c = res["counts"]
        print(f"Phase 1 validation: {'PASS' if res['ok'] else 'FAIL'} | reels={c.get('inventory_rows')} reports={c.get('reports')} frames={c.get('frames')} contact_sheets={c.get('contact_sheets')} keyframes={c.get('key_frames')} srt={c.get('srt_files')} claims={c.get('claims', 0)}")
        for e in res["errors"]:
            print("ERROR:", e)
        for w in res["warnings"]:
            print("WARN:", w)
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
