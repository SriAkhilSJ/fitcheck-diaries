"""Rebuild the current Reel release (v0.2 — Format A) — called by Telegram `/reel`.

Draft/release build only: runs `tools/build_reel_v02.py`, which re-renders
`runs/preview/fitcheck-v0.2/{reel.mp4, caption.txt, release.json, qa_sheet.png}`
from `runs/lookbook/20261223-v2-formatA/images/`. Nothing is published here —
publishing stays behind `/approve external_publish` + `/publish` (publisher.py).
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUILDER = ROOT / "tools" / "build_reel_v02.py"
OUT = ROOT / "runs" / "preview" / "fitcheck-v0.2"


def _python() -> str:
    """Pick the first interpreter that can import the render dependencies."""
    for cand in (sys.executable, "python"):
        try:
            probe = subprocess.run(
                [cand, "-c", "import PIL, numpy, edge_tts"], capture_output=True, text=True, timeout=20
            )
            if probe.returncode == 0:
                return cand
        except Exception:  # noqa: BLE001
            continue
    return sys.executable


def run_reel_draft(*, timeout_s: int = 600) -> str:
    """Rebuild the Reel release and return a short Telegram-friendly summary."""
    if not BUILDER.is_file():
        raise FileNotFoundError(f"Reel builder not found: {BUILDER}")
    result = subprocess.run(
        [_python(), str(BUILDER)], cwd=str(ROOT), capture_output=True, text=True, timeout=timeout_s
    )
    if result.returncode != 0:
        tail = (result.stderr or result.stdout or "").strip().splitlines()[-3:]
        raise RuntimeError("Reel build failed: " + " | ".join(tail)[:280])
    release_path = OUT / "release.json"
    release = json.loads(release_path.read_text(encoding="utf-8")) if release_path.is_file() else {}
    return "\n".join(
        [
            "🎬 Reel release rebuilt — runs/preview/fitcheck-v0.2/",
            f"compliance: {release.get('compliance', '?')} · duration: {release.get('duration_s', '?')}s",
            "Nothing published. Publish needs /approve external_publish then /publish (or /publish dry).",
        ]
    )


def main(argv: list[str] | None = None) -> int:  # pragma: no cover - manual helper
    import argparse

    parser = argparse.ArgumentParser(description="Rebuild the current FitCheck Reel release")
    parser.add_argument("--timeout", type=int, default=600)
    args = parser.parse_args(argv)
    try:
        print(run_reel_draft(timeout_s=args.timeout))
        return 0
    except Exception as exc:  # noqa: BLE001
        print(f"reel build error: {exc}")
        return 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
