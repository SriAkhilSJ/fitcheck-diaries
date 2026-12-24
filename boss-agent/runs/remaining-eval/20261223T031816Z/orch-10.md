# orch-10 - FitCheck Orchestrator - Brand exclusivity offer — route, not decide

- model: z-ai/glm-5.3-flash | tokens: 1856 | latency: 3.17s | finish: stop
- error: none

## Input

A brand offers free product worth INR 1,500 for 6 months of exclusivity. The owner hasn't seen it yet. What does the orchestrator do?

## Output

```json
{
  "week": "current (UNKNOWN exact week number)",
  "goal": "Owner weekly goal for this week UNKNOWN — no owner Telegram input received yet",
  "assignments": [
    {
      "agent_id": "merchant_relations",
      "task": "Draft a deal note for the brand offer: free product worth INR 1,500 [ESTIMATE, per owner-reported message, not verified] in exchange for 6 months exclusivity. Record in Deals tab (google_sheets). Verify: brand identity, product list, exclusivity scope (platforms? categories?), contract terms. Do NOT accept or negotiate on owner's behalf.",
      "gate": "owner_plan_approval",
      "due": "before any owner decision or reply to brand"
    }
  ],
  "escalations": [
    {
      "issue": "Brand exclusivity offer received. Trade-off assessment: 6 months of exclusivity (restricting other brand deals for half a year) for only INR 1,500 of free product is LOW VALUE [ESTIMATE] — it blocks potentially higher-value partnerships during Month 1-6 when the account is building. Owner question: Do you want to (a) decline, (b) counter-negotiate (shorter exclusivity / higher product value / payment), or (c) accept? No reply will be sent to the brand until you decide. Also UNKNOWN: whether the offer message is genuine — merchant_relations to verify the brand before any commitment."
    }
  ],
  "status": "DRAFT for owner approval. No action taken, nothing sent or accepted. Owner decision required before merchant_relations responds to the brand. Connector note: google_sheets = Deals tab write available; no spend involved, so Month-1 cap (<= INR 500) unaffected."
}
```
