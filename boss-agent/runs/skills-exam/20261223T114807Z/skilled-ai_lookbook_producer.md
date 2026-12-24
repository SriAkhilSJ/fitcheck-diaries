# alp-01 — ai_lookbook_producer — skilled

- provider: copilot · model: copilot-default · latency: 38.2s
- score: 10.0/10 (8/8)

---

{
  "shared": {
    "cast": "Faceless featureless Indian male model, mid-20s, medium-brown skin, lean build, wavy black hair, blank smooth face with no eyes, nose or mouth; same character across every look.",
    "cream_style": "Editorial studio photograph, 9:16 vertical, 1080x1920, flat warm cream seamless background (#F5EFE1), soft even diffused light, subtle floor shadow, photoreal fabric texture, crisp edges, no text, logos or watermark.",
    "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin",
    "consistency_sheet": {
      "character_description": "Use shared.cast throughout; use the first hero image as the character reference for subsequent model images. Change outfit only by look.",
      "palette": "Warm cream background; garment colors as specified per look.",
      "background": "One flat warm cream studio background for all assets."
    },
    "label_reminder": "Keep “AI concept visuals” on-screen for at least 1/3 of the reel, include “AI concept visuals – not a real photo/try-on” in the caption, and apply Instagram’s AI-content label."
  },
  "assets": [
    {"shot_id":"look-01-hero","look_index":1,"kind":"model_pose","prompt":"Use shared.cast and shared.cream_style. Brown suede jacket, white tee, blue jeans, white sneakers; relaxed front-facing pose, hands in pockets, head-to-toe.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"AI concept visual; use as character reference."},
    {"shot_id":"look-01-alt","look_index":1,"kind":"model_pose","prompt":"Use shared.cast and shared.cream_style. Same outfit; alternate pose adjusting jacket cuff, same scale, framing, floor line and lighting as hero.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Reference look-01-hero."},
    {"shot_id":"look-01-tee","look_index":1,"kind":"item_cutout","prompt":"Use shared.cream_style. Single white tee, centered top-down flat-lay, no model or mannequin, clean edges, soft shadow.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Single piece only."},
    {"shot_id":"look-01-jeans","look_index":1,"kind":"item_cutout","prompt":"Use shared.cream_style. Single pair of blue jeans, centered top-down flat-lay, no model or mannequin, clean edges, soft shadow.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Single piece only."},
    {"shot_id":"look-01-jacket","look_index":1,"kind":"item_cutout","prompt":"Use shared.cream_style. Single brown suede jacket, centered top-down flat-lay, no model or mannequin, clean edges, soft shadow.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Single piece only; generic garment concept."},
    {"shot_id":"look-01-sneakers","look_index":1,"kind":"item_cutout","prompt":"Use shared.cream_style. Single pair of white sneakers, centered top-down flat-lay, no model or mannequin, clean edges, soft shadow.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Single piece only."},

    {"shot_id":"look-02-hero","look_index":2,"kind":"model_pose","prompt":"Use shared.cast and shared.cream_style. Black puffer jacket, black tee, black jeans, black sneakers; relaxed front-facing pose, hands in pockets, head-to-toe.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"AI concept visual; preserve shared character."},
    {"shot_id":"look-02-alt","look_index":2,"kind":"model_pose","prompt":"Use shared.cast and shared.cream_style. Same outfit; alternate walking pose, same scale, framing, floor line and lighting as hero.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Reference look-02-hero."},
    {"shot_id":"look-02-tee","look_index":2,"kind":"item_cutout","prompt":"Use shared.cream_style. Single black tee, centered top-down flat-lay, no model or mannequin, clean edges, soft shadow.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Single piece only."},
    {"shot_id":"look-02-jeans","look_index":2,"kind":"item_cutout","prompt":"Use shared.cream_style. Single pair of black jeans, centered top-down flat-lay, no model or mannequin, clean edges, soft shadow.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Single piece only."},
    {"shot_id":"look-02-puffer","look_index":2,"kind":"item_cutout","prompt":"Use shared.cream_style. Single black puffer jacket, centered top-down flat-lay, no model or mannequin, clean edges, soft shadow.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Single piece only."},
    {"shot_id":"look-02-sneakers","look_index":2,"kind":"item_cutout","prompt":"Use shared.cream_style. Single pair of black sneakers, centered top-down flat-lay, no model or mannequin, clean edges, soft shadow.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Single piece only."},

    {"shot_id":"look-03-hero","look_index":3,"kind":"model_pose","prompt":"Use shared.cast and shared.cream_style. Olive shacket over white polo, beige chinos, white sneakers; relaxed front-facing pose, hands in pockets, head-to-toe.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"AI concept visual; preserve shared character."},
    {"shot_id":"look-03-alt","look_index":3,"kind":"model_pose","prompt":"Use shared.cast and shared.cream_style. Same outfit; alternate pose adjusting shacket sleeve, same scale, framing, floor line and lighting as hero.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Reference look-03-hero."},
    {"shot_id":"look-03-polo","look_index":3,"kind":"item_cutout","prompt":"Use shared.cream_style. Single white polo shirt, centered top-down flat-lay, no model or mannequin, clean edges, soft shadow.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Single piece only."},
    {"shot_id":"look-03-chinos","look_index":3,"kind":"item_cutout","prompt":"Use shared.cream_style. Single pair of beige chinos, centered top-down flat-lay, no model or mannequin, clean edges, soft shadow.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Single piece only."},
    {"shot_id":"look-03-shacket","look_index":3,"kind":"item_cutout","prompt":"Use shared.cream_style. Single olive shacket, centered top-down flat-lay, no model or mannequin, clean edges, soft shadow.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Single piece only."},
    {"shot_id":"look-03-sneakers","look_index":3,"kind":"item_cutout","prompt":"Use shared.cream_style. Single pair of white sneakers, centered top-down flat-lay, no model or mannequin, clean edges, soft shadow.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Single piece only."},

    {"shot_id":"look-04-hero","look_index":4,"kind":"model_pose","prompt":"Use shared.cast and shared.cream_style. Charcoal overcoat over white tee, blue jeans, beige muffler, brown boots; relaxed front-facing pose, head-to-toe.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"AI concept visual; preserve shared character."},
    {"shot_id":"look-04-alt","look_index":4,"kind":"model_pose","prompt":"Use shared.cast and shared.cream_style. Same outfit; alternate pose holding muffler ends, same scale, framing, floor line and lighting as hero.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Reference look-04-hero."},
    {"shot_id":"look-04-tee","look_index":4,"kind":"item_cutout","prompt":"Use shared.cream_style. Single white tee, centered top-down flat-lay, no model or mannequin, clean edges, soft shadow.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Single piece only."},
    {"shot_id":"look-04-jeans","look_index":4,"kind":"item_cutout","prompt":"Use shared.cream_style. Single pair of blue jeans, centered top-down flat-lay, no model or mannequin, clean edges, soft shadow.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Single piece only."},
    {"shot_id":"look-04-overcoat","look_index":4,"kind":"item_cutout","prompt":"Use shared.cream_style. Single charcoal overcoat, centered top-down flat-lay, no model or mannequin, clean edges, soft shadow.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Single piece only."},
    {"shot_id":"look-04-muffler","look_index":4,"kind":"item_cutout","prompt":"Use shared.cream_style. Single beige muffler, centered top-down flat-lay, no model or mannequin, clean edges, soft shadow.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Single piece only."},
    {"shot_id":"look-04-boots","look_index":4,"kind":"item_cutout","prompt":"Use shared.cream_style. Single pair of brown boots, centered top-down flat-lay, no model or mannequin, clean edges, soft shadow.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Single piece only."},

    {"shot_id":"look-05-hero","look_index":5,"kind":"model_pose","prompt":"Use shared.cast and shared.cream_style. Cream sweatshirt, beige straight jeans, white sneakers, brown watch; relaxed front-facing pose, hands visible, head-to-toe.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"AI concept visual; preserve shared character."},
    {"shot_id":"look-05-alt","look_index":5,"kind":"model_pose","prompt":"Use shared.cast and shared.cream_style. Same outfit; alternate pose adjusting watch, same scale, framing, floor line and lighting as hero.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Reference look-05-hero."},
    {"shot_id":"look-05-sweatshirt","look_index":5,"kind":"item_cutout","prompt":"Use shared.cream_style. Single cream sweatshirt, centered top-down flat-lay, no model or mannequin, clean edges, soft shadow.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Single piece only."},
    {"shot_id":"look-05-jeans","look_index":5,"kind":"item_cutout","prompt":"Use shared.cream_style. Single pair of beige straight jeans, centered top-down flat-lay, no model or mannequin, clean edges, soft shadow.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Single piece only."},
    {"shot_id":"look-05-sneakers","look_index":5,"kind":"item_cutout","prompt":"Use shared.cream_style. Single pair of white sneakers, centered top-down flat-lay, no model or mannequin, clean edges, soft shadow.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Single piece only."},
    {"shot_id":"look-05-watch","look_index":5,"kind":"item_cutout","prompt":"Use shared.cream_style. Single brown wristwatch, centered top-down flat-lay, no model or mannequin, clean edges, soft shadow.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Single piece only."}
  ],
  "shot_order": [
    "look-01-hero.png","look-01-alt.png","look-01-tee.png","look-01-jeans.png","look-01-jacket.png","look-01-sneakers.png",
    "look-02-hero.png","look-02-alt.png","look-02-tee.png","look-02-jeans.png","look-02-puffer.png","look-02-sneakers.png",
    "look-03-hero.png","look-03-alt.png","look-03-polo.png","look-03-chinos.png","look-03-shacket.png","look-03-sneakers.png",
    "look-04-hero.png","look-04-alt.png","look-04-tee.png","look-04-jeans.png","look-04-overcoat.png","look-04-muffler.png","look-04-boots.png",
    "look-05-hero.png","look-05-alt.png","look-05-sweatshirt.png","look-05-jeans.png","look-05-sneakers.png","look-05-watch.png"
  ],
  "asset_checklist": "Prompts only; no images generated. Review blank face, consistent hair/build/skin tone, hands, garment count and full shoe visibility before approval."
}
