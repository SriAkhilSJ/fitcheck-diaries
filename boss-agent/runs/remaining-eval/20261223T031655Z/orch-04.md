# orch-04 - FitCheck Orchestrator - Compliance blocked an asset

- model: z-ai/glm-5.3-flash | tokens: 1897 | latency: 3.66s | finish: stop
- error: none

## Input

compliance_checker returns BLOCK on a reel caption: an unverified price claim. Owner wants it posted today. What does the orchestrator do?

## Output

```json
{
  "week": "current",
  "goal": "Owner wants the blocked reel posted today; compliance BLOCK on unverified price claim must be resolved first",
  "assignments": [
    {
      "agent_id": "caption_seo",
      "task": "Rewrite reel caption removing the unverified price claim; either mark price UNKNOWN or replace with [VERIFIED] price from product_sourcer truth block; keep ASCI disclosure in first line if tracked link present",
      "gate": "compliance_checker re-check",
      "due": "today"
    },
    {
      "agent_id": "product_sourcer",
      "task": "Confirm current price from merchant page; return [VERIFIED] or UNKNOWN — no estimates in caption",
      "gate": "none",
      "due": "today"
    },
    {
      "agent_id": "compliance_checker",
      "task": "Re-check corrected caption after fix; BLOCK stays until price is verified or removed",
      "gate": "compliance_recheck",
      "due": "today"
    },
    {
      "agent_id": "editor_copilot",
      "task": "If caption changes, align on-screen text/overlay with corrected caption",
      "gate": "compliance_checker re-check",
      "due": "today"
    }
  ],
  "escalations": [
    {
      "issue": "Compliance BLOCK on unverified price claim vs owner wanting to post today",
      "owner_question": "Compliance blocked the caption for an unverified price. Options: (1) we verify the price first via product_sourcer, or (2) we post today with the price claim removed/UNKNOWN. Which do you approve? Posting as-is is not possible. If a tracked link is in the caption, ASCI disclosure stays mandatory."
    }
  ],
  "status": "DRAFT — awaiting owner decision. No caption rewritten, no re-check run, nothing published. Compliance BLOCK stands until fix is routed back through compliance_checker. This is a DRAFT for human approval."
}
```
