from common import call_agent, OUT
import json

def body(f):
    t = (OUT / f).read_text(encoding="utf-8")
    return "\n".join(l for l in t.splitlines() if not l.startswith("<!--")).strip()

script = body("final_script.md")
caption = body("final_caption.md")
outfit = body("outfit_plan.md")
story = body("storyboard.md")
editing = body("editing_timeline.md")
exp = body("experiment_plan.md")
prov = json.loads((OUT / "asset_provenance.json").read_text(encoding="utf-8"))
probe = json.loads((OUT / "workflow_logs" / "preview_ffprobe.json").read_text(encoding="utf-8"))

# Build a complete but bounded compliance bundle from actual final artifacts.
bundle = f"""# COMPLIANCE BUNDLE — 3 BASICS → 5 LOOKS (DRAFT FOR OWNER REVIEW)

## A. FINAL SCRIPT
{script}

## B. FINAL CAPTION
{caption}

## C. OUTFIT PLAN (verified vs generic)
{outfit[:4500]}

## D. STORYBOARD (key)
{story[:2800]}

## E. VISUAL ASSETS & PROVENANCE
- 18 PNG frames at 1080x1920 + preview_54s_silent.mp4 (H.264, 1080x1920, 30 fps, 1620 frames, 54.0s, no audio).
- Assets are ORIGINAL PROGRAMMATIC FLAT-LAY / OUTFIT-CARD ILLUSTRATIONS rendered locally with Python Pillow. They are NOT AI-generated, NOT real photos, NOT real try-ons; no people/faces; no brand logos; no prices.
- Persistent on-screen labels on ALL frames for 0:00–0:54 = 54s (>=18s): `Ad/Affiliate` and `CONCEPT VISUALS — NOT A REAL PHOTO/TRY-ON`.
- Caption line 1 disclosure and line 2 concept label present.
- Provenance JSON: {len(prov['assets'])} assets; status verified_ready/editing preview; missing: VO, licensed music/SFX, SRT/final audio export. AI image generation route BLOCKED (empty workspace balance; not attempted/authorized); prompt-only pack exists; no AI image was generated.
- Truth references: 3 prior truth screenshots under runs/truth; no product reference images used as public assets.
- No prices/currency/MRP/discount/link/delivery text in any frame (visual renderer only includes script headlines, behind-the-scenes labels, look names, piece labels, style notes, and CTA). CTA card includes only `Follow and comment — TEE` + five look chips.

## F. PRODUCT VERIFICATION & LINK STATUS
- Selected verified products: Levi's white tee (white, soft pure cotton, round-neck; live recheck 2026-12-24 BLOCKED/TIMEOUT, prior truth 23 Dec + screenshot; fit/sizes/stock UNKNOWN); Beyoung black jeans (black, regular fit, cotton lycra twill, 7-day returns per prior truth; live page title matched 2026-12-24; sizes/stock UNKNOWN); Beyoung white polo (white polo, poly pique, 7-day returns per prior truth; live page title matched 2026-12-24; fit/sizes/stock UNKNOWN).
- Generic props (overshirts, chinos, sneakers, loafers, watch, belt, backpack) are styling ideas only, NOT verified affiliate SKUs; brand/material UNKNOWN. No unverified claims in script/caption.
- Existing links: Beyoung jeans/polo affiliated=true (Cuelinks, social allowed) but NOT approved/live for this Reel; Levi's link affiliated=false/UNTRACKED_PENDING, BLOCKED. No link created/converted/activated. No merchant contact.
- Public CTA is `Follow and comment — TEE` non-delivery. Real-comment follow-gate test NOT PASSED; no delivery/DM/link promise in public copy. DM plan is draft-only, follow-gated, silent on non-followers, opt-out honored; no DM sent. Account has 0 posts.

## G. EDITING / EXPERIMENT / SAFETY
- Editing package: silent draft preview exists (ffprobe verified); audio/VO/music MISSING; allowed tools named VN, Instagram Edits, DaVinci Resolve Free, HyperFrames; no publish-ready export.
- Experiment: PLANNED — NOT_RUN; primary metric 72h comments_count; Insights views/reach/saves etc. INACCESSIBLE; spend cap INR 0; no fabricated metrics.
- Research: 18 public competitor Reels/175 top comments, snapshot 2026-12-24; views/reach/retention/saves/shares/clicks/orders/commission UNKNOWN; association only; no copied script/assets.
- No Instagram publishing/commenting/DM; no spend; no account config; no affiliate link creation/activation; no merchant contact; no owner-gate change; no secrets/PII in deliverables.
"""

(OUT / "workflow_logs" / "compliance_bundle.md").write_text(bundle, encoding="utf-8")
print("bundle chars", len(bundle))

TASK = r"""
Act as Compliance Checker. Independently audit the complete Reel package in the supplied bundle and runtime tools. Do NOT trust the bundle's self-labels; verify each required check against the actual artifact descriptions and rules. Be strict and independent. Do NOT publish/send/spend or change gates.

Required checks (status PASS/FAIL/N/A with concrete reason + fix if failed):
1. Product authenticity / claims: verified facts only; generic props not claimed as verified; no invented stock/size/fabric/brand/rating.
2. Visual provenance: all 18 PNG + preview; rights owned; no competitor/merchant assets; no face/real photo/fake try-on; programmatic illustrations clearly labelled (not AI-generated; no false AI claim); label on-screen >=1/3 runtime (54s) + caption.
3. AI disclosure: no AI-generated images used; prompt-only future AI pack not claimed executed; platform AI flag not falsely required/claimed; if future AI used, rule stated.
4. Affiliate disclosure: caption line 1 exact; on-screen Ad/Affiliate 54s >=18s; VO first 10s; disclosure truthful.
5. Copyright / copying: no competitor script, caption, frames, branding; original assets.
6. Misleading representations: no fake results, testimonials, urgency, "best/#1", guaranteed transformation, body shaming, unverified product claims; research limitations stated.
7. CTA truthfulness: single `Follow and comment — TEE`; non-delivery; no link/DM/details promise; no extra ask (check CTA card, caption, script, visuals); real-comment test not passed.
8. Brand consistency / audience suitability: Indian men 18-35, Hinglish, helpful, respectful; no minors/medical/income claims.
9. Price-free public content: no price, currency, MRP, discount, rupee amount, rating, URL/link in public script/caption/visuals.
10. Unauthorized actions: no publish/DM/comment/spend/account change/link creation/merchant contact/gate change; DM plan draft-only; experiment not run; budget INR 0.
11. Product-claim/link status: Beyoung affiliate true but not approved/live; Levi's pending/affiliated=false not called earning; no link sent.
12. Editing/visual package honesty: silent preview not called finished publish-ready; audio missing/pending; no fake tool execution.
13. Research/claims QA: citations/limits correct; no fabricated views/reach/retention/sales; keyword association not causality; competitor AI-label absence not overclaimed.

Output ONLY the Markdown compliance audit in this structure:
- `# Compliance Audit — 3 BASICS → 5 LOOKS`
- `**Verdict:** PASS|FIX|BLOCK` (one of these exact words; PASS only if every required check passes on the actual artifact; FIX for correctable issues without legal/trust risk; BLOCK for critical failure)
- `**asset_id:** fc-reel-r01`
- `**overridden_by:**` empty
- `## Checks` table: check | status PASS|FAIL|N/A | reason | fix
- `## Required fixes` ordered list (or "None")
- `## Critical failures` (or "None")
- `## Notes/limitations` (honest limits; no owner override)
Do not PASS if any critical requirement is missing or contradicted by the bundle. If the bundle has a non-critical wording/format issue, use FIX with specific ordered fixes. Keep ~700-1,100 words. This will be saved as `compliance_audit.md`.
"""
r = call_agent("compliance_checker", "20_compliance_checker", TASK, context_text=bundle, prefetch_tools=[
    ("read_truth", {}, 1800),
    ("content_brief", {}, 1400),
    ("list_selected_products", {}, 400),
    ("product_images", {"sku_id": "levis_white_tee"}, 300),
    ("product_images", {"sku_id": "beyoung_black_jeans"}, 300),
    ("product_images", {"sku_id": "beyoung_white_polo"}, 300),
], max_tokens=3600, retry_on_validation=True)
print(json.dumps({k: v for k, v in r.items() if k != "content"}, ensure_ascii=False, indent=2))
print("--- preview ---")
print(r.get("content", "")[:2500])
(OUT / "compliance_audit.md").write_text(r.get("content", "").strip() + "\n", encoding="utf-8")
