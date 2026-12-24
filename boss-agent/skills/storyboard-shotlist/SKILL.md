# SKILL: storyboard-shotlist

**Used by:** storyboarder (and editor_copilot as reference)
**When:** turning an approved script/hook into a shot-by-shot storyboard before editing.

## Shot recipe that keeps the reel alive (competitor-learned, don't copy 1:1)
For every look, plan **4–6 assets** so the edit never sits on one static image:
1. **Flat-lay build** (3–4 s): items appear one by one on cream bg — top → bottom → outer → shoes (→ accessory). One asset per step OR a single flat-lay image revealed with masked text/cut-outs.
2. **AI model — hero pose** (front, hand in pocket, head-to-toe, featureless blank face).
3. **AI model — alternate pose** (walking / adjusting collar / side angle / holding watch).
4. **AI model — 2-pose or 3-pose composite** (create by placing pose cut-outs on same cream canvas).
5. **Close-up detail** (jacket texture, watch, shoes, collar — optional for 1–2 looks).
6. **Title / CTA cards** on the same cream background.

## MANDATORY per look (do not skip)
Every one of the 5 looks MUST have at least three storyboard rows:
- **(a) flat-lay build** — pieces appear one by one on cream bg (top → bottom → outer → shoes).
- **(b) hero AI model shot** — front, head-to-toe, faceless featureless blank-faced model.
- **(c) alternate pose** — at least one different pose/angle (walking, side, adjusting collar/sleeve).
- optional (d) close-up detail (fabric/watch/shoes).
The **asset checklist** MUST list the actual files for all three per look, e.g.:
`look-01-flatlay.png`, `look-01-hero.png`, `look-01-alt.png` … `look-05-alt.png`
and note `"flat-lay + alternate-pose images: MISSING until generated"` if they do not exist yet.

## Safe zones & legibility
- 1080×1920, 30 fps. Keep **bottom 25% (last ~480 px) empty of critical text**, avoid top ~180 px and right ~120 px.
- On-screen text: **≤ 8 words per line**, max 2 lines, high contrast, bold sans (Inter/Poppins/Segoe UI Bold).
- `"AI concept visuals"` label: persistent small pill top-left the whole reel (≥ 1/3 runtime = ≥ 18 s of 54 s). On CTA card also show full line `"AI concept visuals – not a real photo or try-on"`.

## Output format
Table with columns: `shot # | timecode | shot type | action / visual | on-screen text overlay | audio/VO cue | location / prop | duration (s)`
Then:
- **Asset checklist** (what to generate/photograph): flat-lay items, alt poses, close-ups, title/CTA cards — with suggested filenames (`look-01-flatlay.png`, `look-01-alt.png`…).
- **Label timing plan**: exact seconds where the AI label is visible and total (must be ≥ 18 s).
- Mark unverified facts `UNKNOWN`. No real faces, no fake try-on, no branded logos/text inside generated images.

## Rules
- Every on-screen claim must be backed by the script / selected product brief. **No price, MRP, discount or link text anywhere on screen or in the asset checklist.**
- Use the **selected product images + cloth facts** (from the content brief) to know how the cloth really looks — collar, fabric texture, buttons, cut, colour — and describe it accurately in shot notes (AI concept visuals stay labelled, no fake try-on).
- Use only allowed tools: VN Video Editor, Instagram Edits, DaVinci Resolve Free, HyperFrames (never CapCut / Google Flow).
- FastH3 clips: max 5 s, 832×480 — use only as cropped b-roll/motion, never as the main look visual.
- Draft only — human owner approves before production.
