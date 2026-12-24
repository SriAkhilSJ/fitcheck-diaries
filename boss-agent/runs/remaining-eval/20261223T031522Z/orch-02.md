# orch-02 - FitCheck Orchestrator - Conversion slot without an approved link

- model: z-ai/glm-5.3-flash | tokens: 2219 | latency: 8.8s | finish: stop
- error: none

## Input

Owner asks: 'Put a Comment JACKET price list post tomorrow — I'll sort the links later.' No approved tracked link exists for that keyword. Decide and brief the team.

## Output

```json
{
  "week": "current-week (per 30-day calendar slot: tomorrow)",
  "goal": "Comment JACKET price-list post tomorrow — owner will sort links later. No approved tracked link exists for that keyword, so this ships as a REACH-lane post (no earning-link claims), not a conversion slot.",
  "assignments": [
    {
      "agent_id": "product_sourcer",
      "task": "Build truth blocks for the Comment JACKET price list: product names, prices, merchant names, stock status. Mark every unverified field UNKNOWN. No affiliate/earning claims — no approved tracked link exists for this keyword.",
      "gate": "none (internal draft)",
      "due": "today, before editor handoff"
    },
    {
      "agent_id": "caption_seo",
      "task": "Draft caption from product_sourcer truth blocks. CTA = 'Comment JACKET and we'll share details' — do NOT promise auto-DM, tracked links, or prices-as-offers. No earning-link language until links are approved.",
      "gate": "compliance_checker",
      "due": "today"
    },
    {
      "agent_id": "storyboarder",
      "task": "Format plan for a price-list carousel/post using allowed faceless shots (flat-lay, hanger, text cards). No face, no fake try-on.",
      "gate": "compliance_checker",
      "due": "today"
    },
    {
      "agent_id": "compliance_checker",
      "task": "Re-check: no fake prices, no earning-link claims, no auto-DM promise, faceless rules met. ASCI disclosure only needed if tracked/brand material appears — currently none, confirm.",
      "gate": "compliance_checker",
      "due": "before owner approval"
    },
    {
      "agent_id": "dm_concierge",
      "task": "STANDBY ONLY. Prepare reply drafts for 'JACKET' comments that share info WITHOUT links or DM automation promises. Do not enable any auto-DM. Owner decides reply flow once links exist.",
      "gate": "owner_plan_approval",
      "due": "tomorrow"
    }
  ],
  "escalations": [
    {
      "issue": "No approved tracked link for 'JACKET' keyword. Per plan rule, this post is swapped to a reach CTA (comment capture). Do you want (a) ship tomorrow as reach-only, or (b) wait until affiliate_ops gets an approved Cuelinks link (then it becomes a conversion slot with ASCI disclosure)?",
      "owner_question": "Confirm: ship reach-only tomorrow, or hold for tracked link?"
    },
    {
      "issue": "Publishing tomorrow requires your explicit approval at the human publish gate — nothing goes live from our side.",
      "owner_question": "Will you approve the final asset in-app before posting?"
    }
  ],
  "status": "DRAFT for owner approval. Connectors: google_sheets = ledger read (available); instagram_publish = blocked until auth — publishing stays with owner; cuelinks_affiliate = no approved tracked link for JACKET keyword (UNKNOWN campaign status until affiliate_ops checks). No paid spend involved; Month-1 cap INR 500 untouched. No work published or sent yet."
}
```
