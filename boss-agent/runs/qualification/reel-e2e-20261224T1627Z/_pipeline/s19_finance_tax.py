from common import call_agent, OUT
import json

CONTEXT = r"""
CURRENT FINANCIAL STATE (2026-12-24): This qualification run spent INR 0. No product was purchased; no paid boost; no paid API/provider activated; no plan upgrade; no affiliate link created; no income/commission report exists; no network payout export exists. Existing links: Beyoung 2 links affiliated=true (no earnings data); Levi's link affiliated=false/tracking pending. Owner-approved spend cap for this run is INR 0. Tax/GST/TDS questions are not answered; escalate to human accountant/owner. No secrets/PII. Public content is price-free.
"""

TASK = r"""
Act as Finance / Tax. Produce a short internal cost & reconciliation note (`finance_spend_record.md`) for the owner approval package.

Required Markdown:
1. Header: period 2026-12-24, currency INR, status DRAFT/recorded-only, no banking/filing/payment.
2. Finance ledger table with columns: `date | type (income/expense/pending) | category | description | amount_inr | reference | receipt_path | status (recorded/pending)`. Include actual recorded rows: spend INR 0 on this run (description: local programmatic rendering + existing CLI plan; no paid provider/boost/purchase), no income recorded. Do not invent transactions.
3. Monthly/run summary: inflows_recorded INR 0; outflows_recorded INR 0; net_recorded INR 0; expected_pending: affiliate commissions UNKNOWN — no network report; break_even_note: no revenue/cost recorded; flags: none; spend cap INR 0 respected.
4. Reconciliation: source | expected | reported | difference | explanation | action. State no network payout/commission reports were supplied, so reconciliation NOT_RUN; pending commission must not be treated as received; no forecast as fact.
5. Tax/GST/TDS note: not tax advice; escalate registration/filing questions to a human accountant/owner; provide ledger only.
6. Explicit statement: no banking, filing, payments, spending, account changes or fabricated receipts; private finance data must not enter public content.

Output only complete Markdown (~350-500 words). It will be saved as `agent_outputs/finance_spend_record_pretty.md` and appended to the owner package.
"""
r = call_agent("finance_tax", "19_finance_tax", TASK, context_text=CONTEXT, prefetch_tools=[
    ("read_truth", {}, 1200),
    ("verify_price", {"query": "beyoung black jeans"}, 600),
], max_tokens=1800)
print(json.dumps({k: v for k, v in r.items() if k != "content"}, ensure_ascii=False, indent=2))
print("--- preview ---")
print(r.get("content", "")[:1400])
(OUT / "agent_outputs" / "finance_spend_record_pretty.md").write_text(r.get("content", "").strip() + "\n", encoding="utf-8")
