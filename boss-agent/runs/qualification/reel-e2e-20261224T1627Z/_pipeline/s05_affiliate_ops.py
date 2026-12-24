from common import call_agent, OUT
import json
from pathlib import Path

links = json.loads(Path(r"C:\Users\Administrator\Downloads\Affiliate-Marketting\boss-agent\runs\products\links.json").read_text(encoding="utf-8"))
CONTEXT = "EXISTING LINK LEDGER (runs/products/links.json; read-only; no link creation/changes allowed):\n" + json.dumps(links, ensure_ascii=False, indent=2)

TASK = r"""
Act as Affiliate Ops. Produce the internal affiliate-readiness section for the Reel package, using the runtime truth/selected tools and the existing links ledger. Do NOT call convert_link, do NOT create/activate/change any link or subid, do NOT contact merchants.

Required Markdown sections:
1. Link ledger table: sku_id | network/campaign | social-media permission (as verified) | existing tracked URL present? (yes/no) | subid | affiliated true/false | status (READY for approved use / UNTRACKED_PENDING / BLOCKED) | blocker.
2. What can and cannot be claimed: only affiliated=true links can be called earning links; pending/untracked Levi's link must not be called earning; no earnings/commission forecast; no link is live in public content/DM until owner approval and real-comment test.
3. Recommended product discovery and placement plan for this Reel ONLY: public CTA is non-delivery `Follow and comment — TEE` because the follow-gate has not passed a real-comment test; no link in caption/bio/public comment; future DM path only after owner approval + real-comment test; existing subids preserved if/when approved; no URL shorteners/cloaking; disclosure required.
4. Tracking/measurement plan: keyword comments count, DM state events only if live, 72h likes/comments only; clicks/orders/commission UNKNOWN until network reports; no fabricated data.
5. Blockers/owner decisions: real-comment follow-gate test, Levi's Earnly tracking pending, link-use approval, no new link creation authorized.

Output concise Markdown (~600-900 words). Do not include prices or private full URLs in any public-facing wording; internal ledger may identify links by SKU/network/subid but do not paste clickable URLs.
"""
r = call_agent("affiliate_ops", "05_affiliate_ops", TASK, context_text=CONTEXT, prefetch_tools=[
    ("read_truth", {}, 2200),
    ("list_selected_products", {}, 500),
    ("product_images", {"sku_id": "levis_white_tee"}, 400),
    ("product_images", {"sku_id": "beyoung_black_jeans"}, 400),
    ("product_images", {"sku_id": "beyoung_white_polo"}, 400),
], max_tokens=2600)
print(json.dumps({k: v for k, v in r.items() if k != "content"}, ensure_ascii=False, indent=2))
print("--- preview ---")
print(r.get("content", "")[:1400])
(OUT / "agent_outputs" / "affiliate_ledger_pretty.md").write_text(r.get("content", "").strip() + "\n", encoding="utf-8")
