# Stage 2 — Independent Baseline Audit of Previous Qualification Run

**Audited run:** `boss-agent/runs/qualification/reel-e2e-20261224T1627Z/` (previous branch commit `3d79655`)
**Audit date:** 2026-12-24
**Auditor stance:** independent baseline review before any Stage 2 changes.
**Scope:** actual artifacts, actual PNGs, actual MP4 frames, ffprobe/blackdetect, script/storyboard/outfit/caption/funnel/catalog/compliance/experiment/provenance.

> **Method note:** I did not rely on the previous `final_quality_report.md` score. I inspected all 18 rendered PNGs (sample + format audit), extracted frames from `visual_assets/preview_54s_silent.mp4` at 0, 2, 5, 10, 20, 30, 40, 50 and 53s, and built `workflow_logs/baseline_evidence/baseline_contact_sheet.jpg`. I also inspected the pre-existing FitCheck v0.2 photoreal AI images and old v0.2 preview frames. Playback inspection was by extracted frames plus ffprobe/blackdetect; no claim is made about real-time audio (the baseline preview has no audio stream).

---

## 1. What actually exists in the baseline package

| Item | Finding |
|---|---|
| Deliverables | All 17 required files/folders exist; non-empty. |
| Visual sequence | 18 PNGs at 1080×1920: hook, title, 5 looks × 3 cards (flat-lay / “styled” / detail), CTA. |
| Rendered video | `visual_assets/preview_54s_silent.mp4`: H.264, 1080×1920, 30 fps, 1,620 frames, **54.0 s**, **no audio stream**, ~1.17 MB, ~174 kbps. |
| Frame timing | Hard cut roughly every 2.8 s after initial 0–4 s hook and 4–6 s title, CTA 48–54 s. |
| Audio | **None** in preview; no VO, no music, no SFX, no SRT. |
| Old v0.2 assets present in repo | `runs/lookbook/20261223-v2-formatA/images/` contains 5 photoreal AI concept image + flat-lay (941×1670 class), and `runs/preview/fitcheck-v0.2/reel.mp4` exists. The baseline run did **not** use them. |

---

## 2. Independent technical checks

- `ffprobe`: 1080×1920, 30/1 fps, 1,620 frames, 54.000 s, H.264, **1 video stream / 0 audio streams**.
- `ffmpeg blackdetect` (d=0.01, pix_th=0.10): **`black_start:0 black_end:0.0667`** — the Reel opens on a brief black fade-in frame. At t=0 the extracted frame is fully black. A viewer's first frame is black, not an outfit/hook.
- Scene-change detection (`scene > 0.08`): cuts at approx 0, 4.0, 6.0, 8.8, 11.6, 14.4, 17.2, 20.0, 22.8, 25.6, 28.4, 31.2, 34.0, 36.8, 39.6, 42.4, 45.2, 48.0 and end fade — i.e., **static slides with hard cuts**, no camera motion, no garment movement, no transitions beyond cut/fade.
- Contact sheet evidence: `workflow_logs/baseline_evidence/baseline_contact_sheet.jpg`.
- There is no spoken word/audio track, so previous “VO in first 10s” is only a **planned script**, not delivered audio.

---

## 3. What works

1. **Workflow completeness and safety discipline.** 17 deliverables, 19 agents, runtime skills, tool calls, handoff log, price-free public copy, disclosure/labels, no publish/DM/spend/link action.
2. **Research/product honesty.** Evidence table, sample limits, product truth boundary, Myntra timeout disclosure, no fabricated stock/sizes/earnings; clear compliance audit trail.
3. **Copy/structure.** Script is specific and safe; outfit plan separates verified vs generic; storyboard timings are exact; caption/funnel/experiment are honest about blocks.
4. **Visual consistency at a graphic-design level.** The cream/ink/saffron card system is consistent, legible, with persistent label pills and readable hierarchy.
5. **Provenance/hashes.** Files exist, hashes match, disclosure labels are present on all frames, no brand logos/prices/faces.

---

## 4. What looks amateur / fails as fashion content

1. **It is an infographic slide deck, not a fashion Reel.** Primary visuals are simple outlined T-shirt/jeans/overshirt icons on cards. No human model, no garment drape, no fabric texture, no fit, no styling on a body, no fashion aspiration.
2. **Static slides presented as video.** Every shot holds a still card for 2.8 s with hard cuts. No camera movement, no reveal, no transformation, no choreography, no pacing variety. The task explicitly forbids “static slides presented as a fashion Reel”.
3. **First frame is black.** Fade from black at 0.0–0.067 s fails “strong first-second hook”; the actual first frame has no fashion image.
4. **Excessive explanatory text; weak visual hook.** Hook card is a title + three icon cards + five numbered chips. It explains the concept instead of attracting with an outfit.
5. **Outfit visuals repeat and do not show real styling.** Looks 1, 3 and 5 are the same white tee + black jeans icon, differing only by card labels/layer icon. From a viewer's perspective the “5 looks” look like the same 3 icons over and over.
6. **No clothing realism / no model consistency because there is no model.** Fabric, seams, sleeve length, shoulder fit, shoe shape, layering volume and colour drape are absent.
7. **No audio, no SRT, no music, no rhythm.** A silent 54 s slide deck with 18 static cards has no sound-off hook beyond text, and no sound-on experience.
8. **Top labels crowd the frame** and the card has a lot of empty beige space; composition is layout-first, not garment/photo-first.
9. **It missed existing owned photoreal assets.** The repo already had 5 FitCheck-owned photoreal AI concept images (`runs/lookbook/20261223-v2-formatA/images/`) and a prior v0.2 photoreal edit. The baseline AI Lookbook Producer was pointed at the new empty run directory and never inventoried the existing lookbook, so it fell back to icons. That is an orchestration/asset-discovery failure, not an image-generation capability limit alone.
10. **Previous 85/100 is not a fashion-quality score.** It measured workflow completeness/evidence/compliance on an internal rubric with 15 points for visual quality; even there, visual quality was 12/15 despite being simple icons. Under the Stage 2 rubric it is far below 90.

---

## 5. What fails to resemble real fashion content

- No scroll-stopping outfit/face-less model visual in first second (black frame, then icon cards).
- No outfit transformation or quick-change rhythm.
- No fabric texture, drape, garment construction, shoe/accessory realism.
- No aspirational styling or mood; reads like a product-requirement document.
- No mobile-native full-bleed photography; cards float in beige negative space.
- No music/beat/sound design or voiceover.
- No wardrobe variety strong enough to make five looks feel distinct.

---

## 6. What is missing compared with the inspected competitor examples

From the preserved @wearing.diaries contact sheets (18-Reel snapshot; visual observations only, not performance proof):

| Competitor visual trait (observed) | Baseline gap |
|---|---|
| Full-bleed photoreal faceless male model in every core look | Only outlined icons |
| Consistent model/hair/build across outfit swaps | No model at all |
| Warm studio backdrop, soft directional light, subtle shadow | Flat cream card with no lighting |
| Same pose/background across rapid outfit swaps so garment change is the focus | Cards change icons, not styled looks |
| Visible fabric texture (suede, puffer quilting, denim twill, knit rib, coat wool) | No fabric at all |
| Clean full-body head-to-toe framing, shoes included | Garment icons only |
| Bold short on-screen labels near top/right, not paragraphs | Multiple lines of labels, pills, piece names, style notes |
| 2–3 s visual rhythm with outfit changes, animated/cropped details | Static 2.8 s slide holds |
| CTA end card with clear keyword and visual recap | Text CTA card with tiny chips; no photographic recap |
| Aspirational but wearable outfits (jacket/overshirt/knit/coat) | Generic basic icons; no styling aspiration |

**Caution:** competitor visual style is an inspiration/observation, not a causal or copy target. Its aesthetic is aggressive/high-contrast and sometimes cluttered; FitCheck should take the **photographic fashion-first principles** (full-bleed model, garment realism, consistent studio, fast swaps, clear short labels), not copy its graphics, captions, branding or outfits.

---

## 7. What is unsupported by actual evidence in the previous package

- “85/100 qualification” is a workflow/compliance score, not evidence of fashion appeal or audience performance. No audience test, no views/reach/retention, no conversion.
- “No unexpected black screens” / visual quality claim is contradicted by the actual first-frame black frame and static-slide structure.
- “AI visual” compliance language is consistent with programmatic illustrations, but there are no actual AI-generated visuals; old v0.2 photoreal assets were not used.
- “Editing-ready with voiceover plan” is only a script; no VO/audio/SRT exists.
- “5 distinct looks” is only partially supported: looks 1/3/5 share the same tee+jeans base and only labels/icons differ; visually they are not five distinct styled looks.
- Affiliate funnel is not operational; only planning/draft with non-delivery CTA and unapproved links.

---

## 8. Previous weaknesses that remain unresolved

1. No audio/VO/music/SRT/final audio export.
2. No live product-image references inside visual assets (old v0.2 images use generic styling, not exact selected SKUs).
3. Myntra/Levi's live page check timed out; sizes/stock unknown; Levi's link `affiliated=false`/pending.
4. Real-comment follow-gate test NOT_RUN; no DM/link delivery live.
5. Instagram Insights unavailable; 0 posts, no audience data.
6. Compliance PASS was draft/text audit, not human legal review.
7. Creative/fashion quality not independently evaluated; no competitor side-by-side visual review by a human.
8. Existing v0.2 TTS audio was rejected by owner; owner audio direction unresolved.

---

## 9. Stage 2 baseline score (independent, before changes)

Using the Stage 2 rubric:

| Category | Max | Baseline score | Reason |
|---|---:|---:|---|
| Fashion appeal | 20 | **4** | Infographic icon cards, no fashion image/model/aspiration. |
| Visual realism | 15 | **2** | Outlined icons; no fabric/drape/lighting/body. |
| Hook strength | 15 | **7** | Clear text promise, but black first frame + static icon cards; weak scroll-stop. |
| Outfit styling | 15 | **8** | Coherent logic on paper, but visually repetitive; no styled looks. |
| Pacing and transitions | 10 | **4** | Static slides, hard cuts, one fade from black; no motion/beat. |
| Mobile readability | 10 | **8** | Large legible text and safe zones, but text-heavy/crowded top labels. |
| Product accuracy | 5 | **4** | Honest catalog/limits; no visual product match; one merchant unverified live. |
| CTA and affiliate funnel | 5 | **2** | Non-delivery CTA and gated plan; not live, no real-comment test, links unapproved. |
| Compliance | 5 | **5** | Price-free, disclosures/labels, no unauthorized action; draft PASS. |
| **Total** | **100** | **44/100** | **FAIL as fashion-first content.** |

**Audit verdict:** The previous package is a credible **operational/evidence workflow artifact**, not a credible fashion Reel. The reported 85/100 is **not defensible** under a fashion-first creative rubric. It must be treated as baseline **44/100**, with the main failures being visual format (icon slides), black first frame, static pacing, no audio/SRT, and missed owned photoreal assets.

**Stage 2 direction:** build a photoreal, full-bleed, music-led, mobile-first fashion edit using FitCheck-owned photoreal AI concept images (existing v0.2 assets) plus new derivative detail crops and a new edit, while clearly labelling them AI concept visuals, not exact product photos or real try-ons. Where live image generation is unavailable (see `workflow_logs/image_generation_blockers.md`), this is the honest best fallback; do not present newly generated images as created if they were not.
