"""Structured tool-execution ledger with provenance.

This is the trust boundary between agent text and actual tool execution. Evidence is
written by the execution layer (`run_tool`), not by agents, so an agent cannot
fabricate success by writing arbitrary JSON. Evidence records are append-only
and correlated to actual output files by hash, run_id, stage_id, and task_id.
"""
from __future__ import annotations

import hashlib
import hmac
import json
import os
import uuid
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping

ROOT = Path(__file__).resolve().parents[1]


class LedgerError(RuntimeError):
    """Raised when the tool evidence ledger is missing, disabled, or corrupted."""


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


def _ledger_secret(env: Mapping[str, str] | None = None) -> str:
    values = env or {}
    return str(
        values.get("FITCHECK_LEDGER_SECRET")
        or os.environ.get("FITCHECK_LEDGER_SECRET")
        or ""
    ).strip()


def _compute_record_sig(record: Mapping[str, Any], secret: str) -> str:
    canonical = {k: v for k, v in record.items() if k != "integrity_sig"}
    payload = json.dumps(canonical, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    return hmac.new(secret.encode("utf-8"), payload, hashlib.sha256).hexdigest()


def current_run_id(env: Mapping[str, str] | None = None) -> str:
    values = dict(env or {})
    explicit = str(values.get("FITCHECK_RUN_ID") or os.environ.get("FITCHECK_RUN_ID") or "").strip()
    if explicit:
        return explicit
    run_dir = str(values.get("FITCHECK_RUN_DIR") or os.environ.get("FITCHECK_RUN_DIR") or "").strip()
    if run_dir:
        return Path(run_dir).name
    return ""


def ledger_path(env: Mapping[str, str] | None = None) -> Path | None:
    """Resolve the ledger file path from env or run context. None = no ledger."""
    values = dict(env or {})
    raw = values.get("FITCHECK_TOOL_LEDGER") or os.environ.get("FITCHECK_TOOL_LEDGER")
    if raw is not None and str(raw).strip().lower() in {"none", "off", "disabled", "false", "0"}:
        return None
    if not raw:
        run_dir = values.get("FITCHECK_RUN_DIR") or os.environ.get("FITCHECK_RUN_DIR")
        if run_dir:
            raw = str(Path(run_dir) / "tool_evidence_ledger.json")
    if not raw:
        return None
    p = Path(str(raw))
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
    validation_result: str = ""  # "ok" | "verified" | "missing" | "invalid" | "unverified" | "blocked"
    retry_number: int = 0
    provenance: dict[str, Any] = field(default_factory=dict)
    run_id: str = ""
    integrity_sig: str = ""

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
    run_id: str | None = None,
    env: Mapping[str, str] | None = None,
    allow_missing_ledger: bool = False,
) -> ToolExecutionEvidence:
    """Record one tool execution in the ledger. Returns the evidence record.

    Fail-closed behavior:
      * If ``ledger_path(env)`` is None and ``allow_missing_ledger`` is False,
        raises ``LedgerError`` when ``FITCHECK_REQUIRE_LEDGER`` is enabled.
      * If an existing ledger file is corrupted/unreadable JSON, raises ``LedgerError``
        instead of silently wiping history.
      * Signs the record with HMAC-SHA256 when ``FITCHECK_LEDGER_SECRET`` is set.
    """
    values = env or {}
    started = started_at or _utc_now()
    completed = _utc_now()
    resolved_run_id = run_id if run_id is not None else current_run_id(env)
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
        run_id=resolved_run_id,
    )
    secret = _ledger_secret(env)
    if secret:
        evidence.integrity_sig = _compute_record_sig(evidence.to_dict(), secret)

    path = ledger_path(env)
    require_flag = str(
        values.get("FITCHECK_REQUIRE_LEDGER")
        or os.environ.get("FITCHECK_REQUIRE_LEDGER")
        or ""
    ).strip().lower() in {"1", "true", "yes", "on"}
    if path is None:
        if require_flag and not allow_missing_ledger:
            raise LedgerError(
                f"mandatory tool evidence ledger is not configured for tool '{tool_name}'"
            )
        return evidence

    path.parent.mkdir(parents=True, exist_ok=True)
    existing: list[dict[str, Any]] = []
    if path.is_file():
        try:
            loaded = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise LedgerError(f"tool evidence ledger is corrupted or unreadable: {path}: {exc}") from exc
        if isinstance(loaded, list):
            existing = loaded
        elif isinstance(loaded, dict) and isinstance(loaded.get("records"), list):
            existing = loaded["records"]
        else:
            raise LedgerError(f"tool evidence ledger has invalid schema: {path}")
    existing.append(evidence.to_dict())
    path.write_text(json.dumps({"records": existing}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return evidence


def load_ledger(env: Mapping[str, str] | None = None, *, strict: bool = False) -> list[dict[str, Any]]:
    path = ledger_path(env)
    if path is None:
        if strict:
            raise LedgerError("tool evidence ledger is not configured")
        return []
    if not path.is_file():
        if strict:
            raise LedgerError(f"tool evidence ledger file missing: {path}")
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        if strict:
            raise LedgerError(f"tool evidence ledger corrupted: {path}: {exc}") from exc
        return []
    if isinstance(data, list):
        return data
    if isinstance(data, dict) and isinstance(data.get("records"), list):
        return data["records"]
    if strict:
        raise LedgerError(f"tool evidence ledger has invalid schema: {path}")
    return []


def verify_evidence(
    evidence: Mapping[str, Any],
    *,
    env: Mapping[str, str] | None = None,
    require_output_file: bool = True,
) -> list[str]:
    """Verify one evidence record against actual file state and optional HMAC."""
    errors: list[str] = []
    if not isinstance(evidence, Mapping):
        return ["evidence is not a mapping"]
    for key in ("execution_id", "agent_id", "tool_name", "started_at", "completed_at", "status"):
        if not evidence.get(key):
            errors.append(f"evidence missing required field: {key}")

    secret = _ledger_secret(env)
    if secret:
        sig = str(evidence.get("integrity_sig") or "")
        if not sig:
            errors.append("evidence missing required HMAC integrity_sig")
        else:
            expected = _compute_record_sig(evidence, secret)
            if not hmac.compare_digest(expected, sig):
                errors.append("evidence integrity_sig mismatch (possible forged/tampered record)")

    if evidence.get("success") is True:
        if evidence.get("status") not in ("success", "ok"):
            errors.append(f"success=True but status={evidence.get('status')!r}")
        if evidence.get("error"):
            errors.append("success=True but error is non-empty")
        is_policy_check = str(evidence.get("tool_name") or "").startswith("external_action:")
        if require_output_file and not is_policy_check:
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
    try:
        records = load_ledger(env, strict=True)
    except LedgerError as exc:
        return {"ok": False, "count": 0, "errors": [str(exc)]}
    errors: list[str] = []
    seen_ids: set[str] = set()
    for i, rec in enumerate(records):
        exec_id = str(rec.get("execution_id") or "")
        if exec_id:
            if exec_id in seen_ids:
                errors.append(f"record[{i}]: duplicate execution_id: {exec_id}")
            seen_ids.add(exec_id)
        for e in verify_evidence(rec, env=env):
            errors.append(f"record[{i}]: {e}")
    return {"ok": not errors, "count": len(records), "errors": errors}


def evidence_for_tool(
    tool_name: str,
    *,
    agent_id: str | None = None,
    output_path: str | None = None,
    stage_id: str | None = None,
    task_id: str | None = None,
    run_id: str | None = None,
    env: Mapping[str, str] | None = None,
) -> list[dict[str, Any]]:
    """Find ledger records matching a tool (and optional correlation filters)."""
    matches = []
    for rec in load_ledger(env):
        if rec.get("tool_name") != tool_name:
            continue
        if agent_id and rec.get("agent_id") != agent_id:
            continue
        if output_path and str(rec.get("output_path") or "") != str(output_path):
            continue
        if stage_id and rec.get("stage_id") and rec.get("stage_id") != stage_id:
            continue
        if task_id and rec.get("task_id") and rec.get("task_id") != task_id:
            continue
        if run_id and rec.get("run_id") and rec.get("run_id") != run_id:
            continue
        matches.append(rec)
    return matches
