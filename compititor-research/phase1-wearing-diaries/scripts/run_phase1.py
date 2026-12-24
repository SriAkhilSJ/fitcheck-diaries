#!/usr/bin/env python
"""Single entry point for Phase 1 competitor research reproduction.

Examples:
    python scripts/run_phase1.py                      # validate existing evidence
    python scripts/run_phase1.py --timelines          # derive audio evidence + unified timelines
    python scripts/run_phase1.py --contact-sheets     # create any missing contact sheets
    python scripts/run_phase1.py --input reels.csv --audio-provider local   # analyze missing reels

Default audio provider is ``local`` (free, WatchReel/faster-whisper). ElevenLabs is
only used when explicitly requested AND enabled via env (ELEVENLABS_STT_ENABLED=true
+ ELEVENLABS_API_KEY). Existing evidence is preserved: analysis skips reels that
already have WatchReel reports unless the tool is called with force=true.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
WORKSPACE = HERE.parents[3]
BOSS_AGENT = WORKSPACE / "boss-agent"
if str(BOSS_AGENT) not in sys.path:
    sys.path.insert(0, str(BOSS_AGENT))

from boss_agent import phase1_pipeline as pipe  # noqa: E402
from boss_agent.phase1_validation import validate_phase1  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description="Phase 1 reproduction pipeline (defaults to read-only validation)")
    ap.add_argument("--research-root", default=str(HERE.parents[1]))
    ap.add_argument("--input", default="", help="CSV of Reels to analyze if missing (columns: url, optional reel_id)")
    ap.add_argument("--audio-provider", default="local", choices=["local", "elevenlabs", "compare", "auto"])
    ap.add_argument("--analyze-missing", action="store_true", help="run WatchReel on reels from --input (or inventory) that lack reports")
    ap.add_argument("--transcribe", action="store_true", default=True, help="transcribe newly analyzed media with --audio-provider (default on)")
    ap.add_argument("--timelines", action="store_true", help="generate derived audio evidence + unified timelines")
    ap.add_argument("--contact-sheets", action="store_true", help="create missing contact sheets from extracted frames")
    ap.add_argument("--force-contact-sheets", action="store_true")
    ap.add_argument("--build-reports", action="store_true", help="rebuild REPORT.md/transcripts/inventory via existing build_phase1_reports.py")
    ap.add_argument("--skip-validate", action="store_true")
    args = ap.parse_args(argv)
    root = Path(args.research_root).resolve()
    os.environ["FITCHECK_RESEARCH_ROOT"] = str(root)
    any_action = any([args.analyze_missing, args.timelines, args.contact_sheets, args.build_reports])
    out: dict = {"research_root": str(root), "steps": {}}
    ok = True
    if args.analyze_missing or args.input:
        inp = Path(args.input) if args.input else root / "reel_inventory.csv"
        res = pipe.analyze_input(inp, research_root=root, audio_provider=args.audio_provider, transcribe=args.transcribe)
        out["steps"]["analyze"] = res
        ok = ok and bool(res.get("ok"))
    if args.timelines:
        res = pipe.generate_timelines(root)
        out["steps"]["timelines"] = {"ok": res.get("ok"), "count": res.get("count"), "dest": res.get("dest"), "errors": res.get("errors")}
        ok = ok and bool(res.get("ok"))
    if args.contact_sheets:
        res = pipe.contact_sheets(root, force=args.force_contact_sheets)
        out["steps"]["contact_sheets"] = res
        ok = ok and bool(res.get("ok"))
    if args.build_reports:
        res = pipe.build_reports(root)
        out["steps"]["build_reports"] = res
        ok = ok and bool(res.get("ok"))
    if not args.skip_validate:
        val = validate_phase1(root)
        out["validation"] = {"ok": val["ok"], "counts": val["counts"], "errors": val["errors"], "warnings": val["warnings"]}
        ok = ok and bool(val["ok"])
    out["ok"] = ok
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
