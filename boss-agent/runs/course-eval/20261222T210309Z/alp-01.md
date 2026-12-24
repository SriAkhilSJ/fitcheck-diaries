# alp-01 - AI Lookbook Producer - Winter 5-look asset pack

- model: z-ai/glm-5.3-flash | tokens: 4469 | latency: 11.36s | finish: stop
- error: none

## Input

Theme: Winter. 5 looks: 1 🤎 Brown Suede Look (White T-Shirt, Blue Jeans, Brown Suede Jacket, White Sneakers); 2 🖤 All Black Look (Black T-Shirt, Black Jeans, Black Puffer Jacket, Black Sneakers); 3 🧥 Polo + Shacket Look (White Polo T-Shirt, Beige Chinos, Olive Shacket, White Sneakers); 4 🧣 Muffler Layer Look (White T-Shirt, Blue Jeans, Charcoal Overcoat, Beige Muffler, Brown Boots); 5 🤍 Monochrome Cream Look (Cream Sweatshirt, Beige Straight Jeans, White Sneakers, Brown Watch). Produce the full asset pack JSON for a 54s lookbook reel: presenter hook, title card, per look item cut-outs + model pose, end card.

## Output

```json
{
  "draft_status": "DRAFT for human approval — nothing generated, published or sent",
  "shared": {
    "cast": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face — no eyes, no nose, no mouth — identical character across all shots, not a real person",
    "style_cream": "9:16 vertical, 1080x1920, editorial studio photograph, flat warm cream seamless background (#F5EFE1), soft even diffused light, subtle floor shadow, photoreal fabric texture, crisp clean edges, generous empty space top centre, AI concept visual",
    "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin",
    "consistency_sheet": {
      "character_description": "Mid-20s Indian male, slim-athletic, wavy black hair, smooth blank featureless face, warm medium skin tone — same in every shot",
      "palette": "Warm cream background; garment palette: brown suede, black, olive, charcoal, beige, white",
      "background": "Flat warm cream seamless (#F5EFE1) for ALL shots this reel"
    }
  },
  "asset_pack": [
    {"shot_id":"S01","look_index":0,"kind":"presenter_hook","prompt":"[cast] wearing white shirt, black pleated trousers, leaning over a black hard case with a glowing question mark, [style_cream]","status":"prompt_ready","notes":"Glowing '?' is the only allowed symbol; overlay 'AI concept visuals' by editor"},
    {"shot_id":"S02","look_index":0,"kind":"title_card","prompt":"Flat-lay of brown suede jacket, white t-shirt, blue jeans, white sneakers arranged neatly on [cream background], no model, top space empty","status":"prompt_ready","notes":"Editor overlays 'Winter 5 Looks'"},
    {"shot_id":"S03","look_index":1,"kind":"item_cutout","prompt":"Single white crew-neck t-shirt cut-out, floating, photoreal cotton texture, [cream background], centred, empty space above","status":"prompt_ready"},
    {"shot_id":"S04","look_index":1,"kind":"item_cutout","prompt":"Single pair of blue straight jeans cut-out, floating, photoreal denim texture, [cream background], centred","status":"prompt_ready"},
    {"shot_id":"S05","look_index":1,"kind":"item_cutout","prompt":"Single brown suede jacket cut-out, floating, photoreal suede texture, [cream background], centred","status":"prompt_ready"},
    {"shot_id":"S06","look_index":1,"kind":"item_cutout","prompt":"Single pair of white low-top sneakers cut-out, floating, photoreal leather texture, [cream background], centred","status":"prompt_ready"},
    {"shot_id":"S07","look_index":1,"kind":"model_pose","prompt":"[cast] full body wearing white t-shirt, blue jeans, brown suede jacket, white sneakers, hands in pockets, [style_cream]","status":"prompt_ready"},
    {"shot_id":"S08","look_index":2,"kind":"item_cutout","prompt":"Single black crew-neck t-shirt cut-out, floating, photoreal cotton texture, [cream background], centred","status":"prompt_ready"},
    {"shot_id":"S09","look_index":2,"kind":"item_cutout","prompt":"Single pair of black slim jeans cut-out, floating, photoreal denim texture, [cream background], centred","status":"prompt_ready"},
    {"shot_id":"S10","look_index":2,"kind":"item_cutout","prompt":"Single black puffer jacket cut-out, floating, photoreal quilted nylon texture, [cream background], centred","status":"prompt_ready"},
    {"shot_id":"S11","look_index":2,"kind":"item_cutout","prompt":"Single pair of black sneakers cut-out, floating, photoreal texture, [cream background], centred","status":"prompt_ready"},
    {"shot_id":"S12","look_index":2,"kind":"model_pose","prompt":"[cast] full body wearing black t-shirt, black jeans, black puffer jacket, black sneakers, open palm gesture, [style_cream]","status":"prompt_ready"},
    {"shot_id":"S13","look_index":3,"kind":"item_cutout","prompt":"Single white polo t-shirt cut-out, floating, photoreal pique texture, [cream background], centred","status":"prompt_ready"},
    {"shot_id":"S14","look_index":3,"kind":"item_cutout","prompt":"Single pair of beige chinos cut-out, floating, photoreal cotton twill texture, [cream background], centred","status":"prompt_ready"},
    {"shot_id":"S15","look_index":3,"kind":"item_cutout","prompt":"Single olive shacket cut-out, floating, photoreal wool-blend texture, [cream background], centred","status":"prompt_ready"},
    {"shot_id":"S16","look_index":3,"kind":"item_cutout","prompt":"Single pair of white low-top sneakers cut-out, floating, photoreal texture, [cream background], centred","status":"prompt_ready"},
    {"shot_id":"S17","look_index":3,"kind":"model_pose","prompt":"[cast] full body wearing white polo, beige chinos, olive shacket open, white sneakers, thumbs-up gesture, [style_cream]","status":"prompt_ready"},
    {"shot_id":"S18","look_index":4,"kind":"item_cutout","prompt":"Single white crew-neck t-shirt cut-out, floating, photoreal cotton texture, [cream background], centred","status":"prompt_ready"},
    {"shot_id":"S19","look_index":4,"kind":"item_cutout","prompt":"Single pair of blue straight jeans cut-out, floating, photoreal denim texture, [cream background], centred","status":"prompt_ready"},
    {"shot_id":"S20","look_index":4,"kind":"item_cutout","prompt":"Single charcoal wool overcoat cut-out, floating, photoreal wool texture, [cream background], centred","status":"prompt_ready"},
    {"shot_id":"S21","look_index":4,"kind":"item_cutout","prompt":"Single beige knitted muffler cut-out, softly draped, photoreal knit texture, [cream background], centred","status":"prompt_ready"},
    {"shot_id":"S22","look_index":4,"kind":"item_cutout","prompt":"Single pair of brown leather boots cut-out, floating, photoreal leather texture, [cream background], centred","status":"prompt_ready"},
    {"shot_id":"S23","look_index":4,"kind":"model_pose","prompt":"[cast] full body wearing white t-shirt, blue jeans, charcoal overcoat, beige muffler, brown boots, thinking hand on chin, [style_cream]","status":"prompt_ready"},
    {"shot_id":"S24","look_index":5,"kind":"item_cutout","prompt":"Single cream sweatshirt cut-out, floating, photoreal fleece texture, [cream background], centred","status":"prompt_ready"},
    {"shot_id":"S25","look_index":5,"kind":"item_cutout","prompt":"Single pair of beige straight jeans cut-out, floating, photoreal denim texture, [cream background], centred","status":"prompt_ready"},
    {"shot_id":"S26","look_index":5,"kind":"item_cutout","prompt":"Single pair of white low-top sneakers cut-out, floating, photoreal texture, [cream background], centred","status":"prompt_ready"},
    {"shot_id":"S27","look_index":5,"kind":"item_cutout","prompt":"Single brown leather strap watch cut-out, floating, photoreal texture, [cream background], centred","status":"prompt_ready"},
    {"shot_id":"S28","look_index":5,"kind":"model_pose","prompt":"[cast] full body wearing cream sweatshirt, beige straight jeans, white sneakers, brown watch, holding garment on hanger, [style_cream]","status":"prompt_ready"},
    {"shot_id":"S29","look_index":0,"kind":"end_card","prompt":"[cast] wearing white shirt, black pleated trousers, palms-up gesture, [style_cream], empty space top centre","status":"prompt_ready","notes":"Editor overlays end text + 'AI concept visuals'"}
  ],
  "shot_order": ["S01","S02","S03–S06","S07","S08–S11","S12","S13–S16","S17","S18–S22","S23","S24–S27","S28","S29"],
  "overlay_notes": [
    {"shot":"S01","label":"Winter 5 Looks ❄️","placement":"upper-middle, bottom 25% clear"},
    {"shot":"S07","label":"Look 1 🤎","mark":"✓","placement":"upper-middle"},
    {"shot":"S12","label":"Look 2 🖤","mark":"✓","placement":"upper-middle"},
    {"shot":"S17","label":"Look 3 🧥","mark":"✓","placement":"upper-middle"},
    {"shot":"S23","label":"Look 4 🧣","mark":"✓","placement":"upper-middle"},
    {"shot":"S28","label":"Look 5 🤍","mark":"✓","placement":"upper-middle"},
    {"shot":"all","label":"AI concept visuals","placement":"on-screen ≥ 1/3 runtime; also in caption + platform AI label"}
  ],
  "escalations": [],
  "unknowns": "SKU prices/brands for budget swaps: UNKNOWN — not requested in this pack; verified swap cards would come as separate Truth-row text cards, never inside AI images."
}
```
