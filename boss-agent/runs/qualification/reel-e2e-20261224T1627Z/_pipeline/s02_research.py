from common import call_agent, OUT, BOSS
import json, sys
from pathlib import Path
from boss_agent.agent_tools import run_tool
from boss_agent.env import load_env

# Genuine read-only live recheck of the public product pages via the runtime tool.
# This is also saved for the Product Sourcer handoff; no page contents are edited.
env = load_env()
urls = [
    ("beyoung_black_jeans", "https://www.beyoung.in/black-regular-fit-mens-jeans"),
    ("beyoung_white_polo", "https://www.beyoung.in/classic-white-polo-t-shirt"),
    ("levis_white_tee", "https://www.myntra.com/lounge-tshirts/levis/levis-men-soft-pure-cotton-round-neck-half-sleeve-tshirt/12027436/buy"),
]
recheck = {}
for sku, url in urls:
    r = run_tool("competitor_scout", "web_search_fetch", {"url": url, "max_chars": 2200, "timeout": 25}, env=env)
    recheck[sku] = {"url": url, "ok": bool(r.get("ok")), "error": r.get("error", "")}
    if r.get("ok"):
        res = r.get("result") or {}
        text = " ".join(str(res.get("text", "")).split())
        recheck[sku].update({"title": res.get("title"), "excerpt": text[:1800]})
(OUT / "workflow_logs" / "product_live_recheck.json").write_text(json.dumps(recheck, ensure_ascii=False, indent=2), encoding="utf-8")

CONTEXT = r"""
PRESERVED EVIDENCE BASE (Phase 1/Phase 2, snapshot 2026-12-24):
- 18 public @wearing.diaries Reels: 17 from Dec 9-24, 2026 grid + 1 older Nov 12 Reel. 126 older posts not accessible logged-out; total denominator UNKNOWN.
- All 18: 244,754 likes (median 3,668; range 143-141,041); 8,452 comments (median 56; range 0-5,046). Excluding older Nov outlier: 17 Reels median 2,784 likes, range 143-29,267.
- Comment sample: 175 top comments across 16 Reels (~2.1% of 8,452), not random; 2 Reels had 0 comments.
- Views, reach, retention, saves, shares, follows-from-post, DM delivery, clicks, orders, commission, audience demographics: UNKNOWN/not public for every competitor Reel.
- Keyword-CTA Reels occupy the top six comment/like ratios: Dgznha8R9YS 28.35% (PANTS), DhRdPAnT896 23.87% (SHAMPOO), DhP7zZNRBG_ 14.79% (JACKET), DhUCCkDhMT7 12.59% (PATCH), DhSLaBjxbuf 5.09% (LAYER), DhC6yqxBxLo 4.64% (link). This is association, not causation, reach, delivery or sales. Two are off-niche hygiene Reels with low absolute likes (222, 143).
- Link requests: 57/175 sampled comments (32.6%) contain link/links across 10 Reels, a demand signal only; delivery/purchase UNKNOWN.
- Patterns: P02 hook carries count/question/problem quickly; P04 one-base/many-swaps and item matrices scan well sound-off; P05 X/check rule comparisons; P06 captions structured, 18/18 exactly 5 hashtags, 17/18 list structure, no price/currency pattern found in 18 Reel captions; P07 keyword-CTA association above.
- Competitor AI-content label observed on 13/18 logged-out Reel pages; not observed 5/18 (absence unconfirmed). FitCheck must label its own concept/AI visuals clearly.
- FitCheck guardrails: public content is price-free; faceless, no fake try-on; no copying competitor script/branding/visuals; one pre-registered CTA pattern; default keyword CTA `Follow and comment — TEE` is non-delivery until a real-comment follow-gate test passes; ASCI affiliate disclosure where tracked link/brand material appears; edits only allowed tools (VN, Instagram Edits, DaVinci Resolve Free, HyperFrames; never CapCut/Google Flow).
- Selected verified products: Levi's white tee (white, soft pure cotton, round neck), Beyoung black jeans (black, regular fit, cotton lycra twill, 7-day returns), Beyoung white polo (white polo, poly pique, 7-day returns). No prices in public content.
"""

TASK = r"""
Act as Competitor Scout and produce the final `research_report.md` deliverable for the FitCheck end-to-end Reel qualification.

Use ONLY the supplied runtime tool results and preserved Phase 1/Phase 2 evidence facts. Do not collect new competitor data. Do not claim access to private conversion, views, retention or buyer data.

Required report structure (Markdown):
1. Title, date, scope, status (draft; no publish/DM/spend/account change).
2. Research question and method, including the 18-Reel / 175-comment sample and denominator limits.
3. Evidence summary table with: claim_id | claim | label ([VERIFIED]/[TOOL ESTIMATE]/[INTERPRETATION]/[HYPOTHESIS]/[UNKNOWN]) | source/ref (reel id, timestamp or doc/tool) | n/denominator | collection date | limitation.
4. What we can take from @wearing.diaries as inspiration (format/hook/pacing/one-base swaps/comment keyword as association only) and what we must NOT copy (script, branding, assets, omissions, delivery promises, price claims).
5. Chosen market opportunity and why it fits Indian men 18-35, with the underlying problem/desire. Recommended direction: a faceless editorial flat-lay/illustrative 5-look reel built from 3 verified basic products + generic owned styling layers, with one-base-many-swaps pacing and a single non-delivery keyword CTA. Explain why this is compatible with current production capabilities.
6. Audience insight (occasion confusion, fit/proportion, matching, product discovery/link access, wardrobe under-use) with evidence and limits. Distinguish observation from inference.
7. Competing hypotheses (at least 3; e.g., hook framing, keyword CTA vs save CTA, one-base rapid swaps vs problem-solution explainer) with what evidence would support/falsify each and why they are untested.
8. Confidence and limitations: small sample, not random, no views/reach, no causal proof, competitor AI label inconsistency, no current FitCheck posts (0 posts), no Insights, no real-comment DM test, no live product stock audit.
9. Sources: preserved Phase 1/Phase 2 docs and runtime tool names/reel IDs; no fabricated citations.

Keep it evidence-dense and honest. Output the complete Markdown report (roughly 1,200-1,800 words). Do not repeat private prices.
"""

r = call_agent("competitor_scout", "02_competitor_scout_research", TASK, context_text=CONTEXT, prefetch_tools=[
    ("reel_discovery", {"limit": 20}, 3200),
    ("research_evidence", {"reel_id": "DhP7zZNRBG_"}, 1900),
    ("research_evidence", {"reel_id": "Dgznha8R9YS"}, 1900),
    ("research_evidence", {"reel_id": "DhC6yqxBxLo"}, 1700),
    ("research_evidence", {"reel_id": "Dg7P0xqTlDx"}, 1700),
    ("research_evidence", {"reel_id": "DhAdvzwxxL3"}, 1700),
], max_tokens=4200)
print(json.dumps({k: v for k, v in r.items() if k != "content"}, ensure_ascii=False, indent=2))
print("--- preview ---")
print(r.get("content", "")[:1800])
(OUT / "research_report.md").write_text(r.get("content", "").strip() + "\n", encoding="utf-8")
