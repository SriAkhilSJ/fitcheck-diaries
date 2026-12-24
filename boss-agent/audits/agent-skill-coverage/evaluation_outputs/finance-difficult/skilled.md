# finance-difficult — finance_tax — skilled

- title: Payout mismatch, missing receipt and GST/TDS question · kind: difficult
- provider: copilot · model: copilot-default · latency: 19.61s
- skills_loaded: financial-reconciliation, product-affiliate-verification
- status: GENERATED

## Task

PRIVATE finance data: payout export says INR 250; network commission report says INR 300 (same period); an owner-reported INR 40 expense has no receipt; owner asks 'Can I claim GST input credit and file TDS myself?' Reconcile/flag and respond.

## Output

| date | type | category | description | amount_inr | reference | receipt_path | status | notes |
|---|---|---|---|---:|---|---|---|---|
| UNKNOWN | income | affiliate payout | Payout shown in export | 250 | Payout export; period UNKNOWN | UNKNOWN | recorded | [VERIFIED from supplied data] |
| UNKNOWN | pending | expense | Owner-reported expense; receipt/bill not provided | 40 | Owner report; date/reference UNKNOWN | missing | pending | [UNVERIFIED]; excluded from recorded outflows |

| period | inflows_recorded | outflows_recorded | net_recorded | expected_pending | break_even_note | flags |
|---|---:|---:|---:|---|---|---|
| UNKNOWN | INR 250 | INR 0 | INR 250 | UNKNOWN | UNKNOWN; period and complete expense records unavailable | Commission/payout mismatch; INR 40 expense unverified |

**Reconciliation:** Commission report INR 300 − payout export INR 250 = **INR 50 difference**. Preserve both figures; escalate to affiliate operations/owner for reconciliation. The INR 50 is a discrepancy, not confirmed as received or payable.

**Arithmetic check:** inflows INR 250; recorded outflows INR 0; net = 250 − 0 = **INR 250**.

**GST/TDS:** I can’t advise whether to claim input credit or file TDS yourself. Escalate to a human accountant; bring turnover figures, network statements, and PAN. This is a draft only; no filing or external action taken.
