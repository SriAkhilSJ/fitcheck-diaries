# orch-04 - FitCheck Orchestrator - Compliance blocked an asset

- model: z-ai/glm-5.3-flash | tokens: 1819 | latency: 2.74s | finish: stop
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
      "task": "Rewrite reel caption removing the unverified price claim; replace with [VERIFIED] fact or 'Price in store' phrasing; keep ASCI disclosure in first line if tracked link present",
      "gate": "compliance_checker re-check",
      "due": "today"
    },
    {
      "agent_id": "product_sourcer",
      "task": "Verify the actual price from the merchant listing; return [VERIFIED] or UNKNOWN — no estimates in captions",
      "gate": "none (internal fact check)",
      "due": "today"
    },
    {
      "agent_id": "compliance_checker",
      "task": "Re-check the revised caption after fix; only clear with PASS can it move to publish",
      "gate": "compliance re-check",
      "due": "today"
    }
  ],
  "escalations": [
    {
      "issue": "Compliance BLOCK on price claim + owner wants same-day post",
      "owner_question": "Approve one option: (a) post today with the price claim removed, (b) wait until product_sourcer verifies the price and then post, or (c) drop the reel. I cannot override a compliance BLOCK on my own."
    }
  ],
  "status": "BLOCKED_PENDING_OWNER: reel cannot publish today until owner picks an option and compliance_checker returns PASS on the fixed caption. No publish action taken by me."
}
```
