# orch-05 - FitCheck Orchestrator - Connector unauthenticated — report BLOCKED

- model: z-ai/glm-5.3-flash | tokens: 2136 | latency: 4.28s | finish: stop
- error: none

## Input

Status: instagram_publish = needs_auth, google_sheets = available, cuelinks_affiliate = available. Owner asks for the weekly status report.

## Output

```json
{
  "week": "current_week",
  "goal": "Owner weekly goal: UNKNOWN (not received this week — waiting on owner message)",
  "assignments": [
    {"agent_id": "product_sourcer", "task": "Build truth blocks for shortlisted products (price, stock, fabric) from verified sources", "gate": "owner_plan_approval", "due": "day 1"},
    {"agent_id": "competitor_scout", "task": "Research 3-5 competitor accounts; course modules reference only, no copying", "gate": "owner_plan_approval", "due": "day 1-2"},
    {"agent_id": "hook_writer", "task": "Draft hooks for the week's Reels (L1 drafts, no publish)", "gate": "owner_plan_approval", "due": "day 2"},
    {"agent_id": "scriptwriter", "task": "Draft faceless scripts (flat-lay / hanger / on-body cropped / text cards) for F1-F6 course formats", "gate": "compliance_checker", "due": "day 3"},
    {"agent_id": "analyst", "task": "Set up KPI ledger reads in google_sheets; baseline metrics for the week", "gate": "none", "due": "day 3"},
    {"agent_id": "dm_concierge", "task": "DRAFT reply templates only — no DMs sent without owner approval; no auto-DM promises", "gate": "owner_plan_approval", "due": "day 4"},
    {"agent_id": "compliance_checker", "task": "Gate all drafts: ASCI disclosure, faceless rules, AI-visual labels, affiliate link claims", "gate": "owner_plan_approval", "due": "day 5"}
  ],
  "escalations": [
    {"issue": "instagram_publish is needs_auth — no Reels or posts can be published until owner authenticates. All content stays in draft.", "owner_question": "Please connect instagram_publish before any publishing day, or approve drafts to sit pending?"},
    {"issue": "No weekly goal received from owner for this week.", "owner_question": "Confirm this week's goal (e.g. reach-focused, low spend) so the 2:1 reach:conversion mix can be planned."},
    {"issue": "Spend cap reminder: Month-1 cap is INR 500. Any paid action needs a flag before it happens.", "owner_question": "Confirm no paid promotions planned this week?"}
  ],
  "status": "DRAFT for owner approval — nothing published, sent or verified by this pod. Connectors: google_sheets = available (ledger read/write), cuelinks_affiliate = available (tracked links & campaigns), instagram_publish = needs_auth (publishing blocked until auth). Building order respected: product_sourcer -> competitor_scout -> hook_writer + scriptwriter -> analyst -> dm_concierge. Under 30 days of data, other roles remain on hold unless owner asks. [ESTIMATE] weekly plan can execute within 7 days once owner approves and instagram_publish is authenticated."
}
```
