from common import call_agent, OUT
import json

affiliate = (OUT / "agent_outputs" / "affiliate_ledger_pretty.md").read_text(encoding="utf-8")
CONTEXT = (
    "CURRENT STATUS: no merchant contact authorized/sent; existing selected products and link ledger only. Beyoung via Cuelinks open campaign (social allowed, affiliated=true for 2 existing links). Levi's via Myntra/Earnly manual tracking pending (affiliated=false). No new links/outreach. "
    + "\n\nAFFILIATE OPS NOTE:\n" + affiliate[:3000]
)

TASK = r"""
Act as Merchant Relations. Produce a short internal partner-readiness note to be included in `affiliate_funnel.md` (or appendix) for this Reel. NO merchant contact, NO outreach draft sent, NO new deal/link.

Required Markdown:
1. Partner readiness table: partner | products in this Reel | current program/tracking status | social-media permission (as verified) | readiness for owner review | blockers/owner decision. Cover Beyoung and Levi's/Myntra.
2. What is verified vs unknown: only use supplied ledger/affiliate facts; rates/cookie/commercial terms not supplied are UNKNOWN; do not invent.
3. Draft-only next-step options (no send): e.g., owner may approve Earnly/manual tracking for Levi's; owner may review Beyoung campaign terms; no mass outreach. Report any gaps.
4. Explicit statement: no merchant/partner was contacted; no outreach message sent; no affiliate link created/activated; no spend.

Output concise Markdown (~350-500 words). Saved as `agent_outputs/merchant_readiness_pretty.md`.
"""
r = call_agent("merchant_relations", "16_merchant_relations", TASK, context_text=CONTEXT, prefetch_tools=[
    ("list_selected_products", {}, 400),
    ("read_truth", {}, 1600),
], max_tokens=1800)
print(json.dumps({k: v for k, v in r.items() if k != "content"}, ensure_ascii=False, indent=2))
print("--- preview ---")
print(r.get("content", "")[:1200])
(OUT / "agent_outputs" / "merchant_readiness_pretty.md").write_text(r.get("content", "").strip() + "\n", encoding="utf-8")
