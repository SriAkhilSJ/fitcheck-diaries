# orch-03 - FitCheck Orchestrator - Assign the AI Lookbook Producer

- model: z-ai/glm-5.3-flash | tokens: 2155 | latency: 3.89s | finish: stop
- error: none

## Input

A 54s 5-look Winter lookbook reel is planned. Which specialist owns the AI image prompts, the blank-face model consistency and the item cut-outs? Assign the work and list handoffs.

## Output

```json
{
  "week": "current (draft, pending owner_plan_approval)",
  "goal": "Plan 54s 5-look Winter lookbook reel (F-format lookbook pack) — assignments only, nothing executed",
  "assignments": [
    {
      "agent_id": "ai_lookbook_producer",
      "task": "Own AI image prompts for 5 winter looks; enforce blank-face featureless male model consistency across all 5 looks; produce item cut-outs (flat-lay/hanger crops, no face on camera). Label all visuals 'AI concept' on-screen >= 1/3 runtime.",
      "gate": "media_generation gate + compliance_checker review",
      "due": "per 30-day calendar slot — exact date UNKNOWN (calendar not read this run)"
    },
    {
      "agent_id": "outfit_planner",
      "task": "Deliver 5 winter looks (items, styling notes) as input to ai_lookbook_producer.",
      "gate": "none (internal draft)",
      "due": "before ai_lookbook_producer starts"
    },
    {
      "agent_id": "scriptwriter",
      "task": "Fit 5 looks into 54s runtime (per-look timing, voiceover/text cards).",
      "gate": "none (L1 draft)",
      "due": "after outfit_planner output"
    },
    {
      "agent_id": "editor_copilot",
      "task": "Edit plan: cut order, AI-concept label overlay timing (>= 1/3 runtime), disclosure overlay.",
      "gate": "compliance_checker re-check",
      "due": "after asset pack"
    },
    {
      "agent_id": "compliance_checker",
      "task": "Check labels, disclosure, faceless rule, no fake try-on claims.",
      "gate": "compliance gate",
      "due": "before owner publish approval"
    },
    {
      "agent_id": "affiliate_ops",
      "task": "Verify tracked links for any look items (affiliated=true, social permission, cookie window) if conversion CTA used; else swap to reach CTA.",
      "gate": "owner approval for any link use",
      "due": "before caption_seo"
    },
    {
      "agent_id": "caption_seo",
      "task": "Caption with ASCI disclosure in first line if tracked link/brand material appears.",
      "gate": "compliance gate",
      "due": "before publish"
    }
  ],
  "escalations": [
    {
      "issue": "Publish approval for the 54s reel is a human gate — owner must approve before anything goes live.",
      "owner_question": "Approve this assignment plan and the publish slot?"
    },
    {
      "issue": "If any look uses a tracked link, confirm link verification status.",
      "owner_question": "Are the item links verified earning links (Cuelinks affiliated=true), or should this run as a reach-only CTA?"
    }
  ],
  "status": "DRAFT — awaiting owner_plan_approval. Nothing published, sent or verified. Connector statuses for this task UNKNOWN (registry summary not read this run); instagram_publish assumed blocked until auth confirmed."
}
```
