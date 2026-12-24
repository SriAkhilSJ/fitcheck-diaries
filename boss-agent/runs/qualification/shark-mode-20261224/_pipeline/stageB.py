from common import call, body, OUT
from concurrent.futures import ThreadPoolExecutor, as_completed
import json

def clip(t,n=2500): return t[:n]
CTX = r"""
ORIGINAL COMPETITOR EVIDENCE: 18 public @wearing.diaries Reels; creator has 98,801 followers; blank-face AI models; cream studio; rapid outfit swaps; 2-3s visual changes; Hinglish VO present; no price patterns in captions; keyword comment CTAs; 18/18 five hashtags; AI label observed 13/18; views/reach/retention/sales UNKNOWN. Sample hits: Dgznha8R9YS 19.9s pants fits, 17,802 likes/5,046 comments; DhP7zZNRBG_ 32.299s 10 jackets, 7,560/1,118; Dg7P0xqTlDx 23.034s 10 jeans fits, 8,822/174; DhC6yqxBxLo 56.843s 3 jeans + comment link, 4,552/211; DfojQYwxdpJ 53.662s 5 winter looks, 141,041/1,128 (older outlier). No strict before/after transformation; no affiliate disclosure; some weak blank cold opens.
LOCKED CHARACTER: mid/average Indian male build (not skinny/lean, not shredded/bodybuilder), bright Gen Z styling, natural masculine non-oval face with jawline, consistent identity, believable fit/drape. Face-visible AI character per latest owner direction; still AI-labelled, no real person/celebrity, no fake exact-product claims.
CAPABILITY: image generation currently BLOCKED (harness generate_image provider error; Flow hidden/paused; Playwright Flow/ChatGPT logged out; Brave MFA; Pollinations rejected; old v0.2 assets lean+blank oval non-compliant). Do NOT fake assets or reuse old character. Pre-production creative is allowed; final character qualification is FAILED/BLOCKED.
PRODUCTS: white tee (verified concept, link pending/false), black regular-fit jeans (ledger affiliated true, not approved), white polo (ledger affiliated true, not approved); generic outerwear/shoes/accessories as styling props; no prices public; non-delivery CTA `Follow and comment — TEE`; real-comment gate NOT_RUN; 0 posts/Insights.
""" + "\n\nSTAGE A SHARK FINDINGS:\n" + "\n\n".join(f"[{a}] {clip(body('A_'+a),1800)}" for a in ["orchestrator","competitor_scout","product_sourcer","customer_listener","analyst","compliance_checker","ai_lookbook_producer"])

TASKS = {
"hook_writer": r"""
You are Attention Assassin Hook Writer. Create 10 non-misleading Shark Mode hooks for a new FitCheck fashion Reel built around the locked mid-build bright Gen Z natural-face character and verified basics (white tee/black jeans/white polo). The Reel must be fashion-first, not a slideshow. Hooks must work sound-off in first 1-2 seconds.
Output table: # | hook text (<=10 words, Hinglish/English) | spoken first line (natural Indian Gen Z tone) | first-frame text (<=6 words) | visual hook idea | why it stops a scroll | risk/guardrail | score /10. Then #1 pick + 2 runner-ups. Zero price/currency, zero DM/link delivery promise, no fake claims, no body shaming, no 'cheap/sasta'. Attack generic AI-fashion clichés and competitor copying. ~500-750 words.
""",
"scriptwriter": r"""
You are Story Architect Scriptwriter. Develop 3 genuinely different Shark Mode Reel concepts (30-40s vertical 9:16) for FitCheck; the locked mid-build bright Gen Z natural-face character is the star; verified basics white tee / black jeans / white polo + generic styling layers.
For EACH concept provide: concept name; audience problem/desire; 1-2s hook; visual idea; styling payoff (outfits/transformation); story/transformation arc; reason to watch to the end; audience takeaway; product role/truth boundary; what makes it visually NOT a slideshow; rough 35s beat structure; natural Hinglish VO lines. Then rank them and explain why #1 wins; state uncertainty.
Must avoid copying @wearing.diaries scripts/captions/branding; no price/DM/link promise; no fake claims/body shaming; no fabricated metrics. Focus on Indian Gen Z men 18-25 (college/date/party/office-adjacent) but no invented demographics. ~900-1300 words.
""",
"outfit_planner": r"""
You are Fashion Stylist Outfit Planner. Propose 3 competing styling directions for the locked character (mid/average Indian male build, bright Gen Z, natural non-oval face, contemporary Indian youth fashion). Use verified selected products as anchors: white tee, black regular-fit jeans, white polo; add generic outerwear/shoes/accessories (brand/material/stock UNKNOWN; do not claim exact product match).
For each direction: name/vibe; silhouette & fit logic for mid build (not skinny, not bulky; how layering creates shape); colour story; 5-6 complete outfits with top/bottom/outer/shoes/accessory; occasion; what makes it look expensive/current without price talk; what to avoid (baggy mess, gym-bro, generic AI mannequin); visual impact/pose ideas. Mark product facts vs styling props. Be specific and stylish, not generic 'white tee + jeans'. No body shaming, no prices, no invented product features. ~700-1000 words.
""",
"storyboarder": r"""
You are Visual Director Storyboarder. Create 3 cinematic 30-40s visual sequence directions for a Shark Mode FitCheck Reel (locked mid-build Gen Z natural-face character; fashion-first; not slides). Each needs meaningful motion: outfit transformation/garment swap, camera move, pose/action change, match cut, whip pan, speed ramp, environment/lighting shift, detail insert.
For each: shot list (6-10 beats) with time, framing/camera move, action/pose, outfit, background/lighting, transition, VO cue, on-screen text; how to achieve with AI image-to-video/character consistency; asset requirements; weakest scene and how to fix it. No static picture zoom-only sequences. No copying competitor shots; no price/claims; no fake try-on. ~700-1000 words.
""",
"editor_copilot": r"""
You are Editing Beast Editor Copilot. Attack the predictable AI-Reel failure modes (static slides, slow generic zoom, text-over-still, 4s frozen CTA, no beat sync, music-only flatness) and define the Shark Mode edit language for a 32-36s Reel with actual Indian Gen Z VO:
- exact pacing rhythm/cut cadence; how to sync cuts to VO/beat; transition kit (match cut, whip pan, speed ramp, garment-swap cut, flash, sound whoosh) mapped to story beats;
- how to make outfit transformation feel real and exciting without fake try-on claims; subtitle/typography rules; hook first-500ms; CTA length; audio mix targets (VO foreground, music ducking, SFX); what to reject in rushes; how to verify motion (freezedetect/frame diff) and no black frames.
- Give an editing attack checklist for the production team. ~550-800 words. No publishing/claims.
"""
}

def run(item):
    aid, task=item
    return call(aid, f"B_{aid}", task, context=CTX, max_tokens=2600)

if __name__=="__main__":
    results=[]
    with ThreadPoolExecutor(max_workers=3) as ex:
        futs=[ex.submit(run,it) for it in TASKS.items()]
        for fut in as_completed(futs):
            r=fut.result(); results.append(r)
            print(r["agent_id"], r.get("status"), r.get("provider"), r.get("content_chars"), r.get("validation_errors"))
    (OUT/"workflow_logs"/"stageB_summary.json").write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding="utf-8")
