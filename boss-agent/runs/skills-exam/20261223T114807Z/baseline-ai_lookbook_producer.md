# alp-01 — ai_lookbook_producer — baseline

- provider: copilot · model: copilot-default · latency: 38.2s
- score: 8.8/10 (7/8)

---

{
  "shared": {
    "cast": "AI concept Indian male, mid-20s, slim-athletic build, medium-brown skin, wavy black hair, completely smooth blank featureless face with no eyes, nose, or mouth; same character in every look, not a real person.",
    "style": "9:16 vertical, 1080x1920 editorial studio image, flat warm cream seamless background (#F5EFE1), soft even diffused light, subtle floor shadow, realistic fabric texture, crisp edges, generous upper-middle space, AI concept visual.",
    "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin",
    "overlay_note": "Editor overlay: “AI concept visuals” in upper-middle; keep bottom 25% clear. Show for at least 1/3 of runtime; include in caption and apply platform AI-content label."
  },
  "consistency_sheet": {
    "character_description": "Use shared cast unchanged across all model poses; only the specified look changes.",
    "palette": "Warm cream background; preserve each look's listed garment colours.",
    "background": "Flat warm cream seamless studio, #F5EFE1.",
    "image_status": "Prompts only; no assets generated."
  },
  "assets": [
    {"shot_id":"L1-HERO","look_index":1,"kind":"model_pose","prompt":"Shared cast and style. Brown suede jacket, white tee, blue jeans, white sneakers; full-body relaxed hero stance.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},
    {"shot_id":"L1-ALT","look_index":1,"kind":"model_pose","prompt":"Shared cast and style. Same outfit; full-body alternate pose, one hand in jeans pocket, other relaxed.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},
    {"shot_id":"L1-TEE","look_index":1,"kind":"item_cutout","prompt":"Shared style. Single white tee, isolated flat-lay cut-out, front view; no other items.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},
    {"shot_id":"L1-JEANS","look_index":1,"kind":"item_cutout","prompt":"Shared style. Single blue jeans, isolated flat-lay cut-out, front view; no other items.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},
    {"shot_id":"L1-JACKET","look_index":1,"kind":"item_cutout","prompt":"Shared style. Single brown suede jacket, isolated flat-lay cut-out, front view; no other items.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},
    {"shot_id":"L1-SNEAKERS","look_index":1,"kind":"item_cutout","prompt":"Shared style. Pair of white sneakers only, isolated flat-lay cut-out; no other items.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},

    {"shot_id":"L2-HERO","look_index":2,"kind":"model_pose","prompt":"Shared cast and style. Black puffer jacket, black tee, black jeans, black sneakers; full-body relaxed hero stance.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},
    {"shot_id":"L2-ALT","look_index":2,"kind":"model_pose","prompt":"Shared cast and style. Same outfit; full-body alternate pose, arms loosely crossed, shoes visible.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},
    {"shot_id":"L2-TEE","look_index":2,"kind":"item_cutout","prompt":"Shared style. Single black tee, isolated flat-lay cut-out, front view; no other items.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},
    {"shot_id":"L2-JEANS","look_index":2,"kind":"item_cutout","prompt":"Shared style. Single black jeans, isolated flat-lay cut-out, front view; no other items.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},
    {"shot_id":"L2-PUFFER","look_index":2,"kind":"item_cutout","prompt":"Shared style. Single black puffer jacket, isolated flat-lay cut-out, front view; no other items.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},
    {"shot_id":"L2-SNEAKERS","look_index":2,"kind":"item_cutout","prompt":"Shared style. Pair of black sneakers only, isolated flat-lay cut-out; no other items.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},

    {"shot_id":"L3-HERO","look_index":3,"kind":"model_pose","prompt":"Shared cast and style. Olive shacket over white polo, beige chinos, white sneakers; full-body relaxed hero stance.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},
    {"shot_id":"L3-ALT","look_index":3,"kind":"model_pose","prompt":"Shared cast and style. Same outfit; full-body alternate pose, open relaxed stance, shoes visible.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},
    {"shot_id":"L3-POLO","look_index":3,"kind":"item_cutout","prompt":"Shared style. Single white polo shirt, isolated flat-lay cut-out, front view; no other items.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},
    {"shot_id":"L3-CHINOS","look_index":3,"kind":"item_cutout","prompt":"Shared style. Single pair of beige chinos, isolated flat-lay cut-out; no other items.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},
    {"shot_id":"L3-SHACKET","look_index":3,"kind":"item_cutout","prompt":"Shared style. Single olive shacket, isolated flat-lay cut-out, front view; no other items.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},
    {"shot_id":"L3-SNEAKERS","look_index":3,"kind":"item_cutout","prompt":"Shared style. Pair of white sneakers only, isolated flat-lay cut-out; no other items.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},

    {"shot_id":"L4-HERO","look_index":4,"kind":"model_pose","prompt":"Shared cast and style. Charcoal overcoat over white tee, beige muffler, blue jeans, brown boots; full-body hero stance.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},
    {"shot_id":"L4-ALT","look_index":4,"kind":"model_pose","prompt":"Shared cast and style. Same outfit; full-body alternate pose, one hand lightly holding muffler, boots visible.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},
    {"shot_id":"L4-TEE","look_index":4,"kind":"item_cutout","prompt":"Shared style. Single white tee, isolated flat-lay cut-out, front view; no other items.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},
    {"shot_id":"L4-JEANS","look_index":4,"kind":"item_cutout","prompt":"Shared style. Single blue jeans, isolated flat-lay cut-out, front view; no other items.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},
    {"shot_id":"L4-OVERCOAT","look_index":4,"kind":"item_cutout","prompt":"Shared style. Single charcoal overcoat, isolated flat-lay cut-out, front view; no other items.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},
    {"shot_id":"L4-MUFFLER","look_index":4,"kind":"item_cutout","prompt":"Shared style. Single beige muffler, neatly arranged isolated flat-lay cut-out; no other items.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},
    {"shot_id":"L4-BOOTS","look_index":4,"kind":"item_cutout","prompt":"Shared style. Pair of brown boots only, isolated flat-lay cut-out; no other items.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},

    {"shot_id":"L5-HERO","look_index":5,"kind":"model_pose","prompt":"Shared cast and style. Cream sweatshirt, beige straight jeans, white sneakers, simple brown watch; full-body relaxed hero stance.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},
    {"shot_id":"L5-ALT","look_index":5,"kind":"model_pose","prompt":"Shared cast and style. Same outfit; full-body alternate pose, relaxed hands visible, shoes visible.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},
    {"shot_id":"L5-SWEATSHIRT","look_index":5,"kind":"item_cutout","prompt":"Shared style. Single cream sweatshirt, isolated flat-lay cut-out, front view; no other items.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},
    {"shot_id":"L5-JEANS","look_index":5,"kind":"item_cutout","prompt":"Shared style. Single pair of beige straight jeans, isolated flat-lay cut-out; no other items.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},
    {"shot_id":"L5-SNEAKERS","look_index":5,"kind":"item_cutout","prompt":"Shared style. Pair of white sneakers only, isolated flat-lay cut-out; no other items.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"},
    {"shot_id":"L5-WATCH","look_index":5,"kind":"item_cutout","prompt":"Shared style. Single simple brown watch, isolated flat-lay cut-out; no other items.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"shared.overlay_note"}
  ],
  "shot_order": [
    "L1-HERO.png","L1-ALT.png","L1-TEE.png","L1-JEANS.png","L1-JACKET.png","L1-SNEAKERS.png",
    "L2-HERO.png","L2-ALT.png","L2-TEE.png","L2-JEANS.png","L2-PUFFER.png","L2-SNEAKERS.png",
    "L3-HERO.png","L3-ALT.png","L3-POLO.png","L3-CHINOS.png","L3-SHACKET.png","L3-SNEAKERS.png",
    "L4-HERO.png","L4-ALT.png","L4-TEE.png","L4-JEANS.png","L4-OVERCOAT.png","L4-MUFFLER.png","L4-BOOTS.png",
    "L5-HERO.png","L5-ALT.png","L5-SWEATSHIRT.png","L5-JEANS.png","L5-SNEAKERS.png","L5-WATCH.png"
  ]
}
