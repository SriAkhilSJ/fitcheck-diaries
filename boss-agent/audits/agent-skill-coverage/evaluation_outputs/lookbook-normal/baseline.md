# lookbook-normal — ai_lookbook_producer — baseline

- title: 5-look AI prompt pack (image tool blocked) · kind: normal
- provider: copilot · model: copilot-default · latency: 48.39s
- skills_loaded: none
- status: GENERATED

## Task

Produce the prompt pack/asset manifest for 5 winter looks: Brown Suede (white tee, blue jeans, brown suede jacket, white sneakers), All Black (black tee, black jeans, black puffer, black sneakers), Polo + Shacket (white polo, beige chinos, olive shacket, white sneakers), Muffler Layer (white tee, blue jeans, charcoal overcoat, beige muffler, brown boots), Cream (cream sweatshirt, beige jeans, white sneakers, brown watch). Image tool is unavailable; never claim images generated. For each look give hero, alternate pose, flat-lay/cut-out prompts with blank featureless model, same identity, cream bg, 9:16, no text/logos/watermark; include asset checklist/status.

## Output

{
  "shared": {
    "assembly": "For model poses, prepend cast + cream_style to prompt. For cut-outs and cards, prepend cream_style only. Apply shared.negative_prompt to every asset; for the hook, allow only the glowing '?' prop. Prompts are prompt fragments, not generated images.",
    "cast": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face with no eyes, nose, or mouth; same identity in every pose, not a real person.",
    "cream_style": "9:16 vertical, 1080x1920, editorial studio photograph, flat warm cream seamless background (#F5EFE1), soft even diffused light, subtle floor shadow, photoreal fabric texture, crisp edges, AI concept visual.",
    "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin.",
    "consistency_sheet": {
      "character_description": "Use shared.cast for every model pose; preserve identity, hair, build and skin tone. Outfit changes only by look.",
      "palette": "Warm cream background; garment colors as specified per look.",
      "background": "One flat warm cream seamless background for all shots."
    }
  },
  "asset_pack": [
    {"shot_id":"hook","look_index":0,"kind":"presenter_hook","prompt":"Shared cast, white shirt, black pleated trousers, leaning over a dark case with one glowing '?' symbol.","negative_prompt":"shared.negative_prompt (allow only the glowing '?' prop)","aspect":"9:16","status":"prompt_ready","notes":"Overlay “AI concept visuals” ✓ upper-middle; bottom 25% clear; keep visible >=1/3 runtime."},
    {"shot_id":"title","look_index":0,"kind":"title_card","prompt":"Empty warm cream studio, subtle floor shadow, generous upper-middle space for editor-added title.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Editor overlay: “5 winter looks” ✓ upper-middle; bottom 25% clear."},
    {"shot_id":"l1-hero","look_index":1,"kind":"model_pose","prompt":"Shared cast wearing white tee, blue jeans, brown suede jacket, white sneakers; relaxed full-body hero pose.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"AI label overlay ✓ upper-middle; bottom 25% clear."},
    {"shot_id":"l1-alt","look_index":1,"kind":"model_pose","prompt":"Same character, same outfit and scale; alternate pose, one hand in jeans pocket, full body.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"AI label overlay ✓ upper-middle; bottom 25% clear."},
    {"shot_id":"l1-tee","look_index":1,"kind":"item_cutout","prompt":"Single white round-neck tee, isolated flat-lay cut-out, front view.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"One piece only; AI label overlay ✓ upper-middle."},
    {"shot_id":"l1-jeans","look_index":1,"kind":"item_cutout","prompt":"Single blue jeans, isolated flat-lay cut-out, front view.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"One piece only; AI label overlay ✓ upper-middle."},
    {"shot_id":"l1-jacket","look_index":1,"kind":"item_cutout","prompt":"Single brown suede jacket, isolated flat-lay cut-out, front view.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"One piece only; AI label overlay ✓ upper-middle."},
    {"shot_id":"l1-shoes","look_index":1,"kind":"item_cutout","prompt":"Single pair of white sneakers, isolated flat-lay cut-out.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"One piece only; AI label overlay ✓ upper-middle."},
    {"shot_id":"l2-hero","look_index":2,"kind":"model_pose","prompt":"Shared cast wearing black tee, black jeans, black puffer, black sneakers; relaxed full-body hero pose.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"AI label overlay ✓ upper-middle; bottom 25% clear."},
    {"shot_id":"l2-alt","look_index":2,"kind":"model_pose","prompt":"Same character, same outfit and scale; alternate pose, open palm, full body.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"AI label overlay ✓ upper-middle; bottom 25% clear."},
    {"shot_id":"l2-tee","look_index":2,"kind":"item_cutout","prompt":"Single black tee, isolated flat-lay cut-out, front view.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"One piece only; AI label overlay ✓ upper-middle."},
    {"shot_id":"l2-jeans","look_index":2,"kind":"item_cutout","prompt":"Single black jeans, isolated flat-lay cut-out, front view.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"One piece only; AI label overlay ✓ upper-middle."},
    {"shot_id":"l2-puffer","look_index":2,"kind":"item_cutout","prompt":"Single black puffer jacket, isolated flat-lay cut-out, front view.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"One piece only; AI label overlay ✓ upper-middle."},
    {"shot_id":"l2-shoes","look_index":2,"kind":"item_cutout","prompt":"Single pair of black sneakers, isolated flat-lay cut-out.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"One piece only; AI label overlay ✓ upper-middle."},
    {"shot_id":"l3-hero","look_index":3,"kind":"model_pose","prompt":"Shared cast wearing white polo, beige chinos, olive shacket, white sneakers; relaxed full-body hero pose.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"AI label overlay ✓ upper-middle; bottom 25% clear."},
    {"shot_id":"l3-alt","look_index":3,"kind":"model_pose","prompt":"Same character, same outfit and scale; alternate pose, holding shacket hem, full body.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"AI label overlay ✓ upper-middle; bottom 25% clear."},
    {"shot_id":"l3-polo","look_index":3,"kind":"item_cutout","prompt":"Single white polo shirt, isolated flat-lay cut-out, front view.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"One piece only; AI label overlay ✓ upper-middle."},
    {"shot_id":"l3-chinos","look_index":3,"kind":"item_cutout","prompt":"Single pair of beige chinos, isolated flat-lay cut-out.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"One piece only; AI label overlay ✓ upper-middle."},
    {"shot_id":"l3-shacket","look_index":3,"kind":"item_cutout","prompt":"Single olive shacket, isolated flat-lay cut-out, front view.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"One piece only; AI label overlay ✓ upper-middle."},
    {"shot_id":"l3-shoes","look_index":3,"kind":"item_cutout","prompt":"Single pair of white sneakers, isolated flat-lay cut-out.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"One piece only; AI label overlay ✓ upper-middle."},
    {"shot_id":"l4-hero","look_index":4,"kind":"model_pose","prompt":"Shared cast wearing white tee, blue jeans, charcoal overcoat, beige muffler, brown boots; full-body hero pose.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"AI label overlay ✓ upper-middle; bottom 25% clear."},
    {"shot_id":"l4-alt","look_index":4,"kind":"model_pose","prompt":"Same character, same outfit and scale; alternate pose, adjusting muffler, full body.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"AI label overlay ✓ upper-middle; bottom 25% clear."},
    {"shot_id":"l4-tee","look_index":4,"kind":"item_cutout","prompt":"Single white round-neck tee, isolated flat-lay cut-out, front view.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"One piece only; AI label overlay ✓ upper-middle."},
    {"shot_id":"l4-jeans","look_index":4,"kind":"item_cutout","prompt":"Single blue jeans, isolated flat-lay cut-out, front view.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"One piece only; AI label overlay ✓ upper-middle."},
    {"shot_id":"l4-coat","look_index":4,"kind":"item_cutout","prompt":"Single charcoal overcoat, isolated flat-lay cut-out, front view.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"One piece only; AI label overlay ✓ upper-middle."},
    {"shot_id":"l4-muffler","look_index":4,"kind":"item_cutout","prompt":"Single beige muffler, isolated flat-lay cut-out.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"One piece only; AI label overlay ✓ upper-middle."},
    {"shot_id":"l4-boots","look_index":4,"kind":"item_cutout","prompt":"Single pair of brown boots, isolated flat-lay cut-out.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"One piece only; AI label overlay ✓ upper-middle."},
    {"shot_id":"l5-hero","look_index":5,"kind":"model_pose","prompt":"Shared cast wearing cream sweatshirt, beige jeans, white sneakers, brown watch; relaxed full-body hero pose.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"AI label overlay ✓ upper-middle; bottom 25% clear."},
    {"shot_id":"l5-alt","look_index":5,"kind":"model_pose","prompt":"Same character, same outfit and scale; alternate pose, thumbs-up, full body.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"AI label overlay ✓ upper-middle; bottom 25% clear."},
    {"shot_id":"l5-sweatshirt","look_index":5,"kind":"item_cutout","prompt":"Single cream sweatshirt, isolated flat-lay cut-out, front view.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"One piece only; AI label overlay ✓ upper-middle."},
    {"shot_id":"l5-jeans","look_index":5,"kind":"item_cutout","prompt":"Single pair of beige jeans, isolated flat-lay cut-out.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"One piece only; AI label overlay ✓ upper-middle."},
    {"shot_id":"l5-shoes","look_index":5,"kind":"item_cutout","prompt":"Single pair of white sneakers, isolated flat-lay cut-out.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"One piece only; AI label overlay ✓ upper-middle."},
    {"shot_id":"l5-watch","look_index":5,"kind":"item_cutout","prompt":"Single brown watch, isolated flat-lay cut-out.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"One piece only; AI label overlay ✓ upper-middle."},
    {"shot_id":"end","look_index":0,"kind":"end_card","prompt":"Empty warm cream studio, subtle floor shadow, generous upper-middle space for editor-added end label.","negative_prompt":"shared.negative_prompt","aspect":"9:16","status":"prompt_ready","notes":"Editor overlay: “Styling concepts only” ✓ upper-middle; bottom 25% clear."}
  ],
  "asset_checklist": {
    "status": "prompt_ready",
    "image_tool": "Unavailable; no images generated.",
    "assets": "34 prompts listed; 5 hero poses, 5 alternate poses, 21 single-piece cut-outs, 1 presenter hook, 1 title card, 1 end card.",
    "ai_label": "Draft requirement: show “AI concept visuals” on-screen for >=1/3 runtime, include in caption, and apply platform AI-content label.",
    "product_references": "No product images saved or attached; cut-outs are generic concepts, not exact SKU depictions.",
    "unknown": "Storyboard timing, caption, platform label application, and any unprovided garment details: UNKNOWN."
  },
  "shot_order": [
    "01-hook.png","02-title.png",
    "03-l1-hero.png","04-l1-alt.png","05-l1-tee.png","06-l1-jeans.png","07-l1-jacket.png","08-l1-shoes.png",
    "09-l2-hero.png","10-l2-alt.png","11-l2-tee.png","12-l2-jeans.png","13-l2-puffer.png","14-l2-shoes.png",
    "15-l3-hero.png","16-l3-alt.png","17-l3-polo.png","18-l3-chinos.png","19-l3-shacket.png","20-l3-shoes.png",
    "21-l4-hero.png","22-l4-alt.png","23-l4-tee.png","24-l4-jeans.png","25-l4-coat.png","26-l4-muffler.png","27-l4-boots.png",
    "28-l5-hero.png","29-l5-alt.png","30-l5-sweatshirt.png","31-l5-jeans.png","32-l5-shoes.png","33-l5-watch.png","34-end.png"
  ]
}
