"""Corrective rerun: final script + storyboard aligned to actual SRT timing and locked character.
Fixes independent-audit defects: timing drift, faceless character substitution, stale edit plan.
"""
from common import call, OUT
import json

CUE_TABLE = (OUT / "timing_map.md").read_text(encoding="utf-8")

LOCKED = r"""
LOCKED CHARACTER DIRECTION (owner brief; MUST NOT be replaced with a faceless or blank-face model):
mid/average male build (NOT skinny/lean, NOT shredded/bodybuilder), bright modern Gen Z styling, natural non-oval face with jawline, consistent identity across shots, believable fit/drape, AI-labelled concept visuals, no real-person/celebrity likeness, no fake exact-product match or try-on.

POLICY CONFLICT: the current repo faceless-channel skill rule says no face. The owner's latest direction explicitly calls for a natural non-oval face. This conflict is UNRESOLVED and is a production BLOCKER. In this deliverable the LOCKED direction governs the creative description; you must state the conflict prominently and mark character qualification FAILED / production BLOCKED. Do NOT silently redesign the character as "featureless faceless", "blank face", or "no eyes, nose, mouth" — that substitution was rejected in audit. If your skill tells you to use a faceless model, flag the conflict and decline that substitution in the deliverable prose.

GENERATION STATUS: no compliant character or visual asset exists. Do not imply assets are approved, generated, or ready.

PRODUCT & COMPLIANCE TRUTH:
- Verified: white tee listing/colour; black regular-fit jeans listing/colour/category (23 Dec 2026 checks); current availability UNKNOWN; Myntra live recheck 24 Dec timed out.
- White tee link affiliated=false / Earnly tracking pending. Beyoung black jeans ledger affiliated=true but NOT approved/live. Do not call any link earning/live.
- Overshirt, belt, watch, shoes, light layer, white sneakers = generic styling props, NOT verified products or exact matches.
- No prices/currency/MRP/discount, no fabricated fabric/fit/stock/comfort claims, no fake try-on or exact-product visual match.
- Non-delivery CTA exactly: Follow and comment — TEE. No DM/link/details delivery promise.
- Actual recorded VO (edge-tts en-IN-PrabhatNeural, +32% rate, +3Hz, 35.904s, Hinglish male TTS, disclosed as TTS not human). Do not invent new VO lines; use the exact cue text from timing_map.md.
"""

CUE_RULES = r"""
TIMING IS AUTHORITATIVE. Use ONLY the cue start/end times in timing_map.md (35.904s audio, 30fps => ~1077 frames). The previous version drifted from the SRT (e.g. put CTA at 0:31.4-0:35.9); that was an audit defect. Cue 14 "Follow and comment — TEE." is at 33.996-35.861s. If you group cues into a beat/shot, the time range must equal the first cue's start to the last cue's end. Every time value in tables must come from timing_map.md.
"""

if __name__ == "__main__":
    script_task = r"""
Act as Scriptwriter. Produce the corrected FINAL script for the winning concept "One Tee, Three Scenes" (pre-production only; character BLOCKED).

Deliverable structure (~650-950 words):
- Header: target 35.904s actual VO, 1080x1920 9:16, 30fps, Hinglish Indian Gen Z TTS VO (existing audio), status PRE-PRODUCTION / CHARACTER BLOCKED.
- A short "What changed in this corrected version" note: (a) timing now matches the actual SRT cue grid, (b) locked face-visible character direction is restored and the earlier "featureless faceless" substitution is rejected, (c) CTA moved to its real 33.996-35.861s slot.
- The timed script table: Cue(s) | Time (exact from timing_map) | Scene | VO line (exact) | Visual action / transformation in motion (not static slide) | On-screen text (safe area) | Outfit pieces | Truth / guardrail tag.
  Group cues sensibly into the beats: Hook+AI label (1-2), 01 College (3-5), 02 Sharper (6-8), 03 Evening hangout (9-11), Recap (12-13), CTA (14). You may split cue 7 into its tuck/belt/shoe actions within the visual-action column but keep the time exact.
- Three scene outfits: College = white tee + black jeans + generic open overshirt; Sharper = same tee/jeans tucked + generic belt/watch + shoe swap; Evening = same tee/jeans + generic light layer + generic white sneakers. State styling props are generic and current product availability is UNKNOWN.
- On-screen text plan: "AI concept visuals" label must cover at least one-third of runtime (>=11.97s); show exact label window(s); scene titles 01/02/03; CTA only once at 33.996-35.861s; bottom 25% clear; safe area note.
- CTA/motion: CTA over continuous motion (e.g. model completes a forward step/turn as the line lands), not a static folded-tee card. No price/DM/link promise.
- Guardrails: AI concept disclosure, no exact product/try-on claim, no copied competitor wording, no price, no unsupported claims.
- Explicit character blocker + policy conflict statement; what cannot be produced until resolved.
"""

    sb_task = r"""
Act as Storyboarder. Produce the corrected FINAL cinematic storyboard for "One Tee, Three Scenes", pre-production only (character BLOCKED), with 10-12 shots, each aligned EXACTLY to the cue boundaries in timing_map.md.

Requirements:
- Header: 35.904s audio, 9:16 1080x1920, 30fps (~1077 frames), status PRE-PRODUCTION / CHARACTER BLOCKED.
- Prominent "Correction" note: this version restores the LOCKED mid/average-build, bright Gen Z, natural non-oval face with jawline character. The earlier featureless-faceless/blank-face substitution was an audit defect and is rejected. State the unresolved conflict with the faceless-channel rule.
- Storyboard table columns: Shot # | Time (exact) | Cues | Framing / camera move | Model action / pose + outfit or garment change | Background / light | Transition in | VO cue (exact) | On-screen text | Continuity requirement | Asset status.
- Use these shot boundaries (exact): 1: 0.100-5.785 (cues 1-2, hook + AI label, may be one continuous moving garment-led open); 2: 5.785-11.164 (cues 3-4, College build: overshirt opens on); 3: 11.164-15.473 (cues 5-6, College settle / transition to Sharper); 4: 15.473-19.564 (cue 7, tuck + belt + watch + shoe swap with hand/camera motion); 5: 19.564-23.352 (cues 8-9, date-ready beat into evening setup); 6: 23.352-27.509 (cue 10, evening light layer + white sneakers); 7: 27.509-29.535 (cue 11, half-turn/walk); 8: 29.535-33.996 (cues 12-13, three quick moving passes, not a lineup); 9: 33.996-35.861/35.904 (cue 14, CTA with continuous forward step/turn, no static card; label through end). If you need 10-12 shots, split shot 1 into 1a/1b or shot 4 into sub-shots but ALL cut times must be exact cue boundaries from timing_map.md. Shot count 9 is acceptable if each shot is genuinely motion-led; do not pad.
- Every shot must be motion/transformation-led (walk-ins, turns, garment swipes match cut, garment swap by hand, camera tracking, whip pans). No zoom-only stills, no slideshow cards.
- Character in every shot: consistent LOCKED mid/average-build bright Gen Z male with natural non-oval face; face may be full or partial but is NOT blank/featureless/faceless. No real-person likeness.
- Outfits/props/truth: same as script; generic props; no brand marks invented; no price/claims.
- Continuity: same tee shade, jeans, build, face identity, light direction; three outfits only.
- Asset status column: MISSING / BLOCKED for every shot; specify required approved character reference/keyframes/motion clips.
- Footer: label timing: "AI concept visuals" >=11.97s (suggest full duration 0.000-35.904s); safe zones (top 180px / right 120px avoid critical text; bottom 25% clear); no copied competitor shots; cut times must match actual VO; no final Reel exists.
"""

    script_ctx = LOCKED + "\n" + CUE_RULES + "\n\n=== AUTHORITATIVE TIMING MAP ===\n" + CUE_TABLE + "\n\n=== WINNING CONCEPT (corrected) ===\n" + (OUT / "winning_concept.md").read_text(encoding="utf-8")[:4200]
    sb_ctx = script_ctx + "\n\n=== CAPTION / AI DISCLOSURE ===\n" + (OUT / "caption.md").read_text(encoding="utf-8")[:1200]

    r1 = call("scriptwriter", "D_scriptwriter_final", script_task, context=script_ctx, max_tokens=3200)
    print("scriptwriter", r1.get("status"), r1.get("provider"), r1.get("content_chars"), r1.get("validation_errors"))
    r2 = call("storyboarder", "D_storyboarder_final", sb_task, context=sb_ctx, max_tokens=3200)
    print("storyboarder", r2.get("status"), r2.get("provider"), r2.get("content_chars"), r2.get("validation_errors"))
