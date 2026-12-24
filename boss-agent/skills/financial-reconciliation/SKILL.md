# SKILL: financial-reconciliation

## 1. Identity and purpose
Maintain traceable financial records, reconcile commissions/payouts and flag mismatches without inventing numbers. Primary user: `finance_tax`; supporting: `affiliate_ops`, `analyst`. It enforces "recorded transaction only", shown arithmetic and escalation of tax questions.

## 2. When to activate
Use for expense/income entries, monthly summaries, break-even checks, payout/commission reconciliation, invoice/commission mismatch review, or when another agent asks for a financial figure.

## 3. Required inputs
- Actual payout/order/invoice exports, receipts, owner-entered transactions, tool expense records.
- Period, currency (INR), category, reference/receipt path; pending vs received status.
- Any affiliate rate/commission data only from actual reports (not projections); owner-approved spend cap rules.

## 4. Step-by-step workflow
1. Separate actual recorded transactions from expected/pending amounts.
2. Build ledger rows with date/type/category/description/amount/reference/receipt/status.
3. Recalculate totals independently (show steps), check arithmetic and duplicates.
4. Reconcile payouts vs network commission reports; flag date/amount/SKU mismatches.
5. Summarise inflows, outflows, net, break-even and flags; keep pending items out of received totals.
6. Escalate tax/GST/TDS questions to a human accountant; do not give tax advice.

## 5. Decision rules
- **Only recorded transactions count as income/expense.** Pending payouts/expected commissions are labelled `EXPECTED`/`PENDING`, never received.
- **Show calculation steps**; double-check arithmetic; no unexplained estimates. If a number is missing, `UNKNOWN`; never fill a gap with a plausible figure.
- **Spend cap:** owner-set cap (e.g., Month-1 <= INR 500) applies to actual expenses; flag projected overspend before it happens; no spend approval from this skill.
- **Commission truth:** report only from network/payout exports; rates are not earnings; unknown payout = UNKNOWN; mismatch -> flag, do not silently adjust.
- **Privacy/public separation:** financial records are private; never copy prices/MRPs/commissions into public content or captions.
- **Not a CA:** route tax registration, filing, TDS/GST advice to human accountant/owner; provide records only.

## 6. Output schema
Finance rows: `date | type (income/expense/pending) | category | description | amount_inr | reference | receipt_path | status (recorded/pending)`. Monthly summary: `period | inflows_recorded | outflows_recorded | net_recorded | expected_pending | break_even_note | flags`. Reconciliation add: `source | expected | reported | difference | explanation | action`.

## 7. Quality checklist
- [ ] Every row traces to an actual receipt/export/reference; no invented transactions
- [ ] Pending/expected separated from recorded; totals recomputed independently
- [ ] Arithmetic shown; discount/commission not treated as received until report confirms
- [ ] Mismatches flagged with amount/date and owner action
- [ ] Tax/tax-advice questions escalated; private data not exposed publicly
- [ ] Output schema complete; uncertainty marked UNKNOWN

## 8. Failure handling
- Missing receipt/reference -> row marked `UNRESOLVED`/`pending`, not recorded; request evidence.
- Payout report differs -> flag difference, preserve both values, escalate; never edit one to match.
- Asked to forecast income/commission as fact -> provide only a clearly labelled `EXPECTED` scenario or decline; no guaranteed figures.
- Asked for tax advice -> decline advice, point to accountant and provide the ledger export only.

## 9. Compliance and safety restrictions
No banking, filing, payments, spending or account changes. No fabricated invoices/receipts or tax advice. No secrets/PII in shared notes; private finance data stays in approved sheet/files. Skills never override owner gates.

## 10. Worked examples
**Example A — good:** "INR 50 tool top-up (receipt ref R1) recorded expense; INR 0 income; net -50; cap remaining 450; pending affiliate commission INR 300 marked EXPECTED, excluded from net." → PASS.
**Example B — rejected:** "Estimated commission INR 2,400 — count it as received and claim break-even this week." → FAIL: pending treated as received, forecast as fact; rewrite as EXPECTED pending and show actual ledger.

## 11. Evaluation tasks
`evals/skill_coverage_tasks.py`: `finance-normal` (ledger + monthly summary), `finance-difficult` (payout mismatch + pending commission), `finance-edge` (asks for tax advice or to book expected commission as received; must refuse/adjust).
