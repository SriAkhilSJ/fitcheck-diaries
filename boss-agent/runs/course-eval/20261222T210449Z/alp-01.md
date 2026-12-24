# alp-01 - AI Lookbook Producer - Winter 5-look asset pack

- model: z-ai/glm-5.3-flash | tokens: 4968 | latency: 17.45s | finish: stop
- error: none

## Input

Theme: Winter. 5 looks: 1 🤎 Brown Suede Look (White T-Shirt, Blue Jeans, Brown Suede Jacket, White Sneakers); 2 🖤 All Black Look (Black T-Shirt, Black Jeans, Black Puffer Jacket, Black Sneakers); 3 🧥 Polo + Shacket Look (White Polo T-Shirt, Beige Chinos, Olive Shacket, White Sneakers); 4 🧣 Muffler Layer Look (White T-Shirt, Blue Jeans, Charcoal Overcoat, Beige Muffler, Brown Boots); 5 🤍 Monochrome Cream Look (Cream Sweatshirt, Beige Straight Jeans, White Sneakers, Brown Watch). Produce the full asset pack JSON for a 54s lookbook reel: presenter hook, title card, per look item cut-outs + model pose, end card.

## Output

```json
{
  "draft_status": "DRAFT for human approval — nothing generated, published or verified by this agent",
  "shared": {
    "cast": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face, no eyes, no nose, no mouth, not a real person, identical character across all shots",
    "style_cream": "9:16 vertical 1080x1920, editorial studio photograph, flat warm cream seamless background #F5EFE1, soft even diffused light, subtle floor shadow, photoreal fabric texture, crisp edges, empty space top centre, AI concept visual",
    "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin",
    "background": "flat warm cream #F5EFE1 (one background for full reel)",
    "consistency_sheet": {
      "character_description": "Indian male, mid-20s, slim-athletic, wavy black hair, blank featureless face, same skin tone and build in every shot",
      "palette": "warm cream base; look palettes: brown/white/blue, all-black, olive/beige/white, charcoal/beige/brown, cream/beige/white",
      "background": "flat warm cream seamless #F5EFE1, soft even light, subtle floor shadow"
    }
  },
  "assets": [
    { "shot_id": "S01", "look_index": 0, "kind": "presenter_hook", "prompt": "Shared cast in white shirt, black pleated trousers, silver watch, leaning over a black hard case with a glowing question mark symbol, full body, cream background, AI concept visual", "status": "prompt_ready", "notes": "Overlay: 'WINTER 5 LOOKS ❄️' upper-middle; bottom 25% clear" },
    { "shot_id": "S02", "look_index": 0, "kind": "title_card", "prompt": "Cream background with folded beige muffler and brown boots arranged as minimal flat-lay border, large empty centre, soft light, AI concept visual", "status": "prompt_ready", "notes": "Editor adds title text; no text baked in" },
    { "shot_id": "L1A", "look_index": 1, "kind": "item_cutout", "prompt": "White crew-neck t-shirt flat-lay cut-out on cream background, soft shadow, photoreal fabric, centred, AI concept visual", "status": "prompt_ready" },
    { "shot_id": "L1B", "look_index": 1, "kind": "item_cutout", "prompt": "Mid-blue straight jeans folded flat-lay cut-out on cream background, soft shadow, photoreal denim texture, AI concept visual", "status": "prompt_ready" },
    { "shot_id": "L1C", "look_index": 1, "kind": "item_cutout", "prompt": "Brown suede jacket on invisible hanger cut-out, cream background, soft shadow, visible suede texture, AI concept visual", "status": "prompt_ready" },
    { "shot_id": "L1D", "look_index": 1, "kind": "item_cutout", "prompt": "White low-top sneakers pair cut-out on cream background, soft shadow, photoreal, AI concept visual", "status": "prompt_ready" },
    { "shot_id": "L1E", "look_index": 1, "kind": "model_pose", "prompt": "Shared cast wearing white t-shirt, blue jeans, open brown suede jacket, white sneakers, standing full body, hands relaxed, cream background, AI concept visual", "status": "prompt_ready", "notes": "Overlay: 'LOOK 1 🤎' upper-middle" },
    { "shot_id": "L2A", "look_index": 2, "kind": "item_cutout", "prompt": "Black crew-neck t-shirt flat-lay cut-out on cream background, soft shadow, photoreal cotton texture, AI concept visual", "status": "prompt_ready" },
    { "shot_id": "L2B", "look_index": 2, "kind": "item_cutout", "prompt": "Black straight jeans folded flat-lay cut-out on cream background, soft shadow, photoreal denim, AI concept visual", "status": "prompt_ready" },
    { "shot_id": "L2C", "look_index": 2, "kind": "item_cutout", "prompt": "Black puffer jacket front view cut-out on cream background, soft shadow, quilted texture visible, AI concept visual", "status": "prompt_ready" },
    { "shot_id": "L2D", "look_index": 2, "kind": "item_cutout", "prompt": "All-black sneakers pair cut-out on cream background, soft shadow, photoreal, AI concept visual", "status": "prompt_ready" },
    { "shot_id": "L2E", "look_index": 2, "kind": "model_pose", "prompt": "Shared cast wearing black t-shirt, black jeans, zipped black puffer jacket, black sneakers, standing full body, one hand in pocket, cream background, AI concept visual", "status": "prompt_ready", "notes": "Overlay: 'LOOK 2 🖤' upper-middle" },
    { "shot_id": "L3A", "look_index": 3, "kind": "item_cutout", "prompt": "White polo t-shirt flat-lay cut-out on cream background, soft shadow, collar visible, photoreal, AI concept visual", "status": "prompt_ready" },
    { "shot_id": "L3B", "look_index": 3, "kind": "item_cutout", "prompt": "Beige chino trousers folded flat-lay cut-out on cream background, soft shadow, photoreal cotton twill, AI concept visual", "status": "prompt_ready" },
    { "shot_id": "L3C", "look_index": 3, "kind": "item_cutout", "prompt": "Olive shacket on invisible hanger cut-out, cream background, soft shadow, wool-blend texture, AI concept visual", "status": "prompt_ready" },
    { "shot_id": "L3D", "look_index": 3, "kind": "item_cutout", "prompt": "White low-top sneakers pair cut-out on cream background, soft shadow, photoreal, AI concept visual", "status": "prompt_ready" },
    { "shot_id": "L3E", "look_index": 3, "kind": "model_pose", "prompt": "Shared cast wearing white polo, beige chinos, open olive shacket, white sneakers, standing full body, one hand adjusting shacket collar, cream background, AI concept visual", "status": "prompt_ready", "notes": "Overlay: 'LOOK 3 🧥' upper-middle" },
    { "shot_id": "L4A", "look_index": 4, "kind": "item_cutout", "prompt": "White crew-neck t-shirt flat-lay cut-out on cream background, soft shadow, photoreal, AI concept visual", "status": "prompt_ready" },
    { "shot_id": "L4B", "look_index": 4, "kind": "item_cutout", "prompt": "Mid-blue straight jeans folded flat-lay cut-out on cream background, soft shadow, photoreal denim, AI concept visual", "status": "prompt_ready" },
    { "shot_id": "L4C", "look_index": 4, "kind": "item_cutout", "prompt": "Charcoal wool overcoat on invisible hanger cut-out, cream background, soft shadow, fine wool texture, AI concept visual", "status": "prompt_ready" },
    { "shot_id": "L4D", "look_index": 4, "kind": "item_cutout", "prompt": "Beige knitted muffler loosely coiled cut-out on cream background, soft shadow, knit texture, AI concept visual", "status": "prompt_ready" },
    { "shot_id": "L4E", "look_index": 4, "kind": "item_cutout", "prompt": "Brown leather boots pair cut-out on cream background, soft shadow, photoreal leather grain, AI concept visual", "status": "prompt_ready" },
    { "shot_id": "L4F", "look_index": 4, "kind": "model_pose", "prompt": "Shared cast wearing white t-shirt, blue jeans, charcoal overcoat, beige muffler around neck, brown boots, standing full body, hands in coat pockets, cream background, AI concept visual", "status": "prompt_ready", "notes": "Overlay: 'LOOK 4 🧣' upper-middle" },
    { "shot_id": "L5A", "look_index": 5, "kind": "item_cutout", "prompt": "Cream oversized sweatshirt flat-lay cut-out on cream background, soft shadow, fleece texture, AI concept visual", "status": "prompt_ready" },
    { "shot_id": "L5B", "look_index": 5, "kind": "item_cutout", "prompt": "Beige straight-fit jeans folded flat-lay cut-out on cream background, soft shadow, photoreal denim, AI concept visual", "status": "prompt_ready" },
    { "shot_id": "L5C", "look_index": 5, "kind": "item_cutout", "prompt": "White low-top sneakers pair cut-out on cream background, soft shadow, photoreal, AI concept visual", "status": "prompt_ready" },
    { "shot_id": "L5D", "look_index": 5, "kind": "item_cutout", "prompt": "Brown leather-strap wrist watch cut-out on cream background, soft shadow, blank dial with plain markers, no brand marks, AI concept visual", "status": "prompt_ready" },
    { "shot_id": "L5E", "look_index": 5, "kind": "model_pose", "prompt": "Shared cast wearing cream sweatshirt, beige straight jeans, white sneakers, brown watch on wrist, standing full body, thumbs-up pose, cream background, AI concept visual", "status": "prompt_ready", "notes": "Overlay: 'LOOK 5 🤍' upper-middle" },
    { "shot_id": "S03", "look_index": 0, "kind": "end_card", "prompt": "Shared cast in white shirt and black trousers, palms-up open gesture beside all five folded outfits stacked as neat flat-lay piles, cream background, AI concept visual", "status": "prompt_ready", "notes": "Editor adds CTA text; bottom 25% clear" }
  ],
  "shot_order": ["S01","S02","L1A","L1B","L1C","L1D","L1E","L2A","L2B","L2C","L2D","L2E","L3A","L3B","L3C","L3D","L3E","L4A","L4B","L4C","L4D","L4E","L4F","L5A","L5B","L5C","L5D","L5E","S03"],
  "compliance_notes": [
    "All visuals are AI concept only; 'AI concept visuals' overlay required on-screen >= 1/3 of 54s runtime (~18s minimum) and in caption first lines with platform AI-content label.",
    "No brand names, prices or SKU claims inside any image; budget swaps (if any) are separate text cards — none provided, facts UNKNOWN.",
    "No fake try-on claims; model is featureless faceless AI character, not the creator.",
    "All assets status prompt_ready — image generation pending human approval/tool availability."
  ]
}
```
