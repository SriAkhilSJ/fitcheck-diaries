"""Tool-calling loop over text-only CLI brains (Copilot CLI / OpenCode CLI).

Reliable two-phase protocol (no native function calling needed):
  1. TOOL PLANNER call — minimal system prompt: "choose at most ONE tool".
     Reply JSON only: {"tool": "<name>", "args": {...}}  or  {"tool": null}
  2. If a tool was chosen: Python runs the agent-allowlisted tool
     (boss_agent.agent_tools.run_tool) and injects:
     "TOOL RESULTS (live connectors): {...}" into the agent's task.
  3. MAIN call — the agent's normal system prompt + skill packs + task + TOOL RESULTS
     → final agent output.
"""

from __future__ import annotations

import json
import re
from typing import Any

from .agent_tools import TOOL_DESCRIPTIONS, run_tool, tool_names_for
from .text_brain import BrainResult, TextBrain, TextBrainError

PLANNER_SYSTEM = """You are the tool router for a FitCheck agent. Read the task and choose AT MOST ONE tool
that gives live data needed to answer it accurately. If no tool is needed, return {{"tool": null}}.
Reply with ONLY one JSON object and nothing else:
{{"tool": "<tool name>", "args": {{ ... }}}}   or   {{"tool": null}}

Allowed tools for this agent: {allowed}
Tool descriptions:
{descriptions}"""


def extract_tool_call(text: str) -> dict[str, Any] | None:
    """Return {'tool','args'} if the text is a tool-call JSON, else None."""
    s = (text or "").strip()
    if not s:
        return None
    if s.startswith("```"):
        s = re.sub(r"^```[a-zA-Z]*\s*", "", s)
        s = re.sub(r"\s*```$", "", s).strip()
    start = s.find("{")
    end = s.rfind("}")
    if start == -1 or end <= start:
        return None
    try:
        obj = json.loads(s[start : end + 1])
    except json.JSONDecodeError:
        return None
    if not isinstance(obj, dict) or "tool" not in obj:
        return None
    tool = obj.get("tool")
    if tool is None:
        return {"tool": None, "args": {}}
    if isinstance(tool, str) and set(obj.keys()) <= {"tool", "args", "thought"}:
        args = obj.get("args") if isinstance(obj.get("args"), dict) else {}
        return {"tool": tool.strip(), "args": args}
    return None


def _planner_messages(agent_id: str, messages: list[dict[str, Any]], allowed: list[str]) -> list[dict[str, Any]]:
    descriptions = "\n".join(f"- {name}: {TOOL_DESCRIPTIONS.get(name, '')}" for name in allowed)
    system = PLANNER_SYSTEM.format(allowed=", ".join(allowed), descriptions=descriptions)
    task_text = ""
    for msg in reversed(messages):
        if msg.get("role") == "user":
            task_text = str(msg.get("content", ""))
            break
    if not task_text:
        task_text = str(messages[-1].get("content", "")) if messages else ""
    return [{"role": "system", "content": system}, {"role": "user", "content": task_text[:4000]}]


def _append_tool_results(messages: list[dict[str, Any]], tool_name: str, outcome: dict[str, Any]) -> list[dict[str, Any]]:
    msgs = [dict(m) for m in messages]
    block = (
        "## TOOL RESULTS (live connectors — use these; never contradict or invent)\n"
        f"Tool `{tool_name}` returned:\n```json\n{json.dumps(outcome, ensure_ascii=False)[:5000]}\n```\n"
        "If the tool failed, say the data is UNKNOWN instead of guessing."
    )
    for idx in range(len(msgs) - 1, -1, -1):
        if msgs[idx].get("role") == "user":
            msgs[idx] = {"role": "user", "content": str(msgs[idx].get("content", "")).rstrip() + "\n\n" + block}
            break
    else:
        msgs.append({"role": "user", "content": block})
    return msgs


def run_with_tools(
    agent_id: str,
    messages: list[dict[str, Any]],
    *,
    brain: TextBrain | None = None,
    max_tokens: int = 2048,
    temperature: float = 0.4,
    approvals: set[str] | list[str] | tuple[str, ...] | None = None,
    env: dict[str, str] | None = None,
    stage_id: str = "",
    task_id: str = "",
) -> tuple[BrainResult, list[dict[str, Any]]]:
    """Plan one tool (if useful), execute it, then run the agent's main call."""
    brain = brain or TextBrain.for_agent(agent_id, env)
    allowed = tool_names_for(agent_id)
    if not allowed:
        return brain.chat(messages, max_tokens=max_tokens, temperature=temperature), []

    trace: list[dict[str, Any]] = []
    total_latency = 0.0
    msgs = [dict(m) for m in messages]

    try:
        plan_res = brain.chat(_planner_messages(agent_id, messages, allowed), max_tokens=500, temperature=0.0)
        total_latency += plan_res.latency_s
        call = extract_tool_call(plan_res.content)
    except TextBrainError:
        call = None

    if call and call.get("tool"):
        outcome = run_tool(agent_id, call["tool"], call.get("args") or {}, approvals=approvals, env=env,
                           stage_id=stage_id, task_id=task_id)
        trace.append(
            {
                "step": 1,
                "tool": call["tool"],
                "args": call.get("args") or {},
                "ok": bool(outcome.get("ok")),
                "error": str(outcome.get("error", ""))[:200],
            }
        )
        msgs = _append_tool_results(msgs, call["tool"], outcome)

    result = brain.chat(msgs, max_tokens=max_tokens, temperature=temperature)
    total_latency += result.latency_s
    result.latency_s = round(total_latency, 3)
    return result, trace
