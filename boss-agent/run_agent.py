#!/usr/bin/env python
"""Run one FitCheck agent via the text brain (Copilot CLI -> OpenCode CLI -> Velona) on a task and save the draft.

Examples:
    python run_agent.py --list
    python run_agent.py --agent hook_writer --task "Day 2: 3 budget college outfits" --context runs/week-1-.../days/day-02.md
    python run_agent.py --agent compliance_checker --task "Review draft" --context draft.md --max-tokens 2000

Text generation only: this script never publishes, sends, or spends. Output is
a DRAFT for the human owner and is saved under runs/agents/.
"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from boss_agent.agent_specs import AGENTS, get_agent  # noqa: E402
from boss_agent.agent_tools import inject_tools  # noqa: E402
from boss_agent.env import load_env  # noqa: E402
from boss_agent.skills import SkillError, skill_names, with_skills  # noqa: E402
from boss_agent.text_brain import TextBrain, TextBrainError  # noqa: E402
from boss_agent.tool_loop import run_with_tools  # noqa: E402
from boss_agent.velona import log_usage  # noqa: E402

MAX_CONTEXT_CHARS = 16000


def _read_context(paths: list[str]) -> str:
    blocks: list[str] = []
    used = 0
    for raw in paths:
        path = Path(raw)
        if not path.exists():
            blocks.append(f"### Context file NOT FOUND: {path}")
            continue
        text = path.read_text(encoding="utf-8-sig", errors="replace")
        remaining = MAX_CONTEXT_CHARS - used
        if remaining <= 0:
            blocks.append(f"### Context file skipped (limit reached): {path.name}")
            continue
        clipped = text[:remaining]
        used += len(clipped)
        blocks.append(f"### Context: {path.name}\n{clipped}")
    return "\n\n".join(blocks)


def _utf8_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def main(argv: list[str] | None = None) -> int:
    _utf8_stdio()
    parser = argparse.ArgumentParser(description="Run one FitCheck agent via Velona")
    parser.add_argument("--list", action="store_true", help="list agents")
    parser.add_argument("--agent", help="agent id")
    parser.add_argument("--task", default="", help="task brief")
    parser.add_argument("--context", action="append", default=[], help="context file (repeatable)")
    parser.add_argument("--package-dir", default="", help="lookbook package dir for live asset inventory (optional)")
    parser.add_argument("--approve", action="append", default=[], help="approval gate to allow gated tools (repeatable)")
    parser.add_argument("--max-tokens", type=int, default=3000)
    parser.add_argument("--temperature", type=float, default=0.4)
    parser.add_argument("--dry-run", action="store_true", help="show the prompt without calling the model")
    parser.add_argument("--out", default=str(HERE / "runs" / "agents"))
    args = parser.parse_args(argv)

    if args.list:
        for spec in AGENTS:
            print(f"{spec.id:20} {spec.pod:11} {spec.autonomy:28} gate={spec.gate}")
        print(f"\n{len(AGENTS)} roles")
        return 0
    if not args.agent:
        parser.error("--agent is required (or use --list)")
    if not args.task and not args.context:
        parser.error("--task or --context is required")
    try:
        spec = get_agent(args.agent)
    except KeyError:
        print(f"Unknown agent: {args.agent}. Use --list.", file=sys.stderr)
        return 2

    env = load_env()
    try:
        system_prompt = with_skills(spec.id, spec.system_prompt(), env=env)
    except SkillError as exc:
        print(f"Skill load error for {spec.id}: {exc}", file=sys.stderr)
        return 2
    context = _read_context(args.context)
    user_content = args.task.strip() or "(see context files)"
    if context:
        user_content += "\n\n" + context
    user_content = inject_tools(spec.id, user_content, package_dir=args.package_dir or None)
    user_content += (
        "\n\nReturn only the output schema above. Mark unsupported facts as UNKNOWN. "
        "This output is a DRAFT for human approval; do not claim anything was published, sent or verified by you."
    )

    if args.dry_run:
        print("AGENT:", spec.id, "|", spec.name, "| skills:", ", ".join(skill_names(spec.id)) or "none")
        print("SYSTEM CHARS:", len(system_prompt), "| USER CHARS:", len(user_content))
        print("--- system prompt preview ---")
        print(system_prompt[:1200])
        print("--- user preview ---")
        print(user_content[:1200])
        return 0

    tool_trace: list[dict] = []
    try:
        brain = TextBrain.for_agent(spec.id, env)
        result, tool_trace = run_with_tools(
            spec.id,
            [{"role": "system", "content": system_prompt}, {"role": "user", "content": user_content}],
            brain=brain,
            max_tokens=args.max_tokens,
            temperature=args.temperature,
            approvals=set(args.approve),
            env=env,
        )
    except TextBrainError as exc:
        print(f"Text brain error: {exc}", file=sys.stderr)
        return 1
    for item in tool_trace:
        print(
            f"[tool {item['step']}] {item['tool']} args={item['args']} -> {'ok' if item['ok'] else 'ERR ' + item['error']}",
            file=sys.stderr,
        )

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{stamp}-{spec.id}.md"
    out_path.write_text(
        "\n".join(
            [
                f"# {spec.name} — DRAFT ({stamp})",
                "",
                f"- agent: `{spec.id}` · provider: `{result.provider}` · model: `{result.model}` · tokens: {result.usage.get('total_tokens')} · latency: {result.latency_s}s",
                f"- task: {args.task.strip() or '(context only)'}",
                f"- gate before use: `{spec.gate}` · autonomy: {spec.autonomy}",
                "- status: DRAFT — human must review. Nothing was published, sent or spent.",
                "",
                "---",
                "",
                result.content.strip(),
                "",
            ]
        ),
        encoding="utf-8",
    )
    log_usage(HERE / "state" / "usage.jsonl", agent=spec.id, task=args.task or "(context only)", result=result)
    print(result.content)
    print(f"\n[saved draft: {out_path}]", file=sys.stderr)
    print(f"[provider: {result.provider} · model: {result.model} · tokens: {result.usage.get('total_tokens')} · {result.latency_s}s]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
