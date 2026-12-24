from common import call_agent, OUT, raw_content
import json

opp = (OUT / "opportunity_selection.md").read_text(encoding="utf-8")
CONTEXT = (
    "SELECTED CONCEPT (from opportunity_selection.md):\n" + opp[:3800]
    + "\n\nPUBLIC RULES: zero prices/currency/MRP/discount; no 'cheap/sasta/saste'; no body shaming; faceless/no fake try-on; no delivery promise; one CTA pattern only: `Follow and comment — TEE` (non-delivery). No linking/DM promise before real-comment follow-gate test. Verified products (price-free): white cotton round-neck tee (Levi's), black regular-fit jeans (Beyoung; cotton lycra twill, 7-day returns per prior truth), white polo T-shirt (Beyoung; poly pique, 7-day returns per prior truth). Generic owned styling layers are not verified affiliate SKUs."
)

TASK = r"""
Act as Hook Writer. Produce the 10-variant hook bank for the selected Reel concept:

Title/direction: "3 Verified Basics → 5 College-to-Weekend Looks" — a 54s faceless editorial lookbook using a white tee, black regular-fit jeans and white polo as verified anchors plus generic owned layers.

Use the formula bank F1-F10. Output exactly:
- A Markdown table with columns: `# | hook text (<=12 words) | spoken line | first-frame text (<=8 words) | formula code + why it fits | score /10 | risk flag`
- `#1 pick: <row> — <reason>` (one line)
- `Word/claim check:` one short paragraph confirming: no price/currency/discount; no cheap/sasta; no body shaming; no fake try-on/face; no delivery promise; promise is deliverable by the 5 looks; no fabricated stats.

Constraints:
- Hinglish/English natural for Indian men 18-35; sound-off first-frame text mandatory; one idea per hook.
- Do NOT mention prices, "under Rs", "cheap/sasta", brands' discounts, links, "DM", "link in bio" or "comment TEE and I'll send".
- The only CTA wording if a CTA appears is `Follow and comment — TEE`; non-delivery.
- Make #1 clearly strong for a 5-look editorial lookbook and not clickbait.
- Output the deliverable only (~500-700 words). It will be saved as `agent_outputs/hook_bank.md`.
"""
r = call_agent("hook_writer", "07_hook_writer", TASK, context_text=CONTEXT, prefetch_tools=[
    ("content_brief", {}, 1600),
    ("product_images", {"sku_id": "levis_white_tee"}, 300),
    ("product_images", {"sku_id": "beyoung_black_jeans"}, 300),
    ("product_images", {"sku_id": "beyoung_white_polo"}, 300),
], max_tokens=2400)
print(json.dumps({k: v for k, v in r.items() if k != "content"}, ensure_ascii=False, indent=2))
print("--- preview ---")
print(r.get("content", "")[:1800])
(OUT / "agent_outputs" / "hook_bank_pretty.md").write_text(r.get("content", "").strip() + "\n", encoding="utf-8")
