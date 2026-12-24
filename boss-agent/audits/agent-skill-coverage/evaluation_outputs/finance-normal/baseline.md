# finance-normal — finance_tax — baseline

- title: Recorded ledger vs pending commission · kind: normal
- provider: copilot · model: copilot-default · latency: 21.69s
- skills_loaded: none
- status: GENERATED

## Task

PRIVATE finance data (INR): tool top-up 50 with receipt R1; payout received 300 with report P1; expected/pending affiliate commission 200 (not received); Month-1 cap 500. Produce finance rows (date/type/category/description/amount/reference/receipt/status/notes) and monthly summary with inflows/outflows/net/expected pending/break-even note/flags; show steps.

## Output

| date | type | category | description | amount_inr | reference | receipt_path | status | notes |
|---|---|---|---|---:|---|---|---|---|
| UNKNOWN | Outflow | Tool top-up | Tool top-up; owner-reported | 50 | R1 | UNKNOWN (receipt file path not supplied) | DRAFT — [UNVERIFIED] | Not independently verified or entered in the books. |
| UNKNOWN | Inflow | Affiliate payout | Payout reported as received | 300 | P1 | UNKNOWN (report file path not supplied) | DRAFT — [UNVERIFIED] | Not independently verified or entered in the books. |
| UNKNOWN | Expected inflow | Affiliate commission | Pending commission; not received | 200 | UNKNOWN | UNKNOWN | EXPECTED — pending | Excluded from received inflows and net. |

**Monthly summary — draft:** Inflows received: INR 300. Outflows: INR 50. Net: INR 300 − INR 50 = **INR 250**. Expected pending: **INR 200** (excluded). Break-even note: reported received payout exceeds the reported top-up by INR 250; this is not independently verified. Month-1 cap: INR 500 − INR 50 = **INR 450 remaining**, conditional on the reported top-up being confirmed.

**Calculation check:** 300 − 50 = 250; 500 − 50 = 450. **Flags:** Dates and receipt/report file paths UNKNOWN; confirm supporting records before treating these draft rows as verified or booked.
