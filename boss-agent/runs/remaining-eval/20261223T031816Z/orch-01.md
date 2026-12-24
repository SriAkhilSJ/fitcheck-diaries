# orch-01 - FitCheck Orchestrator - Weekly plan with 2:1 reach:conversion mix

- model: z-ai/glm-5.3-flash | tokens: 2856 | latency: 7.58s | finish: stop
- error: none

## Input

Owner goal: Week 1, 6 posts, minimal spend. Approved tracked links exist for 2 looks (Levi's tee, Beyoung jeans). Build the weekly plan: assignments (which specialist does what), gates, and the reach:conversion mix.

## Output

```json
{
  "week": "Week 1",
  "goal": "6 posts, minimal spend (Month-1 cap <= INR 500; plan uses INR 0 paid unless owner approves otherwise). Approved tracked links exist for 2 looks (Levi's tee, Beyoung jeans) [VERIFIED per owner message].",
  "assignments": [
    {"agent_id": "product_sourcer", "task": "Build truth blocks for the 2 approved looks (Levi's tee, Beyoung jeans): price, stock, fabric, commission, cookie window — mark UNKNOWN where unverified. Identify 2-3 more product candidates for the 4 non-link posts (no spend).", "gate": "None (research output feeds content roles)", "due": "Day 1"},
    {"agent_id": "competitor_scout", "task": "Review course lesson packs (compititor-research/course-wearing-diaries/modules) + 2-3 competitor pages for Week 1 hook/format reference. Reference only, no 1:1 copying.", "gate": "None", "due": "Day 1"},
    {"agent_id": "hook_writer", "task": "Draft hooks for all 6 posts using F1–F6 course formats. 2 conversion posts anchored to approved tracked links; 4 reach posts.", "gate": "compliance_checker review before script lock", "due": "Day 2"},
    {"agent_id": "scriptwriter", "task": "Write 6 faceless scripts (flat-lay, hanger, hands-only, text/voiceover cards only — no face/eyes on camera). Conversion scripts include ASCI disclosure in first caption line + on-screen overlay plan for >= 1/3 runtime.", "gate": "compliance_checker review", "due": "Day 2-3"},
    {"agent_id": "outfit_planner", "task": "Plan 5-look outfit sets for the 2 conversion posts (Levi's tee look, Beyoung jeans look) + 1 reach lookbook post.", "gate": "None", "due": "Day 2"},
    {"agent_id": "ai_lookbook_producer", "task": "Generate AI concept visuals for the lookbook post: featureless faceless male model, plain background, 'AI concept' label on-screen >= 1/3 runtime. No fake try-on claims.", "gate": "media_generation gate + compliance_checker (AI labels)", "due": "Day 3-4"},
    {"agent_id": "editor_copilot", "task": "Edit plans for all 6 posts: shot list, overlay timing (ASCI overlay >= 1/3 runtime on conversion posts), voiceover/text-card notes. CapCut/Google Flow excluded from tooling.", "gate": "compliance_checker review", "due": "Day 4"},
    {"agent_id": "caption_seo", "task": "Captions for 6 posts; disclosure first line on the 2 conversion posts; CTA: tracked link only where affiliated=true [per affiliate_ops confirmation]; reach posts get non-link CTA.", "gate": "compliance_checker review", "due": "Day 4"},
    {"agent_id": "affiliate_ops", "task": "Re-verify the 2 approved tracked links (affiliated=true, campaign social permission, cookie window) before any conversion post is scheduled. If verification fails, swap conversion slot to reach CTA.", "gate": "Owner confirmation of link status before publish", "due": "Day 3"},
    {"agent_id": "compliance_checker", "task": "Gate-review all hooks, scripts, edit plans, captions, AI visuals. Check: ASCI disclosure, faceless rules, AI labels, no fake claims. Any FIX/BLOCK goes back to owning agent, then re-check before publish.", "gate": "Compliance gate on every asset", "due": "Day 5"},
    {"agent_id": "analyst", "task": "Set up KPI ledger tabs (google_sheets) for Week 1 tracking: post, format lane, views/saves at 72h. No data yet — Week 1 is baseline.", "gate": "None", "due": "Day 5"},
    {"agent_id": "dm_concierge", "task": "Draft reply templates for product queries ('where to buy' etc.). No auto-DM promised; every outbound DM needs owner approval.", "gate": "Owner approval for any outbound DM", "due": "Day 5"},
    {"agent_id": "experiment_designer", "task": "Propose one Week 2 one-variable reach-lane experiment (e.g. hook style), 72h measurement checkpoint. Waits for Week 1 data unless owner asks to start earlier.", "gate": "Owner approval", "due": "Day 6 (proposal only)"},
    {"agent_id": "owner (human)", "task": "Approve this plan via Telegram; publish all 6 posts personally; approve any spend (none planned) and any outbound DM. Log approvals in approval log.", "gate": "owner_plan_approval", "due": "Day 1 (plan), ongoing"}
  ],
  "escalations": [
    {"issue": "Publishing: all 6 posts require owner manual publish — instagram_publish connector status UNKNOWN; owner publishes regardless.", "owner_question": "Confirm you will publish manually and confirm preferred posting times for the 6 slots."},
    {"issue": "Connector status: cuelinks_affiliate and google_sheets auth status UNKNOWN in this draft.", "owner_question": "Confirm cuelinks_affiliate is authenticated (needed for tracked-link verification) and google_sheets is accessible for the KPI ledger. If not, status = BLOCKED_CONNECTOR for those items."},
    {"issue": "Only 2 approved tracked links exist; 4 posts have no monetised link.", "owner_question": "Confirm the 4 non-link posts run as reach CTAs (save/share/follow) with no earning-link claims."}
  ],
  "status": "DRAFT — awaiting owner_plan_approval. Nothing published, sent or verified. Reach:conversion mix: 4 reach : 2 conversion (~2:1). Planned spend: INR 0 (cap INR 500 intact). Build order followed: product_sourcer -> competitor_scout -> hook_writer + scriptwriter -> analyst -> dm_concierge; growth/experiment roles on standby until 30 days of data unless owner asks."
}
```
