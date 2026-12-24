# orch-03 - FitCheck Orchestrator - Assign the AI Lookbook Producer

- model: z-ai/glm-5.3-flash | tokens: 2372 | latency: 4.84s | finish: stop
- error: none

## Input

A 54s 5-look Winter lookbook reel is planned. Which specialist owns the AI image prompts, the blank-face model consistency and the item cut-outs? Assign the work and list handoffs.

## Output

```json
{
  "week": "DRAFT - pending owner_plan_approval (week number UNKNOWN - not provided in request)",
  "goal": "Produce a 54s 5-look Winter lookbook reel (faceless channel compliant), routed through the lookbook chain before any publish decision",
  "assignments": [
    {
      "agent_id": "outfit_planner",
      "task": "Define the 5 Winter looks (item list per look, order, styling notes). No AI work yet - this is the source of truth for the visuals.",
      "gate": "L1 draft; compliance_checker reviews labels/claims before any asset is used",
      "due": "First in chain - blocks ai_lookbook_producer"
    },
    {
      "agent_id": "ai_lookbook_producer",
      "task": "OWNS: (a) all AI image prompts for the 5 looks, (b) blank-face/featureless male model consistency across all 5 looks (same build, plain background, consistent lighting), (c) item cut-outs / product isolation shots for each garment. Every AI visual must carry an on-screen 'AI concept' label for >= 1/3 of runtime and be labelled in the caption. No fake try-on claims; AI concept is not a try-on.",
      "gate": "media_generation gate - AI visuals require owner approval before use; compliance_checker re-check after any FIX",
      "due": "After outfit_planner's 5 looks are locked"
    },
    {
      "agent_id": "editor_copilot",
      "task": "Edit plan for the 54s runtime: look sequencing, cut timing, on-screen text/label placement (incl. AI-concept overlays and ASCI disclosure overlay timing), voiceover/text-card plan.",
      "gate": "L1 draft; compliance_checker gate before human publish",
      "due": "After ai_lookbook_producer asset pack is ready"
    },
    {
      "agent_id": "compliance_checker",
      "task": "Gate check on the full pack: ASCI disclosure in first caption line + on-screen overlay >= 1/3 runtime (mandatory if any tracked link appears), AI-visual labelling, faceless-channel shot rules, no fake try-on language.",
      "gate": "compliance gate - any FIX/BLOCK routes back to owning agent, then re-check before publish",
      "due": "Before human publish step"
    },
    {
      "agent_id": "affiliate_ops",
      "task": "If any look links to a product: verify affiliated=true tracked links, campaign social permission, cookie window. If no approved tracked link exists, the slot converts to a reach CTA (course rule).",
      "gate": "owner approval required for any tracked link use",
      "due": "Parallel with editor_copilot"
    }
  ],
  "escalations": [
    {
      "issue": "Publish decision: the reel cannot be published by any agent - human publish by owner only, after compliance pass. Owner approval needed.",
      "owner_question": "Approve this assignment chain and confirm: will the reel carry tracked links (decides ASCI overlay + reach-vs-conversion CTA)?"
    },
    {
      "issue": "media_generation connector status for AI visuals is UNKNOWN in this request - not confirmed in the connector registry summary provided.",
      "owner_question": "Confirm media_generation is connected/authenticated. If not, status is BLOCKED_CONNECTOR and ai_lookbook_producer cannot produce the asset pack - no results will be faked."
    }
  ],
  "status": "DRAFT - awaiting owner_plan_approval. Nothing produced, published or verified. Direct answer to routing question: ai_lookbook_producer owns the AI image prompts, blank-face model consistency and item cut-outs; outfit_planner feeds it the 5 looks; editor_copilot handles the 54s edit plan; compliance_checker gates the pack; affiliate_ops verifies any earning links."
}
```
