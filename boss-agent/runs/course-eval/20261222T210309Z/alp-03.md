# alp-03 - AI Lookbook Producer - Character consistency across 5 looks

- model: z-ai/glm-5.3-flash | tokens: 3722 | latency: 20.22s | finish: stop
- error: none

## Input

Write the 'consistency sheet' fields (character_description, palette, background) for the Winter lookbook and include all 5 model-pose prompts (one per look: 1 White T-Shirt, Blue Jeans, Brown Suede Jacket, White Sneakers; 2 Black T-Shirt, Black Jeans, Black Puffer Jacket, Black Sneakers; 3 White Polo T-Shirt, Beige Chinos, Olive Shacket, White Sneakers; 4 White T-Shirt, Blue Jeans, Charcoal Overcoat, Beige Muffler, Brown Boots; 5 Cream Sweatshirt, Beige Straight Jeans, White Sneakers, Brown Watch) — each prompt must reuse the same character wording.

## Output

```json
{
  "draft": true,
  "status_note": "DRAFT for human approval — nothing generated, sent or published. Image tool not invoked this turn; all assets prompt_ready.",
  "shared": {
    "cast": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face — no eyes, no nose, no mouth — identical character across all shots, not a real person",
    "style_cream": "9:16 vertical, 1080x1920, editorial studio photograph, flat warm cream seamless background (#F5EFE1), soft even diffused light, subtle floor shadow, photoreal fabric texture, crisp clean edges, full body head-to-toe, AI concept visual",
    "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin"
  },
  "consistency_sheet": {
    "character_description": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face (no eyes, no nose, no mouth), warm medium-brown skin tone, ~5'10" proportions [ESTIMATE for render consistency only], identical character in every shot of the reel, not a real person",
    "palette": "Winter warm-neutral palette: cream #F5EFE1 base, white, beige, brown suede/tan, olive, charcoal, black; accents of light blue denim; no neon, no logos",
    "background": "ONE background for whole reel: flat warm cream seamless (#F5EFE1), soft even diffused light, subtle floor shadow, generous empty space top centre for title overlay"
  },
  "assets": [
    {
      "shot_id": "L1-pose",
      "look_index": 1,
      "kind": "model_pose",
      "prompt": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face — no eyes, no nose, no mouth — identical character, not a real person; wearing plain white t-shirt, blue jeans, brown suede jacket open, white sneakers; standing relaxed, one hand in pocket; 9:16 vertical, 1080x1920, editorial studio photograph, flat warm cream seamless background #F5EFE1, soft diffused light, subtle floor shadow, photoreal fabric texture, full body, AI concept visual",
      "status": "prompt_ready",
      "notes": "Overlay (editor): 'Winter Look 1' upper-middle; bottom 25% clear"
    },
    {
      "shot_id": "L2-pose",
      "look_index": 2,
      "kind": "model_pose",
      "prompt": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face — no eyes, no nose, no mouth — identical character, not a real person; wearing black t-shirt, black jeans, black puffer jacket zipped, black sneakers; confident stance, arms relaxed; 9:16 vertical, 1080x1920, editorial studio photograph, flat warm cream seamless background #F5EFE1, soft diffused light, subtle floor shadow, photoreal fabric texture, full body, AI concept visual",
      "status": "prompt_ready",
      "notes": "Overlay: 'Winter Look 2' upper-middle"
    },
    {
      "shot_id": "L3-pose",
      "look_index": 3,
      "kind": "model_pose",
      "prompt": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face — no eyes, no nose, no mouth — identical character, not a real person; wearing white polo t-shirt, beige chinos, olive shacket open, white sneakers; walking pose mid-step; 9:16 vertical, 1080x1920, editorial studio photograph, flat warm cream seamless background #F5EFE1, soft diffused light, subtle floor shadow, photoreal fabric texture, full body, AI concept visual",
      "status": "prompt_ready",
      "notes": "Overlay: 'Winter Look 3' upper-middle"
    },
    {
      "shot_id": "L4-pose",
      "look_index": 4,
      "kind": "model_pose",
      "prompt": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face — no eyes, no nose, no mouth — identical character, not a real person; wearing white t-shirt, blue jeans, charcoal overcoat, beige muffler, brown boots; hands adjusting muffler; 9:16 vertical, 1080x1920, editorial studio photograph, flat warm cream seamless background #F5EFE1, soft diffused light, subtle floor shadow, photoreal fabric texture, full body, AI concept visual",
      "status": "prompt_ready",
      "notes": "Overlay: 'Winter Look 4' upper-middle"
    },
    {
      "shot_id": "L5-pose",
      "look_index": 5,
      "kind": "model_pose",
      "prompt": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face — no eyes, no nose, no mouth — identical character, not a real person; wearing cream sweatshirt, beige straight jeans, white sneakers, brown wristwatch; casual lean, thumbs in pocket; 9:16 vertical, 1080x1920, editorial studio photograph, flat warm cream seamless background #F5EFE1, soft diffused light, subtle floor shadow, photoreal fabric texture, full body, AI concept visual",
      "status": "prompt_ready",
      "notes": "Overlay: 'Winter Look 5' upper-middle"
    }
  ],
  "shot_order": ["L1-pose", "L2-pose", "L3-pose", "L4-pose", "L5-pose"],
  "compliance_flags": [
    "Every AI reel: 'AI concept visuals' on-screen >= 1/3 runtime, in caption, plus platform AI-content label",
    "No brand names or prices inside AI images; budget swaps as separate text cards with Truth rows — prices UNKNOWN until verified by owner",
    "No fake try-on claims; concept styling only"
  ]
}
```
