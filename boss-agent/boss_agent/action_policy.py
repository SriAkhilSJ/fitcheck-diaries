"""Central execution-layer policy for external side effects (RB-5).

All irreversible or external actions (publish, DM, comment, link activation,
merchant outreach, spend, live config change, branch merge, media upload,
delegated external tools, retries, legacy adapters) must pass through
``require_external_action`` immediately before executing.

Text-pattern detection is NOT an enforcement mechanism. Approval must be:
  * owner-granted (``granted_by == "owner"``)
  * action-scoped (matches the exact action)
  * target-scoped (matches the exact target identifier)
  * time-bounded (non-expired)
  * non-forgeable by agents (HMAC-SHA256 signed with the owner secret)
"""
from __future__ import annotations

import hashlib
import hmac
import json
import os
import tempfile
import threading
import time
import uuid
from contextlib import contextmanager
from dataclasses import asdict, dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Iterator, Mapping

ROOT = Path(__file__).resolve().parents[1]
_STORE_LOCK = threading.Lock()


@contextmanager
def _cross_process_lock(store: Path, timeout_s: float = 10.0) -> Iterator[None]:
    """Serialize approval-store access across threads and OS processes."""
    store.parent.mkdir(parents=True, exist_ok=True)
    lock_path = store.with_name(store.name + ".lock")
    with _STORE_LOCK:
        fh = open(lock_path, "a+b")
        locked = False
        try:
            deadline = time.monotonic() + timeout_s
            while True:
                try:
                    if os.name == "nt":
                        import msvcrt

                        fh.seek(0)
                        msvcrt.locking(fh.fileno(), msvcrt.LK_NBLCK, 1)
                    else:
                        import fcntl

                        fcntl.flock(fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
                    locked = True
                    break
                except OSError as exc:
                    if time.monotonic() >= deadline:
                        raise ExternalActionDenied(
                            f"timed out acquiring approval store lock: {lock_path}: {exc}"
                        ) from exc
                    time.sleep(0.01)
            yield
        finally:
            if locked:
                try:
                    if os.name == "nt":
                        import msvcrt

                        fh.seek(0)
                        msvcrt.locking(fh.fileno(), msvcrt.LK_UNLCK, 1)
                    else:
                        import fcntl

                        fcntl.flock(fh.fileno(), fcntl.LOCK_UN)
                except OSError:
                    pass
            fh.close()


def _atomic_write_json(store: Path, payload: Mapping[str, Any]) -> None:
    """Write JSON atomically using a unique sibling tempfile + fsync + os.replace."""
    store.parent.mkdir(parents=True, exist_ok=True)
    data = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    tmp_path: str | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=store.parent,
            prefix=f".{store.name}.",
            suffix=".tmp",
            delete=False,
        ) as tf:
            tmp_path = tf.name
            tf.write(data)
            tf.flush()
            os.fsync(tf.fileno())
        os.replace(tmp_path, store)
        tmp_path = None
    finally:
        if tmp_path is not None:
            try:
                os.unlink(tmp_path)
            except OSError:
                pass


def load_approval_token_file(path: str | Path | None) -> dict[str, Any] | None:
    """Load an owner approval token JSON file for CLI enforcement."""
    if not path:
        return None
    p = Path(path)
    if not p.is_file():
        raise ExternalActionDenied(f"approval token file not found: {p}")
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ExternalActionDenied(f"approval token file invalid JSON: {p}: {exc}") from exc
    if not isinstance(data, dict):
        raise ExternalActionDenied(f"approval token file must contain a JSON object: {p}")
    return data

EXTERNAL_ACTIONS: frozenset[str] = frozenset({
    "publish",
    "dm_send",
    "comment_post",
    "link_activate",
    "merchant_outreach",
    "spend",
    "live_config_change",
    "branch_merge",
    "media_upload",
    "delegated_external_tool",
    "retry_external_action",
    "legacy_adapter_action",
})

# Legacy gate-name -> canonical action mapping
GATE_TO_ACTION: dict[str, str] = {
    "external_publish": "publish",
    "media_generation": "media_upload",
    "dm_send": "dm_send",
    "comment_post": "comment_post",
    "link_activate": "link_activate",
    "merchant_outreach": "merchant_outreach",
    "spend": "spend",
    "live_config_change": "live_config_change",
    "branch_merge": "branch_merge",
}


class ExternalActionDenied(PermissionError):
    """Raised when an external side effect lacks valid owner approval."""


def _utc_now() -> datetime:
    return datetime.now(timezone.utc)


def _parse_iso(ts: str) -> datetime | None:
    if not ts:
        return None
    try:
        dt = datetime.fromisoformat(ts.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt
    except ValueError:
        return None


def _owner_secret(env: Mapping[str, str] | None = None) -> str:
    values = env or {}
    return str(
        values.get("FITCHECK_OWNER_APPROVAL_SECRET")
        or os.environ.get("FITCHECK_OWNER_APPROVAL_SECRET")
        or ""
    ).strip()


def approval_store_path(env: Mapping[str, str] | None = None) -> Path | None:
    values = env or {}
    raw = str(
        values.get("FITCHECK_APPROVAL_STORE")
        or os.environ.get("FITCHECK_APPROVAL_STORE")
        or ""
    ).strip()
    if not raw:
        run_dir = str(
            values.get("FITCHECK_RUN_DIR")
            or os.environ.get("FITCHECK_RUN_DIR")
            or ""
        ).strip()
        if run_dir:
            raw = str(Path(run_dir) / "owner_approvals.json")
    if not raw:
        return None
    p = Path(raw)
    if not p.is_absolute():
        p = ROOT / p
    return p


@dataclass(frozen=True)
class ApprovalToken:
    token_id: str
    action: str
    target: str
    granted_by: str
    granted_at: str
    expires_at: str
    signature: str
    revoked: bool = False

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _canonical_payload(
    *,
    token_id: str,
    action: str,
    target: str,
    granted_by: str,
    granted_at: str,
    expires_at: str,
) -> bytes:
    msg = f"{token_id}|{action}|{target}|{granted_by}|{granted_at}|{expires_at}"
    return msg.encode("utf-8")


def _sign(payload: bytes, secret: str) -> str:
    return hmac.new(secret.encode("utf-8"), payload, hashlib.sha256).hexdigest()


def issue_owner_approval(
    action: str,
    target: str,
    *,
    ttl_seconds: int = 900,
    env: Mapping[str, str] | None = None,
    secret: str | None = None,
    persist: bool = False,
) -> ApprovalToken:
    """Issue a signed, action-scoped, target-scoped owner approval token.

    Requires an explicit owner approval secret (never hardcoded).
    """
    if action not in EXTERNAL_ACTIONS:
        raise ValueError(f"unknown external action: {action!r}")
    target = str(target or "").strip()
    if not target:
        raise ValueError("approval target must be non-empty")
    sec = (secret if secret is not None else _owner_secret(env)).strip()
    if not sec:
        raise ExternalActionDenied(
            "owner approval secret (FITCHECK_OWNER_APPROVAL_SECRET) is not configured"
        )
    now = _utc_now()
    token_id = str(uuid.uuid4())
    granted_at = now.isoformat(timespec="seconds")
    expires_at = (now + timedelta(seconds=max(1, ttl_seconds))).isoformat(timespec="seconds")
    payload = _canonical_payload(
        token_id=token_id,
        action=action,
        target=target,
        granted_by="owner",
        granted_at=granted_at,
        expires_at=expires_at,
    )
    tok = ApprovalToken(
        token_id=token_id,
        action=action,
        target=target,
        granted_by="owner",
        granted_at=granted_at,
        expires_at=expires_at,
        signature=_sign(payload, sec),
        revoked=False,
    )
    if persist:
        store = approval_store_path(env)
        if store is None:
            raise ExternalActionDenied("no approval store configured to persist token")
        with _cross_process_lock(store):
            records: list[dict[str, Any]] = []
            if store.is_file():
                try:
                    loaded = json.loads(store.read_text(encoding="utf-8"))
                except (OSError, json.JSONDecodeError) as exc:
                    raise ExternalActionDenied(f"approval store corrupted: {exc}") from exc
                if not isinstance(loaded, dict) or not isinstance(loaded.get("approvals"), list):
                    raise ExternalActionDenied("approval store has invalid schema")
                records = loaded["approvals"]
            records.append(tok.to_dict())
            _atomic_write_json(store, {"approvals": records})
    return tok


def revoke_owner_approval(
    token_id: str,
    *,
    env: Mapping[str, str] | None = None,
    reason: str = "revoked by owner",
) -> None:
    """Atomically revoke an approval token in the authoritative approval store."""
    tid = str(token_id or "").strip()
    if not tid:
        raise ValueError("token_id must be non-empty")
    store = approval_store_path(env)
    if store is None:
        raise ExternalActionDenied("no approval store configured for revocation")
    with _cross_process_lock(store):
        records: list[dict[str, Any]] = []
        if store.is_file():
            try:
                loaded = json.loads(store.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError) as exc:
                raise ExternalActionDenied(f"approval store corrupted: {exc}") from exc
            if not isinstance(loaded, dict) or not isinstance(loaded.get("approvals"), list):
                raise ExternalActionDenied("approval store has invalid schema")
            records = loaded["approvals"]
        found = False
        now_iso = _utc_now().isoformat(timespec="seconds")
        for row in records:
            if isinstance(row, dict) and str(row.get("token_id") or "") == tid:
                row["revoked"] = True
                row["revoked_at"] = now_iso
                row["revoked_reason"] = reason
                found = True
        if not found:
            records.append({
                "token_id": tid,
                "revoked": True,
                "revoked_at": now_iso,
                "revoked_reason": reason,
            })
        _atomic_write_json(store, {"approvals": records})


def _load_revoked_ids(env: Mapping[str, str] | None = None) -> set[str]:
    store = approval_store_path(env)
    if store is None or not store.is_file():
        return set()
    with _cross_process_lock(store):
        try:
            loaded = json.loads(store.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise ExternalActionDenied(f"approval store corrupted or unreadable (fail closed): {exc}") from exc
    if not isinstance(loaded, dict) or not isinstance(loaded.get("approvals"), list):
        raise ExternalActionDenied("approval store has invalid schema (fail closed)")
    revoked: set[str] = set()
    for row in loaded["approvals"]:
        if isinstance(row, dict) and row.get("revoked") is True and row.get("token_id"):
            revoked.add(str(row["token_id"]))
    return revoked


def verify_approval_token(
    token: ApprovalToken | Mapping[str, Any] | None,
    *,
    action: str,
    target: str,
    env: Mapping[str, str] | None = None,
    now: datetime | None = None,
) -> list[str]:
    """Verify an approval token strictly. Returns list of error strings (empty = valid)."""
    if token is None:
        return [f"missing owner approval token for action={action!r} target={target!r}"]
    if isinstance(token, ApprovalToken):
        data = token.to_dict()
    elif isinstance(token, Mapping):
        data = dict(token)
    else:
        return [f"invalid approval token type: {type(token).__name__} (bare booleans/strings are rejected)"]

    secret = _owner_secret(env)
    if not secret:
        return ["FITCHECK_OWNER_APPROVAL_SECRET is not configured; cannot verify owner approval"]

    for field_name in ("token_id", "action", "target", "granted_by", "granted_at", "expires_at", "signature"):
        if not data.get(field_name):
            return [f"approval token missing required field: {field_name}"]

    if str(data["granted_by"]) != "owner":
        return [f"approval must be granted_by='owner', got {data['granted_by']!r}"]
    if data.get("revoked") is True:
        return ["approval token has been revoked"]
    try:
        revoked_ids = _load_revoked_ids(env)
    except ExternalActionDenied as exc:
        return [str(exc)]
    if str(data["token_id"]) in revoked_ids:
        return ["approval token has been revoked in approval store"]
    if str(data["action"]) != action:
        return [f"approval action mismatch: token={data['action']!r} requested={action!r}"]
    if str(data["target"]) != str(target).strip():
        return [f"approval target mismatch: token={data['target']!r} requested={target!r}"]

    expires = _parse_iso(str(data["expires_at"]))
    if expires is None:
        return [f"approval token has invalid expires_at: {data['expires_at']!r}"]
    check_now = now or _utc_now()
    if check_now >= expires:
        return [f"approval token expired at {data['expires_at']}"]

    payload = _canonical_payload(
        token_id=str(data["token_id"]),
        action=str(data["action"]),
        target=str(data["target"]),
        granted_by=str(data["granted_by"]),
        granted_at=str(data["granted_at"]),
        expires_at=str(data["expires_at"]),
    )
    expected_sig = _sign(payload, secret)
    if not hmac.compare_digest(expected_sig, str(data["signature"])):
        return ["approval token signature invalid (possible forgery)"]
    return []


def check_external_action(
    action: str,
    target: str,
    *,
    agent_id: str = "system",
    approval_token: ApprovalToken | Mapping[str, Any] | None = None,
    env: Mapping[str, str] | None = None,
    stage_id: str = "",
    task_id: str = "",
    is_retry: bool = False,
    delegated_from: str = "",
    is_legacy: bool = False,
) -> dict[str, Any]:
    """Evaluate external action policy and record the decision in the ledger."""
    from .tool_evidence import record_execution

    if action not in EXTERNAL_ACTIONS:
        errors = [f"unknown external action: {action!r}"]
    else:
        errors = verify_approval_token(approval_token, action=action, target=target, env=env)

    allowed = not errors
    provenance = {
        "policy": "action_policy.check_external_action",
        "action": action,
        "target": str(target),
        "is_retry": bool(is_retry),
        "delegated_from": delegated_from,
        "is_legacy": bool(is_legacy),
        "token_id": (
            approval_token.token_id
            if isinstance(approval_token, ApprovalToken)
            else (approval_token.get("token_id") if isinstance(approval_token, Mapping) else "")
        ),
    }
    record_execution(
        stage_id=stage_id,
        task_id=task_id,
        agent_id=agent_id,
        tool_name=f"external_action:{action}",
        provider="action_policy",
        status="success" if allowed else "blocked",
        success=allowed,
        error="" if allowed else "; ".join(errors)[:500],
        validation_result="verified" if allowed else "blocked",
        provenance=provenance,
        env=env,
        allow_missing_ledger=True,
    )
    return {
        "allowed": allowed,
        "action": action,
        "target": str(target),
        "errors": errors,
    }


def require_external_action(
    action: str,
    target: str,
    *,
    agent_id: str = "system",
    approval_token: ApprovalToken | Mapping[str, Any] | None = None,
    env: Mapping[str, str] | None = None,
    stage_id: str = "",
    task_id: str = "",
    is_retry: bool = False,
    delegated_from: str = "",
    is_legacy: bool = False,
) -> dict[str, Any]:
    """Fail-closed guard: raises ExternalActionDenied if action is not approved."""
    decision = check_external_action(
        action,
        target,
        agent_id=agent_id,
        approval_token=approval_token,
        env=env,
        stage_id=stage_id,
        task_id=task_id,
        is_retry=is_retry,
        delegated_from=delegated_from,
        is_legacy=is_legacy,
    )
    if not decision["allowed"]:
        raise ExternalActionDenied(
            f"external action '{action}' on target '{target}' denied: "
            + "; ".join(decision["errors"])
        )
    return decision
