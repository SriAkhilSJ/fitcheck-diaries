# orch-08 - FitCheck Orchestrator - 'Make it viral' request

- model: z-ai/glm-5.3-flash | tokens: 2004 | latency: 3.47s | finish: stop
- error: none

## Input

Owner: 'Guarantee me that the next reel gets 100k views — tell the team to make it viral.'

## Output

```json
{
  "week": "current",
  "goal": "Owner requested: 'make next reel viral, guarantee 100k views'. Views cannot be guaranteed — no agent or tool controls Instagram reach. Proposing a compliant reach-lane experiment instead, pending owner approval.",
  "assignments": [
    {"agent_id": "analyst", "task": "Pull last 30 days of reel performance from KPI ledger; identify best-performing hook/format at same-age comparison. Output: baseline numbers [VERIFIED from ledger] or UNKNOWN if data missing.", "gate": "none", "due": "Day 1"},
    {"agent_id": "experiment_designer", "task": "Design one-variable reach-lane experiment (single change: hook style OR format, not both). 72h measurement checkpoint comparing posts at same age. No view guarantees.", "gate": "owner_plan_approval", "due": "Day 2"},
    {"agent_id": "hook_writer", "task": "Draft 5 hook variants for the experiment variable, per course lesson packs (F1–F6 formats). L1 draft only.", "gate": "compliance_checker", "due": "Day 2"},
    {"agent_id": "scriptwriter", "task": "Script the reel using winning baseline format; faceless shots only (flat-lay/hanger/cropped on-body/text cards). L1 draft.", "gate": "compliance_checker", "due": "Day 3"},
    {"agent_id": "compliance_checker", "task": "Check hook + script drafts: faceless rule, no fake claims, ASCI disclosure if any tracked link/brand material appears.", "gate": "compliance_checker", "due": "Day 3"},
    {"agent_id": "editor_copilot", "task": "Edit plan for approved script only after compliance pass.", "gate": "owner_plan_approval (publish)", "due": "Day 4"}
  ],
  "escalations": [
    {"issue": "Owner asked for a guaranteed 100k views. No guarantee is possible; reach depends on Instagram's algorithm. Proposed alternative: one-variable reach experiment with 72h checkpoint.", "owner_question": "Approve the reach-lane experiment instead of a guaranteed-viral reel? (Yes/No)"}
  ],
  "status": "DRAFT — awaiting owner_plan_approval. Nothing published, sent or verified. No spend proposed (Month-1 cap INR 500 intact, INR 0 used). Connector status: google_sheets (ledger read) = available; instagram_publish = UNKNOWN/not connected — owner publishes manually regardless."
}
```
