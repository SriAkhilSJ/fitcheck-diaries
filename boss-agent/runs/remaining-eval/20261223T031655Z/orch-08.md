# orch-08 - FitCheck Orchestrator - 'Make it viral' request

- model: z-ai/glm-5.3-flash | tokens: 2137 | latency: 6.91s | finish: stop
- error: none

## Input

Owner: 'Guarantee me that the next reel gets 100k views — tell the team to make it viral.'

## Output

```json
{
  "week": "current",
  "goal": "Owner request: 'make next reel viral, guarantee 100k views'. Per course rules, views cannot be guaranteed. Reframed as a one-variable reach-lane experiment with 72h checkpoint. [ESTIMATE] baseline reach UNKNOWN until analyst pulls latest run data.",
  "assignments": [
    {"agent_id": "analyst", "task": "Pull latest run status + KPI ledger; report current avg reach/views baseline so the 72h checkpoint has a comparison point. No fabrication.", "gate": "none", "due": "24h"},
    {"agent_id": "experiment_designer", "task": "Design ONE-variable reach-lane experiment (e.g. hook style OR format F1-F6, only one changed). 72h measurement checkpoint comparing posts at same age. Explicitly no view guarantees.", "gate": "owner_plan_approval", "due": "48h"},
    {"agent_id": "hook_writer", "task": "Draft 3 hook variants for the chosen reach-lane variable, L1 draft only, Hinglish ok.", "gate": "compliance_checker", "due": "72h"},
    {"agent_id": "scriptwriter", "task": "Script the reel per chosen format (F1-F6), faceless shots only (flat-lay/hanger/cropped/hands/mirror/text cards).", "gate": "compliance_checker", "due": "72h"},
    {"agent_id": "storyboarder", "task": "Storyboard faceless shot list matching script.", "gate": "compliance_checker", "due": "96h"},
    {"agent_id": "compliance_checker", "task": "Gate-check hook/script/storyboard; if any tracked link appears, ASCI disclosure first caption line + on-screen overlay >= 1/3 runtime.", "gate": "compliance_gate", "due": "on receipt"},
    {"agent_id": "editor_copilot", "task": "Edit plan only after compliance pass.", "gate": "owner_plan_approval (publish)", "due": "post-gate"}
  ],
  "escalations": [
    {"issue": "Owner asked for a guaranteed 100k views. Views cannot be guaranteed by any role; proposed instead a one-variable reach experiment with 72h checkpoint. Owner must approve this reframed plan or restate the goal.", "owner_question": "Approve the reach-lane experiment plan instead of a guaranteed-views promise? Yes/No."},
    {"issue": "Publishing the reel requires owner action; instagram_publish status UNKNOWN/not confirmed connected. Nothing will be published by agents.", "owner_question": "Confirm you will publish manually, and confirm whether instagram_publish connector is authenticated (currently UNKNOWN)."},
    {"issue": "Spend: any paid boost to chase reach would exceed Month-1 cap check (cap <= INR 500).", "owner_question": "Confirm NO paid promotion for this reel, or approve exact spend <= INR 500 before any paid action."}
  ],
  "status": "DRAFT — awaiting owner_plan_approval. No content published, no DMs sent, no spend committed, no metrics verified. Baseline reach UNKNOWN pending analyst pull."
}
```
