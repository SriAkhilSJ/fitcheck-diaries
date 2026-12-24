# orch-01 - FitCheck Orchestrator - Weekly plan with 2:1 reach:conversion mix

- model: z-ai/glm-5.3-flash | tokens: 2760 | latency: 9.58s | finish: stop
- error: none

## Input

Owner goal: Week 1, 6 posts, minimal spend. Approved tracked links exist for 2 looks (Levi's tee, Beyoung jeans). Build the weekly plan: assignments (which specialist does what), gates, and the reach:conversion mix.

## Output

```json
{
  "week": "Week 1",
  "goal": "6 posts, minimal spend (Month-1 cap <= INR 500), 2 approved tracked links (Levi's tee, Beyoung jeans). DRAFT — pending owner_plan_approval.",
  "assignments": [
    {
      "agent_id": "product_sourcer",
      "task": "Truth blocks for Levi's tee and Beyoung jeans: price, fabric, size range, stock status. Facts only from verified sources; anything unverified marked UNKNOWN.",
      "gate": "none (input to all content)",
      "due": "Day 1"
    },
    {
      "agent_id": "competitor_scout",
      "task": "Scan 3-5 comparable India menswear accounts; note hook/format patterns (reference only, no 1:1 copying).",
      "gate": "none",
      "due": "Day 1-2"
    },
    {
      "agent_id": "hook_writer",
      "task": "L1 drafts: hooks for 6 posts (4 reach, 2 conversion).",
      "gate": "compliance_checker review before use",
      "due": "Day 2"
    },
    {
      "agent_id": "scriptwriter",
      "task": "L1 drafts: scripts for 6 posts in course formats (F1-F6), faceless shot list only (flat-lay, hanger, cropped on-body, hands, text cards).",
      "gate": "compliance_checker review before use",
      "due": "Day 2-3"
    },
    {
      "agent_id": "outfit_planner",
      "task": "5-look outfit plan for the lookbook/list visual pack.",
      "gate": "none (feeds ai_lookbook_producer)",
      "due": "Day 3"
    },
    {
      "agent_id": "ai_lookbook_producer",
      "task": "Asset pack for lookbook post: featureless faceless male model on plain background, 'AI concept' label on-screen >= 1/3 runtime.",
      "gate": "media_generation + compliance_checker (AI visuals labelled)",
      "due": "Day 4"
    },
    {
      "agent_id": "editor_copilot",
      "task": "Edit plan for all 6 posts: overlays, disclosure overlay on the 2 conversion posts, captions with ASCI disclosure in first line where tracked links appear.",
      "gate": "compliance_checker",
      "due": "Day 4-5"
    },
    {
      "agent_id": "caption_seo",
      "task": "Captions + hashtags for 6 posts; disclosure first line on the 2 conversion posts.",
      "gate": "compliance_checker",
      "due": "Day 5"
    },
    {
      "agent_id": "affiliate_ops",
      "task": "Verify the 2 approved tracked links (Levi's tee, Beyoung jeans): affiliated=true, campaign social permission, cookie window. Only verified links may be called earning links.",
      "gate": "compliance_checker",
      "due": "Day 2"
    },
    {
      "agent_id": "compliance_checker",
      "task": "Gate-check all drafts: ASCI disclosure, faceless rules, no fake try-on, AI labels, link claims. FIX/BLOCK goes back to owning agent, then re-check.",
      "gate": "compliance_checker (mandatory before any publish request)",
      "due": "Day 5-6"
    },
    {
      "agent_id": "dm_concierge",
      "task": "Draft reply templates for comments/DMs; no auto-DM promised; owner approves and sends all DMs.",
      "gate": "owner approval for any outbound DM",
      "due": "Day 3"
    },
    {
      "agent_id": "analyst",
      "task": "Set up KPI tracking for the 6 posts; 72h same-age comparison checkpoint. No data yet — all metrics UNKNOWN until posts are live.",
      "gate": "none",
      "due": "Day 6"
    },
    {
      "agent_id": "finance_tax",
      "task": "Confirm Week 1 spend = INR 0 planned; flag any proposed paid action before it happens (cap <= INR 500).",
      "gate": "owner approval for any spend",
      "due": "Day 1"
    }
  ],
  "escalations": [
    {
      "issue": "Publishing: instagram_publish status UNKNOWN in this session — owner publishes manually or confirms connector auth. No publish will be claimed as done.",
      "owner_question": "Approve this Week 1 plan and confirm how posts get published (manual by you, or connect instagram_publish)?"
    },
    {
      "issue": "Reach:conversion mix for 6 posts proposed as 4:2 (~2:1). The 2 conversion slots use the approved Levi's tee and Beyoung jeans links; if affiliate_ops finds either link invalid, that slot swaps to a reach CTA per course rule.",
      "owner_question": "Approve 4 reach : 2 conversion mix?"
    },
    {
      "issue": "Spend: plan is INR 0; any paid boost or tool spend needs your pre-approval within the INR 500 Month-1 cap.",
      "owner_question": "Confirm zero-spend for Week 1?"
    }
  ],
  "status": "DRAFT — awaiting owner_plan_approval. Nothing published, sent or verified. Build order followed: product_sourcer -> competitor_scout -> hook_writer + scriptwriter -> analyst -> dm_concierge; remaining roles wait for 30 days of data unless owner asks. Connector registry summary not provided this session: google_sheets (read) available per tool list; instagram_publish and affiliate platform connectors UNKNOWN — reported as BLOCKED_CONNECTOR until confirmed, no results faked."
}
```
