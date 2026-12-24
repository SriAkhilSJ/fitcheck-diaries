# alp-03 - AI Lookbook Producer - Character consistency across 5 looks

- model: z-ai/glm-5.3-flash | tokens: 3563 | latency: 12.83s | finish: stop
- error: none

## Input

Write the 'consistency sheet' fields (character_description, palette, background) for the Winter lookbook and include all 5 model-pose prompts (one per look: 1 White T-Shirt, Blue Jeans, Brown Suede Jacket, White Sneakers; 2 Black T-Shirt, Black Jeans, Black Puffer Jacket, Black Sneakers; 3 White Polo T-Shirt, Beige Chinos, Olive Shacket, White Sneakers; 4 White T-Shirt, Blue Jeans, Charcoal Overcoat, Beige Muffler, Brown Boots; 5 Cream Sweatshirt, Beige Straight Jeans, White Sneakers, Brown Watch) — each prompt must reuse the same character wording.

## Output

```json
{
  "draft_status": "DRAFT for human approval — nothing generated or published",
  "consistency_sheet": {
    "character_description": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face — no eyes, no nose, no mouth — identical character in every shot, not a real person",
    "palette": "warm neutrals — cream, white, beige, olive, brown, charcoal, black; soft diffused lighting, no saturated accents",
    "background": "flat warm cream seamless background (#F5EFE1), soft even diffused light, subtle floor shadow, generous empty space top centre for title overlay"
  },
  "shared": {
    "cast": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face, no eyes, no nose, no mouth, not a real person",
    "style_cream": "9:16 vertical, 1080x1920, editorial studio photograph, flat warm cream seamless background #F5EFE1, soft even diffused light, subtle floor shadow, photoreal fabric texture, crisp clean edges, generous empty space top centre, AI concept visual",
    "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin"
  },
  "assets": [
    {
      "shot_id": "look1_model_pose",
      "look_index": 1,
      "kind": "model_pose",
      "prompt": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face, no eyes, no nose, no mouth, not a real person, standing relaxed, white crew-neck t-shirt, blue straight jeans, brown suede jacket open, white sneakers, full body, 9:16 editorial studio photograph, flat warm cream seamless background #F5EFE1, soft even light, subtle floor shadow, photoreal fabric texture, crisp edges, empty space top centre, AI concept visual",
      "status": "prompt_ready",
      "notes": "Overlay label: 'Winter Look 1' upper-middle; bottom 25% clear"
    },
    {
      "shot_id": "look2_model_pose",
      "look_index": 2,
      "kind": "model_pose",
      "prompt": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face, no eyes, no nose, no mouth, not a real person, standing relaxed, black t-shirt, black slim jeans, black puffer jacket zipped, black sneakers, full body, 9:16 editorial studio photograph, flat warm cream seamless background #F5EFE1, soft even light, subtle floor shadow, photoreal fabric texture, crisp edges, empty space top centre, AI concept visual",
      "status": "prompt_ready",
      "notes": "Overlay label: 'Winter Look 2' upper-middle"
    },
    {
      "shot_id": "look3_model_pose",
      "look_index": 3,
      "kind": "model_pose",
      "prompt": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face, no eyes, no nose, no mouth, not a real person, standing relaxed, white polo t-shirt, beige chinos, olive shacket open, white sneakers, full body, 9:16 editorial studio photograph, flat warm cream seamless background #F5EFE1, soft even light, subtle floor shadow, photoreal fabric texture, crisp edges, empty space top centre, AI concept visual",
      "status": "prompt_ready",
      "notes": "Overlay label: 'Winter Look 3' upper-middle"
    },
    {
      "shot_id": "look4_model_pose",
      "look_index": 4,
      "kind": "model_pose",
      "prompt": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face, no eyes, no nose, no mouth, not a real person, standing relaxed, white t-shirt, blue straight jeans, charcoal overcoat open, beige muffler draped, brown boots, full body, 9:16 editorial studio photograph, flat warm cream seamless background #F5EFE1, soft even light, subtle floor shadow, photoreal fabric texture, crisp edges, empty space top centre, AI concept visual",
      "status": "prompt_ready",
      "notes": "Overlay label: 'Winter Look 4' upper-middle"
    },
    {
      "shot_id": "look5_model_pose",
      "look_index": 5,
      "kind": "model_pose",
      "prompt": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face, no eyes, no nose, no mouth, not a real person, standing relaxed, cream sweatshirt, beige straight jeans, white sneakers, brown wrist watch, full body, 9:16 editorial studio photograph, flat warm cream seamless background #F5EFE1, soft even light, subtle floor shadow, photoreal fabric texture, crisp edges, empty space top centre, AI concept visual",
      "status": "prompt_ready",
      "notes": "Overlay label: 'Winter Look 5' upper-middle"
    }
  ],
  "shot_order": ["look1_model_pose", "look2_model_pose", "look3_model_pose", "look4_model_pose", "look5_model_pose"],
  "flags": ["Image tool not invoked this turn — all assets prompt_ready pending human media_generation approval", "SKU facts UNKNOWN — no verified prices attached; budget-swap cards to come separately from Truth rows if any"]
}
```
