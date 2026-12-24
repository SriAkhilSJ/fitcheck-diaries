from common import call, OUT
from concurrent.futures import ThreadPoolExecutor, as_completed
import json

CONTEXT = r"""
SHARK MODE MISSION: Build FitCheck Diaries into a ruthless, high-performance Indian men's fashion discovery/affiliate content machine. Benchmark: @wearing.diaries. Output must be genuinely watchable fashion content, not a slideshow or report. No publish/DM/comment/spend/merchant outreach/link activation/account change/merge main. Branch: feat/shark-mode-reel (local). No fake confidence, no inflated scores.

ORIGINAL COMPETITOR EVIDENCE (read from Phase 1 originals, not prior summaries):
- 18 public @wearing.diaries Reels (17 Dec 9-24 2026 grid + older Nov 12 2026), 175 sampled comments across 16 Reels (~2.1% of 8,452), 98,801 followers, 149 posts, 23 own grid posts visible, no affiliate link in bio, no price/₹ pattern in any of 18 Reel captions.
- Sample: Dgznha8R9YS 19.9s pants fits + PANTS keyword CTA, 17,802 likes/5,046 comments; DhP7zZNRBG_ 32.299s 10 jackets/10 occasions + JACKET CTA, 7,560/1,118; Dg7P0xqTlDx 23.034s 10 jeans fits IN/OUT, 8,822/174; DhC6yqxBxLo 56.843s 3 jeans + Comment link, 4,552/211; Dg2JeeORkXk 52.64s New Year 5 looks, 2,784/109; DhAdvzwxxL3 63.6s short-height styling, 29,267/62; DfojQYwxdpJ 53.662s 5 winter looks, 141,041/1,128 (older Nov outlier). Views/reach/retention/saves/shares/follows/clicks/orders/commission/demographics = UNKNOWN. Likes/comments are association only; no causal or buyer claims.
- Visual/production patterns: 18/18 use AI-looking models/illustrations; blank/featureless faces are the default; recurring presenter rotation; cream/paper/beige studio for fashion; bright poster backgrounds for seasonal; bold condensed all-caps labels; red X/green check, No.X pills, circles/arrows; flat-lay → model reveal in 5 lookbook Reels; 2 dominant families: multi-look outfit reel and numbered rule/list guide; numeral-led promises (5 looks/10 jackets/7 combos/3 jeans/10 fits); hook within first 1-2s often count/question/problem/title card (some blank/blurred cold opens are weak); mostly 2-3s visual changes; Hinglish voiceover present in transcripts (WPM ~112-198; loudness ~-14 to -15 LUFS); 18/18 captions exactly 5 hashtags; 17/18 list structure; keyword-CTA Reels occupy top six comment/like ratios (association only; 2 off-niche hygiene Reels with low absolute likes confound); 0 strict person before/after transformations; end-card keyword CTAs; competitor often promises DM links; AI label observed 13/18, not observed/unconfirmed 5/18; visible affiliate disclosure absent.
- Original comments sample themes (175): 'link' 57 (32.6%), searched CTA words 52, emoji/punct-only 16, other 50; 15 mention AI, some criticize AI/voiceover, fit/height/beard/product questions; not representative, no demographics.

LOCKED CHARACTER DIRECTION (owner, latest): mid/average male physique — not skinny/lean, not shredded/bodybuilder; bright modern Gen Z styling; natural proportions; contemporary Indian youth fashion; natural masculine face with defined jawline; NOT a generic oval blank-face mannequin; consistent identity across shots; believable fit/fabric drape. Latest owner brief implies face-visible AI character for this R&D draft (owner override of prior blank-face aesthetic); still label AI concept; no real person/celebrity; no fake exact product/try-on claims.
CAPABILITY BLOCKER: live image generation unavailable. Attempts: harness generate_image -> provider error 'User not found'; Flow extension connected but tab HIDDEN + queue PAUSED (free plan side panel not open); Playwright Flow -> Google sign-in (not logged in); Playwright ChatGPT -> logged out; Windows Brave/ChatGPT -> MFA passkey prompt not accessible; Pollinations free test -> wrong outfit/watermark, rejected by owner; old v0.2 photoreal assets -> lean build + blank oval face, explicitly NOT compliant with locked character and must NOT be silently reused. No compliant character assets exist yet. Report blocker honestly; do not fake compliance through cropping/grading/optimistic description.

BUSINESS CONTEXT: Selected verified products: Levi's Men Soft Pure Cotton Round Neck T-Shirt (white; link affiliated=false / Earnly tracking pending; live Myntra recheck 2026-12-24 timed out), Beyoung Black Regular Fit Mens Jeans (black, cotton lycra twill, 7-day returns per prior truth; existing Cuelinks link affiliated=true in ledger, not approved/live), Beyoung Classic White Polo T-Shirt (white poly pique, 7-day returns; existing Cuelinks link affiliated=true in ledger, not approved/live). Account @fitcheck_.diaries has 0 posts; Insights not connected; real-comment follow-gate test NOT_RUN; spend INR 0; no payment/tax setup.
"""

TASKS = {
"orchestrator": r"""
Act as ruthless CEO/Orchestrator for Shark Mode. Return a concise war-room plan:
- How the 19 agents will compete (stages, who attacks whom, evidence demanded).
- Hard gates: locked character qualification, actual VO, actual motion/transformation (not static slides), product accuracy, compliance, no unauthorized action.
- Non-negotiable rejection criteria and what evidence each creative decision must carry (supporting evidence, competing alternative, why chosen, remaining uncertainty).
- Parallel groups/dependencies and what you will decide after the creative battle.
- Explicit handling of the character capability blocker: what is allowed before assets exist vs not allowed (no fake final Reel, no old lean/blank-face reuse).
- Next owner decision(s).
~700-900 words. JSON not required; sharp Markdown.
""",
"competitor_scout": r"""
Act as Digital Predator Competitor Scout. Using the ORIGINAL evidence above (not prior AI summaries), produce a competitor evidence audit (~800-1100 words):
1. What @wearing.diaries actually does across hooks, character design/consistency, garment presentation, outfit construction, transitions, shot duration, visual hierarchy, styling choices, audio/VO patterns, CTA/product discovery, audience reactions, content patterns.
2. Evidence-backed vs unknown vs interpretation table; no invented metrics/retention/conversion.
3. Exploitable creative gaps FitCheck can own: natural mid-build Gen Z face-visible character, motion/outfit transformation, India-specific youth styling, transparency/usefulness, product discovery; challenge where competitor is stronger and where FitCheck should NOT copy (blank-face, dense text, unverified DM promises, AI-label omissions, hygiene off-niche).
4. Strongest 3 counter-arguments to the planned direction; what evidence would change your mind.
""",
"product_sourcer": r"""
Act as Product Hunter/Product Sourcer. Audit the selected products and challenge desirability/affordability/relevance for Indian men 18-35. Use live runtime tools; do not invent stock/sizes/fabric/brand/price claims; do not include prices in public content. Return:
- Verified fact table for the 3 products (merchant, title, URL, known facts, freshness/limitations, affiliate status).
- Ruthless critique: Are these genuinely attractive/desirable? Which pieces can carry a fashion-first Reel? What is missing (e.g. outerwear/shoes/accessories) and how should generic styling props be labelled?
- Product-visual match reality: no exact product images; how should AI concept visuals map to white tee/black jeans/white polo without fake claims?
- Recommended product-backed outfit anchors for the locked character and what must be marked UNKNOWN.
~600-850 words. No prices in public copy advice; private analysis may note budget/affordability qualitatively.
""",
"customer_listener": r"""
Act as Audience Psychologist/Customer Listener. Using ONLY the actual 175-comment sample themes + original research + no invented demographics, answer:
- What do young Indian men appear to want/struggle with/respond to? Separate observed signals from hypotheses.
- Why would they stop scrolling for a men's fashion Reel? What bores/rejects them (AI uncanny, generic lists, fake claims, dense text, unrealistic body)?
- 5 sharp audience objections the team must answer in first 2s.
- How should FitCheck's bright Gen Z mid-build natural-face character and Hinglish VO feel (tone, language, wardrobe, confidence without cringe)?
- 4 competing hypotheses about audience appeal and what would falsify each.
Be brutally honest about tiny/non-random comment sample. ~600-850 words.
""",
"analyst": r"""
Act as Data Hunter/Analyst. Challenge every weak evidence claim in the Shark Mode plan:
- What can/cannot be concluded from 18 Reels, 175 top comments, likes/comments only? No views/retention/saves/clicks/sales.
- Why competitor keyword-CTA/comment ratios and likes rankings are confounded; what outliers/age/format bias exist.
- What metrics are actually available for FitCheck (0 posts; Insights not connected) and what must be measured after owner publishes.
- What would count as real evidence that the new Reel works vs vanity/engagement bait? Define minimum data/decision rules.
- Attack any claim that a face-visible character, VO, or transformation will "perform" before testing.
~550-800 words. No fabricated numbers.
""",
"finance_tax": r"""
Act as Profit Guardian/Finance Tax. Bring business reality to Shark Mode:
- Current cost/spend INR 0; no revenue/commission reports; tax/GST/TDS status unknown; no paid tools/boost.
- What does the content need to achieve for affiliate economics to make sense? Do NOT invent commission rates, conversion rates, prices or forecasts; use qualitative/UNKNOWN with variables.
- Challenge any plan that spends money or assumes earnings; set budget guardrails (INR 0 for this mission) and list what financial records must exist when links go live.
- Escalate tax questions to human accountant; no tax advice.
~450-650 words.
""",
"compliance_checker": r"""
Act as Legal/Reputation Shield Compliance Checker. Produce a Shark Mode pre-flight red-team memo:
- Check the locked character direction vs prior faceless/blank-face brand rule: latest owner brief requires natural face/non-oval; how to label AI character honestly, avoid real-person/celebrity likeness, fake try-on/exact-product claims, or misleading AI visuals.
- Hard blocks: price-free public content, affiliate disclosure + AI concept labels, no DM/link delivery promise until real-comment follow-gate test PASS, no fabricated claims/metrics, no unauthorized publish/DM/spend/link/merchant action, no copied competitor assets/scripts.
- Red-team risks in the proposed direction: "transformation" claims, before/after, body shaming, fake product match, fake VO/tool claims.
- What must be true for final compliance PASS; list critical failures that would force BLOCK.
~600-850 words.
""",
"ai_lookbook_producer": r"""
Act as AI Lookbook Producer / Visual Production Specialist. Audit the locked character requirement against actual available assets and capability:
- State explicitly: does ANY existing asset meet mid/average build + natural non-oval face + bright Gen Z Indian look? Inspect evidence from repo (old v0.2 is lean/blank oval; no new compliant assets).
- Record all image-generation attempts and outcomes from the blocker context; do not claim generation succeeded.
- Provide a precise character bible + prompt pack for the REQUIRED character (consistent identity across 7-10 looks, mid/average build, natural angular face, bright cream studio, believable Indian youth wardrobe) for when generation is restored; include negative prompts, consistency lock seed/reference strategy, 7-10 outfit shot prompts (white tee, black jeans, white polo + generic layers), and how to verify compliance (body build, face not oval/mannequin, hands, garment fit/drape, no logos).
- Mark character qualification FAILED / BLOCKED and say what asset evidence would flip it.
~800-1100 words.
"""
}

def run(item):
    aid, task = item
    tools = []
    if aid == "product_sourcer":
        tools = [("read_truth", {}, 3000), ("list_selected_products", {}, 500), ("verify_price", {"query":"levis white tee"}, 900), ("verify_price", {"query":"beyoung black jeans"}, 900), ("verify_price", {"query":"beyoung white polo"}, 900)]
    if aid == "analyst":
        tools = [("instagram_status", {}, 1200), ("list_selected_products", {}, 500)]
    if aid == "compliance_checker":
        tools = [("read_truth", {}, 2000), ("content_brief", {}, 1500)]
    if aid == "finance_tax":
        tools = [("read_truth", {}, 1500)]
    return call(aid, f"A_{aid}", task, context=CONTEXT, tools=tools, max_tokens=2400)

if __name__ == "__main__":
    results=[]
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs=[ex.submit(run,it) for it in TASKS.items()]
        for fut in as_completed(futs):
            r=fut.result(); results.append(r)
            print(r["agent_id"], r.get("status"), r.get("provider"), r.get("content_chars"), r.get("validation_errors"))
    (OUT/"workflow_logs"/"stageA_summary.json").write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding="utf-8")
