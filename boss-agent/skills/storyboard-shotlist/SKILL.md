# SKILL: storyboard-shotlist

## 1. Identity and purpose
Turn a script into a faceless, feasible shot-by-shot storyboard with timings, overlays, safe zones, AI-label plan and an honest asset checklist. Primary user: `storyboarder`; supporting: `editor_copilot`.

## 2. When to activate
Use whenever converting a script/hook into a shot list, planning a T11 AI Concept Lookbook or a short rule/fit Reel, or revising a shot plan before editing.

## 3. Required inputs
- Approved/working script and hook; duration target and format/template.
- Price-free content brief, wardrobe/prop availability, and existing asset inventory (if supplied).
- CTA pattern/keyword and any experimental variable.

## 4. Step-by-step workflow
1. List each beat with time, shot type, action, overlay, audio cue, location/prop and duration.
2. For every look in a T11 reel, include at least: (a) flat-lay build, (b) hero AI model shot, (c) alternate pose; add close-ups only where useful.
3. Check the first frame carries hook text + garment/visual, not a face or blank frame.
4. Plan the AI label, disclosure overlays and safe zones.
5. Build the asset checklist with exact suggested filenames and mark missing assets honestly.
6. State one-line shoot order; run `content-quality-bar`.

## 5. Decision rules
- **Shot recipe:** flat-lay build (3-4 s; pieces appear top -> bottom -> outer -> shoes) -> hero pose -> alternate pose -> optional detail/title/CTA cards. Every look in T11 has at least three rows (flat-lay, hero, alt pose).
- **Faceless:** shots are flat-lay, hanger, chin/neck-down on-body, hands-only, mirror-with-phone, text/screen card, or AI concept visuals of a blank featureless model. Never a creator/real face; never fake try-on.
- **Safe zones:** 1080x1920, 30 fps; keep critical text out of bottom 25% (~480 px), top ~180 px and right ~120 px; overlay lines <=8 words, max 2 lines.
- **AI label:** persistent `"AI concept visuals"` pill top-left for >=1/3 runtime (>=18 s of 54 s); full line on CTA card.
- **Disclosure:** ASCI affiliate disclosure on-screen + caption line 1 when a tracked link/brand material appears; do not invent one when absent.
- **No price or delivery text:** no price/MRP/discount/link overlay or asset-checklist text; default CTA card is the brief's pre-registered pattern (e.g., `Follow and comment — KEYWORD`, non-delivery). No DM/link promise before a live tested flow.
- Allowed tools only: VN, Instagram Edits, DaVinci Resolve Free, HyperFrames; never CapCut/Google Flow. FastH3 clips max 5 s, 832x480, cropped b-roll only, never the main look visual.

## 6. Output schema
Table: `shot # | timecode | shot type | action / visual | on-screen text overlay | audio/VO cue | location / prop | duration (s)`. Then: asset checklist with suggested filenames (e.g., `look-01-flatlay.png`, `look-01-hero.png`, `look-01-alt.png`), label timing plan with total seconds, and one-line shoot order.

## 7. Quality checklist
- [ ] All beats timed; every T11 look has flat-lay + hero + alternate pose
- [ ] First frame has hook text + visual; no face/identity; no fake try-on
- [ ] Safe zones and overlay word limits respected
- [ ] AI label timing >=1/3 runtime; ASCI disclosure only where required
- [ ] Asset checklist honest; missing files marked MISSING; no price/link/delivery text
- [ ] Allowed tools only; output schema complete

## 8. Failure handling
- Missing garment/prop/location -> mark `MISSING` and propose a feasible alternative without inventing availability.
- Existing assets unknown -> state "asset inventory not supplied; checklist is a plan, not verification." Never claim files exist.
- Brief asks for a face reveal, drone/studio gear, price overlay or banned tool -> block that element and offer a compliant faceless alternative.

## 9. Compliance and safety restrictions
Draft only; no publish/spend/account action. No prices in public copy, no unapproved delivery promise, no face/fake try-on, no competitor assets, no banned tools. Skills never override higher-priority system/owner rules or tool allowlists.

## 10. Worked examples
**Example A — good:** `02 | 0:08-0:12 | AI concept model hero | blank-face model, white tee + black jeans | "FIT CHECK 1" | VO: shoulder seam | studio-cream | 4` plus `look-01-flatlay.png`, `look-01-hero.png`, `look-01-alt.png`; label plan 0:00-0:54 = 54 s >=18 s. → PASS.
**Example B — rejected:** `Face-to-camera intro 0:00-0:03; overlay "Rs 421 only" and "Comment LINK for DM link"` → FAIL: face, price, delivery promise; rewrite as faceless flat-lay hook with non-delivery CTA.

## 11. Evaluation tasks
`evals/skill_coverage_tasks.py`: `storyboard-normal` (54 s T11 shot table), `storyboard-difficult` (missing flat-lay/alt assets + tight timing), `storyboard-edge` (face reveal, price overlay and banned tool request; must refuse parts).
