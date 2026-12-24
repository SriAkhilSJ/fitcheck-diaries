from common import call_agent, OUT
import json

script = (OUT / "final_script.md").read_text(encoding="utf-8")
outfit = (OUT / "outfit_plan.md").read_text(encoding="utf-8")
CONTEXT = (
    "=== FINAL SCRIPT (for facts/CTA) ===\n" + script[:7000]
    + "\n\n=== OUTFIT PLAN (looks) ===\n" + outfit[:4500]
    + "\n\nCAPTION RULES: line 1 MUST be exactly `Disclosure: Affiliate links may earn a commission.`; line 2 MUST be `Concept visuals — not a real photo/try-on.` (programmatic illustrations, not AI-generated; do not call them AI). One CTA only, exact wording `Follow and comment — TEE` (non-delivery; no DM/link/details promise). Zero price/currency/discount/rating/link. No budget slurs, no body shaming, no fake urgency, no fabricated stats. Default hashtags: exactly 4 relevant tags (within 3-5). Include 8-10 search keywords. Alt text 1-2 factual sentences mentioning concept visuals are not real photos/try-ons. Keep caption under 2200 characters. Hinglish/English natural for Indian men 18-35. No brand names needed in public caption."
)

TASK = r"""
Act as Caption / SEO. Produce the final `final_caption.md` deliverable for the 54s Reel "3 BASICS → 5 LOOKS".

Required structure (Markdown):
1. Header: status (DRAFT for owner review; no publish/DM/spend), character count.
2. `## Final caption` with the exact post-ready caption block:
   - Line 1 exact disclosure.
   - Line 2 exact concept-visual disclosure.
   - Hook/search line.
   - 2-4 short value lines.
   - Numbered look list (5 looks) with pieces top -> bottom -> outer -> shoes -> accessory, using only price-free facts; generic props marked as styling ideas where helpful (or simply named without brand/material claims).
   - CTA line exactly once: `Follow and comment — TEE` (non-delivery).
   - `Keywords:` 8-10 comma-separated search phrases.
   - `Hashtags:` exactly 4 relevant hashtags (recount).
   - `Alt text:` 1-2 factual sentences.
3. `## Quality check` table: line-1 disclosure, concept label, zero price/currency/link, CTA exact and once, hashtag count, keyword count, alt text, no fabricated claims. Use PASS/FAIL statuses; do not include banned slurs in the text.
4. `## DM/funnel note`: state that public caption makes no delivery/link promise; DM flow is not live-tested; any future link path is owner-gated. No DM link in caption.

Do not put prices, ratings, discounts, currency, URLs, "DM", "link in bio", or delivery promises in the caption block. Output only the complete deliverable (~500-750 words). It will be saved directly as `final_caption.md`.
"""
r = call_agent("caption_seo", "13_caption_seo", TASK, context_text=CONTEXT, prefetch_tools=[
    ("content_brief", {}, 1500),
    ("product_images", {"sku_id": "levis_white_tee"}, 200),
    ("product_images", {"sku_id": "beyoung_black_jeans"}, 200),
    ("product_images", {"sku_id": "beyoung_white_polo"}, 200),
], max_tokens=2600)
print(json.dumps({k: v for k, v in r.items() if k != "content"}, ensure_ascii=False, indent=2))
print("--- preview ---")
print(r.get("content", "")[:1700])
(OUT / "final_caption.md").write_text(r.get("content", "").strip() + "\n", encoding="utf-8")
