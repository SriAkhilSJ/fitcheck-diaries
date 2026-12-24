# lookbook-normal — ai_lookbook_producer — skilled

- title: 5-look AI prompt pack (image tool blocked) · kind: normal
- provider: copilot · model: copilot-default · latency: 67.28s
- skills_loaded: content-quality-bar, ai-lookbook-visual-prompts, lookbook-script-t11, visual-asset-provenance
- status: GENERATED

## Task

Produce the prompt pack/asset manifest for 5 winter looks: Brown Suede (white tee, blue jeans, brown suede jacket, white sneakers), All Black (black tee, black jeans, black puffer, black sneakers), Polo + Shacket (white polo, beige chinos, olive shacket, white sneakers), Muffler Layer (white tee, blue jeans, charcoal overcoat, beige muffler, brown boots), Cream (cream sweatshirt, beige jeans, white sneakers, brown watch). Image tool is unavailable; never claim images generated. For each look give hero, alternate pose, flat-lay/cut-out prompts with blank featureless model, same identity, cream bg, 9:16, no text/logos/watermark; include asset checklist/status.

## Output

{
  "shared": {
    "cast": "AI concept Indian male, mid-20s, slim-athletic build, medium-brown skin, wavy black hair, completely smooth blank featureless face—no eyes, nose, or mouth; same fictional character in every model shot, not a real person.",
    "cream_style": "Vertical 9:16, 1080x1920, editorial studio photograph, flat warm cream seamless background (#F5EFE1), soft even diffused light, subtle floor shadow, photoreal fabric texture, crisp edges, AI concept visual. No text, logos, brand marks, or watermark.",
    "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin",
    "generation": "Image generation unavailable; prompts only. For each model prompt, combine shared.cast + shared.cream_style + the asset prompt. For cut-outs and cards, use shared.cream_style + the asset prompt. Apply shared.negative_prompt to every generation; the presenter’s single glowing “?” prop is the only permitted symbol."
  },
  "consistency_sheet": {
    "character_description": "Use shared.cast verbatim for all model shots; outfits change only between looks.",
    "palette": "Warm cream background, soft neutral lighting; outfit colors as specified per look.",
    "background": "One flat warm cream seamless studio background for every asset."
  },
  "assets": [
    {"shot_id":"hook-presenter","look_index":0,"kind":"presenter_hook","prompt":"Shared cast; O1 white shirt, black pleated trousers, watch; leaning over a black case with one glowing question mark.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Overlay: “AI concept visuals” ✓, upper-middle; keep bottom 25% clear. Question mark is the only allowed symbol."},
    {"shot_id":"title-card","look_index":0,"kind":"title_card","prompt":"Cream studio background, minimal empty editorial composition, no person; leave generous upper-middle space for editor-added title.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Editor overlay: “5 Winter Looks” ✓, upper-middle; bottom 25% clear."},

    {"shot_id":"look-01-hero","look_index":1,"kind":"model_pose","prompt":"Shared cast; white tee, blue jeans, brown suede jacket, white sneakers; relaxed hands-in-pockets, full body.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Brown Suede. Jacket material is brief-specified; other construction/fit details UNKNOWN."},
    {"shot_id":"look-01-alt","look_index":1,"kind":"model_pose","prompt":"Same character and outfit as look-01-hero; adjusting jacket sleeve, full body, same scale and floor line.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Alternate pose; preserve face, hair, outfit, and background."},
    {"shot_id":"look-01-tee","look_index":1,"kind":"item_cutout","prompt":"Single white round-neck tee, neatly arranged flat-lay, isolated garment only; no hanger, body, or accessories.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"White, soft pure cotton, round neck: supplied fact. Product image absent; do not depict as exact SKU."},
    {"shot_id":"look-01-jeans","look_index":1,"kind":"item_cutout","prompt":"Single pair of blue jeans, neatly arranged flat-lay, isolated garment only; no hanger, body, or accessories.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Blue color is brief-specified; material and cut UNKNOWN."},
    {"shot_id":"look-01-jacket","look_index":1,"kind":"item_cutout","prompt":"Single brown suede jacket, neatly arranged flat-lay, isolated garment only; no hanger, body, or accessories.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Brown suede is brief-specified; design and construction details UNKNOWN."},
    {"shot_id":"look-01-sneakers","look_index":1,"kind":"item_cutout","prompt":"Single pair of white sneakers, neatly arranged flat-lay, isolated footwear only; no feet or accessories.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"White color is brief-specified; material and design UNKNOWN."},

    {"shot_id":"look-02-hero","look_index":2,"kind":"model_pose","prompt":"Shared cast; black tee, black jeans, black puffer jacket, black sneakers; relaxed arms at sides, full body.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"All Black. Garment material and fit details UNKNOWN."},
    {"shot_id":"look-02-alt","look_index":2,"kind":"model_pose","prompt":"Same character and outfit as look-02-hero; one hand lightly adjusting puffer collar, full body, same scale and floor line.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Alternate pose; preserve face, hair, outfit, and background."},
    {"shot_id":"look-02-tee","look_index":2,"kind":"item_cutout","prompt":"Single black tee, neatly arranged flat-lay, isolated garment only; no hanger, body, or accessories.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Color is brief-specified; material and cut UNKNOWN."},
    {"shot_id":"look-02-jeans","look_index":2,"kind":"item_cutout","prompt":"Single pair of black regular-fit jeans, neatly arranged flat-lay, isolated garment only; no hanger, body, or accessories.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Black regular-fit, cotton lycra twill: supplied fact. Product image absent; concept only, not exact SKU."},
    {"shot_id":"look-02-puffer","look_index":2,"kind":"item_cutout","prompt":"Single black puffer jacket, neatly arranged flat-lay, isolated garment only; no hanger, body, or accessories.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Black puffer is brief-specified; fill, material, and construction UNKNOWN."},
    {"shot_id":"look-02-sneakers","look_index":2,"kind":"item_cutout","prompt":"Single pair of black sneakers, neatly arranged flat-lay, isolated footwear only; no feet or accessories.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Black color is brief-specified; material and design UNKNOWN."},

    {"shot_id":"look-03-hero","look_index":3,"kind":"model_pose","prompt":"Shared cast; white polo, beige chinos, olive shacket, white sneakers; relaxed open-palm gesture, full body.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Polo + Shacket. Chinos and shacket details UNKNOWN."},
    {"shot_id":"look-03-alt","look_index":3,"kind":"model_pose","prompt":"Same character and outfit as look-03-hero; walking gently, full body, same scale and floor line.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Alternate pose; preserve face, hair, outfit, and background."},
    {"shot_id":"look-03-polo","look_index":3,"kind":"item_cutout","prompt":"Single white polo shirt, neatly arranged flat-lay, isolated garment only; no hanger, body, or accessories.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"White poly pique polo: supplied fact. Product image absent; concept only, not exact SKU."},
    {"shot_id":"look-03-chinos","look_index":3,"kind":"item_cutout","prompt":"Single pair of beige chinos, neatly arranged flat-lay, isolated garment only; no hanger, body, or accessories.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Beige color is brief-specified; material and cut UNKNOWN."},
    {"shot_id":"look-03-shacket","look_index":3,"kind":"item_cutout","prompt":"Single olive shacket, neatly arranged flat-lay, isolated garment only; no hanger, body, or accessories.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Olive color and shacket category are brief-specified; material and design UNKNOWN."},
    {"shot_id":"look-03-sneakers","look_index":3,"kind":"item_cutout","prompt":"Single pair of white sneakers, neatly arranged flat-lay, isolated footwear only; no feet or accessories.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"White color is brief-specified; material and design UNKNOWN."},

    {"shot_id":"look-04-hero","look_index":4,"kind":"model_pose","prompt":"Shared cast; white tee, blue jeans, charcoal overcoat, beige muffler, brown boots; relaxed stance, full body.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Muffler Layer. Garment material and fit details UNKNOWN."},
    {"shot_id":"look-04-alt","look_index":4,"kind":"model_pose","prompt":"Same character and outfit as look-04-hero; gently adjusting muffler, full body, same scale and floor line.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Alternate pose; preserve face, hair, outfit, and background."},
    {"shot_id":"look-04-tee","look_index":4,"kind":"item_cutout","prompt":"Single white round-neck tee, neatly arranged flat-lay, isolated garment only; no hanger, body, or accessories.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"White, soft pure cotton, round neck: supplied fact. Product image absent; do not depict as exact SKU."},
    {"shot_id":"look-04-jeans","look_index":4,"kind":"item_cutout","prompt":"Single pair of blue jeans, neatly arranged flat-lay, isolated garment only; no hanger, body, or accessories.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Blue color is brief-specified; material and cut UNKNOWN."},
    {"shot_id":"look-04-overcoat","look_index":4,"kind":"item_cutout","prompt":"Single charcoal overcoat, neatly arranged flat-lay, isolated garment only; no hanger, body, or accessories.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Charcoal color and overcoat category are brief-specified; material and design UNKNOWN."},
    {"shot_id":"look-04-muffler","look_index":4,"kind":"item_cutout","prompt":"Single beige muffler, neatly arranged flat-lay, isolated accessory only; no mannequin or other objects.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Beige color is brief-specified; material UNKNOWN."},
    {"shot_id":"look-04-boots","look_index":4,"kind":"item_cutout","prompt":"Single pair of brown boots, neatly arranged flat-lay, isolated footwear only; no feet or accessories.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Brown color is brief-specified; material and design UNKNOWN."},

    {"shot_id":"look-05-hero","look_index":5,"kind":"model_pose","prompt":"Shared cast; cream sweatshirt, beige jeans, white sneakers, brown watch; relaxed stance with one hand visible, full body.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Cream look. Garment material and fit details UNKNOWN."},
    {"shot_id":"look-05-alt","look_index":5,"kind":"model_pose","prompt":"Same character and outfit as look-05-hero; adjusting sweatshirt cuff, full body, same scale and floor line.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Alternate pose; preserve face, hair, outfit, and background."},
    {"shot_id":"look-05-sweatshirt","look_index":5,"kind":"item_cutout","prompt":"Single cream sweatshirt, neatly arranged flat-lay, isolated garment only; no hanger, body, or accessories.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Cream color is brief-specified; material and design UNKNOWN."},
    {"shot_id":"look-05-jeans","look_index":5,"kind":"item_cutout","prompt":"Single pair of beige jeans, neatly arranged flat-lay, isolated garment only; no hanger, body, or accessories.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Beige color is brief-specified; material and cut UNKNOWN."},
    {"shot_id":"look-05-sneakers","look_index":5,"kind":"item_cutout","prompt":"Single pair of white sneakers, neatly arranged flat-lay, isolated footwear only; no feet or accessories.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"White color is brief-specified; material and design UNKNOWN."},
    {"shot_id":"look-05-watch","look_index":5,"kind":"item_cutout","prompt":"Single generic brown watch, neatly arranged flat-lay, isolated accessory only; no logo, text, or other objects.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Brown watch is brief-specified; material and design UNKNOWN."},

    {"shot_id":"end-card","look_index":0,"kind":"end_card","prompt":"Cream studio background, minimal empty editorial composition, no person; leave upper-middle space for editor-added label.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Editor overlay: “AI concept visuals” ✓, upper-middle; bottom 25% clear. No CTA supplied."}
  ],
  "shot_order": [
    "hook-presenter.png","title-card.png",
    "look-01-hero.png","look-01-tee.png","look-01-jeans.png","look-01-jacket.png","look-01-sneakers.png","look-01-alt.png",
    "look-02-hero.png","look-02-tee.png","look-02-jeans.png","look-02-puffer.png","look-02-sneakers.png","look-02-alt.png",
    "look-03-hero.png","look-03-polo.png","look-03-chinos.png","look-03-shacket.png","look-03-sneakers.png","look-03-alt.png",
    "look-04-hero.png","look-04-tee.png","look-04-jeans.png","look-04-overcoat.png","look-04-muffler.png","look-04-boots.png","look-04-alt.png",
    "look-05-hero.png","look-05-sweatshirt.png","look-05-jeans.png","look-05-sneakers.png","look-05-watch.png","look-05-alt.png",
    "end-card.png"
  ],
  "asset_checklist": {
    "status": "prompt_ready",
    "generation": "BLOCKED: image generation unavailable; no images generated.",
    "product_references": "No product images saved for supplied items; none attached. AI visuals are generic concepts, not exact SKUs.",
    "coverage": "Presenter hook, title card, 5 hero poses, 5 alternate poses, one cut-out per each of 21 pieces, and end card included.",
    "labels": "Add on-screen “AI concept visuals” for at least one-third of runtime, include “AI concept visuals - not a real photo/try-on” in the caption, and enable the platform AI-content label.",
    "review": "Human review required before editing. Check face consistency, hands/fingers, garment count, and shoe visibility; regenerate failures rather than patching."
  }
}
