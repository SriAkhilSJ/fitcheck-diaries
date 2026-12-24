from common import call, body, OUT
from concurrent.futures import ThreadPoolExecutor, as_completed
import json

CTX = "=== WINNING CONCEPT ===\n"+body("../winning_concept")[:5000] if False else ""
# read winning concept file directly
wc=(OUT/"winning_concept.md").read_text(encoding="utf-8")[:5500]
vo=(OUT/"audio"/"voiceover_script.txt").read_text(encoding="utf-8").strip()
BASE = f"""
WINNING CONCEPT:
{wc}

FINAL VO TEXT (actual recorded edge-tts en-IN-PrabhatNeural +32% voiceover.mp3, duration 35.904s):
{vo}

LOCKED CHARACTER: mid/average Indian male build (not lean/skinny, not shredded), bright Gen Z, natural non-oval face with jawline, consistent identity, believable fit/drape. Latest owner direction implies face-visible AI lead; this conflicts with existing faceless-channel skill/rule, and no compliant character asset exists (image generation blocked: generate_image User not found, Flow hidden/paused, Playwright Flow/ChatGPT logged out, Brave MFA, Pollinations rejected; old v0.2 lean/blank-face rejected). Do NOT claim final Reel exists or character qualifies. Pre-production allowed; final Reel/render blocked.

PRODUCTS/TRUTH: Levi's white tee (white cotton round-neck; link affiliated=false/Earnly pending; live Myntra recheck timed out), Beyoung black regular-fit jeans (cotton lycra twill/7-day returns per prior truth; ledger affiliated=true but NOT approved/live), Beyoung white polo (poly pique/7-day returns per prior truth; ledger affiliated=true but NOT approved/live). Generic styling props only; no prices public; non-delivery CTA `Follow and comment — TEE`; real-comment follow-gate test NOT_RUN; account 0 posts/Insights missing; spend INR 0.
"""
TASKS = {
"scriptwriter": ("D_scriptwriter_final", r"""
Finalize the winning Reel script for 'One Tee, Three Scenes' using the EXACT recorded VO text above (35.9s), timed scene-by-scene. Deliver:
- Header: 35.9s target, 1080x1920, 9:16, 30fps, Hinglish Indian Gen Z VO (actual voiceover.mp3 exists), status PRE-PRODUCTION / character blocked.
- Timed table: time | scene | VO line (exact) | visual action/transformation (not static slide) | on-screen text (short, safe area) | outfit pieces | truth/guardrail tag.
- Explicit 3 scenes: College / Sharper date-or-campus / Evening hangout, each with actual outfit change in motion and styling payoff; map to verified white tee/black jeans/white polo + generic props.
- AI/ affiliate labels + CTA rules; no price/DM/link promise; no fake try-on/exact product.
- State what cannot be produced until compliant character assets exist.
~700-950 words.
"""),
"storyboarder": ("D_storyboarder_final", r"""
Create final cinematic storyboard for 'One Tee, Three Scenes' matching the exact 35.9s VO and winning concept. 3 scenes, 9-12 shots total (not slides). For every shot: time, cinematic framing/camera move, model action/pose (mid/average build natural face Gen Z), outfit/garment change, background/lighting, transition, VO cue, on-screen text, continuity requirement, asset status.
Must show meaningful movement: arm/garment swap, match cut, whip pan, walking/turn, detail insert; no zoom-only stills. Character/visual assets are MISSING/BLOCKED — label clearly; asset requirements for AI image-to-video/character reference; label durations >=12s of 35.9s; safe zones. No copied competitor shots; no price/claims. ~700-950 words.
"""),
"caption_seo": ("D_caption_seo", r"""
Write final price-free Instagram caption + caption metadata for 'One Tee, Three Scenes'. Include:
- line 1 exact `Disclosure: Affiliate links may earn a commission.` (treat as affiliate-intent content; no link in caption)
- line 2 `AI concept visuals — not a real photo/try-on.`
- Hinglish hook/search line matching winner; short value lines; 3 scene/look list with generic styling; exact single non-delivery CTA `Follow and comment — TEE`; 4 hashtags; 8 keywords kept as metadata not public body; alt text separate.
- No prices/currency/MRP/rating/link/DM promise/brand-exact claims; no invented metrics.
~350-500 words plus caption block.
"""),
"dm_concierge": ("D_dm_concierge", r"""
Audit DM/conversion path for the winning concept. Public CTA is non-delivery `Follow and comment — TEE` because real-comment follow-gate test NOT_RUN; 0 posts; links not approved/live; Levi's affiliated=false/pending; Beyoung true in ledger but not approved. Produce:
- Public posture and what cannot be promised.
- Follow-gate state table (comment/DONE/follow true-false-unknown/opt-out/ordinary DM/duplicate/bad signature) draft only; NO DM sent.
- Draft support JSON for keyword TEE (first reply only DONE, no link; follow_true message only after approvals; blockers).
- What must be tested before any delivery wording; no fake PASS.
~450-650 words.
"""),
"community_manager": ("D_community_manager", r"""
Design community/comment strategy for 'One Tee, Three Scenes' launch without fake engagement:
- keyword TEE response taxonomy + illustrative reply drafts (keyword echo, styling question, fit/size, link request, praise, criticism, order/refund, abuse/spam, ordinary chat); no price/DM/link promise; no PII; escalate rules.
- how to build trust when FitCheck has 0 posts and no live comments; what NOT to do (mass comments, fake accounts, engagement bait, competitor spam).
~400-600 words.
"""),
"experiment_designer": ("D_experiment_designer", r"""
Create real one-variable test plan for the new creative direction 'One Tee, Three Scenes'. We cannot produce/publish the final Reel yet (character blocked), so mark PLANNED — NOT_RUN. Define hypothesis, target audience (positioning only; demographics UNKNOWN), creative variable (e.g., numbered/transformation hook vs styling-question hook; same body/VO length/CTA), controls, posting requirements, primary metric 72h comments_count (only available), secondary likes_count + comment themes, minimum data (3 matched pairs), evaluation window 72h ±1h, success/failure heuristic, next decision, ROI/affiliate metric limits (clicks/orders/commission INACCESSIBLE/UNKNOWN; Insights not connected; INR 0). No fabricated data.
~500-700 words.
"""),
"merchant_relations": ("D_merchant_relations", r"""
Assess partnerships for winning concept: Beyoung (black jeans + white polo; Cuelinks open campaign social allowed; ledger affiliated=true; not approved/live; rates/cookie UNKNOWN in current inputs) and Levi's/Myntra (white tee; Earnly manual tracking pending; affiliated=false; social permission UNKNOWN). Draft internal partner readiness note + optional owner-approval-only outreach draft (do not send/contact). Challenge whether these products/partners make business sense and what gaps must close. ~400-550 words.
"""),
"affiliate_ops": ("D_affiliate_ops", r"""
Audit affiliate operations for winning concept: existing links/ledger status (Beyoung affiliated=true ledger but not approved/live; Levi's false/pending), no link creation/activation, no prices public, product visual match limitations, non-delivery CTA, tracking/measurement gaps (Insights missing, no clicks/orders, no revenue). Provide link ledger table, what can/cannot be claimed, blockers, owner decisions to make funnel operational. ~400-600 words.
""")
}

def run(k):
    aid,(label,task)=k[0],k[1]
    tools=[]
    if aid in ("dm_concierge","affiliate_ops","merchant_relations"):
        tools=[("read_truth",{},2200),("list_selected_products",{},400)]
    if aid=="caption_seo":
        tools=[("content_brief",{},1500)]
    return call(aid,label,task,context=BASE,tools=tools,max_tokens=2400)

if __name__=="__main__":
    results=[]
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs=[ex.submit(run,it) for it in TASKS.items()]
        for fut in as_completed(futs):
            r=fut.result(); results.append(r)
            print(r["agent_id"],r.get("status"),r.get("provider"),r.get("content_chars"),r.get("validation_errors"))
    (OUT/"workflow_logs"/"stageD_summary.json").write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding="utf-8")
