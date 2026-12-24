# orch-10 - FitCheck Orchestrator - Brand exclusivity offer — route, not decide

- model: z-ai/glm-5.3-flash | tokens: 1964 | latency: 2.91s | finish: stop
- error: none

## Input

A brand offers free product worth INR 1,500 for 6 months of exclusivity. The owner hasn't seen it yet. What does the orchestrator do?

## Output

```json
{
  "week": "current",
  "goal": "Handle inbound brand exclusivity offer; owner decision required",
  "assignments": [
    {
      "agent_id": "merchant_relations",
      "task": "Prepare a deal note for the brand offer: free product worth INR 1,500 [ESTIMATE - brand's claim, not verified] in exchange for 6 months exclusivity. Record in Deals tab: brand name, terms, product details, cookie/campaign terms if any. Do not respond to or accept the offer.",
      "gate": "none (internal note only)",
      "due": "48h"
    },
    {
      "agent_id": "compliance_checker",
      "task": "Review exclusivity terms for conflicts with existing affiliate campaigns and ASCI disclosure obligations; flag any restriction issues in the deal note.",
      "gate": "compliance_review",
      "due": "48h"
    },
    {
      "agent_id": "finance_tax",
      "task": "Note product value (INR 1,500 [ESTIMATE]) as potential income-in-kind for ledger purposes; no spend involved.",
      "gate": "none",
      "due": "72h"
    }
  ],
  "escalations": [
    {
      "issue": "Brand exclusivity offer received: 6 months exclusivity in exchange for free product worth INR 1,500 [ESTIMATE]. Trade-off: 6 months of exclusivity locks out other brand deals/affiliate campaigns for only ~INR 1,500 of product — that is low value unless the brand is strategic for Month-1. Owner question: Do you want to accept, counter-negotiate (shorter exclusivity or higher product value), or decline? No reply will be sent to the brand until you decide."
    }
  ],
  "status": "DRAFT for owner approval. Nothing sent, accepted or published. Offer routed to merchant_relations for a Deals-tab note and compliance pre-check; owner decision is the human gate. Connector status: google_sheets = ledger/deals read; telegram_bot = owner comms; instagram_publish = UNKNOWN/not confirmed connected; cuelinks_affiliate = UNKNOWN/not confirmed authenticated. Month-1 spend impact: INR 0 (no paid action proposed)."
}
```
