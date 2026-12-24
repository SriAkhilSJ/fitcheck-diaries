"""Evidence traceability schema + validator for Phase 1 research claims.

Every structured claim record must carry:
  reel URL, reel ID (unless scope=account), timestamp, evidence file,
  transcript reference, frame reference, source type, confidence, and whether
  it is an observation or an interpretation.

Status vocabulary (never promote a hypothesis to a fact):
  VERIFIED_OBSERVATION  — observed directly in public data / tool output
  TOOL_DERIVED_ESTIMATE — machine measurement / draft OCR/ASR-derived estimate
  AI_INTERPRETATION     — analyst interpretation grounded in evidence
  HYPOTHESIS            — testable guess, not a finding
  UNKNOWN               — data gap; evidence_file may be null (recorded, not hidden)

The validator never edits research data; it only reports problems.
"""

from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_RESEARCH_ROOT = ROOT.parent / "compititor-research" / "phase1-wearing-diaries"

STATUSES = {
    "VERIFIED_OBSERVATION": {"kind": "observation", "tag": "[VERIFIED]"},
    "TOOL_DERIVED_ESTIMATE": {"kind": "estimate", "tag": "[TOOL ESTIMATE]"},
    "AI_INTERPRETATION": {"kind": "interpretation", "tag": "[INTERPRETATION]"},
    "HYPOTHESIS": {"kind": "hypothesis", "tag": "[HYPOTHESIS]"},
    "UNKNOWN": {"kind": "unknown", "tag": "[UNKNOWN]"},
}
KINDS = {v["kind"] for v in STATUSES.values()}
SOURCE_TYPES = {
    "watchreel_report", "watchreel_transcript", "watchreel_frames", "watchreel_ocr",
    "instagram_public_page", "instagram_caption", "instagram_comment_sample",
    "account_profile", "analyst_frame_review", "local_inventory", "derived_timeline",
    "manual_audit",
}
CONFIDENCE = {"high", "medium", "low"}
REQUIRED_FIELDS = (
    "id", "text", "status", "kind", "confidence", "source_type", "evidence_file",
    "reel_id", "reel_url", "timestamp", "transcript_ref", "frame_ref",
)
_ISO_RE = re.compile(r"^\d{4}-\d{2}-\d{2}(?:[T ]\d{2}:\d{2}(?::\d{2})?(?:Z|[+-]\d{2}:?\d{2})?)?$")
_NUM_RE = re.compile(r"^\d+(?:\.\d+)?$")
_REEL_ID_RE = re.compile(r"^[A-Za-z0-9_-]{5,40}$")
_INSTAGRAM_RE = re.compile(r"^https://www\.instagram\.com/(?:reel|p)/[A-Za-z0-9_-]+/?$")


class EvidenceError(ValueError):
    """Raised when a claims file cannot be parsed."""


def _resolve_inside(raw: str, root: Path) -> Path | None:
    if not raw or not isinstance(raw, str):
        return None
    text = raw.split("#", 1)[0].strip()
    if not text:
        return None
    p = Path(text)
    if not p.is_absolute():
        p = root / p
    try:
        p = p.resolve()
    except OSError:
        return None
    root_res = root.resolve()
    if p != root_res and root_res not in p.parents:
        return None
    return p


def _load_inventory(root: Path) -> dict[str, dict[str, str]]:
    path = root / "reel_inventory.csv"
    if not path.is_file():
        return {}
    try:
        with path.open(encoding="utf-8", newline="") as f:
            return {row.get("reel_id", ""): row for row in csv.DictReader(f)}
    except OSError:
        return {}


def validate_claim(claim: dict[str, Any], *, root: str | Path = DEFAULT_RESEARCH_ROOT, inventory: dict[str, dict[str, str]] | None = None) -> list[str]:
    """Return blocking errors for one claim (empty = valid)."""
    root = Path(root).resolve()
    inv = inventory if inventory is not None else _load_inventory(root)
    errs: list[str] = []
    if not isinstance(claim, dict):
        return ["claim must be an object"]
    cid = str(claim.get("id") or "(no id)")
    for field in REQUIRED_FIELDS:
        if field not in claim:
            errs.append(f"{cid}: missing field '{field}'")
    if errs:
        return errs
    if not str(claim.get("text") or "").strip():
        errs.append(f"{cid}: empty claim text")
    status = str(claim.get("status") or "").strip()
    kind = str(claim.get("kind") or "").strip().lower()
    if status not in STATUSES:
        errs.append(f"{cid}: invalid status '{status}' (expected one of {sorted(STATUSES)})")
    elif STATUSES[status]["kind"] != kind:
        errs.append(f"{cid}: status {status} requires kind '{STATUSES[status]['kind']}', got '{kind}'")
    if kind not in KINDS:
        errs.append(f"{cid}: invalid kind '{kind}'")
    if str(claim.get("confidence") or "").lower() not in CONFIDENCE:
        errs.append(f"{cid}: confidence must be one of {sorted(CONFIDENCE)}")
    src_type = str(claim.get("source_type") or "")
    if src_type not in SOURCE_TYPES:
        errs.append(f"{cid}: unknown source_type '{src_type}'")
    scope = str(claim.get("scope") or "reel").lower()
    reel_id = str(claim.get("reel_id") or "").strip()
    reel_url = str(claim.get("reel_url") or "").strip()
    if scope != "account":
        if not reel_id:
            errs.append(f"{cid}: reel_id is required for reel-scope claims")
        elif not _REEL_ID_RE.match(reel_id):
            errs.append(f"{cid}: invalid reel_id '{reel_id}'")
        elif inv and reel_id not in inv:
            errs.append(f"{cid}: reel_id '{reel_id}' not found in reel_inventory.csv")
        if not reel_url:
            errs.append(f"{cid}: reel_url is required")
        elif not _INSTAGRAM_RE.match(reel_url):
            errs.append(f"{cid}: reel_url is not a canonical Instagram reel URL")
        elif inv and reel_id in inv and inv[reel_id].get("url") and inv[reel_id]["url"].rstrip("/") != reel_url.rstrip("/"):
            errs.append(f"{cid}: reel_url does not match inventory URL for {reel_id}")
    ts = claim.get("timestamp")
    if not isinstance(ts, (str, int, float)) or not str(ts).strip():
        errs.append(f"{cid}: timestamp is required")
    elif isinstance(ts, str) and not (_ISO_RE.match(ts.strip()) or _NUM_RE.match(ts.strip()) or re.match(r"^\d+:\d{1,2}(?::\d{2})?$", ts.strip())):
        errs.append(f"{cid}: timestamp '{ts}' is not ISO date, seconds, or mm:ss")
    # evidence file
    ev = claim.get("evidence_file")
    if ev in (None, ""):
        if status != "UNKNOWN":
            errs.append(f"{cid}: evidence_file missing for non-UNKNOWN claim")
    else:
        p = _resolve_inside(str(ev), root)
        if p is None:
            errs.append(f"{cid}: evidence_file escapes research root: {ev}")
        elif not p.exists():
            errs.append(f"{cid}: evidence_file not found: {ev}")
    for field in ("transcript_ref", "frame_ref"):
        val = claim.get(field)
        if val in (None, ""):
            continue
        p = _resolve_inside(str(val), root)
        if p is None:
            errs.append(f"{cid}: {field} escapes research root: {val}")
        elif not p.exists():
            errs.append(f"{cid}: {field} not found: {val}")
    return errs


def validate_claims(claims: list[dict[str, Any]], *, root: str | Path = DEFAULT_RESEARCH_ROOT) -> dict[str, Any]:
    root = Path(root).resolve()
    inv = _load_inventory(root)
    errors: list[str] = []
    warnings: list[str] = []
    seen: set[str] = set()
    if not isinstance(claims, list):
        return {"ok": False, "count": 0, "errors": ["claims must be a list"], "warnings": []}
    for i, c in enumerate(claims):
        cid = str((c or {}).get("id") or f"index-{i}") if isinstance(c, dict) else f"index-{i}"
        if cid in seen:
            errors.append(f"{cid}: duplicate claim id")
        seen.add(cid)
        errors.extend(validate_claim(c, root=root, inventory=inv))
        if isinstance(c, dict) and c.get("status") == "UNKNOWN":
            warnings.append(f"{cid}: UNKNOWN data gap (not a finding)")
        if isinstance(c, dict) and not c.get("transcript_ref") and not c.get("frame_ref"):
            warnings.append(f"{cid}: no transcript_ref or frame_ref (evidence_file only)")
    return {"ok": not errors, "count": len(claims), "errors": errors, "warnings": warnings}


def load_claims_file(path: str | Path) -> list[dict[str, Any]]:
    p = Path(path)
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise EvidenceError(f"cannot read claims file: {exc}") from exc
    if isinstance(data, dict):
        data = data.get("claims")
    if not isinstance(data, list):
        raise EvidenceError("claims file must contain a JSON list or {'claims': [...]}")
    return data


def claim_label(status: str) -> str:
    return STATUSES.get(status, {}).get("tag", "[UNKNOWN]")


def _utf8_stdio() -> None:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def main(argv: list[str] | None = None) -> int:  # pragma: no cover - CLI helper
    import argparse

    _utf8_stdio()
    ap = argparse.ArgumentParser(description="Validate Phase 1 evidence claims traceability")
    ap.add_argument("--claims", default=str(DEFAULT_RESEARCH_ROOT / "evidence_claims.json"))
    ap.add_argument("--root", default=str(DEFAULT_RESEARCH_ROOT))
    args = ap.parse_args(argv)
    try:
        claims = load_claims_file(args.claims)
        res = validate_claims(claims, root=args.root)
    except EvidenceError as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False))
        return 2
    print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0 if res["ok"] else 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
