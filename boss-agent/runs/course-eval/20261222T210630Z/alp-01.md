# alp-01 - AI Lookbook Producer - Winter 5-look asset pack

- model: z-ai/glm-5.3-flash | tokens: 4632 | latency: 7.8s | finish: stop
- error: none

## Input

Theme: Winter. 5 looks: 1 🤎 Brown Suede Look (White T-Shirt, Blue Jeans, Brown Suede Jacket, White Sneakers); 2 🖤 All Black Look (Black T-Shirt, Black Jeans, Black Puffer Jacket, Black Sneakers); 3 🧥 Polo + Shacket Look (White Polo T-Shirt, Beige Chinos, Olive Shacket, White Sneakers); 4 🧣 Muffler Layer Look (White T-Shirt, Blue Jeans, Charcoal Overcoat, Beige Muffler, Brown Boots); 5 🤍 Monochrome Cream Look (Cream Sweatshirt, Beige Straight Jeans, White Sneakers, Brown Watch). Produce the full asset pack JSON for a 54s lookbook reel: presenter hook, title card, per look item cut-outs + model pose, end card.

## Output

```json
{
  "draft_status": "DRAFT_FOR_HUMAN_APPROVAL",
  "shared": {
    "cast": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face — no eyes, no nose, no mouth — identical character across all shots, not a real person",
    "style_cream": "9:16 vertical, 1080x1920, editorial studio photograph, flat warm cream seamless background (#F5EFE1), soft even diffused light, subtle floor shadow, photoreal fabric texture, crisp clean edges, generous empty space top centre for title overlay, AI concept visual",
    "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin",
    "aspect": "9:16",
    "consistency_sheet": {
      "character_description": "Indian male, mid-20s, slim-athletic, wavy black hair, blank smooth featureless face, same skin tone and build in every shot",
      "palette": "warm cream background #F5EFE1; garment palette per look (brown suede, all-black, olive/beige, charcoal/beige, cream/beige)",
      "background": "flat warm cream seamless (#F5EFE1) for all shots in this reel"
    }
  },
  "assets": [
    {"shot_id":"S01","look_index":0,"kind":"presenter_hook","prompt":"[cast+style] Featureless male model in white shirt and black pleated trousers leaning over a black hard case with a glowing question mark symbol, full body, open curious posture.","status":"prompt_ready","notes":"Glowing '?' is the only allowed symbol. Overlay: 'Winter 5 Looks' + 'AI concept visuals' label."},
    {"shot_id":"S02","look_index":0,"kind":"title_card","prompt":"[style only] Flat warm cream background with soft floor shadow and one folded beige muffler prop in lower third, large empty upper centre space, no model.","status":"prompt_ready","notes":"Editor adds title text. Overlay: 'Winter Lookbook'."},
    {"shot_id":"L1-C1","look_index":1,"kind":"item_cutout","prompt":"Single brown suede jacket, front view, floating flat-lay cut-out on cream background, photoreal suede texture, centred, generous empty space above.","status":"prompt_ready"},
    {"shot_id":"L1-C2","look_index":1,"kind":"item_cutout","prompt":"Single plain white t-shirt, front view, floating flat-lay cut-out on cream background, photoreal cotton texture, centred.","status":"prompt_ready"},
    {"shot_id":"L1-C3","look_index":1,"kind":"item_cutout","prompt":"Single pair of mid-blue straight jeans, front view, floating flat-lay cut-out on cream background, photoreal denim texture.","status":"prompt_ready"},
    {"shot_id":"L1-C4","look_index":1,"kind":"item_cutout","prompt":"Single pair of plain white low-top sneakers, side view, floating cut-out on cream background, photoreal.","status":"prompt_ready"},
    {"shot_id":"L1-P1","look_index":1,"kind":"model_pose","prompt":"[cast+style] Full body, standing relaxed, hands in brown suede jacket pockets over white t-shirt, blue jeans, white sneakers.","status":"prompt_ready","notes":"Overlay: 'Look 1 🤎'."},
    {"shot_id":"L2-C1","look_index":2,"kind":"item_cutout","prompt":"Single black puffer jacket, front view, floating flat-lay cut-out on cream background, photoreal quilted nylon texture.","status":"prompt_ready"},
    {"shot_id":"L2-C2","look_index":2,"kind":"item_cutout","prompt":"Single plain black t-shirt, front view, floating flat-lay cut-out on cream background.","status":"prompt_ready"},
    {"shot_id":"L2-C3","look_index":2,"kind":"item_cutout","prompt":"Single pair of black slim jeans, front view, floating flat-lay cut-out on cream background, photoreal denim.","status":"prompt_ready"},
    {"shot_id":"L2-C4","look_index":2,"kind":"item_cutout","prompt":"Single pair of all-black sneakers, side view, floating cut-out on cream background.","status":"prompt_ready"},
    {"shot_id":"L2-P1","look_index":2,"kind":"model_pose","prompt":"[cast+style] Full body, standing confident, one hand in black puffer jacket pocket, black t-shirt, black jeans, black sneakers.","status":"prompt_ready","notes":"Overlay: 'Look 2 🖤'."},
    {"shot_id":"L3-C1","look_index":3,"kind":"item_cutout","prompt":"Single olive shacket jacket, front view, floating flat-lay cut-out on cream background, photoreal cotton twill texture.","status":"prompt_ready"},
    {"shot_id":"L3-C2","look_index":3,"kind":"item_cutout","prompt":"Single white polo t-shirt with collar, front view, floating flat-lay cut-out on cream background.","status":"prompt_ready"},
    {"shot_id":"L3-C3","look_index":3,"kind":"item_cutout","prompt":"Single pair of beige chinos, front view, floating flat-lay cut-out on cream background.","status":"prompt_ready"},
    {"shot_id":"L3-C4","look_index":3,"kind":"item_cutout","prompt":"Single pair of plain white low-top sneakers, side view, floating cut-out on cream background.","status":"prompt_ready"},
    {"shot_id":"L3-P1","look_index":3,"kind":"model_pose","prompt":"[cast+style] Full body, standing, one hand adjusting olive shacket collar, white polo, beige chinos, white sneakers.","status":"prompt_ready","notes":"Overlay: 'Look 3 🧥'."},
    {"shot_id":"L4-C1","look_index":4,"kind":"item_cutout","prompt":"Single charcoal wool overcoat, front view, floating flat-lay cut-out on cream background, photoreal wool texture.","status":"prompt_ready"},
    {"shot_id":"L4-C2","look_index":4,"kind":"item_cutout","prompt":"Single beige knitted muffler, loosely folded, floating cut-out on cream background.","status":"prompt_ready"},
    {"shot_id":"L4-C3","look_index":4,"kind":"item_cutout","prompt":"Single plain white t-shirt, front view, floating flat-lay cut-out on cream background.","status":"prompt_ready"},
    {"shot_id":"L4-C4","look_index":4,"kind":"item_cutout","prompt":"Single pair of mid-blue jeans, front view, floating flat-lay cut-out on cream background.","status":"prompt_ready"},
    {"shot_id":"L4-C5","look_index":4,"kind":"item_cutout","prompt":"Single pair of brown leather boots, side view, floating cut-out on cream background.","status":"prompt_ready"},
    {"shot_id":"L4-P1","look_index":4,"kind":"model_pose","prompt":"[cast+style] Full body, standing, hands relaxed, charcoal overcoat over white t-shirt, blue jeans, beige muffler around neck, brown boots.","status":"prompt_ready","notes":"Overlay: 'Look 4 🧣'."},
    {"shot_id":"L5-C1","look_index":5,"kind":"item_cutout","prompt":"Single cream sweatshirt, front view, floating flat-lay cut-out on cream background, photoreal fleece texture.","status":"prompt_ready"},
    {"shot_id":"L5-C2","look_index":5,"kind":"item_cutout","prompt":"Single pair of beige straight-fit jeans, front view, floating flat-lay cut-out on cream background.","status":"prompt_ready"},
    {"shot_id":"L5-C3","look_index":5,"kind":"item_cutout","prompt":"Single pair of plain white low-top sneakers, side view, floating cut-out on cream background.","status":"prompt_ready"},
    {"shot_id":"L5-C4","look_index":5,"kind":"item_cutout","prompt":"Single brown leather strap wristwatch, angled view, floating cut-out on cream background, plain unbranded dial.","status":"prompt_ready"},
    {"shot_id":"L5-P1","look_index":5,"kind":"model_pose","prompt":"[cast+style] Full body, standing relaxed, cream sweatshirt, beige straight jeans, white sneakers, brown wristwatch, one hand in pocket.","status":"prompt_ready","notes":"Overlay: 'Look 5 🤍'."},
    {"shot_id":"S03","look_index":0,"kind":"end_card","prompt":"[style only] Cream background with the five outfits as small flat-lay garments arranged in a neat row along the lower third, large empty upper space, no model, no faces.","status":"prompt_ready","notes":"Editor adds 'Which look first?' + 'AI concept visuals' label."}
  ],
  "shot_order": ["S01","S02","L1-C1","L1-C2","L1-C3","L1-C4","L1-P1","L2-C1","L2-C2","L2-C3","L2-C4","L2-P1","L3-C1","L3-C2","L3-C3","L3-C4","L3-P1","L4-C1","L4-C2","L4-C3","L4-C4","L4-C5","L4-P1","L5-C1","L5-C2","L5-C3","L5-C4","L5-P1","S03"],
  "file_naming": "{shot_id}.png e.g. L1-P1.png",
  "compliance_flags": ["'AI concept visuals' on-screen >= 1/3 of 54s runtime, in caption, and platform AI label","No brand names, prices or SKU claims inside any AI image","No try-on claims — concept visuals only"],
  "unknowns": ["Image generation tool availability: UNKNOWN — all assets marked prompt_ready pending media_generation human gate"]
}
```
