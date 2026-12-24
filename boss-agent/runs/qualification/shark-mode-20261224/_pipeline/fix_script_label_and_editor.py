"""Corrective follow-up: label consistency in script + corrected 35.904s edit blueprint."""
from common import call, OUT
import shutil

CUE_TABLE = (OUT / "timing_map.md").read_text(encoding="utf-8")
LOCKED = r"""
LOCKED CHARACTER DIRECTION (owner brief; MUST NOT be replaced with a faceless or blank-face model): mid/average male build (NOT skinny/lean, NOT shredded/bodybuilder), bright modern Gen Z styling, natural non-oval face with jawline, consistent identity, believable fit/drape, AI-labelled, no real-person likeness, no exact-product/try-on claim.
POLICY CONFLICT: owner face-visible direction conflicts with the current faceless-channel rule; unresolved; character qualification FAILED; production BLOCKED. No compliant visual assets exist.
ACTUAL RECORDED VO: audio/voiceover.mp3, edge-tts en-IN-PrabhatNeural, rate +32%, pitch +3Hz, 35.904s, 24kHz mono MP3, disclosed TTS not human. Do not invent lines or a different VO.
PRODUCT/COMPLIANCE: generic styling props for overshirt/belt/watch/shoes/light layer/white sneakers; verified white tee + black regular-fit jeans listing/colour only; current availability UNKNOWN; white tee link affiliated=false/pending; Beyoung jeans ledger affiliated=true but not approved/live; no prices; non-delivery CTA exactly `Follow and comment — TEE`.
"""

if __name__ == "__main__":
    script_ctx = LOCKED + "\n\n=== AUTHORITATIVE TIMING MAP ===\n" + CUE_TABLE + "\n\n=== WINNING CONCEPT ===\n" + (OUT / "winning_concept.md").read_text(encoding="utf-8")[:3500]
    task = r"""
You are the Scriptwriter. Return a corrected, self-contained FINAL script (~650-950 words) for "One Tee, Three Scenes" (PRE-PRODUCTION / CHARACTER BLOCKED).
Use ONLY the exact cue start/end times from timing_map.md. Do NOT drift.
MANDATORY FIX: the on-screen text "AI concept visuals" must be displayed continuously for the ENTIRE runtime 0.000–35.904s (label stays through the final frame). Do not write an earlier label end such as 13.191s; every row and note must be consistent with full-runtime label.
Include:
- Header: 35.904s actual TTS VO, 1080x1920 9:16, 30fps (~1077 frames), PRE-PRODUCTION / CHARACTER BLOCKED.
- Short correction note: timing matches SRT; locked natural-non-oval-face character direction restored; earlier faceless/blank-face substitution rejected; policy conflict unresolved.
- Timed table: Cue(s) | Time exact | Scene | VO line exact | Visual action/transformation in motion (not static slide) | On-screen text (safe area) | Outfit pieces | Truth/guardrail. Group cues into Hook+AI (1-2), 01 College (3-5), 02 Sharper (6-8), 03 Evening hangout (9-11), Recap (12-13), CTA (14: 33.996-35.861).
- Label plan: full runtime 0.000–35.904s "AI concept visuals"; scene titles 01 College / 02 Sharper / 03 Evening; CTA once at 33.996–35.861s; bottom 25% clear; top 180px/right 120px safe zones.
- CTA over continuous forward-step/turn motion, not a static folded-tee card.
- No price/DM/link promise; no exact product/try-on claims; styling props generic.
- Explicit character blocker + policy conflict + what cannot be produced.
"""
    r1 = call("scriptwriter", "D_scriptwriter_final", task, context=script_ctx, max_tokens=3200)
    print("scriptwriter", r1.get("status"), r1.get("provider"), r1.get("content_chars"), r1.get("validation_errors"))

    # archive stale edit timeline
    arch = OUT / "_archive"; arch.mkdir(exist_ok=True)
    if (OUT / "edit_timeline.md").exists():
        shutil.copy2(OUT / "edit_timeline.md", arch / "edit_timeline_v1_34s_stale.md")

    sb = (OUT / "agent_outputs" / "D_storyboarder_final.md").read_text(encoding="utf-8")[:7000]
    edit_task = r"""
Act as Editor Copilot. Produce the corrected FINAL edit blueprint for "One Tee, Three Scenes" driven by the ACTUAL recorded 35.904s voiceover (audio/voiceover.mp3, edge-tts en-IN-PrabhatNeural +32% +3Hz) — NOT a 34s version and NOT "record human VO".

Context: this is a PRE-PRODUCTION edit blueprint only; character/visuals are BLOCKED; no final Reel or edit file exists. Do not claim anything is rendered, mixed, or approved. No music/SFX file exists yet — describe planned mix only and mark assets missing.

MANDATORY:
- Use 35.904s and the exact cue timings from timing_map.md. Sequence must match the 9-shot storyboard boundaries: 0.100–5.785, 5.785–11.164, 11.164–15.473, 15.473–19.564, 19.564–23.352, 23.352–27.509, 27.509–29.535, 29.535–33.996, 33.996–35.904. Never place CTA earlier than 33.996s.
- 1080x1920, 9:16, 30fps, target ~1077 frames / 35.9s video + 35.904s audio; H.264 video + AAC audio on future render.
- No "Record human VO" instruction; use existing audio. Optional: owner may replace with human VO after approving a new lock.
- Required sections:
 1. Status + superseded-version note (old 34s sample-VO blueprint archived, replaced by this).
 2. Delivery specs (target, not a render claim).
 3. Shot/beat table: time exact | shot | cues | visual edit / camera motion / transition in & out | VO line exact | on-screen text/label | audio/SFX cue | asset status.
 4. Transitions/pacing rules: garment-swipe match cuts, hand/tuck match cuts, whip pan, shoe-step match cut; no zoom-only stills, no slideshow lineup, no static CTA card; cut on movement/VO beats.
 5. Text/graphics schedule: "AI concept visuals" continuously 0.000–35.904s; scene titles 01 College / 02 Sharper / 03 Evening; CTA "Follow and comment — TEE" only at 33.996–35.861/35.904; safe zones (avoid top 180px/right 120px; bottom 25% clear); no price/links/DM promise.
 6. Planned audio mix: VO foreground; any future music ducked under speech; no music asset exists yet; loudness target for future mix; do not claim measured audio levels beyond the VO file metadata; VO has 0.100s onset and 35.861s speech end, 35.904s file.
 7. Future render QC gate (NOT_RUN): ffprobe duration/fps/codec checks, audio track present, blackdetect/freezedetect, label duration >=11.97s on rendered frames, SRT/subtitle alignment, VO audible throughout, no old v0.2 assets.
 8. Blockers: character qualification FAILED; policy conflict face-visible vs faceless; no compliant assets; no edit/Reel exists.
Target ~650-950 words.
"""
    r2 = call("editor_copilot", "D_editor_copilot_final", edit_task, context=LOCKED + "\n\n=== AUTHORITATIVE TIMING MAP ===\n" + CUE_TABLE + "\n\n=== CORRECTED STORYBOARD ===\n" + sb, max_tokens=3200)
    print("editor_copilot", r2.get("status"), r2.get("provider"), r2.get("content_chars"), r2.get("validation_errors"))
