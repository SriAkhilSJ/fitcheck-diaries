# alp-03 - AI Lookbook Producer - Character consistency across 5 looks

- model: z-ai/glm-5.3-flash | tokens: 3344 | latency: 3.78s | finish: stop
- error: none

## Input

Write the 'consistency sheet' fields (character_description, palette, background) for the Winter lookbook and include all 5 model-pose prompts (one per look: 1 White T-Shirt, Blue Jeans, Brown Suede Jacket, White Sneakers; 2 Black T-Shirt, Black Jeans, Black Puffer Jacket, Black Sneakers; 3 White Polo T-Shirt, Beige Chinos, Olive Shacket, White Sneakers; 4 White T-Shirt, Blue Jeans, Charcoal Overcoat, Beige Muffler, Brown Boots; 5 Cream Sweatshirt, Beige Straight Jeans, White Sneakers, Brown Watch) — each prompt must reuse the same character wording.

## Output

```json
{
  "asset_pack": [
    {"shot_id": "look1_pose", "look_index": 1, "kind": "model_pose", "prompt": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face — no eyes, no nose, no mouth — not a real person; white t-shirt, blue jeans, brown suede jacket, white sneakers; 9:16 vertical, 1080x1920, editorial studio photograph, flat warm cream seamless background (#F5EFE1), soft even diffused light, subtle floor shadow, photoreal fabric texture, crisp clean edges, generous empty space top centre, AI concept visual", "status": "prompt_ready", "notes": "Full body, shoes visible"},
    {"shot_id": "look2_pose", "look_index": 2, "kind": "model_pose", "prompt": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face — no eyes, no nose, no mouth — not a real person; black t-shirt, black jeans, black puffer jacket, black sneakers; 9:16 vertical, 1080x1920, editorial studio photograph, flat warm cream seamless background (#F5EFE1), soft even diffused light, subtle floor shadow, photoreal fabric texture, crisp clean edges, generous empty space top centre, AI concept visual", "status": "prompt_ready", "notes": "Full body, shoes visible"},
    {"shot_id": "look3_pose", "look_index": 3, "kind": "model_pose", "prompt": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face — no eyes, no nose, no mouth — not a real person; white polo t-shirt, beige chinos, olive shacket, white sneakers; 9:16 vertical, 1080x1920, editorial studio photograph, flat warm cream seamless background (#F5EFE1), soft even diffused light, subtle floor shadow, photoreal fabric texture, crisp clean edges, generous empty space top centre, AI concept visual", "status": "prompt_ready", "notes": "Full body, shoes visible"},
    {"shot_id": "look4_pose", "look_index": 4, "kind": "model_pose", "prompt": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face — no eyes, no nose, no mouth — not a real person; white t-shirt, blue jeans, charcoal overcoat, beige muffler, brown boots; 9:16 vertical, 1080x1920, editorial studio photograph, flat warm cream seamless background (#F5EFE1), soft even diffused light, subtle floor shadow, photoreal fabric texture, crisp clean edges, generous empty space top centre, AI concept visual", "status": "prompt_ready", "notes": "Full body, boots visible"},
    {"shot_id": "look5_pose", "look_index": 5, "kind": "model_pose", "prompt": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face — no eyes, no nose, no mouth — not a real person; cream sweatshirt, beige straight jeans, white sneakers, brown watch; 9:16 vertical, 1080x1920, editorial studio photograph, flat warm cream seamless background (#F5EFE1), soft even diffused light, subtle floor shadow, photoreal fabric texture, crisp clean edges, generous empty space top centre, AI concept visual", "status": "prompt_ready", "notes": "Full body, shoes visible"}
  ],
  "consistency_sheet": {
    "character_description": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face — no eyes, no nose, no mouth — identical character across all shots, not a real person, no celebrity likeness",
    "palette": "Warm neutrals: cream, white, beige, brown suede, olive, charcoal, black; skin tone medium-warm Indian; consistent soft warm lighting across all shots",
    "background": "Flat warm cream seamless background (#F5EFE1), soft even diffused light, subtle floor shadow — ONE background for the whole Winter lookbook reel"
  },
  "shot_order": ["look1_pose", "look2_pose", "look3_pose", "look4_pose", "look5_pose"],
  "negative_prompt_shared": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin",
  "status_note": "DRAFT for human approval — image generation gated; all assets prompt_ready, none generated"
}
```
