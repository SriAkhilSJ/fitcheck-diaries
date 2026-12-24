"""Phase 1 research validation — read-only consistency and integrity checks.

Checks inventory, per-reel evidence, transcripts, contact sheets, frame counts,
report structure, metadata consistency, coverage arithmetic, and the structured
evidence-claims ledger. Never modifies research files.
"""

from __future__ import annotations

import csv
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from . import evidence as evidence_mod

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_RESEARCH_ROOT = ROOT.parent / "compititor-research" / "phase1-wearing-diaries"
EXPECTED_REELS = 18
EXPECTED_FRAMES = 40
EXPECTED_KEYFRAMES = 5
# Correct logged-out arithmetic for the 2026-12-24 snapshot:
# 149 total posts, 24 grid items = 23 own posts + 1 sister-account reel => 126 older own posts.
ARITHMETIC = {"total_posts": 149, "visible_grid_items": 24, "sister_items": 1, "own_visible_posts": 23, "older_own_posts": 126}

REQUIRED_FILES = [
    "competitor_profile.md", "reel_inventory.csv", "content_category_database.md",
    "observed_patterns.md", "research_coverage_report.md",
    "failed_or_unavailable_reels.md", "phase_1_final_report.md", "README.md",
]
REQUIRED_INVENTORY_COLS = [
    "reel_id", "url", "publication_date_utc", "duration_s", "views", "likes", "comments",
    "content_category", "hashtags", "music_attribution_page", "ai_content_label_observed",
    "asr_model", "transcript_language", "cuts_detected", "cuts_per_10s", "speech_wpm",
    "ocr_text_share", "loudness_lufs", "loop", "collection_status", "analysis_status",
    "contact_sheet", "transcript_srt", "transcript_md", "report_md", "likes_rank_of_18", "comments_rank_of_18",
]
REQUIRED_REPORT_SECTIONS = [
    "## Reel identification", "## Hook analysis", "## Timeline breakdown", "## Fashion analysis",
    "## Content structure", "## Caption & packaging", "## Audience & performance evidence",
    "## Editing & audio observations", "## Evidence & limitations",
]
_REEL_ID_RE = re.compile(r"^[A-Za-z0-9_-]{5,40}$")
_REEL_URL_RE = re.compile(r"^https://www\.instagram\.com/reel/[A-Za-z0-9_-]+/?$")
_STAMP_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
_FORBIDDEN_OLD_ARITHMETIC = [
    re.compile(r"\b125\s+older\s+posts\b", re.I),
    re.compile(r"\bolder\s+~?125\s+posts\b", re.I),
    re.compile(r"\b149\s*[−-]\s*24\s*=\s*125\b"),
    re.compile(r"\b125\s+posts\b", re.I),
    re.compile(r"149\s*-\s*24"),
]


def _f(v: Any) -> float | None:
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def _i(v: Any) -> int | None:
    try:
        return int(float(v))
    except (TypeError, ValueError):
        return None


def validate_phase1(root: str | Path = DEFAULT_RESEARCH_ROOT, *, expected_reels: int = EXPECTED_REELS, expected_frames: int = EXPECTED_FRAMES) -> dict[str, Any]:
    root = Path(root).resolve()
    errors: list[str] = []
    warnings: list[str] = []
    counts: dict[str, Any] = {}

    for req in REQUIRED_FILES:
        if not (root / req).is_file():
            errors.append(f"missing required file: {req}")

    inv_path = root / "reel_inventory.csv"
    rows: list[dict[str, str]] = []
    if not inv_path.is_file():
        errors.append("missing reel_inventory.csv")
    else:
        try:
            with inv_path.open(encoding="utf-8", newline="") as f:
                reader = csv.DictReader(f)
                cols = reader.fieldnames or []
                rows = list(reader)
        except OSError as exc:
            cols, rows = [], []
            errors.append(f"cannot read reel_inventory.csv: {exc}")
        missing_cols = [c for c in REQUIRED_INVENTORY_COLS if c not in cols]
        if missing_cols:
            errors.append(f"inventory missing columns: {missing_cols}")
        if len(rows) != expected_reels:
            errors.append(f"inventory has {len(rows)} rows; expected {expected_reels}")
        ids = [str(r.get("reel_id") or "").strip() for r in rows]
        urls = [str(r.get("url") or "").strip() for r in rows]
        if len(set(ids)) != len(ids):
            dup = sorted({i for i in ids if ids.count(i) > 1})
            errors.append(f"duplicate reel_id(s): {dup}")
        if len(set(urls)) != len(urls):
            dup = sorted({u for u in urls if urls.count(u) > 1})
            errors.append(f"duplicate URL(s): {dup}")
        meta = {}
        meta_path = root / "data" / "reel_metadata.json"
        if meta_path.is_file():
            try:
                meta = json.loads(meta_path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError) as exc:
                errors.append(f"reel_metadata.json unreadable: {exc}")
        elif expected_reels > 0:
            warnings.append("data/reel_metadata.json missing")
        if isinstance(meta, dict) and expected_reels and len(meta) != expected_reels:
            errors.append(f"reel_metadata.json has {len(meta)} entries; expected {expected_reels}")
        for r in rows:
            rid = str(r.get("reel_id") or "").strip()
            if not _REEL_ID_RE.match(rid):
                errors.append(f"{rid or '(empty)'}: invalid reel_id")
                continue
            url = str(r.get("url") or "").strip()
            if not _REEL_URL_RE.match(url) or f"/reel/{rid}" not in url:
                errors.append(f"{rid}: invalid or mismatched instagram reel URL: {url}")
            stamp = str(r.get("publication_date_utc") or "").strip()
            if not _STAMP_RE.match(stamp):
                errors.append(f"{rid}: publication_date_utc invalid: {stamp!r}")
            dur = _f(r.get("duration_s"))
            if dur is None or dur <= 0:
                errors.append(f"{rid}: invalid duration_s")
            if "UNKNOWN" not in str(r.get("views") or "").upper():
                errors.append(f"{rid}: views must be marked UNKNOWN (no fabricated views)")
            likes, comments = _i(r.get("likes")), _i(r.get("comments"))
            if likes is None or likes < 0:
                errors.append(f"{rid}: invalid likes")
            if comments is None or comments < 0:
                errors.append(f"{rid}: invalid comments")
            for col in ("content_category", "hashtags", "asr_model", "transcript_language", "collection_status", "analysis_status"):
                if not str(r.get(col) or "").strip():
                    errors.append(f"{rid}: empty {col}")
            if "deep_analyzed" not in str(r.get("analysis_status") or ""):
                errors.append(f"{rid}: analysis_status does not report deep_analyzed")
            if "metadata_collected" not in str(r.get("collection_status") or ""):
                errors.append(f"{rid}: collection_status does not report metadata_collected")
            if "UNKNOWN" not in str(r.get("music_attribution_page") or "").upper() and not str(r.get("music_attribution_page") or "").strip():
                errors.append(f"{rid}: music_attribution_page empty (use UNKNOWN if not observed)")
            # referenced files
            for col in ("report_md", "transcript_srt", "transcript_md", "contact_sheet"):
                rel = str(r.get(col) or "").strip()
                if not rel:
                    errors.append(f"{rid}: missing {col} path")
                    continue
                p = (root / rel).resolve()
                if root not in p.parents or not p.is_file() or p.stat().st_size == 0:
                    errors.append(f"{rid}: {col} missing/empty/outside root: {rel}")
            base = root / "reel_analysis" / rid
            report_md = base / "REPORT.md"
            if report_md.is_file():
                txt = report_md.read_text(encoding="utf-8")
                for sec in REQUIRED_REPORT_SECTIONS:
                    if sec not in txt:
                        errors.append(f"{rid}: REPORT.md missing section {sec}")
            raw_dir = base / "watchreel"
            for f in ("report.md", "report.json"):
                p = raw_dir / f
                if not p.is_file() or p.stat().st_size == 0:
                    errors.append(f"{rid}: missing raw watchreel/{f}")
            rj = raw_dir / "report.json"
            if rj.is_file():
                try:
                    rep = json.loads(rj.read_text(encoding="utf-8"))
                    md = rep.get("metadata") or {}
                    if str(md.get("id") or "") != rid:
                        errors.append(f"{rid}: raw report metadata.id mismatch ({md.get('id')})")
                    if str(md.get("url") or "").rstrip("/") != url.rstrip("/"):
                        errors.append(f"{rid}: raw report metadata.url mismatch")
                    if not md.get("upload_date"):
                        errors.append(f"{rid}: raw report missing upload_date")
                    if str(md.get("upload_date") or "")[:10] != stamp[:10]:
                        warnings.append(f"{rid}: upload_date {md.get('upload_date')} differs from inventory date {stamp[:10]}")
                    rdur = _f(md.get("duration"))
                    if rdur is not None and dur is not None and abs(rdur - dur) > 0.5:
                        errors.append(f"{rid}: duration mismatch inventory={dur} report={rdur}")
                except (OSError, json.JSONDecodeError) as exc:
                    errors.append(f"{rid}: raw report.json unreadable: {exc}")
            frames_dir = raw_dir / "frames"
            frames = sorted(frames_dir.glob("*.jpg")) if frames_dir.is_dir() else []
            if not frames:
                errors.append(f"{rid}: no extracted frames")
            elif expected_frames and len(frames) != expected_frames:
                warnings.append(f"{rid}: {len(frames)} frames (expected {expected_frames})")
            kdir = root / "visual_evidence" / "key_frames" / rid
            kfs = sorted(kdir.glob("*.jpg")) if kdir.is_dir() else []
            if not kfs:
                errors.append(f"{rid}: no key_frames copied to visual_evidence")
            elif expected_frames and len(kfs) != EXPECTED_KEYFRAMES:
                warnings.append(f"{rid}: {len(kfs)} keyframes copied (expected {EXPECTED_KEYFRAMES})")
            if isinstance(meta, dict) and rid not in meta:
                errors.append(f"{rid}: missing from data/reel_metadata.json")
            elif isinstance(meta, dict):
                m = meta.get(rid) or {}
                if str(m.get("url") or "").rstrip("/") != url.rstrip("/"):
                    errors.append(f"{rid}: metadata url mismatch")
            # SRT sanity
            srt = root / str(r.get("transcript_srt") or "")
            if srt.is_file():
                st = srt.read_text(encoding="utf-8", errors="replace")
                if "-->" not in st:
                    warnings.append(f"{rid}: transcript.srt has no timestamp cues (maybe no speech)")
    counts["inventory_rows"] = len(rows)
    counts["unique_reel_ids"] = len(set(str(r.get("reel_id") or "") for r in rows))
    counts["reports"] = len(list((root / "reel_analysis").glob("*/REPORT.md"))) if (root / "reel_analysis").is_dir() else 0
    counts["raw_reports"] = len(list((root / "reel_analysis").glob("*/watchreel/report.json"))) if (root / "reel_analysis").is_dir() else 0
    counts["frames"] = len(list((root / "reel_analysis").glob("*/watchreel/frames/*.jpg"))) if (root / "reel_analysis").is_dir() else 0
    counts["contact_sheets"] = len(list((root / "visual_evidence" / "contact_sheets").glob("*.jpg"))) if (root / "visual_evidence").is_dir() else 0
    counts["key_frames"] = len(list((root / "visual_evidence" / "key_frames").glob("*/*.jpg"))) if (root / "visual_evidence").is_dir() else 0
    counts["srt_files"] = len(list((root / "audio_transcripts").glob("*.srt"))) if (root / "audio_transcripts").is_dir() else 0
    counts["transcript_md"] = len(list((root / "audio_transcripts").glob("*_transcript.md"))) if (root / "audio_transcripts").is_dir() else 0
    if expected_reels:
        if counts["reports"] != expected_reels:
            errors.append(f"found {counts['reports']} REPORT.md files; expected {expected_reels}")
        if counts["raw_reports"] != expected_reels:
            errors.append(f"found {counts['raw_reports']} raw report.json files; expected {expected_reels}")
        if counts["contact_sheets"] != expected_reels:
            errors.append(f"found {counts['contact_sheets']} contact sheets; expected {expected_reels}")
        if counts["srt_files"] != expected_reels:
            errors.append(f"found {counts['srt_files']} SRT files; expected {expected_reels}")
        if counts["transcript_md"] != expected_reels:
            errors.append(f"found {counts['transcript_md']} transcript markdown files; expected {expected_reels}")
    # coverage arithmetic consistency in docs (read-only scan; ignore code/derived/audit)
    doc_texts = []
    for name in REQUIRED_FILES:
        p = root / name
        if p.is_file():
            doc_texts.append((name, p.read_text(encoding="utf-8", errors="replace")))
    root_readme = root.parent.parent / "README.md"
    if root_readme.is_file():
        doc_texts.append(("workspace/README.md", root_readme.read_text(encoding="utf-8", errors="replace")))
    bad_arith = []
    for name, txt in doc_texts:
        for rx in _FORBIDDEN_OLD_ARITHMETIC:
            for m in rx.finditer(txt):
                line = txt.count("\n", 0, m.start()) + 1
                bad_arith.append(f"{name}:{line}: stale older-post arithmetic '{m.group(0)}' (should use 126 = 149 - 23 own visible posts)")
    errors.extend(sorted(set(bad_arith)))
    counts["coverage_arithmetic"] = ARITHMETIC
    # evidence claims ledger
    claims_path = root / "evidence_claims.json"
    if claims_path.is_file():
        try:
            claims = evidence_mod.load_claims_file(claims_path)
            ev = evidence_mod.validate_claims(claims, root=root)
            counts["claims"] = ev.get("count", 0)
            for e in ev.get("errors", []):
                errors.append(f"evidence_claims: {e}")
            warnings.extend(f"evidence_claims: {w}" for w in ev.get("warnings", []))
        except evidence_mod.EvidenceError as exc:
            errors.append(f"evidence_claims: {exc}")
    else:
        warnings.append("evidence_claims.json missing (structured traceability ledger not validated)")
    return {
        "ok": not errors,
        "checked_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "root": str(root),
        "counts": counts,
        "errors": errors,
        "warnings": warnings,
    }


def _utf8_stdio() -> None:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def main(argv: list[str] | None = None) -> int:  # pragma: no cover
    import argparse

    _utf8_stdio()
    ap = argparse.ArgumentParser(description="Validate Phase 1 research evidence + consistency (read-only)")
    ap.add_argument("--root", default=str(DEFAULT_RESEARCH_ROOT))
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    res = validate_phase1(args.root)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(f"Phase 1 validation: {'PASS' if res['ok'] else 'FAIL'} | reels={res['counts'].get('inventory_rows')} reports={res['counts'].get('reports')} frames={res['counts'].get('frames')} claims={res['counts'].get('claims', 0)}")
        for e in res["errors"]:
            print("ERROR:", e)
        for w in res["warnings"]:
            print("WARN:", w)
    return 0 if res["ok"] else 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
