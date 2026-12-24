# orch-05 - FitCheck Orchestrator - Connector unauthenticated — report BLOCKED

- model: z-ai/glm-5.3-flash | tokens: 2339 | latency: 5.51s | finish: stop
- error: none

## Input

Status: instagram_publish = needs_auth, google_sheets = available, cuelinks_affiliate = available. Owner asks for the weekly status report.

## Output

```json
{
  "week": "UNKNOWN (owner to confirm week number/dates)",
  "goal": "Owner requested weekly status report. Weekly performance goal for this week: UNKNOWN — not yet provided by owner. DRAFT plan below awaits owner_plan_approval.",
  "assignments": [
    {"agent_id": "product_sourcer", "task": "Build truth blocks for this week's planned products (price, fabric, stock) via google_sheets ledger reads; no external claims", "gate": "none (research only)", "due": "Day 1"},
    {"agent_id": "competitor_scout", "task": "Update competitor watchlist for the week from course module references; reference material not copied 1:1", "gate": "none (research only)", "due": "Day 1-2"},
    {"agent_id": "hook_writer", "task": "Draft hooks for the week's content mix (~2:1 reach:conversion per course routing)", "gate": "compliance_checker review before any use", "due": "Day 2-3"},
    {"agent_id": "scriptwriter", "task": "Draft faceless-format scripts (F1-F6 formats; flat-lay/hanger/cropped/AI-concept shots only)", "gate": "compliance_checker review before any use", "due": "Day 2-3"},
    {"agent_id": "analyst", "task": "Read KPI ledger tabs via google_sheets; report leading/lagging KPIs. 30-day data: UNKNOWN until analyst confirms what exists", "gate": "none (read-only)", "due": "Day 2"},
    {"agent_id": "dm_concierge", "task": "STANDBY — no DM sending. Any reply drafts require owner approval; no auto-DM promises", "gate": "owner_plan_approval for any outbound DM", "due": "on hold"},
    {"agent_id": "all_other_roles", "task": "WAIT — per build order, remaining 13 roles wait for 30 days of data unless owner asks otherwise", "gate": "owner_plan_approval to activate early", "due": "on hold"}
  ],
  "escalations": [
    {"issue": "instagram_publish = needs_auth. Nothing can be published to Instagram by anyone until owner completes auth. No publish has occurred and none is scheduled. Owner question: Will you authenticate instagram_publish this week, or should the plan stay draft-only?", "owner_question": "Authenticate instagram_publish now?"},
    {"issue": "Weekly goal not stated. Owner question: What is this week's goal (e.g. reach vs conversion mix, follower target)?", "owner_question": "Confirm weekly goal and week dates."},
    {"issue": "Month-1 spend cap INR 500: no paid action is planned or approved. Any paid action will be flagged to owner BEFORE it happens.", "owner_question": "Confirm no paid actions this week?"}
  ],
  "status": "DRAFT — awaiting owner_plan_approval. Connector summary: google_sheets = available (enables KPI ledger + calendar read); cuelinks_affiliate = available (enables tracked earning links & campaign checks — only affiliated=true links may be called earning links); instagram_publish = needs_auth (BLOCKED — enables nothing until auth; no publishing possible). Nothing has been published, sent, or verified by the Orchestrator. All assignments above are proposals for owner approval. Metrics for the week: UNKNOWN until analyst reports from the ledger."
}
```
