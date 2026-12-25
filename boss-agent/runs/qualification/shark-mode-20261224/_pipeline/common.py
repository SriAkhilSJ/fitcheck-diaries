"""Shark Mode war-room agent runner.
Draft/read-only orchestration: loaded skills, runtime read-only tools, text agents.
No publish/DM/spend/account/link action.
"""
from __future__ import annotations
import json, os, sys, time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

BOSS = Path(r"C:\Users\Administrator\Downloads\Affiliate-Marketting\boss-agent")
OUT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BOSS))
from boss_agent.agent_specs import get_agent
from boss_agent.env import load_env
from boss_agent.output_validation import validate_agent_output
from boss_agent.skills import SkillError, skill_names, with_skills
from boss_agent.text_brain import TextBrain, TextBrainError
from boss_agent.agent_tools import run_tool
from boss_agent.legacy_guard import require_legacy_draft_only

require_legacy_draft_only("shark-mode-20261224/_pipeline/common.py")

def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")

def _json_safe(v, limit=4500):
    s=json.dumps(v,ensure_ascii=False,indent=2)
    return s if len(s)<=limit else s[:limit]+"\n... [truncated]"

def call(agent_id, label, task, *, context="", tools=None, max_tokens=2600, temperature=0.4):
    env=load_env()
    env["TEXT_PROVIDERS"]="copilot,opencode"
    env.setdefault("FITCHECK_RUN_DIR", str(OUT))
    require_legacy_draft_only("shark-mode-20261224/_pipeline/common.py", env=env)
    spec=get_agent(agent_id)
    rec={"agent_id":agent_id,"agent_name":spec.name,"label":label,"started_at":now(),"skills_loaded":skill_names(agent_id),"tool_calls":[],"status":"STARTED"}
    try:
        system=with_skills(agent_id,spec.system_prompt(),env=env)
    except SkillError as exc:
        rec.update(status="SKILL_ERROR",error=str(exc),finished_at=now()); _log(rec); return rec
    rec["system_prompt_chars"]=len(system)
    blocks=[]
    for item in tools or []:
        name,args=item[0],item[1]; lim=int(item[2]) if len(item)>2 else 4000
        res=run_tool(agent_id,name,args,env=env,is_legacy=True)
        rec["tool_calls"].append({"tool":name,"args":args,"ok":bool(res.get("ok")),"error":str(res.get("error",""))[:250]})
        if res.get("ok"):
            blocks.append(f"### RUNTIME TOOL `{name}` (ok=true)\n```json\n{_json_safe(res.get('result'),lim)}\n```")
        else:
            blocks.append(f"### RUNTIME TOOL `{name}` FAILED\nError: {str(res.get('error',''))[:250]}\nMark missing data UNKNOWN/BLOCKED; do not claim success.")
    user=task.strip()
    if context.strip(): user += "\n\n## SHARED EVIDENCE / CONTEXT\n"+context.strip()
    if blocks: user += "\n\n## LIVE TOOL RESULTS\n"+"\n\n".join(blocks)
    user += "\n\nOutput only the requested deliverable. Draft only: never claim publication/DM/send/spend/approval or a tool success that did not happen."
    try:
        brain=TextBrain.for_agent(agent_id,env)
        t0=time.monotonic()
        res=brain.chat([{"role":"system","content":system},{"role":"user","content":user}],max_tokens=max_tokens,temperature=temperature)
        out=(res.content or "").strip()
    except TextBrainError as exc:
        rec.update(status="PROVIDER_ERROR",error=str(exc)[:500],finished_at=now(),latency_s=round(time.monotonic()-t0,1)); _log(rec); return rec
    errs=validate_agent_output(agent_id,out)
    path=OUT/"agent_outputs"/f"{label}.md"
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(f"<!-- agent={agent_id} label={label} provider={res.provider} model={res.model} skills={','.join(skill_names(agent_id))} tools={json.dumps(rec['tool_calls'],ensure_ascii=False)} guardrails={json.dumps(errs,ensure_ascii=False)} -->\n{out}\n",encoding="utf-8")
    rec.update(status="OK" if not errs else "OK_WITH_GUARDRAIL_WARNINGS",provider=res.provider,model=res.model,latency_s=res.latency_s,total_latency_s=round(time.monotonic()-t0,2),output_file=str(path.relative_to(OUT)),content_chars=len(out),validation_errors=errs,finished_at=now())
    _log(rec)
    return {**rec,"content":out}

def _log(rec):
    p=OUT/"workflow_logs"/"handoff_records.jsonl"; p.parent.mkdir(parents=True,exist_ok=True)
    with p.open("a",encoding="utf-8") as f: f.write(json.dumps(rec,ensure_ascii=False)+"\n")

def body(label):
    p=OUT/"agent_outputs"/f"{label}.md"
    if not p.is_file(): return ""
    return "\n".join(l for l in p.read_text(encoding="utf-8").splitlines() if not l.startswith("<!--")).strip()
