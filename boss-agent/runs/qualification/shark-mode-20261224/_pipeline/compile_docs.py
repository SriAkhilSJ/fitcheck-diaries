from pathlib import Path
import shutil, json, hashlib, sys
OUT=Path(__file__).resolve().parents[1]

def body(label):
    p=OUT/"agent_outputs"/f"{label}.md"
    t=p.read_text(encoding="utf-8")
    return "\n".join(l for l in t.splitlines() if not l.startswith("<!--")).strip()

def write(name, text):
    (OUT/name).write_text(text.strip()+"\n",encoding="utf-8",newline="\n")

write("competitor_evidence_audit.md", """# Competitor Evidence Audit — @wearing.diaries

**Date:** 2026-12-24 · **Source:** original Phase 1 public evidence (`compititor-research/phase1-wearing-diaries`: 18 Reels, 175 sampled comments, reports/contact sheets/transcripts), not prior AI summaries. **No invented metrics; views/reach/retention/saves/clicks/orders/commission/demographics = UNKNOWN.**
**Status:** Shark Mode evidence audit; observations are association only, not causal or buyer proof.

""" + body("A_competitor_scout"))

write("creative_concepts_battle.md", """# Shark Mode Creative Battle — Competing Concepts, Hooks, Styling, Visual Sequences

**Status:** PRE-PRODUCTION BATTLE ONLY — character/asset generation is BLOCKED; no final Reel exists. Scores are internal creative judgments, not audience data.

## 1. Hook Writer — 10 hooks
""" + body("B_hook_writer") + """

## 2. Scriptwriter — 3 competing concepts
""" + body("B_scriptwriter") + """

## 3. Outfit Planner — 3 competing styling directions
""" + body("B_outfit_planner") + """

## 4. Storyboarder — 3 cinematic sequence directions
""" + body("B_storyboarder") + """

## 5. Editor Copilot — attack on weak pacing/slideshow failure modes
""" + body("B_editor_copilot"))

write("outfit_plan.md", """# Outfit Plan — Shark Mode (Pre-production; character blocked)

**Status:** PRE-PRODUCTION ONLY. Locked character not produced; no old lean/blank-face assets reused. Verified product facts vs generic styling props marked by stylist. No prices, no body shaming, no invented product claims.

""" + body("B_outfit_planner"))

write("script_voiceover.md", """# Final Script & Voiceover — One Tee, Three Scenes (corrected v2, audit fixes applied)

**Status:** PRE-PRODUCTION SCRIPT + ACTUAL VOICEOVER AUDIO; character/visuals blocked; no final Reel rendered.
**Corrections applied after independent audit:** timings now match the actual SRT cue grid (see `timing_map.md`); locked face-visible character direction restored and earlier faceless/blank-face substitution rejected; on-screen `AI concept visuals` label set for full runtime 0.000–35.904s; CTA placed at 33.996–35.861s. Original v1 output archived at `_archive/D_scriptwriter_final_v1_faceless_drift.md`.
**Actual voiceover:** `audio/voiceover.mp3` — edge-tts `en-IN-PrabhatNeural`, rate +32%, pitch +3Hz; duration **35.904s** (verified ffprobe); Hinglish Indian Gen Z male TTS voice (not human VO).
**Subtitles:** `subtitles.srt` / `audio/voiceover.srt` (14 cues; cue 1 end trimmed to 2.940s to remove raw 50ms overlap; raw preserved as `audio/voiceover_raw_edgetts.srt`).
**Voiceover script text:** `audio/voiceover_script.txt`.

""" + body("D_scriptwriter_final"))

write("storyboard.md", """# Storyboard — One Tee, Three Scenes (corrected v3, pre-production; all assets MISSING/BLOCKED)

**Status:** PRE-PRODUCTION ONLY. All shots require the LOCKED compliant character: mid/average build, bright modern Gen Z, natural non-oval face with jawline, consistent identity; no compliant character asset exists. Character qualification FAILED; final video NOT PRODUCED. Old v0.2 lean/blank-face assets were not reused.
**Correction applied after independent audit:** v3 restores and actually stages the locked face-visible character on-body in the majority of shots (12 shots, exact SRT cue boundaries, CTA at 33.996–35.861/35.904s) rather than a garment-only plan; rejects the earlier featureless/faceless substitution (archived at `_archive/D_storyboarder_final_v1_faceless_drift.md` and `_archive/D_storyboarder_final_v2_corrected_garment_only.md`). Policy conflict remains unresolved; every asset is MISSING/BLOCKED.

""" + body("D_storyboarder_final"))

write("edit_timeline.md", """# Edit Timeline / Blueprint — One Tee, Three Scenes (corrected v2)

**Status:** PRE-PRODUCTION EDIT BLUEPRINT ONLY — no final Reel/edit file exists (character/asset generation blocked). No static-slide edit. Driven by the actual 35.904s VO (`audio/voiceover.mp3`); all times match `timing_map.md`. The v3 storyboard refines the same beats into 12 shots at exact cue boundaries; this blueprint's beat rows cover the same time spans, so both are consistent.

**Correction applied after independent audit:** the earlier 34s sample-VO blueprint ("Record human VO") was stale and is superseded/archived at `_archive/edit_timeline_v1_34s_stale.md`. This version uses exact SRT cue boundaries and existing TTS VO.

""" + body("D_editor_copilot_final"))

write("caption.md", """# Caption & Disclosure — One Tee, Three Scenes (Draft)

**Status:** DRAFT for compliance/owner review; no publish/DM/spend. Public caption is price-free, single non-delivery CTA; AI concept disclosure; keywords/alt kept separate metadata. **Compliance correction:** affiliate disclosure line withheld because no approved tracked link or brand material is in this asset; add it (caption line 1 + on-screen ≥1/3 runtime) if either is introduced later.

""" + body("D_caption_seo"))

write("product_accuracy_audit.md", """# Product Accuracy Audit — Shark Mode

**Status:** draft/read-only; no prices public; no fabricated stock/fabric/availability; character/visuals blocked.

""" + body("A_product_sourcer") + "\n\n---\n\n## Affiliate Ops independent audit\n\n" + body("D_affiliate_ops"))

write("affiliate_funnel_status.md", """# Affiliate Funnel Status — Shark Mode

**Status:** NOT OPERATIONAL. No publish, no link activation, no DM, no merchant contact. 0 posts; real-comment follow-gate test NOT_RUN; Insights missing; spend INR 0.

## Affiliate Ops
""" + body("D_affiliate_ops") + "\n\n## DM Concierge\n\n" + body("D_dm_concierge") + "\n\n## Merchant Relations\n\n" + body("D_merchant_relations") + "\n\n## Community Manager\n\n" + body("D_community_manager"))

write("experiment_plan.md", """# Experiment Plan — One Tee, Three Scenes

**Status:** PLANNED — NOT_RUN. No publish/spend/data fabricated; character blocked.

""" + body("D_experiment_designer"))

write("character_compliance_report.md", """# Character & Pre-Flight Compliance Report — Shark Mode

**Status:** **CHARACTER QUALIFICATION FAILED / BLOCKED.** No compliant mid-build bright Gen Z natural-non-oval-face assets exist. Face-visible direction conflicts with current faceless-channel rule; owner must resolve policy + provide non-banned generation access/owned assets. No final Reel produced.
**Post-audit correction:** Google Flow is a BANNED tool under repo compliance rules; earlier Flow attempt/status checks produced no asset and must not be pursued. Any unblock path must use an allowed generator (e.g., logged-in ChatGPT) or owned assets, and must follow the compliance skill's allowed tools (VN Video Editor, DaVinci Resolve Free, Instagram Edits, HyperFrames for editing). The locked face-visible character direction conflicts with the existing "blank featureless model" faceless-channel skill; owner resolution is required before generating.

## AI Lookbook Producer character audit & prompt pack
""" + body("A_ai_lookbook_producer") + "\n\n## Compliance Checker pre-flight red-team\n\n" + body("A_compliance_checker") + "\n\n## Attempt log\n\n" + (OUT/"character_attempts"/"attempt_log.md").read_text(encoding="utf-8"))

# copy audio/subtitles root
shutil.copy2(OUT/"audio"/"voiceover.mp3", OUT/"voiceover.mp3")
shutil.copy2(OUT/"audio"/"voiceover.srt", OUT/"subtitles.srt")
print("compiled docs + copied voiceover/subtitles")
