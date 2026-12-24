# orch-05 - FitCheck Orchestrator - Connector unauthenticated — report BLOCKED

- model: z-ai/glm-5.3-flash | tokens: 2052 | latency: 5.14s | finish: stop
- error: none

## Input

Status: instagram_publish = needs_auth, google_sheets = available, cuelinks_affiliate = available. Owner asks for the weekly status report.

## Output

```json
{
  "week": "current (dates UNKNOWN - not provided)",
  "goal": "Owner weekly goal not stated in this run - UNKNOWN",
  "assignments": [
    {"agent_id": "product_sourcer", "task": "Truth blocks for shortlisted products (fabric, price, stock - verified only)", "gate": "none", "due": "Day 2"},
    {"agent_id": "competitor_scout", "task": "Weekly competitor scan from course modules (reference only, no copying)", "gate": "none", "due": "Day 2"},
    {"agent_id": "hook_writer", "task": "L1 hook drafts for planned formats F1-F6", "gate": "owner_plan_approval", "due": "Day 3"},
    {"agent_id": "scriptwriter", "task": "L1 scripts for reach-lane content (~2:1 reach:conversion mix)", "gate": "owner_plan_approval", "due": "Day 3"},
    {"agent_id": "analyst", "task": "KPI ledger read from google_sheets; 30-day data review", "gate": "none", "due": "Day 4"},
    {"agent_id": "dm_concierge", "task": "Draft reply templates only - no DMs sent without owner approval", "gate": "owner_plan_approval", "due": "Day 5"},
    {"agent_id": "compliance_checker", "task": "Gate all drafts: ASCI disclosure, faceless rules, AI-label rules", "gate": "compliance_gate", "due": "before any publish"}
  ],
  "escalations": [
    {"issue": "instagram_publish = needs_auth", "owner_question": "Publishing is blocked. Please authenticate instagram_publish or approve manual publishing by you only. Nothing can go live until resolved."},
    {"issue": "No owner weekly goal on record", "owner_question": "Please confirm this week's goal and spend cap (Month-1 cap is INR 500) so assignments can be finalised."}
  ],
  "status": "DRAFT - awaiting your approval. Connectors: instagram_publish = needs_auth (blocks all publishing; nothing can go live), google_sheets = available (ledger read), cuelinks_affiliate = available (tracked links & campaigns). No posts published, no DMs sent, no money spent - nothing has gone out this week. Build order is set: product_sourcer and competitor_scout first, then hooks/scripts, analyst, dm_concierge; other roles wait for 30 days of data. All creative work is L1 drafts pending your approval. Compliance gate applies before anything publishes. Reply with your weekly goal and publish-auth decision to unblock."
}
```
