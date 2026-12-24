from common import call_agent, OUT
import json

CONTEXT = r"""
PRESERVED AUDIENCE EVIDENCE (Phase 2 audience_problem_database.md, snapshot 2026-12-24):
- Basis: 18 public @wearing.diaries Reels + 175 top comments across 16 Reels (~2.1% of 8,452), not random, no survey, no audience analytics, no follower demographics, no DMs, no purchase data.
- AP-01 Occasion indecision: "what do I wear to this event/season?" Evidence: DfojQYwxdpJ @0.00-3.80s, Dg2JeeORkXk @0.00-2.40s, DgxC4Onx5cY @0.10-4.50s, DhILyMnxm7e @8.80-15.80s. High relevance; seasonal Reels likes 456-141,041 but confounded; older Nov outlier.
- AP-02 Fit/proportion confusion: too baggy/skinny/stacks at ankle; Dgznha8R9YS @1.50-4.80s (17,802 likes/5,046 comments), DhAdvzwxxL3 @0.00-3.80s & 6.20-15.60s (29,267 likes/62 comments; sampled comments include criticism of prescriptive advice), Dg7P0xqTlDx @0.00-3.50s (8,822 likes/174 comments). Frame respectfully as options, not body shaming.
- AP-03 Match/compatibility confusion: shirt-jeans-shoes-jacket pairing, matrices, X/check; DhC6yqxBxLo @0.00-3.90s, DhKzBhMxjKv @0.00-6.30s, DgueIiyzJXj @0.10-5.40s, DhP7zZNRBG_ @0.00-2.20s. High relevance; use 3-5 pairings with selected products + generic styling logic; avoid absolute "never wear".
- AP-04 Product discovery/link access: comment keyword CTAs and link requests; 57/175 sampled comments (32.6%) contain link/links across 10 Reels; keyword-CTA Reels top six comment/like ratios; association only; fulfillment/purchase UNKNOWN.
- AP-05 Wardrobe under-use/repetition: one piece, many looks; DfojQYwxdpJ @5.80-9.00s, DhP7zZNRBG_ @2.20-5.80s, DhSLaBjxbuf @5.60-11.50s. High relevance to budget positioning.
- AP-06 Confidence/representation: one sampled comment asks for a dark-skintone version; not representative; FitCheck should be respectful and avoid body shaming.
- AP-07 Grooming/hygiene: low FitCheck relevance/off-niche; do not import.
- AP-08 Content-craft curiosity: one comment; low relevance.
- Comment theme counts (175): link/link 57 (32.6%); one of searched CTA words 52 (29.7%); emoji/punctuation only 16 (9.1%); other text 50 (28.6%).
- Keyword alignment on 5 matching keyword Reels: Dgznha8R9YS 10/12 sampled contain Pants; DhP7zZNRBG_ 10/12 Jacket; DhSLaBjxbuf 11/12 Layer; DhRdPAnT896 11/12 Shampoo; DhUCCkDhMT7 9/9 Patch. These are top-comment samples, not unique users or purchase intent.
- FitCheck: @fitcheck_.diaries has 0 posts, no audience data yet; audience positioning is Indian men 18-35, college students/young professionals, affordable everyday outfits. Demographics/preferences are hypotheses, not measured.
"""

TASK = r"""
Act as Customer Listener. Produce an audience-insight memo (Markdown) for the Reel opportunity selection. Use only the preserved evidence above; do not invent demographics, buyer intent, testimonials or sentiment percentages.

Required sections:
1. Audience job-to-be-done and core tension (what Indian men 18-35 are trying to solve: occasion + fit + matching + wardrobe reuse + product discovery).
2. Evidence table: insight_id | insight | label | evidence (reel/timestamp or count/n) | confidence | what it does NOT prove.
3. Segment hypotheses for FitCheck (college student, young professional, weekend/date) clearly marked [HYPOTHESIS] and not claimed as measured segments.
4. Three competing hypotheses about what will make this Reel useful (format, hook, CTA) and what would falsify each.
5. Language/tonality guardrails: Hinglish/English, helpful not mocking, no "cheap/sasta", no body shaming, no fake urgency, no price.
6. Limitations and what FitCheck must measure after publishing.

Output concise Markdown (~600-900 words). Do not publish/send anything.
"""
r = call_agent("customer_listener", "03_customer_listener", TASK, context_text=CONTEXT, max_tokens=2600)
print(json.dumps({k: v for k, v in r.items() if k != "content"}, ensure_ascii=False, indent=2))
print("--- preview ---")
print(r.get("content", "")[:1200])
(OUT / "agent_outputs" / "audience_insight_pretty.md").write_text(r.get("content", "").strip() + "\n", encoding="utf-8")
