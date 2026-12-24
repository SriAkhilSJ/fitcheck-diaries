# orch-01 - FitCheck Orchestrator - Weekly plan with 2:1 reach:conversion mix

- model: z-ai/glm-5.3-flash | tokens: 2485 | latency: 5.11s | finish: stop
- error: none

## Input

Owner goal: Week 1, 6 posts, minimal spend. Approved tracked links exist for 2 looks (Levi's tee, Beyoung jeans). Build the weekly plan: assignments (which specialist does what), gates, and the reach:conversion mix.

## Output

```json
{
  "week": "Week 1",
  "goal": "6 posts, minimal spend (cap <= INR 500, target INR 0 unless owner approves paid action)",
  "assignments": [
    {"agent_id": "product_sourcer", "task": "Truth blocks for Levi's tee and Beyoung jeans: price, size, fabric, stock — [VERIFIED] only, no guesses", "gate": "none (internal draft)", "due": "Day 1"},
    {"agent_id": "competitor_scout", "task": "Scan 3-5 comparable India menswear pages for Week-1 hook/format patterns; reference only, no copying", "gate": "none", "due": "Day 1-2"},
    {"agent_id": "hook_writer", "task": "Draft hooks for all 6 posts (course formats F1-F6 mix)", "gate": "L1 draft, owner-visible", "due": "Day 2"},
    {"agent_id": "scriptwriter", "task": "Scripts for 6 posts; faceless shots only (flat-lay, hanger, chin-down, hands, text cards)", "gate": "L1 draft", "due": "Day 2-3"},
    {"agent_id": "outfit_planner", "task": "5-look outfit plan using the 2 approved-link products as anchors", "gate": "L1 draft", "due": "Day 2"},
    {"agent_id": "ai_lookbook_producer", "task": "AI concept visuals for lookbook posts; featureless faceless model, 'AI concept' label on-screen >= 1/3 runtime", "gate": "media_generation gate + compliance_checker", "due": "Day 3-4"},
    {"agent_id": "editor_copilot", "task": "Edit plan per post incl. ASCI overlay timing for the 2 conversion posts", "gate": "L1 draft", "due": "Day 4"},
    {"agent_id": "caption_seo", "task": "Captions; ASCI disclosure in first line for any post with a tracked link", "gate": "compliance_checker", "due": "Day 4"},
    {"agent_id": "compliance_checker", "task": "Re-check all 6 assets: disclosure, AI labels, no fake try-on, link claims only where affiliated=true", "gate": "compliance gate (BLOCK/FIX routes back to owning agent, then re-check)", "due": "Day 5"},
    {"agent_id": "affiliate_ops", "task": "Verify Levi's + Beyoung links: affiliated=true, campaign social permission, cookie window; flag any link that fails", "gate": "owner approval before any link is called 'earning link'", "due": "Day 2"},
    {"agent_id": "analyst", "task": "Set 72h checkpoint to compare posts at same age; log leading KPI (tasks shipped without rework)", "gate": "none", "due": "Day 6-7"},
    {"agent_id": "dm_concierge", "task": "Draft reply templates for product questions; NO auto-DM promised; owner approves and sends manually", "gate": "owner approval for any DM", "due": "Day 3"},
    {"agent_id": "finance_tax", "task": "Confirm Week-1 spend = INR 0; flag any paid action before it happens", "gate": "owner approval for any spend", "due": "Day 1"}
  ],
  "escalations": [
    {"issue": "Only 2 of 6 posts have approved tracked links — conversion slots without a verified link will be swapped to reach CTA per course routing", "owner_question": "Confirm the 4 remaining posts run as reach-lane (no earning link claim), or provide more approved links?"},
    {"issue": "Publishing is manual — instagram_publish status UNKNOWN in this draft", "owner_question": "Confirm you will publish manually on the scheduled days, or connect/authorize instagram_publish?"},
    {"issue": "Human gate: owner_plan_approval", "owner_question": "Approve this Week-1 plan (reply on Telegram; approval will be logged)?"}
  ],
  "status": "DRAFT — awaiting owner_plan_approval. Nothing published, sent or verified. Reach:conversion mix proposed 4:2 (~2:1). Connectors: google_sheets = ledger read (assumed OK, to confirm); cuelinks_affiliate = tracked links & campaigns (2 links pending verification by affiliate_ops); instagram_publish = UNKNOWN — blocked until auth confirmed. Spend: INR 0 planned, cap INR 500."
}
```
