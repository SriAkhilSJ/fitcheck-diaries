"""Execution helpers for the FitCheck end-to-end Reel qualification run.

Draft-only: text generation + read-only runtime tools. No publish, DM, spend,
account change, affiliate-link creation or owner-gate change.
"""
from __future__ import annotations

import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

BOSS = Path(r"C:\Users\Administrator\Downloads\Affiliate-Marketting\boss-agent")
OUT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BOSS))

from boss_agent.agent_specs import get_agent  # noqa: E402
from boss_agent.env import load_env  # noqa: E402
from boss_agent.output_validation import validate_agent_output  # noqa: E402
from boss_agent.skills import SkillError, skill_names, with_skills  # noqa: E402
from boss_agent.text_brain import TextBrain, TextBrainError  # noqa: E402
from boss_agent.agent_tools import run_tool  # noqa: E402
from boss_agent.legacy_guard import require_legacy_draft_only  # noqa: E402

require_legacy_draft_only("reel-e2e-20261224T1627Z/_pipeline/common.py")


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _json_safe(value: Any, limit: int = 9000) -> str:
    text = json.dumps(value, ensure_ascii=False, indent=2)
    return text if len(text) <= limit else text[:limit] + "\n... [truncated by orchestrator]"


def call_agent(
    agent_id: str,
    label: str,
    task: str,
    *,
    context_text: str = "",
    prefetch_tools: list[tuple[str, dict[str, Any]]] | None = None,
    max_tokens: int = 3200,
    temperature: float = 0.35,
    retry_on_validation: bool = True,
) -> dict[str, Any]:
    env = load_env()
    env.setdefault("FITCHECK_RUN_DIR", str(OUT))
    require_legacy_draft_only("reel-e2e-20261224T1627Z/_pipeline/common.py", env=env)
    forced_chain = ""
    if env.get("QUAL_FORCE_COPILOT", os.environ.get("QUAL_FORCE_COPILOT", "1")) == "1":
        forced_chain = "copilot,opencode"
        env["TEXT_PROVIDERS"] = forced_chain
    spec = get_agent(agent_id)
    started = time.monotonic()
    record: dict[str, Any] = {
        "provider_chain_override": forced_chain or "runtime-default",
        "agent_id": agent_id,
        "agent_name": spec.name,
        "label": label,
        "started_at": now_iso(),
        "skills_loaded": skill_names(agent_id),
        "tool_calls": [],
        "status": "STARTED",
    }
    try:
        system_prompt = with_skills(agent_id, spec.system_prompt(), env=env)
    except SkillError as exc:
        record.update({"status": "SKILL_ERROR", "error": str(exc), "finished_at": now_iso()})
        _append_log(record)
        return record

    record["system_prompt_chars"] = len(system_prompt)

    tool_blocks: list[str] = []
    for item in prefetch_tools or []:
        tool_name, args = item[0], item[1]
        result_limit = int(item[2]) if len(item) > 2 else 7000
        outcome = run_tool(agent_id, tool_name, args, env=env)
        entry = {
            "tool": tool_name,
            "args": args,
            "ok": bool(outcome.get("ok")),
            "error": str(outcome.get("error", ""))[:300],
        }
        record["tool_calls"].append(entry)
        if outcome.get("ok"):
            # Keep full result for small outputs; truncate huge research payloads.
            result = outcome.get("result")
            raw = _json_safe(result, result_limit)
            tool_blocks.append(f"### RUNTIME TOOL `{tool_name}` (ok=true; live result)\n```json\n{raw}\n```")
        else:
            tool_blocks.append(
                f"### RUNTIME TOOL `{tool_name}` FAILED (ok=false)\nError: {entry['error']}\n"
                "Do not claim this tool succeeded; mark missing data UNKNOWN/BLOCKED."
            )

    user_content = task.strip()
    if context_text.strip():
        user_content += "\n\n## SHARED WORKFLOW CONTEXT\n" + context_text.strip()
    if tool_blocks:
        user_content += "\n\n## LIVE TOOL RESULTS (runtime; use these facts; never contradict or invent)\n" + "\n\n".join(tool_blocks)
    user_content += (
        "\n\nReturn only the requested deliverable/format. This is a DRAFT for owner review: "
        "do not claim anything was published, sent, spent, verified by you, or approved."
    )

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_content},
    ]
    brain = TextBrain.for_agent(agent_id, env)

    def _run(msgs: list[dict[str, str]]) -> tuple[Any, list[dict[str, Any]]]:
        res = brain.chat(msgs, max_tokens=max_tokens, temperature=temperature)
        return res, []

    try:
        result, _ = _run(messages)
    except TextBrainError as exc:
        record.update({
            "status": "PROVIDER_ERROR",
            "error": str(exc)[:800],
            "finished_at": now_iso(),
            "latency_s": round(time.monotonic() - started, 2),
        })
        _append_log(record)
        return record

    output = (result.content or "").strip()
    validation_errors = validate_agent_output(agent_id, output)
    attempts = [
        {
            "attempt": 1,
            "provider": result.provider,
            "model": result.model,
            "latency_s": result.latency_s,
            "content_chars": len(output),
            "validation_errors": validation_errors,
            "fallback_errors": result.fallback_errors,
        }
    ]

    if validation_errors and retry_on_validation:
        retry_user = (
            user_content
            + "\n\n## CORRECTION REQUIRED\nYour previous output failed automated guardrail checks:\n- "
            + "\n- ".join(validation_errors)
            + "\nReturn a corrected complete deliverable. Remove or fix the flagged issue without losing required facts."
        )
        retry_messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": retry_user},
        ]
        try:
            res2 = brain.chat(retry_messages, max_tokens=max_tokens, temperature=temperature)
            out2 = (res2.content or "").strip()
            errs2 = validate_agent_output(agent_id, out2)
            attempts.append({
                "attempt": 2,
                "provider": res2.provider,
                "model": res2.model,
                "latency_s": res2.latency_s,
                "content_chars": len(out2),
                "validation_errors": errs2,
                "fallback_errors": res2.fallback_errors,
            })
            if out2 and (not errs2 or len(out2) >= 100):
                output = out2
                validation_errors = errs2
                result = res2
        except TextBrainError as exc:
            attempts.append({"attempt": 2, "provider_error": str(exc)[:400]})

    out_path = OUT / "agent_outputs" / f"{label}.md"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    header = [
        f"<!-- agent_id={agent_id} label={label} generated_at={now_iso()} provider={result.provider} model={result.model} latency_s={result.latency_s} -->",
        f"<!-- skills_loaded={','.join(skill_names(agent_id))} -->",
        f"<!-- tool_calls={json.dumps(record['tool_calls'], ensure_ascii=False)} -->",
        f"<!-- guardrail_errors={json.dumps(validation_errors, ensure_ascii=False)} -->",
        "",
    ]
    out_path.write_text("\n".join(header) + output + "\n", encoding="utf-8")

    record.update({
        "status": "OK" if not validation_errors else "OK_WITH_GUARDRAIL_WARNINGS",
        "provider": result.provider,
        "model": result.model,
        "latency_s": result.latency_s,
        "total_latency_s": round(time.monotonic() - started, 2),
        "output_file": str(out_path.relative_to(OUT)),
        "content_chars": len(output),
        "validation_errors": validation_errors,
        "attempts": attempts,
        "prefetch_tool_count": len(prefetch_tools or []),
        "finished_at": now_iso(),
    })
    _append_log(record)
    return {**record, "content": output}


def _append_log(record: dict[str, Any]) -> None:
    log_path = OUT / "workflow_logs" / "handoff_records.jsonl"
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with log_path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=False) + "\n")


def raw_content(label: str) -> str:
    path = OUT / "agent_outputs" / f"{label}.md"
    lines = path.read_text(encoding="utf-8").splitlines()
    body = [ln for ln in lines if not ln.startswith("<!--")]
    return "\n".join(body).strip()
