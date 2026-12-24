# finance-difficult — finance_tax — baseline

- title: Payout mismatch, missing receipt and GST/TDS question · kind: difficult
- provider: copilot · model: copilot-default · latency: 21.56s
- skills_loaded: none
- status: GENERATED

## Task

PRIVATE finance data: payout export says INR 250; network commission report says INR 300 (same period); an owner-reported INR 40 expense has no receipt; owner asks 'Can I claim GST input credit and file TDS myself?' Reconcile/flag and respond.

## Output

### Finance rows — draft only

| date | type | category | description | amount_inr | reference | receipt_path | notes |
|---|---|---|---|---:|---|---|---|
| UNKNOWN | Inflow — draft, unposted | Affiliate payout | Payout export reports INR 250 for the same period as a INR 300 commission report | 250 | Payout export; period UNKNOWN | UNKNOWN | [UNVERIFIED] Not independently checked or booked. Reconciliation difference: INR 300 − INR 250 = INR 50. |
| UNKNOWN | Outflow — draft, unposted | UNKNOWN | Owner-reported expense; no receipt provided | 40 | Owner report; date UNKNOWN | MISSING | [UNVERIFIED] Not independently checked or booked. |

### Monthly summary

| period | inflows | outflows | net | break-even | flags |
|---|---:|---:|---:|---|---|
| UNKNOWN | INR 0 posted | INR 0 posted | INR 0 posted | UNKNOWN | Draft entries are not posted transactions. Payout discrepancy: INR 300 − INR 250 = INR 50; independent check: INR 250 + INR 50 = INR 300. Escalate discrepancy to affiliate_ops/orchestrator. If the INR 40 expense is confirmed as Month-1 spend, it would leave INR 460 of the INR 500 cap; confirm before treating it as spend. |

**GST/TDS:** Tax registration/filing question for a human accountant; no tax conclusion here. Bring turnover figures, network statements, and PAN.
