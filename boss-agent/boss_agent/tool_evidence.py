"""Structured tool-execution ledger with provenance.

This is the trust boundary between agent text and actual tool execution. Evidence is
written by the execution layer (`run_tool`), not by agents, so an agent cannot
fabricate success by writing arbitrary JSON. Evidence records are append-only
and correlated to actual output files by hash.
"""
from __future__ import annotations

import hashlib
import json
import os
import uuid
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping

ROOT = Path(__file__).resolve().parents[1]


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _sha256_file(path: Path) -> str | None:
    if not path.is_file() or path.stat().st_size == 0:
        return None
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def ledger_path(env: Mapping[str, str] | None = None) -> Path | None:
    """Resolve the ledger file path from env or run context. None = no ledger."""
    values = dict(env or {})
    raw = values.get("FITCHECK_TOOL_LEDGER") or os.environ.get("FITCHECK_TOOL_LEDGER")
    if not raw:
        run_dir = values.get("FITCHECK_RUN_DIR") or os.environ.get("FITCHECK_RUN_DIR")
        if run_dir:
            raw = str(Path(run_dir) / "tool_evidence_ledger.json")
    if not raw:
        return None
    p = Path(raw)
    if not p.is_absolute():
        p = ROOT / p
    return p


@dataclass
class ToolExecutionEvidence:
    execution_id: str
    stage_id: str
    task_id: str
    agent_id: str
    tool_name: str
    provider: str
    model_or_version: str
    started_at: str
    completed_at: str
    status: str  # "success" | "failure" | "blocked" | "timeout"
    success: bool
    error: str = ""
    output_path: str = ""
    output_hash: str | None = None
    artifact_type: str = ""
    validation_result: str = ""  # "ok" | "missing" | "invalid" | "unverified"
    retry_number: int = 0
    provenance: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def record_execution(
    *,
    stage_id: str = "",
    task_id: str = "",
    agent_id: str,
    tool_name: str,
    provider: str = "local",
    model_or_version: str = "",
    started_at: str | None = None,
    status: str = "success",
    success: bool = True,
    error: str = "",
    output_path: str = "",
    artifact_type: str = "",
    validation_result: str = "",
    retry_number: int = 0,
    provenance: dict[str, Any] | None = None,
    env: Mapping[str, str] | None = None,
) -> ToolExecutionEvidence:
    """Record one tool execution in the ledger. Returns the evidence record."""
    started = started_at or _utc_now()
    completed = _utc_now()
    evidence = ToolExecutionEvidence(
        execution_id=str(uuid.uuid4()),
        stage_id=stage_id,
        task_id=task_id,
        agent_id=agent_id,
        tool_name=tool_name,
        provider=provider,
        model_or_version=model_or_version,
        started_at=started,
        completed_at=completed,
        status=status,
        success=success,
        error=(error or "")[:500],
        output_path=output_path,
        output_hash=_sha256_file(Path(output_path)) if output_path else None,
        artifact_type=artifact_type,
        validation_result=validation_result,
        retry_number=retry_number,
        provenance=dict(provenance or {}),
    )
    path = ledger_path(env)
    if path is not None:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            existing: list[dict[str, Any]] = []
            if path.is_file():
                try:
                    loaded = json.loads(path.read_text(encoding="utf-8"))
                    if isinstance(loaded, list):
                        existing = loaded
                    elif isinstance(loaded, dict) and isinstance(loaded.get("records"), list):
                        existing = loaded["records"]
                except (OSError, json.JSONDecodeError):
                    existing = []
            existing.append(evidence.to_dict())
            path.write_text(json.dumps({"records": existing}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        except OSError:
            pass
    return evidence


def load_ledger(env: Mapping[str, str] | None = None) -> list[dict[str, Any]]:
    path = ledger_path(env)
    if path is None or not path.is_file():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return []
    if isinstance(data, list):
        return data
    if isinstance(data, dict) and isinstance(data.get("records"), list):
        return data["records"]
    return []


def verify_evidence(evidence: Mapping[str, Any]) -> list[str]:
    """Verify one evidence record against actual file state. Returns errors."""
    errors: list[str] = []
    if not isinstance(evidence, Mapping):
        return ["evidence is not a mapping"]
    for key in ("execution_id", "agent_id", "tool_name", "started_at", "completed_at", "status"):
        if not evidence.get(key):
            errors.append(f"evidence missing required field: {key}")
    if evidence.get("success") is True:
        if evidence.get("status") not in ("success", "ok"):
            errors.append(f"success=True but status={evidence.get('status')!r}")
        if evidence.get("error"):
            errors.append("success=True but error is non-empty")
        output_path = str(evidence.get("output_path") or "")
        if not output_path:
            errors.append("success=True but output_path is empty")
        else:
            pth = Path(output_path)
            if not pth.is_file() or pth.stat().st_size == 0:
                errors.append(f"success=True but output missing/empty: {output_path}")
            else:
                expected_hash = evidence.get("output_hash")
                if not expected_hash:
                    errors.append(f"success=True but output_hash is missing: {output_path}")
                else:
                    actual_hash = _sha256_file(pth)
                    if expected_hash != actual_hash:
                        errors.append(f"output hash mismatch for {output_path}: ledger={expected_hash} actual={actual_hash}")
                artifact_type = str(evidence.get("artifact_type") or "")
                header = pth.read_bytes()[:12]
                if artifact_type == "video":
                    if not (header[:4] == b"\x00\x00\x00" or header[4:8] == b"ftyp" or header[:3] == b"\x1aE\xdf" or header[:4] == b"RIFF"):
                        errors.append(f"output is not a valid video file: {output_path}")
                elif artifact_type == "audio":
                    if header[:2] not in (b"\xff\xfb", b"\xff\xf3", b"\xff\xf2") and header[:3] != b"ID3" and header[:4] != b"RIFF":
                        errors.append(f"output is not a valid audio file: {output_path}")
                elif artifact_type == "image":
                    if header[:3] not in (b"\xff\xd8\xff", b"\x89PNG", b"GIF") and header[:4] != b"RIFF":
                        errors.append(f"output is not a valid image file: {output_path}")
        if not evidence.get("validation_result"):
            errors.append("validation_result is empty")
        elif evidence.get("validation_result") not in ("ok", "verified", "pass", "passed"):
            errors.append(f"invalid validation_result: {evidence.get('validation_result')!r}")
    else:
        if evidence.get("status") in ("success", "ok"):
            errors.append("success=False but status claims success")
        if not evidence.get("error"):
            errors.append("failure status has no error detail")
    return errors

def verify_ledger(env: Mapping[str, str] | None = None) -> dict[str, Any]:
    records = load_ledger(env)
    errors: list[str] = []
    for i, rec in enumerate(records):
        for e in verify_evidence(rec):
            errors.append(f"record[{i}]: {e}")
    return {"ok": not errors, "count": len(records), "errors": errors}


def evidence_for_tool(
    tool_name: str,
    *,
    agent_id: str | None = None,
    output_path: str | None = None,
    env: Mapping[str, str] | None = None,
) -> list[dict[str, Any]]:
    """Find ledger records matching a tool (and optionally agent/output)."""
    matches = []
    for rec in load_ledger(env):
        if rec.get("tool_name") != tool_name:
            continue
        if agent_id and rec.get("agent_id") != agent_id:
            continue
        if output_path and rec.get("output_path") != output_path:
            continue
        matches.append(rec)
    return matches
