"""Revise corrected storyboard so it actually stages the locked face-visible character (still BLOCKED)."""
from common import call, OUT
import shutil

arch = OUT / "_archive"; arch.mkdir(exist_ok=True)
if (OUT / "agent_outputs" / "D_storyboarder_final.md").exists():
    shutil.copy2(OUT / "agent_outputs" / "D_storyboarder_final.md", arch / "D_storyboarder_final_v2_corrected_garment_only.md")

CUE = (OUT / "timing_map.md").read_text(encoding="utf-8")

CTX = r"""
LOCKED CHARACTER DIRECTION (owner brief; governs the creative staging): mid/average male build (NOT skinny/lean, NOT shredded/bodybuilder), bright modern Gen Z styling, natural non-oval face with jawline, consistent identity across shots, believable fit/drape. AI-labelled concept visuals; no real-person/celebrity likeness; no fake exact-product match or try-on.

POLICY CONFLICT: current repo faceless-channel skill requires a blank featureless model; owner direction requires a natural face-visible character. This conflict is UNRESOLVED. Character qualification FAILED; all visual assets MISSING/BLOCKED; production BLOCKED. Do NOT silently substitute a faceless/blank-face model. The storyboard must be designed for the LOCKED face-visible character so it is ready once the owner resolves the policy and grants generation access. Every shot's asset status must stay BLOCKED/MISSING.

Independent auditor's residual critique: the previous corrected storyboard restored the locked direction in labels but staged every shot as garment-led/neck-down/waist-detail with "character depiction BLOCKED" — "a garment-only plan with a lock disclaimer", not actually a storyboard of the locked character. This revision MUST fix that: design a real on-body face-visible character plan.

PRODUCT/COMPLIANCE TRUTH:
- Verified: white tee listing/colour; black regular-fit jeans listing/colour/category (23 Dec 2026 checks); current availability UNKNOWN.
- Overshirt, belt, watch, shoes, light layer, white sneakers = generic styling props, not verified products or exact matches.
- No prices/currency/MRP/discount; no fabricated fabric/fit/stock claims; no fake try-on/exact-product match; no copied competitor shots.
- On-screen "AI concept visuals" label continuous 0.000-35.904s; scene titles 01 College / 02 Sharper / 03 Evening; CTA "Follow and comment — TEE" only 33.996-35.861/35.904s; safe zones: keep critical text out of top 180px and right 120px, bottom 25% clear.
- Actual recorded VO: 35.904s audio, edge-tts en-IN-PrabhatNeural, ~1077 frames at 30fps. Never place CTA earlier than 33.996s.
"""

TASK = r"""
Act as Storyboarder. Produce FINAL STORYBOARD v3 (PRE-PRODUCTION / CHARACTER BLOCKED) for "One Tee, Three Scenes" that actually stages the LOCKED face-visible character.

Hard requirements:
1. 9-12 shots. Every shot time must start/end exactly on cue boundaries from timing_map.md. Required overall structure and key beats:
   - 0.100-5.785 (cues 1-2): hook + AI label. Show the locked character on-body early (e.g., mid/medium shot, natural face visible, bright Gen Z energy, adjusting/pulling on the white tee or stepping into frame with the tee look) — no faceless mannequin, no blank face.
   - 5.785-11.164 (cues 3-4): College build — model on-body face visible wearing white tee + black jeans, generic open overshirt swipes on / opens. Movement: walk-in, overshirt swing, hand adjusting collar/cuff.
   - 11.164-15.473 (cues 5-6): College settle + turn toward Sharper. Face visible in at least one shot.
   - 15.473-19.564 (cue 7): Sharper transformation — tuck tee, add belt/watch, shoe swap; on-body motion (medium/full), face visible or waist/chest detail insert allowed as ONE detail shot, but total shot sequence should keep the character present.
   - 19.564-23.352 (cues 8-9): Date-plan beat into evening setup — on-body walk/turn, face visible.
   - 23.352-27.509 (cue 10): Evening — generic light layer goes on over the same tee + black jeans, white sneakers step; on-body, face visible.
   - 27.509-29.535 (cue 11): half-turn/walk, face visible; outfit movement.
   - 29.535-33.996 (cues 12-13): three quick moving passes (College/Sharper/Evening) with whip-pan/garment-swipe match cuts; face visible; not a lineup.
   - 33.996-35.861/35.904 (cue 14): CTA over continuous forward step/turn, face visible, motion through the end; no static card.
2. At least 7 of the shots must be on-body shots where the model's natural non-oval face/jawline is visible (describe expression/gaze/head turn) with consistent identity, mid/average build, bright Gen Z styling. You may use 1-2 hand/waist detail inserts for transformation mechanics. Do NOT write "featureless", "faceless", "blank face", "no face", "neck-down only", or "character depiction blocked" as the staging. You may (and must) say assets are BLOCKED/MISSING in the Asset status column and in the header; the staging is what the shot WILL show once the policy/asset gate is resolved.
3. No real-person/celebrity likeness; no logos on generic props; no price claims; no fake try-on/exact-product claims.
4. Table columns: Shot # | Time (exact) | Cues | Framing / camera move | Model action / pose + outfit or garment change (including face-visible acting) | Background / light | Transition in | VO cue (exact) | On-screen text | Continuity requirement | Asset status.
5. Header states correction: v3 now stages the locked face-visible character on-body in the majority of shots (fixing auditor's garment-only note), policy conflict unresolved, qualification FAILED, all visual assets MISSING/BLOCKED, no final Reel exists.
6. Footer: persistent "AI concept visuals" 0.000-35.904s; safe zones; 30fps ~1077 frames; exact VO 35.904s; no copied competitor shots; no final Reel; shoot order and asset needs (approved character reference with mid/average build + natural non-oval face + consistent identity; keyframes for 3 outfits; motion clips; non-banned generator/owned assets).
Target ~900-1200 words. Do not include a VO script table; the storyboard table + notes only.
"""

if __name__ == "__main__":
    ctx = CTX + "\n\n=== WINNING CONCEPT (excerpt) ===\n" + (OUT / "winning_concept.md").read_text(encoding="utf-8")[:3800] + "\n\n=== AUTHORITATIVE TIMING MAP ===\n" + CUE
    r = call("storyboarder", "D_storyboarder_final", TASK, context=ctx, max_tokens=3400)
    print(r.get("status"), r.get("provider"), r.get("content_chars"), r.get("validation_errors"))
