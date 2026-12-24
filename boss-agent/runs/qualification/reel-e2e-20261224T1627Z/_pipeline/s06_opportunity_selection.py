from common import call_agent, OUT, raw_content
import json

research = raw_content("02_competitor_scout_research")
audience = raw_content("03_customer_listener")
affiliate = raw_content("05_affiliate_ops")
product = raw_content("04_product_sourcer")

# Concise shared context; full raw outputs remain in agent_outputs/.
CONTEXT = (
    "=== COMPETITOR SCOUT RESEARCH (key sections) ===\n"
    + research[research.find("## Chosen market opportunity"):research.find("## Confidence and limitations")][:3500]
    + "\n\n=== CUSTOMER LISTENER (condensed) ===\n"
    + audience[:2600]
    + "\n\n=== PRODUCT SOURCER (verified selected catalogue JSON) ===\n"
    + product[:4200]
    + "\n\n=== AFFILIATE OPS LEDGER (condensed) ===\n"
    + affiliate[:2600]
)

TASK = r"""
Act as FitCheck Orchestrator and make the opportunity/concept decision for the end-to-end Reel qualification run.

Using the supplied evidence, compare at least THREE internal Reel concepts, then select the strongest one. The selected concept must be original, audience-relevant, visually compelling, understandable without sound, realistic with current capabilities (local programmatic flat-lay/illustrative assets + ffmpeg; paid AI image generation tool is blocked/empty balance), compatible with the 3 verified selected products, faceless, no fake try-on, price-free, and use the non-delivery CTA `Follow and comment — TEE` because the real-comment DM test has not passed.

Candidate concepts to evaluate (you may refine names/angles):
A. "3 Verified Basics → 5 College-to-Weekend Looks" (5-look editorial lookbook, one-base rapid swaps; selected products anchor + generic owned layers).
B. "1 White Tee, 5 Ways" (single-product styling, mostly white tee; narrow product coverage).
C. "Black Jeans Fit Check: 3 Outfits, 3 Occasions" (fit/rule explainer with X/check comparisons; uses black jeans heavily, less use of polo/tee).

Required `opportunity_selection.md` structure:
1. Title, date, decision status (draft, owner review; no publish/DM/spend).
2. Decision summary: selected concept + one-line positioning + format/duration proposal (54s T11-style 5-look, 1080x1920, faceless, silent-preview ready with owner audio pending).
3. Candidate comparison table: concept | hook/angle | audience job | verified product fit | visual feasibility | evidence support | risks | score /10 (be explicit these are internal judgement scores, not audience data).
4. Why the winner beats alternatives (explicit reasoning against B and C).
5. Evidence and citations (reel IDs/timestamps or Phase 2 patterns; label VERIFIED/INTERPRETATION/HYPOTHESIS; sample limits; no fabricated reach/conversion).
6. Audience insight and competing hypotheses (at least 3; state what would falsify; no causal claims).
7. Confidence and limitations, including 18-Reel/175-comment sample, 0 FitCheck posts, no Insights, no real-comment DM test, Myntra live recheck timeout, no exact image rights beyond owned generated assets.
8. Guardrails and constraints for downstream agents: no prices; no "cheap/sasta"; no fake try-on; no face; label concept visuals clearly; disclosure where required; one CTA only; allowed tools only; no external action.
9. One next owner decision.

Keep this to the deliverable only (~900-1,300 words). It will be saved directly as `opportunity_selection.md`.
"""
r = call_agent("orchestrator", "06_orchestrator_opportunity_selection", TASK, context_text=CONTEXT, prefetch_tools=[
    ("list_selected_products", {}, 500),
    ("content_brief", {}, 1800),
], max_tokens=3000)
print(json.dumps({k: v for k, v in r.items() if k != "content"}, ensure_ascii=False, indent=2))
print("--- preview ---")
print(r.get("content", "")[:1500])
(OUT / "opportunity_selection.md").write_text(r.get("content", "").strip() + "\n", encoding="utf-8")
