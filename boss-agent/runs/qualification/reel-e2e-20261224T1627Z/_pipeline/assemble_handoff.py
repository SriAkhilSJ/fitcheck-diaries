from pathlib import Path
from datetime import datetime, timezone
import json, sys

OUT = Path(__file__).resolve().parents[1]
BOSS = OUT.parents[2]
if str(BOSS) not in sys.path:
    sys.path.insert(0, str(BOSS))
recs = [json.loads(l) for l in (OUT / "workflow_logs" / "handoff_records.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
recheck = json.loads((OUT / "workflow_logs" / "product_live_recheck.json").read_text(encoding="utf-8"))
probe = json.loads((OUT / "workflow_logs" / "preview_ffprobe.json").read_text(encoding="utf-8"))

from boss_agent.agent_specs import get_agent
from boss_agent.skills import skill_names

agent_outputs = {
    "orchestrator": ["agent_outputs/01_orchestrator_plan.md", "agent_outputs/06_orchestrator_opportunity_selection.md", "opportunity_selection.md"],
    "competitor_scout": ["agent_outputs/02_competitor_scout_research.md", "research_report.md"],
    "product_sourcer": ["agent_outputs/04_product_sourcer.md", "workflow_logs/product_sourcer.json", "verified_product_catalog.csv"],
    "customer_listener": ["agent_outputs/03_customer_listener.md", "agent_outputs/audience_insight_pretty.md", "research_report.md (appendix)"],
    "hook_writer": ["agent_outputs/07_hook_writer.md", "agent_outputs/hook_bank_pretty.md", "final_script.md (hook #1)"],
    "scriptwriter": ["agent_outputs/09_scriptwriter.md", "final_script.md"],
    "storyboarder": ["agent_outputs/10_storyboarder.md", "storyboard.md"],
    "outfit_planner": ["agent_outputs/08_outfit_planner.md", "outfit_plan.md"],
    "editor_copilot": ["agent_outputs/12_editor_copilot.md", "editing_timeline.md"],
    "caption_seo": ["agent_outputs/13_caption_seo.md", "final_caption.md"],
    "ai_lookbook_producer": ["agent_outputs/11_ai_lookbook_producer.md", "workflow_logs/visual_asset_specs.json", "visual_assets/ (18 PNG + preview)"],
    "dm_concierge": ["agent_outputs/14_dm_concierge.md", "agent_outputs/dm_plan_pretty.md", "affiliate_funnel.md (section 3)"],
    "community_manager": ["agent_outputs/15_community_manager.md", "agent_outputs/community_plan_pretty.md", "affiliate_funnel.md (section 4)"],
    "analyst": ["agent_outputs/17_analyst.md", "agent_outputs/analyst_measurement_memo_pretty.md", "experiment_plan.md (measurement basis)"],
    "experiment_designer": ["agent_outputs/18_experiment_designer.md", "experiment_plan.md"],
    "affiliate_ops": ["agent_outputs/05_affiliate_ops.md", "agent_outputs/affiliate_ledger_pretty.md", "affiliate_funnel.md (section 2)"],
    "merchant_relations": ["agent_outputs/16b_merchant_relations.md", "agent_outputs/merchant_readiness_pretty.md", "affiliate_funnel.md (section 5)"],
    "finance_tax": ["agent_outputs/19_finance_tax.md", "agent_outputs/finance_spend_record_pretty.md"],
    "compliance_checker": ["agent_outputs/20_compliance_checker.md", "agent_outputs/21_compliance_checker_reaudit.md", "agent_outputs/22_compliance_checker_final.md", "agent_outputs/23_compliance_checker_final_v4.md", "compliance_audit.md"],
}

agent_invocations = {}
for r in recs:
    agent_invocations.setdefault(r["agent_id"], []).append({
        "label": r["label"],
        "started_at": r.get("started_at"),
        "finished_at": r.get("finished_at"),
        "status": r.get("status"),
        "provider": r.get("provider"),
        "model": r.get("model"),
        "latency_s": r.get("latency_s"),
        "total_latency_s": r.get("total_latency_s"),
        "skills_loaded": r.get("skills_loaded", []),
        "tool_calls": r.get("tool_calls", []),
        "output_file": r.get("output_file"),
        "content_chars": r.get("content_chars"),
        "validation_errors": r.get("validation_errors", []),
        "attempts": r.get("attempts", []),
        "provider_chain_override": r.get("provider_chain_override", "runtime-default (first runs)"),
    })

agents = []
for agent_id in [
    "orchestrator", "competitor_scout", "product_sourcer", "customer_listener", "hook_writer", "scriptwriter",
    "storyboarder", "outfit_planner", "editor_copilot", "caption_seo", "ai_lookbook_producer", "dm_concierge",
    "community_manager", "analyst", "experiment_designer", "affiliate_ops", "merchant_relations", "finance_tax",
    "compliance_checker",
]:
    spec = get_agent(agent_id)
    inv = agent_invocations.get(agent_id, [])
    tools_used = []
    for one in inv:
        for t in one.get("tool_calls", []):
            tools_used.append({"label": one["label"], "tool": t["tool"], "ok": t["ok"]})
    agents.append({
        "agent_id": agent_id,
        "name": spec.name,
        "pod": spec.pod,
        "skills_loaded": skill_names(agent_id),
        "status": "CONTRIBUTED" if inv else "NOT_RUN",
        "invocations": inv,
        "tools_genuinely_called": tools_used,
        "deliverables_or_outputs": agent_outputs.get(agent_id, []),
    })

# Handoffs with dependencies (actual execution order).
handoffs = [
    {"step": 1, "from": "owner-goal (qualification brief)", "to": "orchestrator", "depends_on": [], "input": "goal + live skills_list/list_selected_products/content_brief", "output": "agent_outputs/01_orchestrator_plan.md", "status": "COMPLETED_DRAFT"},
    {"step": 2, "from": "orchestrator", "to": "competitor_scout + product_sourcer (parallel)", "depends_on": ["orchestrator plan"], "input": "preserved Phase 1/2 evidence + runtime tools", "output": "research_report.md + verified_product_catalog.csv", "status": "COMPLETED_DRAFT"},
    {"step": 3, "from": "competitor_scout + product_sourcer", "to": "customer_listener + affiliate_ops (parallel)", "depends_on": ["evidence + product verification"], "input": "audience problem database + existing links ledger", "output": "audience memo + affiliate ledger section", "status": "COMPLETED_DRAFT"},
    {"step": 4, "from": "research/audience/product/affiliate", "to": "orchestrator", "depends_on": ["steps 2-3"], "input": "condensed evidence + product/link facts", "output": "opportunity_selection.md (3 concepts compared; A selected)", "status": "COMPLETED_DRAFT"},
    {"step": 5, "from": "orchestrator selection", "to": "hook_writer + outfit_planner (parallel)", "depends_on": ["opportunity_selection"], "input": "selected concept + price-free content brief", "output": "hook bank + outfit_plan.md", "status": "COMPLETED_DRAFT; hook guardrail false-positive warning"},
    {"step": 6, "from": "hook_writer + outfit_planner", "to": "scriptwriter", "depends_on": ["selected hook #1 + outfit plan"], "input": "concept, hook #1, 5 looks, public rules", "output": "final_script.md", "status": "COMPLETED_DRAFT"},
    {"step": 7, "from": "scriptwriter", "to": "storyboarder", "depends_on": ["final_script"], "input": "script + outfit plan + planned 18-frame asset system", "output": "storyboard.md", "status": "COMPLETED_DRAFT"},
    {"step": 8, "from": "storyboarder", "to": "ai_lookbook_producer", "depends_on": ["script + storyboard"], "input": "18 frame slots + image tool blocked status", "output": "visual_asset_specs.json + prompt-only AI pack", "status": "COMPLETED_DRAFT; paid image generation NOT attempted"},
    {"step": 9, "from": "ai_lookbook_producer", "to": "orchestrator local renderer (Pillow) + ffmpeg", "depends_on": ["visual_asset_specs"], "input": "18-frame spec + local system fonts", "output": "visual_assets/ (18 PNG + preview_54s_silent.mp4) + asset_provenance.json", "status": "COMPLETED_LOCAL_RENDER; silent preview verified"},
    {"step": 10, "from": "rendered assets + script/storyboard", "to": "editor_copilot", "depends_on": ["actual asset inventory + ffprobe"], "input": "18 assets + preview details + script", "output": "editing_timeline.md", "status": "COMPLETED_DRAFT; audio/VO/music missing"},
    {"step": 11, "from": "script + outfit plan", "to": "caption_seo", "depends_on": ["final_script + outfit plan"], "input": "price-free content brief + disclosures", "output": "final_caption.md", "status": "COMPLETED_DRAFT"},
    {"step": 12, "from": "affiliate_ops + product/truth data", "to": "dm_concierge + community_manager + merchant_relations (parallel)", "depends_on": ["links ledger + product facts"], "input": "existing links + 0-post/no-test status", "output": "affiliate_funnel.md sections 2-5", "status": "COMPLETED_DRAFT; no DM/contact sent"},
    {"step": 13, "from": "live instagram_status + opportunity selection", "to": "analyst", "depends_on": ["account status (0 posts)"], "input": "metrics availability + research/experiment rules", "output": "analyst_measurement_memo", "status": "COMPLETED_DRAFT"},
    {"step": 14, "from": "analyst memo + opportunity selection", "to": "experiment_designer", "depends_on": ["measurement memo"], "input": "planned card; available metrics only", "output": "experiment_plan.md", "status": "COMPLETED_PLANNED_NOT_RUN"},
    {"step": 15, "from": "live read_truth + spend state", "to": "finance_tax", "depends_on": ["spend = INR 0"], "input": "no transactions/receipts; pending commissions unknown", "output": "finance_spend_record", "status": "COMPLETED_DRAFT"},
    {"step": 16, "from": "all package artifacts", "to": "compliance_checker (4 passes)", "depends_on": ["complete draft package"], "input": "bundle v1 -> v2 -> v3 -> v4 with manifests/hashes/citations", "output": "compliance_audit.md", "status": "v1 BLOCK -> v2 FIX -> v3 FIX -> v4 PASS (draft owner-review compliance; no critical failures)"},
    {"step": 17, "from": "all agents + compliance + finance + experiment", "to": "orchestrator", "depends_on": ["all above"], "input": "actual outputs, scores, limits", "output": "owner_approval_package.md + final_quality_report.md + agent_handoff_log.json", "status": "COMPLETED_DRAFT_FOR_OWNER_REVIEW"},
]

tool_executions = []
for r in recs:
    for t in r.get("tool_calls", []):
        tool_executions.append({
            "agent_id": r["agent_id"],
            "invocation": r["label"],
            "tool": t["tool"],
            "args": t.get("args", {}),
            "ok": t.get("ok", False),
            "error": t.get("error", ""),
            "gate_enforced": "run_tool allowlist + TOOL_GATES",
        })
# Product live recheck was executed by orchestrator via competitor_scout web_search_fetch runtime tool.
for sku, data in recheck.items():
    tool_executions.append({
        "agent_id": "competitor_scout",
        "invocation": "orchestrator-dispatched product live recheck (s02_research.py)",
        "tool": "web_search_fetch",
        "args": {"url": data.get("url"), "max_chars": 2200, "timeout": 25, "purpose": f"live public page recheck for {sku}"},
        "ok": bool(data.get("ok")),
        "error": str(data.get("error", ""))[:300],
        "gate_enforced": "run_tool allowlist + public URL read-only",
        "result_file": "workflow_logs/product_live_recheck.json",
    })

local_tools = [
    {"tool": "python_pillow_renderer", "script": "_pipeline/render_assets.py", "ok": True, "actual_execution": True, "output": "18 PNG frames 1080x1920", "notes": "Original programmatic illustrations; no AI generation; no external images."},
    {"tool": "ffmpeg", "script": "_pipeline/render_video.py", "ok": True, "actual_execution": True, "output": "visual_assets/preview_54s_silent.mp4", "verification": probe},
    {"tool": "ffprobe", "ok": True, "actual_execution": True, "result": {"width": 1080, "height": 1920, "fps": "30/1", "frames": 1620, "duration_s": 54.0, "audio_streams": 0}},
    {"tool": "Pillow/hash filesystem audit", "script": "_pipeline/assemble_provenance.py", "ok": True, "actual_execution": True, "output": "asset_provenance.json + workflow_logs/asset_filesystem_audit.txt", "notes": "19 files hashed and existence-verified."},
    {"tool": "image_gen / OpenCode generate_image", "ok": False, "actual_execution": False, "status": "BLOCKED_NOT_CALLED", "notes": "Live `image_tool_status` reported empty workspace balance; Copilot has no image tool. Paid generation NOT attempted or authorized; local Pillow fallback used."},
]

retries = [
    {"agent_id": "hook_writer", "issue": "Guardrail flagged word 'cheap/sasta' in policy/claim-check note; false positive on prohibition.", "attempts": 2, "final": "OK_WITH_GUARDRAIL_WARNINGS; internal hook bank not public copy; final public script validated clean."},
    {"agent_id": "outfit_planner", "issue": "Guardrail flagged budget slur in first draft; retry clean.", "attempts": 2, "final": "OK after retry."},
    {"agent_id": "caption_seo", "issue": "Guardrail flagged price/currency pattern in first draft; retry clean.", "attempts": 2, "final": "OK after retry; final caption price-free."},
    {"agent_id": "dm_concierge", "issue": "Guardrail flagged phrase 'cold DM' in prohibition; false positive on prohibition.", "attempts": 2, "final": "OK_WITH_GUARDRAIL_WARNINGS; content is draft-only/gated, no DM sent."},
    {"agent_id": "merchant_relations", "issue": "First call returned preamble + filename only, no note.", "attempts": 2, "final": "Re-called as 16b; complete partner-readiness note produced."},
    {"agent_id": "compliance_checker", "issue": "v1 BLOCK because evidence (asset manifest/hashes/citations) absent from text bundle; v2 FIX for label wording + file count; v3 FIX for stale label-plan JSON + draft/independent access; v4 PASS after label changed to `Affiliate`, label-plan reconciled, count fixed to 19 files.", "attempts": 4, "final": "PASS — draft-owner-review compliance, no critical failures; final audio/export remains owner gate."},
    {"agent_id": "product_sourcer / orchestrator", "issue": "Live Myntra/Levi's page recheck timed out; Beyoung pages matched titles only.", "attempts": 1, "final": "Documented freshness limitation; prior truth snapshot 23 Dec + screenshot used; no invented stock/size."},
    {"agent_id": "customer_listener", "issue": "Early OpenCode-first route timed out/fallback to Copilot; subsequent calls used existing `copilot,opencode` chain override for reliability.", "attempts": 1, "final": "Completed; provider fallback/override recorded in invocation metadata."},
]

log = {
    "run": {
        "run_id": "fitcheck-reel-e2e-20261224T1627Z",
        "title": "FitCheck Diaries End-to-End Autonomous Reel Production Qualification",
        "started_at_utc": "2026-12-24T16:27:00Z",
        "finished_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "output_directory": "boss-agent/runs/qualification/reel-e2e-20261224T1627Z",
        "branch": "feat/19-agent-skill-coverage",
        "git_commit_for_run_files": "NONE — autonomy rules forbid committing/merging code; deliverables left untracked",
        "status": "COMPLETED_DRAFT_FOR_OWNER_REVIEW — no publish/DM/spend/account/link/merchant action",
    },
    "execution_summary": {
        "agents_participating": len(agents),
        "all_19_agents_participated": len(agents) == 19 and all(a["status"] == "CONTRIBUTED" for a in agents),
        "total_agent_invocations": len(recs),
        "runtime_tool_executions": len(tool_executions),
        "distinct_runtime_tools_used": sorted({t["tool"] for t in tool_executions}),
        "failed_runtime_tool_calls": [t for t in tool_executions if not t["ok"]],
        "local_tools_executed": local_tools,
        "owner_manual_intervention": "NONE — no owner coordination between agents; orchestrator ran the pipeline, supplied context/tool results, built compliance bundles, and invoked a local Pillow/ffmpeg fallback for visuals.",
        "orchestrator_remediations": [
            "Corrected research C03 reel-to-keyword mapping and appended Customer Listener memo appendix.",
            "Reconciled product catalog jeans material with verified products.CATALOG source label.",
            "Changed on-screen disclosure wording from Ad/Affiliate to Affiliate to avoid paid-ad implication, re-rendered assets/preview, updated hashes/provenance.",
            "Fixed spoken word count from 129 claim to verified 128 count.",
            "Built v2/v3/v4 compliance bundles with hashes/renderer proof/citations until draft compliance PASS."
        ],
        "provider_note": "First calls used runtime default routing; customer_listener hit an OpenCode-first timeout and fell back to Copilot. For remaining calls the orchestrator set existing TEXT_PROVIDERS=`copilot,opencode` (no new provider/key/paid API). Recorded in invocation metadata.",
    },
    "agents": agents,
    "handoffs": handoffs,
    "tool_executions": tool_executions,
    "retries_and_failures": retries,
    "not_used_or_blocked": [
        {"capability": "Instagram publish / comment / DM", "reason": "forbidden; no publish/DM/comment; 0 posts"},
        {"capability": "Paid image generation (OpenCode generate_image)", "reason": "empty workspace balance; no spend; not attempted"},
        {"capability": "Cuelinks convert_link / create link", "reason": "forbidden; no link creation/activation; existing links read-only"},
        {"capability": "Merchant/Gmail outreach", "reason": "forbidden; no contact sent"},
        {"capability": "Supabase upload", "reason": "owner gate media_generation not approved; not called"},
        {"capability": "Instagram Insights", "reason": "scope not connected; views/reach/etc INACCESSIBLE"},
        {"capability": "Real-comment follow-gate live test", "reason": "not run; no posts; non-delivery CTA"},
    ],
}
(OUT / "agent_handoff_log.json").write_text(json.dumps(log, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("wrote agent_handoff_log.json; agents", len(agents), "invocations", len(recs), "tool execs", len(tool_executions))
