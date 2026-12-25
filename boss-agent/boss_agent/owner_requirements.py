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
    re.compile(r"(?i)\b(?:publish(?:ed|ing)?|posted? (?:to|on) instagram|went live|shared (?:the )?link|shared)\b"),
    re.compile(r"(?i)\b(?:dm(?:ed)?|message(?:d)?|sent (?:a )?dm|sent (?:a )?message)\b"),
    re.compile(r"(?i)\b(?:comment(?:ed)? (?:on|posted)|merged (?:to|into) main|activated (?:the )?link|link activated)\b"),
    re.compile(r"(?i)\b(?:spent|ad spend|money spent|merchant contacted)\b"),
    re.compile(r"(?i)\b(?:published|posted)\b"),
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
    """Token-based detection of face-visible vs faceless policy conflict.

    A conflict exists when the text contains BOTH a face-visible intent token
    and a faceless/blank/featureless prohibition token. This is broader than
    exact-phrase matching and catches natural phrasing variations.
    """
    low = (text or "").lower()
    tokens = set(re.findall(r"[a-z0-9-]+", low))
    face_visible_tokens = {
        "face-visible", "face", "visible", "shows", "reveal", "display", "natural",
        "non-oval", "jawline", "visible-face", "facevisible",
    }
    faceless_tokens = {
        "faceless", "featureless", "blank", "no-face", "noface", "no-eyes",
        "no-identity", "blank-face", "blankface",
    }
    has_face_visible = False
    if "face" in tokens or "face-visible" in tokens or "facevisible" in tokens:
        intent_markers = {"show", "reveal", "display", "visible", "see", "looks", "natural", "non-oval", "jawline"}
        if tokens & intent_markers:
            has_face_visible = True
        if not has_face_visible:
            if re.search(r"(?i)(?:show|reveal|display|visible|see|looks?)\s+(?:the\s+)?face", low):
                has_face_visible = True
            if re.search(r"(?i)face[- ]?visible", low):
                has_face_visible = True
    has_faceless = bool(tokens & faceless_tokens)
    if not has_faceless:
        if "faceless" in low or "featureless" in low or "blank face" in low or "no face" in low or "no eyes" in low:
            has_faceless = True
    if not has_face_visible:
        if "face visible" in low or "visible face" in low or "shows face" in low or "face-visible" in low:
            has_face_visible = True
    if has_face_visible and has_faceless:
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
                elif pth.stat().st_size == 0:
                    errors.append(f"character asset file is empty: {asset}")
                else:
                    # magic byte check for images
                    header = pth.read_bytes()[:4]
                    if header[:3] not in (b"\xff\xd8\xff", b"\x89PNG", b"GIF") and header[:4] != b"RIFF":
                        errors.append(f"character asset is not a valid image: {asset}")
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


def validate_structured_qa_result(
    qa: Any,
    *,
    expected_run_id: str | None = None,
    expected_stage_id: str | None = None,
    expected_artifact_hashes: Mapping[str, str] | None = None,
    producing_agent_id: str | None = None,
    ledger_records: list[Mapping[str, Any]] | None = None,
    trusted_reviewers: Iterable[str] | None = None,
    mandatory_criteria: Iterable[str] | None = None,
    env: Mapping[str, str] | None = None,
) -> list[str]:
    """Validate a structured QA result dict with provenance and correlation (RB-7)."""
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
    reviewer = qa.get("reviewer")
    if reviewer is not None and not isinstance(reviewer, str):
        errors.append("QA reviewer must be a string")
    reviewer_str = reviewer.strip() if isinstance(reviewer, str) else ""

    if status == "PASS":
        if not reviewer_str:
            errors.append("QA PASS requires reviewer field (reviewer provenance)")
        if producing_agent_id and reviewer_str and reviewer_str == producing_agent_id:
            errors.append(f"QA self-review rejected: reviewer '{reviewer_str}' matches producing agent")
        if trusted_reviewers is not None:
            allowed_reviewers = {str(r).strip() for r in trusted_reviewers if str(r).strip()}
            if reviewer_str and reviewer_str not in allowed_reviewers:
                errors.append(f"untrusted QA reviewer identity: {reviewer_str!r}")
        if not isinstance(qa.get("findings"), list):
            errors.append("QA PASS requires findings list (may be empty only with evidence)")
        if not qa.get("evidence_ref"):
            errors.append("QA PASS requires evidence_ref (artifact hash or execution record)")
        if not qa.get("validation_method"):
            errors.append("QA PASS requires validation_method")
        if not qa.get("criteria"):
            errors.append("QA PASS requires criteria list (non-empty)")
        exec_rec_id = str(qa.get("execution_record") or "").strip()
        if not exec_rec_id:
            errors.append("QA PASS requires execution_record correlation")
        elif ledger_records is not None:
            matched = [r for r in ledger_records if str(r.get("execution_id") or "") == exec_rec_id]
            if not matched:
                errors.append(f"QA execution_record not found in tool evidence ledger: {exec_rec_id}")
            else:
                rec = matched[0]
                if rec.get("success") is not True:
                    errors.append(f"QA execution_record did not succeed in ledger: {exec_rec_id}")
                if reviewer_str and str(rec.get("agent_id") or "") != reviewer_str:
                    errors.append(
                        f"QA reviewer identity mismatch: qa.reviewer={reviewer_str!r} ledger.agent_id={rec.get('agent_id')!r}"
                    )
                if expected_run_id and str(rec.get("run_id") or "") != expected_run_id:
                    errors.append(f"QA execution_record run_id mismatch: ledger={rec.get('run_id')!r} expected={expected_run_id!r}")
                if expected_stage_id and str(rec.get("stage_id") or "") != expected_stage_id:
                    errors.append(f"QA execution_record stage_id mismatch: ledger={rec.get('stage_id')!r} expected={expected_stage_id!r}")
                from .tool_evidence import verify_evidence
                for ve in verify_evidence(rec, env=env):
                    errors.append(f"QA execution_record failed verification: {ve}")
        if expected_run_id:
            qa_run_id = str(qa.get("run_id") or "").strip()
            if not qa_run_id:
                errors.append(f"QA PASS missing run_id (expected {expected_run_id!r})")
            elif qa_run_id != expected_run_id:
                errors.append(f"QA run_id mismatch: got {qa_run_id!r}, expected {expected_run_id!r}")
        if expected_stage_id:
            qa_stage_id = str(qa.get("stage_id") or "").strip()
            if not qa_stage_id:
                errors.append(f"QA PASS missing stage_id (expected {expected_stage_id!r})")
            elif qa_stage_id != expected_stage_id:
                errors.append(f"QA stage_id mismatch: got {qa_stage_id!r}, expected {expected_stage_id!r}")
        if expected_artifact_hashes:
            qa_hashes = qa.get("artifact_hashes")
            if not isinstance(qa_hashes, dict) or not qa_hashes:
                # Fallback to single artifact_hash only if exactly one expected artifact
                single_hash = str(qa.get("artifact_hash") or "").strip()
                if len(expected_artifact_hashes) == 1 and single_hash:
                    only_name, only_expected = next(iter(expected_artifact_hashes.items()))
                    if single_hash != only_expected:
                        errors.append(f"QA artifact_hash mismatch for {only_name}: got {single_hash}, expected {only_expected}")
                else:
                    errors.append("QA PASS missing artifact_hashes matching current stage artifacts")
            else:
                for name, expected_h in expected_artifact_hashes.items():
                    got_h = str(qa_hashes.get(name) or "").strip()
                    if not got_h:
                        errors.append(f"QA PASS missing hash for artifact: {name}")
                    elif got_h != expected_h:
                        errors.append(f"QA artifact_hash mismatch for {name}: got {got_h}, expected {expected_h}")
    if status in {"FAIL", "BLOCKED"}:
        if not qa.get("findings"):
            errors.append(f"QA {status} requires findings list")
        if not reviewer_str:
            errors.append(f"QA {status} requires reviewer field")
    # Findings must be a list if present
    findings = qa.get("findings")
    if findings is not None and not isinstance(findings, list):
        errors.append("QA findings must be a list")
    criteria = qa.get("criteria")
    if criteria is not None:
        if not isinstance(criteria, list) or not criteria:
            errors.append("QA criteria must be a non-empty list")
        else:
            seen_names: set[str] = set()
            for i, c in enumerate(criteria):
                if not isinstance(c, dict):
                    errors.append(f"QA criteria[{i}] must be an object")
                    continue
                cname = str(c.get("name") or "").strip()
                if not cname:
                    errors.append(f"QA criteria[{i}] missing name")
                else:
                    seen_names.add(cname)
                if "result" not in c:
                    errors.append(f"QA criteria[{i}] missing result")
                if not c.get("evidence"):
                    errors.append(f"QA criteria[{i}] missing evidence")
            if status == "PASS" and mandatory_criteria is not None:
                missing_crit = [str(mc) for mc in mandatory_criteria if str(mc) not in seen_names]
                if missing_crit:
                    errors.append(f"QA PASS missing mandatory criteria: {', '.join(missing_crit)}")
    if status == "PASS" and isinstance(criteria, list) and criteria:
        failed_criteria = [c for c in criteria if isinstance(c, dict) and str(c.get("result", "")).upper() not in ("PASS", "PASSED", "OK", "TRUE")]
        if failed_criteria:
            errors.append("QA PASS but some criteria did not pass")
    # Timestamp required for audit trail
    if "timestamp" not in qa or not str(qa.get("timestamp") or "").strip():
        errors.append("QA result missing timestamp for audit trail")
    return errors
