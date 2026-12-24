from common import call_agent, OUT
import json

outfit = (OUT / "outfit_plan.md").read_text(encoding="utf-8")
opp = (OUT / "opportunity_selection.md").read_text(encoding="utf-8")
hook = "Selected #1 hook (row 2): hook text = 'Three basics. Five college-to-weekend looks.'; spoken line = 'See how three basics can anchor five college-to-weekend looks.'; first-frame text = '3 BASICS → 5 LOOKS' (F5)."
CONTEXT = (
    hook + "\n\n" + opp[:2600] + "\n\n=== OUTFIT PLAN ===\n" + outfit[:9000]
    + "\n\nPUBLIC COPY RULES: 54s, 1080x1920 30fps, Hinglish/English, faceless editorial flat-lay/illustrative concept visuals (programmatically drawn, NOT AI-generated; no real photo/try-on claim). "
    + "Zero price/currency/MRP/discount; do NOT use the words cheap/sasta/saste even in a prohibition note (avoid guardrail false positives). No body shaming, no fake urgency, no fabricated stats. "
    + "One CTA only: `Follow and comment — TEE` (non-delivery; never say DM/link/link in bio or promise details). "
    + "Persistent labels: on-screen `Ad/Affiliate` for the full 54s and `CONCEPT VISUALS — NOT A REAL PHOTO/TRY-ON` for the full 54s; caption line 1 `Disclosure: Affiliate links may earn a commission.` and concept-label caption line. VO must say the affiliate disclosure and concept-visual note in the first 10 seconds. "
    + "Visual system: 18-shot sequence = hook (0-4), title (4-6), each look 3 beats of 2.8s (flat-lay card → styled concept card → detail/palette card), CTA (48-54)."
)

TASK = r"""
Act as Scriptwriter. Produce the complete final `final_script.md` for the 54s 5-look Reel "3 BASICS → 5 LOOKS" (concept: 3 Verified Basics → 5 College-to-Weekend Looks). It must be executable by an editor/illustrator without guessing.

Required structure:
1. Header block: title, format, target duration 54s, resolution/fps, language, CTA, status (DRAFT; owner audio approval pending; no publish/DM/spend).
2. Hook + opening visual: first-frame hook `3 BASICS → 5 LOOKS`; opening visual description; spoken opening line; on-screen text; target 0:00-0:06.
3. Complete scene-by-scene script table with columns: `Time | Beat | Spoken line (Hinglish/English) | On-screen text (<=8 words/line; bottom 25% clear) | Visual note | Fact-check tag`. Cover 0:00-0:54:
   - 0:00-0:04 Hook
   - 0:04-0:06 Title
   - 0:06-0:14.4 Look 1 College Layer (3 beats ~2.8s each)
   - 0:14.4-0:22.8 Look 2 Clean Internship (3 beats)
   - 0:22.8-0:31.2 Look 3 Evening Date (3 beats)
   - 0:31.2-0:39.6 Look 4 Weekend Ease (3 beats)
   - 0:39.6-0:48.0 Look 5 Monochrome Minimal (3 beats)
   - 0:48.0-0:54.0 CTA + persistent labels/closing
4. Outfit transitions + visual actions: for each look explain the rapid-swap action and what changes/remains (base anchor stays; generic layer/shoes/accessory swaps); note flat-lay/illustrative cards, no face/fake try-on.
5. Ending + CTA: exact CTA `Follow and comment — TEE` once in spoken and on-screen CTA card; explicit non-delivery wording; no extra ask.
6. Persistent labels + disclosure plan: exact on-screen label wording and durations (>=18s; we plan full 54s), caption line 1, VO first 10s wording. Concept visuals are programmatic illustrations, not AI-generated and not real photos/try-ons.
7. Voiceover word count and timing: total spoken words for 54s must be 122-135 words; state exact count and CTA keyword; confirm CTA appears once and spelling matches.
8. Production notes: no prices/currency; no unverified fabric/brand claims; generic owned props are not affiliate SKUs; allowed tools only (VN, Instagram Edits, DaVinci Resolve Free, HyperFrames); no excluded editing tools.

Make the copy natural Hinglish/English for Indian men 18-35, specific and non-repetitive. Output only the complete Markdown deliverable (~1,000-1,400 words). It will be saved directly as `final_script.md`.
"""
r = call_agent("scriptwriter", "09_scriptwriter", TASK, context_text=CONTEXT, prefetch_tools=[
    ("content_brief", {}, 1600),
    ("product_images", {"sku_id": "levis_white_tee"}, 250),
    ("product_images", {"sku_id": "beyoung_black_jeans"}, 250),
    ("product_images", {"sku_id": "beyoung_white_polo"}, 250),
], max_tokens=3400)
print(json.dumps({k: v for k, v in r.items() if k != "content"}, ensure_ascii=False, indent=2))
print("--- preview ---")
print(r.get("content", "")[:1800])
(OUT / "final_script.md").write_text(r.get("content", "").strip() + "\n", encoding="utf-8")
