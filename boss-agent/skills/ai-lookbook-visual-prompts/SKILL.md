# SKILL: ai-lookbook-visual-prompts

**Used by:** ai_lookbook_producer (and outfit_planner/storyboarder as reference)
**When:** planning or writing AI image prompts for a faceless lookbook reel.

## Identity lock (reuse in every model prompt, verbatim)
`Faceless featureless male model, blank smooth face with no eyes, nose or mouth, [same wavy black hair / lean build / skin tone as ref], relaxed natural pose,`
The model must look like the **same person** across all looks. Only change the garment block + pose.
Every model prompt must end with:
`plain warm cream studio background, soft even light, head-to-toe, vertical 9:16, no text, no logos, no watermark, photoreal editorial lookbook.`

## Assets per look (variety is the point — competitor teardown)
Generate/plan **3–5 stills per look** so the edit does not sit on one static photo:
1. **Hero pose** — front, hands in pockets / relaxed, head-to-toe.
2. **Alternate pose** — walking, adjusting collar/sleeve, side angle, or hand holding watch.
3. **Optional action pose** — lean, hand-in-hair, looking away (still blank face).
4. **Flat-lay / cut-out set** — `Single garment product cut-out of <piece>, centered on plain warm cream background, flat-lay, no model, no mannequin, no text, no logos, soft shadow, photoreal.` (one per piece, or one flat-lay arrangement of all pieces).
5. **Close-up detail** — fabric texture / watch / shoes / collar (optional for 1–2 looks).

## Prompt patterns
- **Model prompt:** `Photoreal vertical 9:16 portrait editorial lookbook image. Faceless featureless male model, blank smooth face with no eyes, nose or mouth, wearing [piece 1, piece 2, piece 3, piece 4], [pose], head-to-toe full body, plain warm cream studio background, soft even light, no text, no logos, no watermark.`
- **Alt-pose prompt:** append the alternate pose and say "same model, same outfit, same background and lighting as previous image" (when continuing in the same chat).
- **Flat-lay prompt:** `Top-down flat-lay of [outfit pieces] arranged neatly on plain warm cream background, soft shadow, no model, no text, no logos, photoreal editorial.`
- **Reel title/CTA cards:** cream background + bold dark text (no AI image needed).

## Style consistency rules
- Use the **selected product images + cloth facts** (content brief) to keep collar, fabric, buttons, colour and cut accurate to the real garment — never invent details or put price/text in the image.
- Same cream background tone (~#F5EFE1), same lighting direction, same crop (model centered, full body with 8–10% headroom).
- 9:16 portrait (e.g., 941×1672 or 1080×1920 output). **Never square.**
- No brand logos, prints with text, watermarks, generated text in images.
- For a 3-pose composite: generate/plan 3 separate poses on the same cream bg and composite side-by-side in the edit.

## Red lines
- No fake try-on of a real garment, no "I wore this", no face reveal.
- AI concept visuals only; labelled `"AI concept visuals"` on-screen ≥ 1/3 runtime + caption + IG AI flag.
- If the image tool is unavailable (empty balance), say so honestly; never claim images were generated. Provide the prompts + asset checklist so a human can generate them (e.g., ChatGPT/Gemini) and drop them in the lookbook `images/` folder.

## Output format
For each look: `look # | look name | pieces | hero prompt | alt pose prompt | flat-lay prompt(s) | file names`. Then list the missing-assets checklist + label reminder.
