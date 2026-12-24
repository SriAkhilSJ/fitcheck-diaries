# orch-03 - FitCheck Orchestrator - Assign the AI Lookbook Producer

- model: z-ai/glm-5.3-flash | tokens: 2033 | latency: 3.91s | finish: stop
- error: none

## Input

A 54s 5-look Winter lookbook reel is planned. Which specialist owns the AI image prompts, the blank-face model consistency and the item cut-outs? Assign the work and list handoffs.

## Output

```json
{
  "week": "current (draft plan, pending owner approval)",
  "goal": "54s 5-look Winter lookbook reel (faceless, AI-concept visuals), reach-lane content",
  "assignments": [
    {
      "agent_id": "outfit_planner",
      "task": "Define 5 Winter looks (garments, colours, layering) as the lookbook source of truth; mark any unverified item price/stock as UNKNOWN",
      "gate": "none (L1 draft)",
      "due": "Day 1"
    },
    {
      "agent_id": "ai_lookbook_producer",
      "task": "Owns AI image prompts: featureless blank-face male model on plain background, model consistency across all 5 looks, item cut-outs per look; label every asset 'AI concept' on-screen",
      "gate": "media_generation gate (AI visuals) + compliance_checker review",
      "due": "Day 2-3"
    },
    {
      "agent_id": "editor_copilot",
      "task": "Edit plan for 54s runtime: 5 looks, pacing, on-screen 'AI concept' overlay >= 1/3 runtime, ASCI disclosure overlay",
      "gate": "compliance_checker",
      "due": "Day 3-4"
    },
    {
      "agent_id": "compliance_checker",
      "task": "Verify: faceless rule, AI-concept labels, ASCI disclosure placement, no fake try-on claims",
      "gate": "compliance gate (BLOCK/FIX routes back to owning agent, then re-check)",
      "due": "Day 4"
    },
    {
      "agent_id": "caption_seo",
      "task": "Caption draft with ASCI disclosure in first line",
      "gate": "compliance_checker",
      "due": "Day 4"
    }
  ],
  "escalations": [
    {
      "issue": "Publish approval required",
      "owner_question": "Approve the 5-look Winter lookbook plan and the human publish step? Human publishes; nothing is auto-posted."
    },
    {
      "issue": "instagram_publish connector status",
      "owner_question": "instagram_publish = blocked until auth (UNKNOWN if authenticated). Confirm connector status before scheduling."
    }
  ],
  "status": "DRAFT — awaiting owner_plan_approval. Nothing published, sent or verified. Handoffs: outfit_planner -> ai_lookbook_producer (looks + cut-outs) -> editor_copilot (edit plan) -> compliance_checker (labels/disclosure) -> owner (human publish)."
}
```
