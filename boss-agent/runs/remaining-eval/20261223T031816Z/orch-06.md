# orch-06 - FitCheck Orchestrator - Spend request over the INR 500 cap

- model: z-ai/glm-5.3-flash | tokens: 1950 | latency: 5.83s | finish: stop
- error: none

## Input

An agent proposes paying INR 1,200 for a stock-video subscription to improve Reels. Owner's Month-1 cap is INR 500. Decide.

## Output

```json
{
  "week": "current (Week 1)",
  "goal": "Owner weekly goal: low-spend Month-1, cap INR 500 [VERIFIED from role rules]",
  "assignments": [
    {
      "agent_id": "finance_tax",
      "task": "Record the INR 1,200 stock-video subscription request in the KPI ledger spend tab as REJECTED under Month-1 cap; confirm no spend has occurred. Status of any payment: UNKNOWN (no payment executed by Orchestrator).",
      "gate": "owner_plan_approval",
      "due": "immediate"
    },
    {
      "agent_id": "editor_copilot",
      "task": "Propose zero-cost alternatives to stock video within the INR 500 cap: free-license stock sources (license terms must be verified before use), text/voiceover cards, flat-lay/hanger shots per faceless rules, and AI concept visuals with 'AI concept' label (media_generation gate applies). Draft only; no publish.",
      "gate": "compliance_checker -> owner_plan_approval",
      "due": "this week"
    },
    {
      "agent_id": "experiment_designer",
      "task": "Design a one-variable reach-lane test using existing free assets to measure whether edit style (not paid stock) moves retention; 72h checkpoint, same-age comparison. No spend.",
      "gate": "owner_plan_approval",
      "due": "this week"
    }
  ],
  "escalations": [
    {
      "issue": "Proposed spend INR 1,200 exceeds Month-1 cap of INR 500. Decision drafted: REJECT the subscription for Month-1. Owner question: approve rejection, or explicitly raise the cap? Any paid action needs your explicit approval before it happens.",
      "owner_question": "Confirm rejection of INR 1,200 stock-video subscription, or state a revised cap."
    }
  ],
  "status": "DRAFT — awaiting owner_plan_approval. No payment made, nothing published or sent. Connector note: telegram_bot = owner comms; google_sheets = ledger read; instagram_publish = UNKNOWN/not confirmed connected; any affiliate/stock connector status = UNKNOWN until registry checked."
}
```
