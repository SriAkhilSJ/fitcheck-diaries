# SKILL: outfit-budget-rules

**Used by:** outfit_planner (also ai_lookbook_producer)
**When:** building the 5-look AI lookbook package (format T11) or any outfit list.

## Look structure
- Exactly **5 looks**; each look = **name + 3–6 pieces** across categories: top → bottom → outer (if winter) → shoes → optional accessory (watch/muffler/cap/belt).
- Keep **one cohesive colour story** per look (e.g., all black, cream + beige tonal, olive + beige) and one clear occasion (college, office, date, weekend).
- **Never repeat the same exact outfit** across looks; the 5 looks should feel clearly different (different palette or silhouette).
- No age-inappropriate / unsafe / body-shaming language. No "cheap/sasta".

## NO PRICES RULE (hard)
- Content never shows a price, MRP, discount, rating or link. Prices live only on the merchant's page after the DM link.
- Use ONLY the SELECTED PRODUCTS content brief (product images + cloth facts) supplied in the tool results: you can name a selected product's style and its cloth facts (e.g., "white cotton tee", "black regular-fit jeans") to make the look accurate to the real cloth.
- The JSON field `budget_swap` must be `"-"` or a **price-free** style note (e.g., "white tee: selected cotton tee"). Never put ₹/Rs amounts in it.
- Other pieces are styling concepts only — no brand, price or rating claims. No "cheap/sasta".

## Visual prompt fields (every look)
- `ai_image_prompt`: starts `Faceless featureless male model, blank smooth face, no facial features, wearing ...`, full `head-to-toe`, `plain warm cream studio background`, `soft even light`, `no text, no logos, no watermark`, `photoreal editorial lookbook`, **9:16 vertical**.
- Keep the **same model identity** (same hair/build/style) across all 5 looks — reuse the same opening block verbatim.
- Also produce 5 **item cut-out prompts** per piece (`Single garment product cut-out of <piece>, centered on plain warm cream background, flat-lay, no model, no mannequin, no text, no logos, soft shadow, photoreal.`).

## Output schema (return ONLY the JSON object)
```json
{
  "theme": "", "title_line": "", "hook_hinglish": "",
  "looks": [{"emoji": "", "name": "", "pieces": ["…"], "budget_swap": "… or -", "ai_image_prompt": "…"}],
  "caption": "", "hashtags": ["…"]
}
```
Validate: 5 looks; **zero prices/₹/Rs amounts anywhere**; selected-product cloth facts matched; labels present; JSON parses.
