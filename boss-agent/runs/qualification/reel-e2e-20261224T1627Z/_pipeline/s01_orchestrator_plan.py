from common import call_agent, OUT
import json, sys

TASK = r"""
Execute the orchestration/planning step for the FitCheck Diaries end-to-end autonomous Reel production qualification.

GOAL: prove the 19-agent system can take a market opportunity and produce a complete, ready-for-owner-approval Instagram Reel package with 17 deliverables:
research_report.md, opportunity_selection.md, verified_product_catalog.csv, reel_concept.md, final_script.md, outfit_plan.md, storyboard.md, visual_assets/, asset_provenance.json, editing_timeline.md, final_caption.md, affiliate_funnel.md, compliance_audit.md, experiment_plan.md, agent_handoff_log.json, final_quality_report.md, owner_approval_package.md.

CONTEXT: Indian men's fashion affiliate channel @fitcheck_.diaries, men 18-35, affordable everyday outfits, faceless, price-free public content. Preserved research baseline: 18 public @wearing.diaries Reels (snapshot 2026-12-24), 175 sampled comments (~2.1% of 8,452), views/reach/retention/saves/shares/clicks/orders/commission UNKNOWN. Existing verified/selected SKUs: Levi's white tee, Beyoung black jeans, Beyoung white polo. Existing links: Beyoung jeans + polo affiliated=true (Cuelinks); Levi's Myntra/Earnly link affiliated=false/tracking pending. DM webhook deployed and signed-event tested, but no real-comment live test. Instagram account has 0 posts. Insights scope not connected. No publish, DM, comment, spend, account config, link creation/activation, merchant contact, or gate change is authorized. No owner coordination should be needed between specialists.

Produce a concise JSON plan with keys:
- goal, success_criteria
- assignments: every one of the 19 agents (agent_id, task, deliverables, required_evidence, tools_allowed, skills_needed, depends_on, can_parallelize_with, gate)
- phases: ordered phases with parallel groups
- tool_plan: which read-only runtime tools should be called and by whom (respect exact allowlists; never grant tools)
- conflict_resolution and rejection_criteria
- blockers (e.g., real-comment DM test not done, image tool balance, Insights missing)
- owner_decisions_needed (include the one next owner decision; do not assume approval)
- status: "DRAFT_PLAN_ONLY"
Use the live skills_list result as the capability map. Do not claim execution happened yet.
"""
r = call_agent("orchestrator", "01_orchestrator_plan", TASK, prefetch_tools=[
    ("skills_list", {}),
    ("list_selected_products", {}),
    ("content_brief", {}),
], max_tokens=3500)
print(json.dumps({k: v for k, v in r.items() if k != "content"}, ensure_ascii=False, indent=2))
print("--- preview ---")
print(r.get("content", "")[:2500])
