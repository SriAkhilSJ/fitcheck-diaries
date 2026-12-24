# M1 — Visual system & AI image prompt library

**Course:** The wearing.diaries Method · **Owner:** Subagent A · **Taught to:** AI Lookbook Producer (#19), Storyboarder, Outfit Planner, Editor Copilot
**Source:** `01-channel-data.md` (dossier, snapshot 2026-12-23) + `20-ai-lookbook-format.md`. Everything is observed from the 12 newest posts; items seen in **one reel only** are tagged **[1 reel]**. Production tools are not verifiable from outside.
**How to use:** take the grammar and prompt templates; never the original images, captions or look names.
**Reel keys:** R1 = reference winter lookbook (DfojQYwxdpJ, 53.6 s) · R2 = short-height rules · R3 = shoes × pants · R4 = 10 jackets · R5 = 3 jeans · R6 = wedding mistakes · R7 = beard styles.

---

## 1. The visual grammar

### 1.1 AI cast (all AI-generated, all with a **blank featureless face** — no eyes, nose or mouth)
| Cast | Job on screen | Look | Seen in |
|---|---|---|---|
| **Presenter** | Talks to camera with gestures; opens reels, holds props, phone, card; closes with CTA | AI male, wavy black hair, same build; waist-up/three-quarter framing | R1–R7 |
| **Look model** | Wears the outfit in list / lookbook segments; single or composited poses | Same featureless AI male, same hair/build inside a reel; full-body head-to-toe incl. shoes | R1, R4, R5 |

**Presenter outfits (rotate one outfit per reel, not per shot):**
- **O1** White shirt + black pleated trousers + watch + necklace — R1 (same colours on a model in R2)
- **O2** Black shirt + brown trousers — R2, R3 (end), R7
- **O3** Navy shirt + grey trousers — R6 **[1 reel]**
- **O4** Green shirt + black trousers — R5 **[1 reel]**

### 1.2 Pose vocabulary
**Presenter / hand poses (all one-hand or two-hand gestures, face stays blank):**
| Pose | What it signals | Seen in |
|---|---|---|
| Open palm, arm extended ("let me show you") | intro / hand-off to next section | R1, R2 (end) |
| Palms-up shrug (both forearms raised) | "so what do you do?" beat, returns mid/end reel | R1, R2, R3 |
| Finger-gun pointing at camera | direct warning / rule beat | R2 |
| Thinking hand on chin | choosing between options | R5 |
| Hand over eyes (peeking) | "look at this" reveal | R5 |
| Thumbs-up | approval / verdict | R5 |
| Holding a garment on a hanger (two jackets) | "First… / Second…" comparison | R2 |
| Holding jeans / shirt + jeans up to camera | item spotlight, with red "?" | R5 |
| Holding a white card "Comment Link 🔗" | conversion CTA | R5 **[1 reel]** |
| Holding phone, pointing at it / holding tablet "WD updates" | follow / channel CTA | R3, R1 |
| Leaning over black hard case glowing **"?"** | curiosity hook | R1, R2 |
| Pointing up beside the agenda list / pointing at end card | roadmap, closing ask | R6 |
| Holding striped shirt, holding two jackets | rule demonstration | R2 |

**Model poses (look segments):** single standing pose → **2-pose composite** (e.g. standing + walking) → **3-pose composite** (e.g. + hand-in-hair or walking) — R1. Models also stand side by side for ✗/✓ comparisons (R2, R6); end of R3 showed 4 mini models in one row (white shirt, brown pants, different shoes).

### 1.3 Backgrounds (pick one per reel and stay on it)
| Background | Used for | Seen in |
|---|---|---|
| Flat warm cream (≈ #F5EFE1, approx.) | Lookbooks, rule/mistake reels — the house default | R1, R2, R6 |
| Textured off-white paper | Item-list reel with "conjuring" presenter poses | R5 **[1 reel]** |
| Studio gradient, beige→blush pink, directional light + soft shadow | Editorial "10 jackets" style | R4 **[1 reel]** |
| Dark info-card / meme template with AI-groomed portrait | Beard-style cards, ✓/✗ banners, face-shape chips | R7 **[1 reel]** |
| White product cards / inserts | "Pro tip 👉" product inset (heel-lift insole) | R6 **[1 reel]** |

### 1.4 Typography & overlay system (use max 2 overlay styles per beat)
| Element | Rule | Seen in |
|---|---|---|
| Title | Bold ALL-CAPS black sans, top centre, e.g. **"10 JACKETS"** | R4 |
| Yellow number | Yellow fill + black outline, top centre: "No.1" … "No.7" (R5: yellow circles 1 2 3) | R3, R5 |
| Item label | White fill + black outline, e.g. "Jeans", "Cargo pants", "Formal trouser", "Chinos", "Baggy", "Joggers", "Linen pants" | R3 |
| Verdict marks | Hand-drawn red ✗ and green ✓, drawn under or over the item | R2, R3 |
| Annotation | Hand-drawn red circles, arrows, red "?", hem/knee arrows, red carpet highlight in the wedding example | R1, R2, R5, R6 |
| Emoji pill | Small white pill tag + emoji: "Date night 🌹", "Doston ke saath ☕" (R2: capsule labels with emoji) | R4, R2 |
| Agenda list | Numbered list top-left before segments: "1. Sherwani 2. Colour combination 3. Ankle fitting 4. Oversized outfit 5. Secret" | R6 **[1 reel]** |
| Mistake card | Text cards "Galti no.1" … "Galti no.4" | R6 **[1 reel]** |
| Small flaw label | Tiny black label with red ✗ at the mistake, e.g. "Extra Fabric" | R2 **[1 reel]** |
| Rule caption | "Vertical stripe shirt ✅" vs "Not horizontal 🚫" | R2 **[1 reel]** |
| End cards | Black CTA bar "COMMENT 'JACKET' 👇" + pill "FOLLOW Wearing Diaries"; "SAARI JACKETS KE LINK 🔗" + 10-jacket thumbnail grid + "KAM PRICE MEIN 😎"; "Comment Link 🔗" card; "comment your height" | R4, R5, R6 |

---

## 2. Copyable AI image-prompt library

**Shared blocks — paste at the start / end of every prompt.** Fill `[ ]` with your own words; never put a real name or brand in a bracket.

```text
[STYLE-CREAM] 9:16 vertical, 1080x1920, editorial studio photograph, flat warm cream seamless background (#F5EFE1), soft even diffused light, subtle floor shadow, photoreal fabric texture, crisp clean edges, generous empty space top centre for a title overlay, AI concept visual.
[STYLE-GRADIENT] 9:16 vertical, 1080x1920, high-end editorial lookbook photograph, seamless studio gradient backdrop from warm beige to soft blush pink, directional key light from upper left, long soft floor shadow, photoreal fabric texture, empty space top centre for a title overlay, AI concept visual.
[CAST] AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face — no eyes, no nose, no mouth — identical character to [my character reference sheet], not a real person.
[NEG] realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin. (Exception: the single glowing "?" symbol when a prompt asks for it.)
```
After generation, the Editor adds the on-screen **"AI concept"** label (≥ 1/3 of runtime), sets Instagram's "AI content" label, and the caption carries the disclosure. A prompt never asks for a real person, real brand or "try-on".

### (a) Presenter pose prompts — cream bg, one pose per image
```text
[STYLE-CREAM] [CAST] Wearing: [PICK ONE — O1 white shirt + black pleated trousers + wrist watch + thin chain | O2 black shirt + brown trousers | O3 navy shirt + grey trousers | O4 green shirt + black trousers]. Framing: [waist-up | three-quarter body], character centred-left with clean space on the right. Pose: [PASTE ONE PHRASE BELOW]. Keep the face completely blank. [NEG]
```
| Use | Pose phrase to paste |
|---|---|
| Open palm | right arm extended toward the camera, open palm facing up, "let me show you" presenting gesture, other arm relaxed |
| Palms-up | both forearms raised at waist height, both palms facing up, shoulders slightly lifted, head tilted, open shrug |
| Pointing at camera | right hand raised at eye level in a finger-gun gesture aimed straight at the camera, index finger extended, thumb up, confident lean forward |
| Thinking | right hand on chin, left arm crossed under the elbow, head tilted, looking toward the upper corner |
| Holding phone | left hand holds a plain black smartphone at chest height, right index finger pointing at its screen, face blank |
| Leaning over a case | leaning forward over an open black hard-shell briefcase on a table, both hands on its edge, one large glowing yellow "?" rising from inside |

### (b) Full-body look model prompt — head-to-toe
```text
[STYLE-CREAM] [CAST] Full-body shot, head to toe, centred, feet on one floor line, margin above the hair. Wearing [LOOK NAME]: [top], [bottom], [optional outer layer], [shoes] — generic garment words, plain colours, no visible labels. Pose: [standing front, hands relaxed | three-quarter stance, weight on back leg | mid-stride walking]. [NEG]
```

### (c) 2-pose / 3-pose composite instruction (append to the look prompt; feed the single-pose image as reference)
```text
Same character, same outfit, same background, same light and camera distance as the attached reference image. One single image with [2 | 3] full-body figures of the SAME model side by side, equal height, feet on a shared floor line, no overlap, no dividers or borders. Left to right: 1) standing front, hands relaxed; 2) [three-quarter stance or hand in hair]; 3) [mid-stride walking]. Keep hair, build, clothes and colours identical in every figure. [NEG]
```
(Two-pose version: delete figure 3 and keep figures 1–2.)

### (d) Garment cut-out prompt
```text
Single [garment] in [colour + fabric], ghost-mannequin product cut-out, isolated on a plain warm cream background (#F5EFE1), no model, no hanger, no props, centred, soft contact shadow, photoreal weave, seams and buttons, design repeated exactly from the reference photo, generic unbranded styling. Negative: text, logos, brand marks, neck tags, wash labels, watermark, mannequin, person, hanger, clutter, cropped garment, extra pockets.
```
(If a hanger shot is needed for a presenter beat, add "held on a simple black hanger by a blank-faced AI presenter" instead of "no hanger".)

### (e) Studio-gradient editorial variant — "10 jackets" style
```text
[STYLE-GRADIENT] [CAST] One base outfit identical in every frame: plain white crew-neck tee, light blue baggy jeans, white sneakers. Wearing over it: [JACKET — denim | bomber | varsity | overshirt | puffer | suede | blazer | overcoat], [colour + fabric], [worn open | zipped up], full-body three-quarter stance, one hand in pocket, weight on back leg, relaxed confident posture. No lettering on the jacket, no text in the image. [NEG]
```

---

## 3. Good vs bad examples

| | ✅ Good | ❌ Bad (and why) |
|---|---|---|
| **Prompt** | "AI concept male model, smooth blank featureless face, flat warm cream studio, head-to-toe, plain black knit polo + beige straight chinos + white sneakers, three-quarter stance, 9:16, no logos, no text." | "Photoreal handsome Ranveer Singh in a Zara puffer on a Mumbai street, smiling, brand logo visible, title '10 JACKETS', 4K." — celebrity likeness, real brand, real face, text baked into the image, wrong aspect. |
| **Overlay** | Own content on the house system: bold black caps title top centre ("5 WINTER LOOKS"), one yellow "No.1", one white emoji pill ("Office fit 💼"), red hand-drawn ✗ under the one wrong shoe. | Re-creating R4 frame-for-frame: "10 JACKETS" + "Date night 🌹" + "COMMENT 'JACKET' 👇" + "FOLLOW Wearing Diaries" in the same order. That is copying the video, not the grammar. |
| **Composite** | Same model, outfit, height and floor line across 2–3 figures; poses read as one person changing pose (R1: standing → walking → hand-in-hair). | A 3-pose prompt with no reference: three different hairstyles, shoes missing in one figure, one figure cropped at the ankles, figures overlapping. |
| **Guardrail** | EDL shows the "AI concept" tag for ≥ 1/3 of runtime, caption discloses AI concept, model's face is blank in every still. | Presenter winking/smiling with detailed eyes, caption "real try-on", or "AI concept" only buried in hashtags. |

---

## 4. Rules our agents must follow

1. **Canvas:** every image and reel is 9:16, 1080×1920. No square or landscape stills in a reel.
2. **Cast is locked and blank-faced:** one presenter + one look model, featureless (no eyes/nose/mouth), same hair/build. Reuse one character reference sheet per account; never present the model as the creator, a customer or a real person.
3. **Outfits:** one presenter outfit per reel from O1–O4 (or a fresh original rotating outfit). In the "10 jackets" format the base outfit never changes — only the jacket does.
4. **Consistency inside a reel:** same background family, same light, same seed/reference; every 2-/3-pose composite uses the same character, outfit, scale and floor line.
5. **Never copy 1:1:** do not reuse the channel's stills, frames, captions, look names, title+pill pairs, thumbnail grids or channel names. Borrow the grammar (cream bg, title top centre, ✓/✗, No.X), write all text ourselves.
6. **No real people:** no celebrity photos, no real wedding/groom photos, no scraped portraits in AI slots. (R2 and R6 used real photos — that is exactly what we do not replicate.)
7. **AI concept, always labelled:** blank prompt = no text baked in; the Editor overlays a persistent "AI concept" label (≥ 1/3 runtime) and caption disclosure, and we tick Instagram's "AI content" label.
8. **No brand marks, no fake try-on:** generic garment words only; no logos, no readable tags. A specific SKU or price appears only from our verified Truth sheet, shown as a separate real product card with "styling concept, actual product may differ".
9. **Negative prompt is mandatory** on every generation; check hands, fingers, garment count and shoe visibility before approving; regenerate rather than patch with blur.
10. **No invented facts:** anything tagged **[1 reel]** above is a single observation, not yet a house rule — test it and log results; never state unverified channel metrics or tools.
11. **Tone guardrails in overlays:** no "cheap/sasta" claims, one CTA per reel, CTA wording is ours (no "auto DM" promise).
12. **Accessibility:** title and labels must be readable at 360 px width (heavy weight, high contrast); do not stack more than two overlay styles on one frame.

---

## 5. Quiz — 10 questions with short answers

1. **What does the AI cast's face look like?** Completely blank and featureless — no eyes, nose or mouth; same hair and build across shots.
2. **Name the four presenter outfits observed.** White shirt + black pleated trousers (+ watch, necklace); black shirt + brown trousers; navy shirt + grey trousers (**[1 reel]**); green shirt + black trousers (**[1 reel]**).
3. **Which background belongs to the "10 jackets" editorial format?** Beige→blush-pink studio gradient with directional light and soft shadow (**[1 reel]** R4).
4. **What is the default background colour and when is it used?** Flat warm cream (≈ #F5EFE1) — lookbooks and rule/mistake reels (R1, R2, R6).
5. **Describe the 3-pose composite progression in R1.** Single standing pose → 2-pose (e.g. standing + walking) → 3-pose (e.g. + hand-in-hair or walking), same model and outfit.
6. **What does the glowing "?" briefcase do?** It is the curiosity hook: the presenter leans over the open black case in the first seconds (R1, R2).
7. **Give the colour recipe for the number overlays and verdict marks.** Yellow "No.X" with black outline (R3); white item label with black outline (R3); red hand-drawn ✗, green hand-drawn ✓ (R2, R3).
8. **Which guardrail words must appear in every prompt and overlay plan?** Featureless/blank face, "AI concept" label (≥ 1/3 runtime) + caption disclosure, no real person/celebrity, no brand logos, negative prompt with no text/watermark/logos.
9. **What is the rule about the "10 jackets" base outfit?** Plain white tee + light blue baggy jeans + white sneakers, identical in every frame; only the jacket changes.
10. **You want to reuse R4's end card. What may you take and what must you change?** Take the structure (price/title line → thumbnail grid → black CTA bar → follow pill); change all wording, keyword, visual assets and channel name — no frame-for-frame or caption copy.
