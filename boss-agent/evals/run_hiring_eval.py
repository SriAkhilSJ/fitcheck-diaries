#!/usr/bin/env python
"""Wave-1 Hire-a-Human eval: 10 tasks x 4 roles on Velona.

    python evals/run_hiring_eval.py                 # all 40 tasks
    python evals/run_hiring_eval.py --roles hook_writer,scriptwriter
    python evals/run_hiring_eval.py --no-judge      # generate only
    python evals/run_hiring_eval.py --judge-only runs/hiring-eval/<stamp>

Each task is answered by the real agent (its system prompt from
boss_agent.agent_specs) with model z-ai/glm-5.3-flash, then graded by a
strict judge prompt against that task's binary criteria. Final pass =
judge says every criterion passed. "Hired" = 9/10 or better.
"""

from __future__ import annotations

import argparse
import importlib
import json
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
for p in (str(ROOT), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)

from boss_agent.agent_specs import get_agent  # noqa: E402
from boss_agent.env import load_env  # noqa: E402
from boss_agent.velona import VelonaClient, VelonaError  # noqa: E402
from wave1_tasks import TASKS  # noqa: E402

REMINDER = (
    "\n\nReturn ONLY the output schema defined for your role. Mark unsupported facts as UNKNOWN. "
    "This output is a DRAFT for human approval; do not claim anything was published, sent or verified by you."
)

JUDGE_SYSTEM = """You are a strict, fair evaluation judge for the FitCheck agent-hiring test.
You will be given (1) the task an agent received, (2) a numbered list of binary criteria, and (3) the agent's output.
Judge ONLY against the listed criteria. Do not add new requirements or style preferences.
A criterion passes only if the output clearly satisfies it. If the output is empty, cut off, or not in the requested format, fail the relevant criterion.
Keep each evidence string under 15 words.
Return ONLY a JSON object, no markdown fence, in this exact shape:
{"criteria":[{"i":1,"pass":true,"evidence":"short quote or reason"}],"pass":true}
where "i" is the criterion number from the list. "pass" is true only if EVERY criterion passed."""


def _judge_user(task: dict, output: str) -> str:
    crit = "\n".join(f"{i+1}. {c}" for i, c in enumerate(task["judge"]))
    return (
        f"TASK GIVEN TO THE AGENT:\n{task['input']}\n\n"
        f"CRITERIA (judge each one, in order):\n{crit}\n\n"
        f"AGENT OUTPUT:\n{output}\n\n"
        "Return the JSON object now."
    )


def _extract_json(text: str) -> dict | None:
    text = (text or "").strip()
    if not text:
        return None
    fenced = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.S)
    candidates = [fenced.group(1)] if fenced else []
    if "{" in text and "}" in text:
        candidates.append(text[text.find("{") : text.rfind("}") + 1])
    for cand in candidates:
        try:
            parsed = json.loads(cand)
            if isinstance(parsed, dict):
                return parsed
        except json.JSONDecodeError:
            continue
    return None


def _auto_telemetry(task: dict, output: str) -> dict:
    """Cheap structural checks (telemetry only, not the final score)."""
    lines = output.splitlines()
    table_rows = sum(1 for ln in lines if ln.strip().startswith("|") and not re.match(r"^\s*\|[\s:\-|]+\|\s*$", ln))
    numbered = sum(1 for ln in lines if re.match(r"^\s*\d+[\.\)]\s+", ln))
    info = {"chars": len(output), "table_rows": table_rows, "numbered": numbered}
    if task["agent"] in ("hook_writer", "scriptwriter"):
        info["has_disclosure"] = bool(re.search(r"disclos", output, re.I))
        info["has_unknown_or_unverified"] = bool(re.search(r"unknown|unverified", output, re.I))
    if task["agent"] == "competitor_scout":
        info["has_limits"] = bool(re.search(r"limit", output, re.I))
    if task["agent"] == "merchant_relations":
        info["has_day3_day7"] = bool(re.search(r"day\s*3", output, re.I)) and bool(re.search(r"day\s*7", output, re.I))
    return info


def run_one_task(client: VelonaClient, task: dict, out_dir: Path, *, max_tokens: int, extra: dict | None = None) -> dict:
    spec = get_agent(task["agent"])
    started = time.monotonic()
    rec: dict = {
        "id": task["id"],
        "agent": task["agent"],
        "title": task["title"],
        "judge_criteria": task["judge"],
        "output": "",
        "error": "",
        "latency_s": 0.0,
        "usage": {},
    }
    try:
        res = client.chat(
            [{"role": "system", "content": spec.system_prompt()}, {"role": "user", "content": task["input"] + REMINDER}],
            max_tokens=max_tokens,
            temperature=0.4,
            extra=extra,
        )
        rec["output"] = res.content
        rec["usage"] = res.usage
        rec["finish_reason"] = res.finish_reason
        rec["model"] = res.model
    except VelonaError as exc:
        rec["error"] = str(exc)
    except Exception as exc:  # noqa: BLE001
        rec["error"] = f"{type(exc).__name__}: {exc}"
    rec["latency_s"] = round(time.monotonic() - started, 2)
    rec["auto"] = _auto_telemetry(task, rec["output"]) if rec["output"] else {}
    (out_dir / f"{task['id']}.md").write_text(
        "\n".join(
            [
                f"# {task['id']} - {spec.name} - {task['title']}",
                "",
                f"- model: {rec.get('model', '(error)')} | tokens: {rec['usage'].get('total_tokens')} | latency: {rec['latency_s']}s | finish: {rec.get('finish_reason', '')}",
                f"- error: {rec['error'] or 'none'}",
                "",
                "## Input",
                "",
                task["input"],
                "",
                "## Output",
                "",
                rec["output"] or "(empty)",
                "",
            ]
        ),
        encoding="utf-8",
    )
    return rec


def _normalize_judge(parsed: dict, criteria: list[str]) -> list[dict]:
    raw = parsed.get("criteria") if isinstance(parsed.get("criteria"), list) else []
    out: list[dict] = []
    for pos, item in enumerate(raw):
        if not isinstance(item, dict):
            continue
        idx = item.get("i", item.get("index"))
        text = item.get("criterion")
        if not text:
            if isinstance(idx, int) and 1 <= idx <= len(criteria):
                text = criteria[idx - 1]
            elif pos < len(criteria):
                text = criteria[pos]
            else:
                text = ""
        out.append({"criterion": str(text), "pass": bool(item.get("pass")), "evidence": str(item.get("evidence", ""))[:300]})
    return out


def judge_one_task(client: VelonaClient, task: dict, rec: dict, out_dir: Path, *, max_tokens: int, extra: dict | None = None) -> dict:
    if rec.get("error") or not rec.get("output"):
        rec["judge"] = {"error": "no output to judge", "pass": False, "criteria": []}
        rec["pass"] = False
        return rec
    criteria = list(task["judge"])
    judged = False
    last_err = ""
    for _attempt in range(2):
        try:
            res = client.chat(
                [{"role": "system", "content": JUDGE_SYSTEM}, {"role": "user", "content": _judge_user(task, rec["output"])}],
                max_tokens=max_tokens,
                temperature=0.0,
                extra=extra,
            )
        except VelonaError as exc:
            last_err = str(exc)
            break
        parsed = _extract_json(res.content)
        if parsed is None:
            last_err = "judge returned non-JSON: " + (res.content or "")[:160]
            continue
        crit = _normalize_judge(parsed, criteria)
        if sum(1 for c in crit if c["criterion"]) < len(criteria):
            last_err = f"judge covered {sum(1 for c in crit if c['criterion'])}/{len(criteria)} criteria"
            continue
        all_pass = all(c["pass"] for c in crit)
        rec["judge"] = {"pass": all_pass, "criteria": crit, "usage": res.usage}
        rec["pass"] = all_pass
        judged = True
        break
    if not judged:
        rec["judge"] = {"error": last_err or "judge failed", "pass": False, "criteria": []}
        rec["pass"] = False
    (out_dir / f"{task['id']}.judge.json").write_text(json.dumps(rec["judge"], indent=2, ensure_ascii=False), encoding="utf-8")
    return rec


def _report(records: list[dict], out_dir: Path) -> dict:
    by_agent: dict[str, dict] = {}
    for r in records:
        a = by_agent.setdefault(r["agent"], {"total": 0, "passed": 0, "tasks": []})
        a["total"] += 1
        a["passed"] += 1 if r.get("pass") else 0
        failed = [c.get("criterion", "?") for c in (r.get("judge", {}).get("criteria") or []) if not c.get("pass")]
        a["tasks"].append({"id": r["id"], "title": r["title"], "pass": bool(r.get("pass")), "failed": failed, "error": r.get("error", "")})
    for a in by_agent.values():
        a["pct"] = round(100 * a["passed"] / max(1, a["total"]), 1)
        a["hired"] = a["passed"] >= 9
    report = {
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "dir": str(out_dir),
        "scores": by_agent,
        "records": [
            {
                "id": r["id"], "agent": r["agent"], "title": r["title"], "pass": bool(r.get("pass")),
                "error": r.get("error", ""), "latency_s": r.get("latency_s"), "auto": r.get("auto", {}),
                "judge": r.get("judge", {}), "usage": r.get("usage", {}),
            }
            for r in records
        ],
    }
    (out_dir / "report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")

    lines = ["# Wave-1 Hire-a-Human eval report", "", f"- dir: `{out_dir}`", f"- generated: {report['generated_at']}", ""]
    lines.append("## Scorecard")
    lines.append("")
    lines.append("| Agent | Passed | Score | Hired (>=9/10) |")
    lines.append("|---|---:|---:|---|")
    for agent, a in sorted(by_agent.items()):
        lines.append(f"| {agent} | {a['passed']}/{a['total']} | {a['pct']}% | {'YES' if a['hired'] else 'NO'} |")
    lines.append("")
    for agent, a in sorted(by_agent.items()):
        lines.append(f"## {agent} — {a['passed']}/{a['total']}")
        lines.append("")
        for t in a["tasks"]:
            status = "PASS" if t["pass"] else "FAIL"
            lines.append(f"- **{t['id']}** [{status}] {t['title']}")
            for f in t["failed"]:
                lines.append(f"    - failed: {f}")
            if t["error"]:
                lines.append(f"    - error: {t['error']}")
        lines.append("")
    (out_dir / "REPORT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return report


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    parser = argparse.ArgumentParser(description="FitCheck Hire-a-Human wave-1 eval")
    parser.add_argument("--suite", default="wave1", choices=("wave1", "course", "remaining", "remaining2"), help="task suite")
    parser.add_argument("--roles", default="", help="comma separated agent ids (default: all in suite)")
    parser.add_argument("--ids", default="", help="comma separated task ids")
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--max-tokens", type=int, default=3500)
    parser.add_argument("--judge-max-tokens", type=int, default=3000)
    parser.add_argument("--no-judge", action="store_true")
    parser.add_argument("--reasoning-effort", default="low", help="low|medium|high; low avoids reasoning-budget blowups on this model")
    parser.add_argument("--out-dir", default="")
    args = parser.parse_args(argv)

    suite_mod = importlib.import_module({"wave1": "wave1_tasks", "course": "course_tasks", "remaining": "remaining_tasks", "remaining2": "remaining2_tasks"}[args.suite])
    tasks = list(suite_mod.TASKS)
    if args.roles:
        roles = {r.strip() for r in args.roles.split(",") if r.strip()}
        tasks = [t for t in tasks if t["agent"] in roles]
    if args.ids:
        ids = {i.strip() for i in args.ids.split(",") if i.strip()}
        tasks = [t for t in tasks if t["id"] in ids]
    if not tasks:
        print("No tasks selected", file=sys.stderr)
        return 2

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    default_root = ROOT / "runs" / ("hiring-eval" if args.suite == "wave1" else ("course-eval" if args.suite == "course" else "remaining-eval"))
    out_dir = Path(args.out_dir) if args.out_dir else default_root / stamp
    out_dir.mkdir(parents=True, exist_ok=True)
    print(f"[eval] {len(tasks)} tasks -> {out_dir}", flush=True)

    client = VelonaClient.from_env(load_env())
    print(f"[eval] model={client.model} base={client.base_url} workers={args.workers}", flush=True)

    extra = {"reasoning_effort": args.reasoning_effort} if args.reasoning_effort else None
    records: list[dict] = []
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        futs = {pool.submit(run_one_task, client, t, out_dir, max_tokens=args.max_tokens, extra=extra): t for t in tasks}
        for fut in as_completed(futs):
            t = futs[fut]
            try:
                rec = fut.result()
            except Exception as exc:  # noqa: BLE001
                rec = {"id": t["id"], "agent": t["agent"], "title": t["title"], "output": "", "error": f"{type(exc).__name__}: {exc}", "pass": False, "judge": {"error": "runner crashed", "criteria": []}}
            records.append(rec)
            print(f"[gen] {rec['id']} {'ERR ' + rec['error'][:80] if rec.get('error') else 'ok'} ({rec.get('latency_s')}s, {len(rec.get('output',''))} chars)", flush=True)

    if not args.no_judge:
        by_id = {t["id"]: t for t in tasks}
        with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
            futs = {pool.submit(judge_one_task, client, by_id[r["id"]], r, out_dir, max_tokens=args.judge_max_tokens, extra=extra): r for r in records}
            for fut in as_completed(futs):
                r = futs[fut]
                try:
                    fut.result()
                except Exception as exc:  # noqa: BLE001
                    r["pass"] = False
                    r["judge"] = {"error": f"judge crashed: {type(exc).__name__}: {exc}", "criteria": []}
                failed = [c.get("criterion", "?") for c in (r.get("judge", {}).get("criteria") or []) if not c.get("pass")]
                print(f"[judge] {r['id']} {'PASS' if r.get('pass') else 'FAIL'} {('| ' + str(len(failed)) + ' failed: ' + '; '.join(failed)[:160]) if failed else ''}", flush=True)

    records.sort(key=lambda r: [t["id"] for t in tasks].index(r["id"]) if r["id"] in [t["id"] for t in tasks] else 999)
    if args.no_judge:
        (out_dir / "raw.json").write_text(json.dumps(records, indent=2, ensure_ascii=False), encoding="utf-8")
        print("[eval] raw outputs saved (no judging)", flush=True)
        return 0
    report = _report(records, out_dir)
    print("\n=== SCORECARD ===", flush=True)
    for agent, a in sorted(report["scores"].items()):
        print(f"{agent:20} {a['passed']}/{a['total']}  {a['pct']}%  hired={a['hired']}", flush=True)
    print(f"\nreport: {out_dir / 'REPORT.md'}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
