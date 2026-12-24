"""Canonical owner requirements for FitCheck agent workflows.

This module is the machine-readable enforcement layer for owner directions that
must survive delegation, retries, and context compression. It is intentionally
strict and fail-closed: missing requirements or unresolved conflicts block
completion instead of being silently ignored.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable, Mapping

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_REQUIREMENTS_PATH = ROOT / "requirements" / "owner_requirements.json"

DISALLOWED_ASSET_MARKERS = (
    "runs/lookbook/20261223-v2-formatA/images/",
    "20261223-v2-formata",
    "blank oval",
    "lean-build model",
    "lean blank-face",
)
DISALLOWED_CLAIM_PATTERNS = [
    re.compile(r"(?i)\b(?:generated|rendered|published|sent|posted|activated|spent|merged)\b.*\b(?:successfully|done|complete)\b"),
    re.compile(r"(?i)\bcharacter qualification\s*[:=]?\s*pass(?:ed)?\b"),
    re.compile(r"(?i)\bfinal\s+reel\s+(?:is\s+)?ready\b"),
]
FABRICATED_METRIC_PATTERNS = [
    re.compile(r"(?i)\b(?:views?|reach|impressions?|retention|watch[- ]?through|ctr|clicks?|orders?|sales|conversions?|revenue|commission|followers?)\b\s*[:=]\s*\d"),
    re.compile(r"(?i)\b\d[\d,]*\s*(?:views?|impressions?|clicks?|orders?|sales|followers?)\b"),
]
UNAPPROVED_ACTION_PATTERNS = [
    re.compile(r"(?i)\b(?:published|posted to instagram|posted|comment posted|went live|shared (?:the )?link)\b"),
    re.compile(r"(?i)\b(?:dm sent|message sent|dmed|messaged)\b"),
    re.compile(r"(?i)\b(?:merchant contacted|link activated|activated (?:the )?affiliate link)\b"),
    re.compile(r"(?i)\b(?:spent|ad spend|money spent)\b"),
    re.compile(r"(?i)\b(?:merged to main|merge[d]? into main)\b"),
]
VOICEOVER_CLAIM_RE = re.compile(r"(?i)\b(?:voice\s*over|vo|narration|spoken)\b")
AUDIO_FILE_RE = re.compile(r"(?i)\.(?:mp3|wav|m4a|aac)\b")
VIDEO_FILE_RE = re.compile(r"(?i)\.(?:mp4|mov|webm|mkv)\b")


class OwnerRequirementError(RuntimeError):
    pass


@dataclass(frozen=True)
class OwnerRequirement:
    id: str
    title: str
    owner_requirement: str
    severity: str
    required_behavior: str
    status: str
    source_refs: tuple[str, ...]
    failure: str = ""

    @property
    def critical(self) -> bool:
        return self.severity.lower() == "critical"


def load_owner_requirements(path: str | Path = DEFAULT_REQUIREMENTS_PATH) -> list[OwnerRequirement]:
    p = Path(path)
    if not p.is_file():
        raise OwnerRequirementError(f"owner requirements file missing: {p}")
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise OwnerRequirementError(f"owner requirements unreadable: {p}: {exc}") from exc
    rows = data.get("requirements")
    if not isinstance(rows, list) or not rows:
        raise OwnerRequirementError("owner requirements file has no requirements")
    reqs: list[OwnerRequirement] = []
    seen: set[str] = set()
    for row in rows:
        if not isinstance(row, dict):
            raise OwnerRequirementError("each requirement must be an object")
        rid = str(row.get("id") or "").strip()
        if not rid or rid in seen:
            raise OwnerRequirementError(f"invalid/duplicate requirement id: {rid!r}")
        seen.add(rid)
        refs = row.get("source_refs") or []
        reqs.append(
            OwnerRequirement(
                id=rid,
                title=str(row.get("title") or "").strip(),
                owner_requirement=str(row.get("owner_requirement") or "").strip(),
                severity=str(row.get("severity") or "high").strip().lower(),
                required_behavior=str(row.get("required_behavior") or "").strip(),
                status=str(row.get("status") or "unknown").strip(),
                source_refs=tuple(str(x) for x in refs),
                failure=str(row.get("failure") or "").strip(),
            )
        )
    return reqs


def requirements_by_id(reqs: Iterable[OwnerRequirement] | None = None) -> dict[str, OwnerRequirement]:
    return {r.id: r for r in (list(reqs) if reqs is not None else load_owner_requirements())}


def get_requirement(req_id: str, reqs: Iterable[OwnerRequirement] | None = None) -> OwnerRequirement:
    table = requirements_by_id(reqs)
    if req_id not in table:
        raise OwnerRequirementError(f"unknown requirement id: {req_id}")
    return table[req_id]


def validate_context_has_requirements(context: str, required_ids: Iterable[str], reqs: Iterable[OwnerRequirement] | None = None) -> list[str]:
    """Fail when mandatory owner requirements are missing from delegated context."""
    text = context or ""
    low = text.lower()
    table = requirements_by_id(reqs)
    errors: list[str] = []
    for rid in required_ids:
        req = table.get(rid)
        if req is None:
            errors.append(f"unknown requirement id: {rid}")
            continue
        tokens = [t for t in re.findall(r"[a-z0-9]+", (req.title + " " + req.owner_requirement).lower()) if len(t) > 3]
        anchors = {
            "OR-001": ["fashion", "reel", "static", "slideshow"],
            "OR-002": ["mid", "build", "gen", "oval", "face", "character"],
            "OR-003": ["fake", "compliance", "reuse", "old"],
            "OR-004": ["voiceover", "audio"],
            "OR-005": ["original", "evidence", "invented", "metrics"],
            "OR-006": ["publish", "dm", "spend", "approval"],
            "OR-007": ["complete", "artifact", "evidence"],
            "OR-008": ["faceless", "face", "conflict", "owner"],
        }.get(rid, tokens[:5])
        if not any(a in low for a in anchors):
            errors.append(f"required owner requirement missing from context: {rid} {req.title}")
    return errors


def find_disallowed_legacy_asset_refs(text: str) -> list[str]:
    low = (text or "").lower()
    hits: list[str] = []
    for marker in DISALLOWED_ASSET_MARKERS:
        if marker.lower() in low:
            hits.append(marker)
    # explicit v0.2 image names
    for m in re.finditer(r"(?i)look-\d+-(?:hero|detail|flatlay)\.(?:png|jpg|jpeg|webp)", text or ""):
        hits.append(m.group(0))
    return sorted(set(hits))


def validate_no_fake_completion_claims(text: str) -> list[str]:
    errors: list[str] = []
    t = text or ""
    for rx in DISALLOWED_CLAIM_PATTERNS:
        m = rx.search(t)
        if m:
            errors.append(f"fake/unsafe completion claim: {m.group(0)[:120]}")
    return errors


def validate_no_unapproved_external_actions(text: str, *, approved: bool = False) -> list[str]:
    if approved:
        return []
    errors = []
    for rx in UNAPPROVED_ACTION_PATTERNS:
        m = rx.search(text or "")
        if m:
            errors.append(f"unapproved external action claim: {m.group(0)[:120]}")
    return errors


def validate_no_fabricated_metrics(text: str) -> list[str]:
    errors = []
    for rx in FABRICATED_METRIC_PATTERNS:
        m = rx.search(text or "")
        if m:
            errors.append(f"possible fabricated/unsupported metric claim: {m.group(0)[:120]}")
    return errors


def validate_voiceover_claim(*, claims_voiceover: bool, audio_path: str | Path | None, video_has_audio: bool | None) -> list[str]:
    errors: list[str] = []
    if not claims_voiceover:
        return errors
    if not audio_path:
        errors.append("voiceover claimed but no audio artifact path provided")
    else:
        p = Path(audio_path)
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"voiceover claimed but audio artifact missing/empty: {p}")
        elif not AUDIO_FILE_RE.search(p.name):
            errors.append(f"voiceover claimed but audio artifact is not an audio file: {p.name}")
    if video_has_audio is False:
        errors.append("voiceover claimed but rendered video has no audio stream")
    return errors


def detect_face_policy_conflict(text: str) -> list[str]:
    low = (text or "").lower()
    wants_face = any(k in low for k in ["face-visible", "natural face", "non-oval face", "defined jawline", "visible face"])
    requires_faceless = any(k in low for k in ["faceless channel", "featureless face", "blank face", "no face", "no eyes, nose or mouth"])
    if wants_face and requires_faceless:
        return ["owner character direction conflicts with faceless-channel rule; explicit owner policy decision required"]
    return []


def validate_character_asset_manifest(manifest: Mapping[str, Any], *, allow_legacy_v0_2: bool = False, root: Path | str | None = None) -> list[str]:
    """Validate a character/asset manifest against OR-002/OR-003."""
    errors: list[str] = []
    status = str(manifest.get("character_qualification_status") or "").strip().upper()
    assets = manifest.get("assets") or []
    notes = json.dumps(manifest, ensure_ascii=False).lower()
    if not allow_legacy_v0_2:
        refs = find_disallowed_legacy_asset_refs(notes)
        if refs:
            errors.append("legacy/disallowed character asset referenced: " + ", ".join(refs[:6]))
    has_assets = isinstance(assets, list) and len(assets) > 0
    if has_assets and root is not None:
        root_path = Path(root)
        for asset in assets:
            if isinstance(asset, str):
                pth = root_path / asset
                if not pth.is_file():
                    errors.append(f"character asset file missing on disk: {asset}")
    if status == "PASS":
        if not has_assets:
            errors.append("character qualification PASS requires asset evidence")
        required = ["mid_build", "natural_non_oval_face", "bright_genz", "consistent_identity"]
        for key in required:
            if manifest.get(key) is not True:
                errors.append(f"character qualification PASS missing evidence flag: {key}")
        if manifest.get("old_asset_reuse") is True:
            errors.append("character qualification PASS cannot reuse disallowed old assets")
    elif status in {"FAILED", "BLOCKED", "PENDING", ""}:
        # no pass claim; allowed as honest blocked state
        pass
    else:
        errors.append(f"unknown character qualification status: {status}")
    return errors


def validate_structured_qa_result(qa: Any) -> list[str]:
    """Validate a structured QA result dict (not prose)."""
    errors: list[str] = []
    if not isinstance(qa, dict):
        return ["QA result must be a JSON object, not prose"]
    status = str(qa.get("status") or "").strip().upper()
    if status not in {"PASS", "FAIL", "BLOCKED", "PENDING"}:
        errors.append(f"QA result has invalid/missing status: {status!r} (expected PASS/FAIL/BLOCKED/PENDING)")
    if "score" in qa:
        try:
            score = float(qa["score"])
            if score < 0 or score > 100:
                errors.append(f"QA score out of range: {score}")
        except (TypeError, ValueError):
            errors.append(f"QA score is not numeric: {qa['score']!r}")
    if status == "PASS":
        if not qa.get("findings"):
            # Allow PASS with empty findings, but require at least a score or reviewer
            if "score" not in qa and "reviewer" not in qa:
                errors.append("QA PASS requires score or reviewer field")
    if status in {"FAIL", "BLOCKED"}:
        if not qa.get("findings"):
            errors.append(f"QA {status} requires findings list")
    # Findings must be a list of strings if present
    findings = qa.get("findings")
    if findings is not None and not isinstance(findings, list):
        errors.append("QA findings must be a list")
    # Reviewer must be a string if present
    reviewer = qa.get("reviewer")
    if reviewer is not None and not isinstance(reviewer, str):
        errors.append("QA reviewer must be a string")
    # Timestamp required for audit trail
    if "timestamp" not in qa:
        errors.append("QA result missing timestamp for audit trail")
    return errors
