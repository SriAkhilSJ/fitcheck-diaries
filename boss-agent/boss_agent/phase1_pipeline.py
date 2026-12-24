"""Phase 1 reproducibility pipeline helpers.

Wraps existing tools (WatchReel CLI, existing build_phase1_reports.py) and adds
derived (never overwriting) outputs:
  * contact sheets for missing sheets (or --force)
  * audio evidence + unified timelines under derived/timelines/
  * optional analysis of missing Reels from an input CSV via WatchReel +
    optional audio transcription provider (local by default; paid provider
    requires explicit env opt-in through audio_providers)
"""

from __future__ import annotations

import csv
import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_RESEARCH_ROOT = ROOT.parent / "compititor-research" / "phase1-wearing-diaries"


def _env(env: dict[str, str] | None = None) -> dict[str, str]:
    from .env import load_env

    return dict(env) if env is not None else load_env()


def _font(size: int = 18):
    from PIL import ImageFont

    for f in (r"C:\Windows\Fonts\arial.ttf", r"C:\Windows\Fonts\segoeui.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if Path(f).exists():
            try:
                return ImageFont.truetype(f, size)
            except Exception:  # noqa: BLE001
                pass
    return ImageFont.load_default()


def make_contact_sheet(frames_dir: str | Path, out_path: str | Path, *, force: bool = False, max_n: int = 16, cols: int = 4) -> dict[str, Any]:
    """Create a labelled contact sheet from extracted frames; existing sheet is preserved unless force=True."""
    frames_dir, out_path = Path(frames_dir), Path(out_path)
    if out_path.is_file() and not force:
        return {"created": False, "skipped": "existing contact sheet preserved (pass force=True to rebuild)", "path": str(out_path)}
    try:
        from PIL import Image, ImageDraw
    except ImportError as exc:
        raise RuntimeError("Pillow (PIL) is required to build contact sheets") from exc
    frames = sorted(frames_dir.glob("*.jpg")) if frames_dir.is_dir() else []
    if not frames:
        raise RuntimeError(f"no frame JPGs found in {frames_dir}")
    if len(frames) > max_n:
        step = (len(frames) - 1) / (max_n - 1)
        frames = [frames[round(i * step)] for i in range(max_n)]
    tw, th, pad, lab = 270, 480, 6, 26
    rows = (len(frames) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (tw + pad) + pad, rows * (th + lab + pad) + pad), "white")
    draw = ImageDraw.Draw(sheet)
    fnt = _font(18)
    for i, fp in enumerate(frames):
        try:
            im = Image.open(fp).convert("RGB")
            im.thumbnail((tw, th))
            x = pad + (i % cols) * (tw + pad)
            y = pad + (i // cols) * (th + lab + pad)
            sheet.paste(im, (x + (tw - im.width) // 2, y + (th - im.height) // 2))
            parts = fp.stem.split("_")
            ts = parts[-1].replace("s", "") if parts else ""
            draw.text((x + 4, y + th + 3), f"{i + 1:02d}  t={ts}s", fill="black", font=fnt)
        except Exception:  # noqa: BLE001 - skip unreadable frame
            continue
    out_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_path, quality=85)
    return {"created": True, "path": str(out_path), "frames": len(frames), "source_frames": sorted(frames_dir.glob("*.jpg")).__len__()}


def generate_timelines(
    research_root: str | Path = DEFAULT_RESEARCH_ROOT,
    *,
    reel_ids: list[str] | None = None,
    out_dir: str | Path | None = None,
    provider_transcript: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Generate derived audio-evidence + unified timelines per reel (does not touch original evidence)."""
    from . import reel_timeline
    from .env import load_env
    from . import research_tools

    root = Path(research_root).resolve()
    env = load_env()
    env["FITCHECK_RESEARCH_ROOT"] = str(root)
    rows = research_tools.tool_reel_discovery({}, env)["reels"]
    ids = [r["reel_id"] for r in rows] if not reel_ids else list(reel_ids)
    dest = Path(out_dir).resolve() if out_dir else root / "derived" / "timelines"
    dest.mkdir(parents=True, exist_ok=True)
    done: list[dict[str, Any]] = []
    errors: list[str] = []
    for rid in ids:
        try:
            raw = root / "reel_analysis" / rid / "watchreel" / "report.json"
            rep_md = root / "reel_analysis" / rid / "REPORT.md"
            if not raw.is_file():
                raise FileNotFoundError(f"missing {raw}")
            audio_ev, timeline = reel_timeline.build_from_paths(raw, rep_md if rep_md.is_file() else None, provider_transcript=provider_transcript)
            (dest / f"{rid}_audio_evidence.json").write_text(json.dumps(audio_ev, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            (dest / f"{rid}_timeline.json").write_text(json.dumps(timeline, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            (dest / f"{rid}_timeline.md").write_text(reel_timeline.render_timeline_markdown(timeline), encoding="utf-8")
            done.append({"reel_id": rid, "rows": len(timeline.get("rows") or []), "events": timeline.get("summary", {}).get("event_type_counts", {})})
        except Exception as exc:  # noqa: BLE001 - report per-reel errors honestly
            errors.append(f"{rid}: {type(exc).__name__}: {exc}")
    return {"ok": not errors, "count": len(done), "dest": str(dest), "reels": done, "errors": errors}


def analyze_input(
    input_csv: str | Path,
    *,
    research_root: str | Path = DEFAULT_RESEARCH_ROOT,
    audio_provider: str = "local",
    env: dict[str, str] | None = None,
    transcribe: bool = True,
) -> dict[str, Any]:
    """Analyze any Reels in an input CSV that are missing from the research tree (preserves existing evidence).

    Expected CSV columns: ``url`` (required) and optional ``reel_id``.
    """
    from . import audio_providers, research_tools

    values = _env(env)
    root = Path(research_root).resolve()
    values["FITCHECK_RESEARCH_ROOT"] = str(root)
    src = Path(input_csv)
    if not src.is_file():
        raise FileNotFoundError(f"input CSV not found: {src}")
    with src.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    results: list[dict[str, Any]] = []
    for row in rows:
        url = str(row.get("url") or row.get("reel_url") or "").strip()
        rid = str(row.get("reel_id") or "").strip()
        if not url:
            results.append({"reel_id": rid, "ok": False, "error": "missing url column value"})
            continue
        res: dict[str, Any] = {"reel_id": rid or None, "url": url}
        try:
            extract = research_tools.tool_video_extract({"url": url, "reel_id": rid or None}, values)
            res["extract"] = extract
            if rid is None:
                rid = str(extract.get("reel_id") or "")
                res["reel_id"] = rid
            res["ok"] = True
            if transcribe and not extract.get("skipped"):
                out_dir = root / str(extract.get("out_dir") or "")
                media = sorted([p for p in out_dir.glob("media.*") if p.is_file()])
                if media:
                    prov = audio_providers.transcribe_audio(
                        media[0], provider=audio_provider, env=values, root=root,
                    )
                    saved = audio_providers.save_transcript(prov, root / "derived" / "transcripts" / f"{rid}_{audio_provider}.json", root=root)
                    res["audio"] = {"provider": audio_provider, "saved": saved}
                else:
                    res["audio"] = {"skipped": "media file not retained by watchreel/no media.* found; existing evidence left intact"}
        except Exception as exc:  # noqa: BLE001
            res["ok"] = False
            res["error"] = f"{type(exc).__name__}: {str(exc)[:300]}"
        results.append(res)
    return {"ok": all(r.get("ok") for r in results), "input": str(src), "count": len(results), "results": results}


def build_reports(research_root: str | Path = DEFAULT_RESEARCH_ROOT) -> dict[str, Any]:
    """Run the existing report generator script (rebuilds REPORT.md/transcripts/inventory from preserved data)."""
    root = Path(research_root).resolve()
    script = root / "scripts" / "build_phase1_reports.py"
    if not script.is_file():
        return {"ok": False, "error": f"missing {script}"}
    proc = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=str(root))
    return {"ok": proc.returncode == 0, "exit": proc.returncode, "stdout": (proc.stdout or "")[-1000:], "stderr": (proc.stderr or "")[-1000:]}


def contact_sheets(research_root: str | Path = DEFAULT_RESEARCH_ROOT, *, force: bool = False) -> dict[str, Any]:
    root = Path(research_root).resolve()
    inv = root / "reel_inventory.csv"
    created, skipped, errors = [], [], []
    if not inv.is_file():
        return {"ok": False, "error": "missing reel_inventory.csv", "created": [], "skipped": [], "errors": []}
    with inv.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        rid = r.get("reel_id", "")
        frames_dir = root / "reel_analysis" / rid / "watchreel" / "frames"
        sheet = root / "visual_evidence" / "contact_sheets" / f"{rid}_contact_sheet.jpg"
        try:
            res = make_contact_sheet(frames_dir, sheet, force=force)
            (created if res.get("created") else skipped).append(rid)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{rid}: {type(exc).__name__}: {exc}")
    return {"ok": not errors, "created": created, "skipped": skipped, "errors": errors}
