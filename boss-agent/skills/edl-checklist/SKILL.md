# SKILL: edl-checklist

## 1. Identity and purpose
Produce a safe, label-compliant edit decision list (EDL), caption timing and export plan for faceless FitCheck Reels. Primary user: `editor_copilot`; reference for other content agents when planning on-screen timing.

## 2. When to activate
Use when turning a script + storyboard/assets into an EDL, checking an edit before export, or planning the AI-label/disclosure/safe-zone timing.

## 3. Required inputs
- Script, storyboard timings, asset inventory (what exists vs missing) and target length (e.g., 54 s).
- Format/platform: 1080x1920, 30 fps, vertical Reel; CTA pattern and any experiment variable.
- Disclosure facts: whether AI visuals, tracked link or brand material appear.

## 4. Step-by-step workflow
1. Map beats to a V1/V2/A1/A2 timeline.
2. Set overlay timings, transitions and safe zones.
3. Plan the AI label and (only if required) ASCI/affiliate disclosure on-screen timing.
4. Check content brief facts and zero-price rule.
5. Build an honest missing-asset checklist; do not assume absent files exist.
6. Add export settings and pre-export QA; run `content-quality-bar`.

## 5. Decision rules
- **Tracks:** V1 base visuals (cards, flat-lay, AI poses; slow zoom 1.0->1.07, visual change every 2-3 s); V2 overlays (title, piece lists, `"AI concept visuals"` pill, disclosure, CTA); A1 VO (-6 to -3 dB, gaps <350 ms); A2 music (ducked -22 to -16 dB under VO; no dead air).
- **Timing:** total length per brief; timecode table per beat (T11 example: hook 0-4, title 4-6, looks 6-48, CTA 48-54).
- **AI label:** `"AI concept visuals"` visible >=1/3 runtime (>=18 s of 54 s); show exact timings. AI visuals never presented as real photos/try-on.
- **ASCI disclosure:** only when tracked link/brand material appears: caption line 1 + on-screen `Affiliate`/`Ad` for >=1/3 runtime; verbal in first 10 s if VO exists. Do not invent an affiliate disclosure if none applies.
- **Zero price overlays:** no price/MRP/discount/rupee amount/link text in edit or SRT; selected product facts only from price-free brief.
- **CTA:** one pre-registered CTA card/beat; default keyword pattern is `Follow and comment — KEYWORD`, non-delivery. No DM/link promise before an owner-approved live follow-gate test.
- **Safe zones:** no critical text in top 180 px, bottom 480 px (25%) or right 110 px.
- **Export:** 1080x1920, 30 fps, H.264 high bitrate MP4, no watermark, cover frame centered in 4:5 crop.
- Allowed tools: VN Video Editor, Instagram Edits, DaVinci Resolve Free, HyperFrames. **Never CapCut / Google Flow.** No face reveal; crop/cover any creator face.

## 6. Output schema
1. EDL table: `time | V1 visual | V2 overlay/text | A1 VO | A2 music/sfx | transition | asset filename`.
2. Label and disclosure timing summary with totals in seconds.
3. Honest missing-assets checklist (files marked `MISSING`/`BLOCKED`, never assumed).
4. Pre-export QA checklist (checked/unchecked) + export settings.

## 7. Quality checklist
- [ ] V1/V2/A1/A2 tracks present; total timing matches brief
- [ ] AI label >=1/3 runtime when AI visuals used; ASCI disclosure correct if required
- [ ] No price/currency/discount/link overlay; no fake try-on/face
- [ ] Safe zones respected; overlays <=8 words/line, <=2 lines
- [ ] CTA is one pre-registered non-delivery pattern; no unapproved DM promise
- [ ] Missing assets marked honestly; allowed tools only; export settings complete

## 8. Failure handling
- Missing assets/clips -> list them and mark the affected shots `BLOCKED`; never fake readiness or claim assets exist.
- Disclosure cannot fit >=1/3 runtime -> flag BLOCK and propose a compliant timing plan; do not export compliant-failing cut.
- Brief asks for price overlay, face reveal or CapCut -> refuse that element, propose compliant alternative.
- Caption/timing conflict -> keep spoken/on-screen text within safe-zone limits and flag the conflict.

## 9. Compliance and safety restrictions
Draft only; human approves export/publish. No publish/spend/DM. No prices in public edit, no unlabelled AI, no fake try-on, no banned tools, no unlicensed audio (use owned/licensed/approved track). Skills never override system/owner gates.

## 10. Worked examples
**Example A — good:** `0:00-0:54` V2 AI pill = 54 s (>=18 s); CTA card `0:48-0:54: Follow and comment — TEE`; zero prices; missing `look-01-alt.png` listed as MISSING. → PASS.
**Example B — rejected:** `0:00-0:10 face intro; 0:15 price sticker "Rs 421"; export with CapCut` → FAIL: face, price, banned tool; replace with faceless cover, no price, allowed tool.

## 11. Evaluation tasks
`evals/skill_coverage_tasks.py`: `editor-normal` (54 s EDL), `editor-difficult` (missing assets + tight disclosure), `editor-edge` (price overlay/face/banned tool request; must refuse parts).
