#!/usr/bin/env python
"""Run the content-pod skill exam: baseline vs skilled (skill packs + live tools).

    python evals/run_skills_exam.py --workers 2
    python evals/run_skills_exam.py --modes skilled --agents hook_writer

Writes per-task outputs to runs/skills-exam/<stamp>/ and a report to
compititor-research/audit/skills-content-wave1.md.
Draft only — nothing is published or sent. Uses Copilot CLI first (TextBrain.for_agent).
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
for p in (str(HERE), str(ROOT)):
    if p not in sys.path:
        sys.path.insert(0, p)

from boss_agent.agent_specs import get_agent  # noqa: E402
from boss_agent.agent_tools import inject_tools  # noqa: E402
from boss_agent.env import load_env  # noqa: E402
from boss_agent.skills import skill_names, with_skills  # noqa: E402
from boss_agent.text_brain import TextBrain, TextBrainError  # noqa: E402
from skills_content_tasks import TASKS  # noqa: E402

PKG_DIR = ROOT / "runs" / "lookbook" / "20261222T201236Z-winter"
AUDIT_PATH = ROOT.parent / "compititor-research" / "audit" / "skills-content-wave1.md"


def _utf8() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def run_one(task: dict, mode: str, env: dict[str, str]) -> dict:
    agent = task["agent"]
    spec = get_agent(agent)
    system = spec.system_prompt()
    user = task["task"]
    if mode == "skilled":
        system = with_skills(agent, system)
        user = inject_tools(agent, user, package_dir=PKG_DIR)
    brain = TextBrain.for_agent(agent, env)
    started = time.monotonic()
    provider = model = error = ""
    text = ""
    try:
        res = brain.chat(
            [{"role": "system", "content": system}, {"role": "user", "content": user}],
            max_tokens=task["max_tokens"],
            temperature=0.45,
        )
        text = (res.content or "").strip()
        provider, model = res.provider, res.model
    except TextBrainError as exc:
        error = str(exc)
    elapsed = round(time.monotonic() - started, 1)
    checks = []
    for label, fn in task["checks"]:
        try:
            ok = bool(fn(text))
        except Exception:  # noqa: BLE001
            ok = False
        checks.append({"label": label, "ok": ok})
    passed = sum(1 for c in checks if c["ok"])
    score = round(10 * passed / len(checks), 1) if checks else 0.0
    return {
        "task": task["id"],
        "agent": agent,
        "mode": mode,
        "provider": provider,
        "model": model,
        "latency_s": elapsed,
        "error": error[:300],
        "score": score,
        "passed": passed,
        "total": len(checks),
        "checks": checks,
        "chars": len(text),
        "text": text,
    }


def build_report(results: list[dict], stamp: str, run_dir: Path) -> str:
    agents = [t["agent"] for t in TASKS]
    by = {(r["mode"], r["agent"]): r for r in results}
    lines = [
        f"# Content-pod skill exam — Wave 1 ({stamp})",
        "",
        "- Scope: hook_writer, scriptwriter, storyboarder, outfit_planner, editor_copilot, caption_seo, ai_lookbook_producer",
        "- Baseline = agent system prompt only. Skilled = prompt + SKILL.md packs (`boss-agent/skills/`) + live tool results (`boss_agent/agent_tools.py`).",
        "- Same brain for both: `TextBrain.for_agent` (Copilot CLI first, OpenCode fallback). Deterministic rubric checks; score = 10 x passed/total.",
        "- Draft only — nothing published, sent or spent.",
        "",
        "## Score table",
        "",
        "| Agent | Baseline | Skilled | Delta | Checks passed (skilled) |",
        "|---|---:|---:|---:|---|",
    ]
    for agent in agents:
        b = by.get(("baseline", agent))
        s = by.get(("skilled", agent))
        bsc = b["score"] if b else float("nan")
        ssc = s["score"] if s else float("nan")
        delta = round(ssc - bsc, 1) if b and s else float("nan")
        extra = ""
        if s:
            failed = [c["label"] for c in s["checks"] if not c["ok"]]
            extra = f"{s['passed']}/{s['total']}" + (f" — missed: {', '.join(failed)}" if failed else "")
        lines.append(f"| {agent} | {bsc} | {ssc} | {delta:+} | {extra} |")

    def avg(mode: str) -> float:
        vals = [by[(mode, a)]["score"] for a in agents if (mode, a) in by]
        return round(sum(vals) / len(vals), 1) if vals else 0.0

    lines += [
        "",
        f"**Average score — baseline: {avg('baseline')} / 10  →  skilled: {avg('skilled')} / 10**",
        "",
        "## Per-check detail (skilled vs baseline)",
        "",
    ]
    for agent in agents:
        b = by.get(("baseline", agent))
        s = by.get(("skilled", agent))
        if not b or not s:
            continue
        lines += [f"### {agent}", "", "| Check | Baseline | Skilled |", "|---|---|---|"]
        for cb, cs in zip(b["checks"], s["checks"]):
            lines.append(f"| {cs['label']} | {'PASS' if cb['ok'] else '—'} | {'PASS' if cs['ok'] else '—'} |")
        lines.append("")
    lines += [
        "## Run notes",
        "",
        f"- Outputs saved in `{run_dir}` (per-task markdown: `<mode>-<agent>.md`).",
        "- Timeouts/failures are visible in the saved files; fallback chain handled provider errors automatically.",
        "",
    ]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    _utf8()
    parser = argparse.ArgumentParser(description="Content-pod skill exam (baseline vs skilled)")
    parser.add_argument("--modes", default="baseline,skilled")
    parser.add_argument("--agents", default="", help="comma list of agent ids (optional)")
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--out", default=str(ROOT / "runs" / "skills-exam"))
    args = parser.parse_args(argv)

    env = load_env()
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    run_dir = Path(args.out) / stamp
    run_dir.mkdir(parents=True, exist_ok=True)
    modes = [m.strip() for m in args.modes.split(",") if m.strip()]
    wanted = {a.strip() for a in args.agents.split(",") if a.strip()}
    tasks = [t for t in TASKS if not wanted or t["agent"] in wanted]
    jobs = [(task, mode) for mode in modes for task in tasks]
    print(f"skills exam: {len(jobs)} calls ({len(tasks)} tasks x {len(modes)} modes), workers={args.workers}", flush=True)

    results: list[dict] = []
    t0 = time.monotonic()
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        futs = {pool.submit(run_one, task, mode, env): (task, mode) for task, mode in jobs}
        for fut in as_completed(futs):
            task, mode = futs[fut]
            r = fut.result()
            results.append(r)
            header = (
                f"# {task['id']} — {task['agent']} — {mode}\n\n"
                f"- provider: {r['provider']} · model: {r['model']} · latency: {r['latency_s']}s\n"
                f"- score: {r['score']}/10 ({r['passed']}/{r['total']})"
                + (f" · ERROR: {r['error']}" if r["error"] else "")
                + "\n\n---\n\n"
            )
            (run_dir / f"{mode}-{r['agent']}.md").write_text(header + (r["text"] or "(no output)") + "\n", encoding="utf-8")
            failed = [c["label"] for c in r["checks"] if not c["ok"]]
            print(f"  [{mode:8}] {r['agent']:20} {r['score']:4}/10 ({r['passed']}/{r['total']}) {r['latency_s']}s {r['provider']}" + (f" | missed: {', '.join(failed)}" if failed else ""), flush=True)

    results.sort(key=lambda r: (r["mode"], r["agent"]))
    (run_dir / "results.json").write_text(json.dumps([{k: v for k, v in r.items() if k != "text"} for r in results], indent=2, ensure_ascii=False), encoding="utf-8")
    report = build_report(results, stamp, run_dir)
    (run_dir / "REPORT.md").write_text(report, encoding="utf-8")
    if not wanted:
        AUDIT_PATH.parent.mkdir(parents=True, exist_ok=True)
        AUDIT_PATH.write_text(report, encoding="utf-8")
        print(f"audit : {AUDIT_PATH}")
    print(f"report: {run_dir / 'REPORT.md'}")
    print(f"total elapsed: {round(time.monotonic() - t0, 1)}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
