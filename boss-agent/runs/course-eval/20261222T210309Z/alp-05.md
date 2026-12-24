# alp-05 - AI Lookbook Producer - Rule-list reel prompts (short height) with ✗/✓ frames

- model: z-ai/glm-5.3-flash | tokens: 3797 | latency: 13.08s | finish: stop
- error: none

## Input

Asset pack for a faceless rule-list reel: 'Short height? Dress smarter and look taller' with 4 rules: ankle-length pants; straight-fit jeans; vertical-stripe shirts; avoid bulky shoes (flat sneakers/loafers). Frames show ✗ vs ✓ comparisons. Produce the shot prompts + overlay notes.

## Output

```json
{
  "draft_status": "DRAFT for human approval — nothing generated, published or verified by this agent",
  "ai_label_note": "Every shot carries editor overlay 'AI concept visuals' on-screen >= 1/3 runtime; caption line + platform AI-content label required before publish.",
  "shared": {
    "cast": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face, no eyes, no nose, no mouth, not a real person, identical character across all shots",
    "style": "9:16 vertical, 1080x1920, editorial studio photograph, flat warm cream seamless background #F5EFE1, soft even diffused light, subtle floor shadow, photoreal fabric texture, crisp edges, generous empty space top centre for overlay, AI concept visual",
    "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin",
    "consistency_sheet": {
      "character_description": "Indian male, mid-20s, slim-athletic, wavy black hair, blank featureless face, light-warm skin tone",
      "palette": "cream #F5EFE1 background; garments in white, black, indigo, soft grey",
      "background": "flat warm cream seamless (rule-list format)"
    }
  },
  "assets": [
    {
      "shot_id": "S01_hook",
      "look_index": 0,
      "kind": "presenter_hook",
      "prompt": "Shared cast + style. Same character in white shirt and black trousers leaning over a black hard case with a glowing question mark symbol, full body, hands visible, 9:16.",
      "status": "prompt_ready",
      "notes": "Overlay: 'Short height? Dress smarter' (upper-middle, safe zone). '?' symbol is the only allowed graphic."
    },
    {
      "shot_id": "S02_title",
      "look_index": 0,
      "kind": "title_card",
      "prompt": "Shared cast + style. Same character standing straight, arms relaxed, wearing white shirt and black trousers, full body centred, large empty space above head, 9:16.",
      "status": "prompt_ready",
      "notes": "Editor adds title text overlay; never baked into image."
    },
    {
      "shot_id": "S03_rule1_x",
      "look_index": 1,
      "kind": "model_pose",
      "prompt": "Shared cast + style. Same character in long baggy trousers pooling over black sneakers, ankles fully covered, full body head to shoes visible, 9:16.",
      "status": "prompt_ready",
      "notes": "Overlay: ✗ 'Pants swallow ankles' (upper-middle). Bottom 25% clear."
    },
    {
      "shot_id": "S04_rule1_ok",
      "look_index": 1,
      "kind": "model_pose",
      "prompt": "Shared cast + style. Same character, same outfit, trousers ending exactly at ankle bone, black sneakers fully visible, full body, 9:16.",
      "status": "prompt_ready",
      "notes": "Overlay: ✓ 'Ankle-length pants'. Same scale and floor line as S03."
    },
    {
      "shot_id": "S05_rule2_x",
      "look_index": 2,
      "kind": "model_pose",
      "prompt": "Shared cast + style. Same character in heavily stacked loose jeans bunched at shoes, white tee, full body, 9:16.",
      "status": "prompt_ready",
      "notes": "Overlay: ✗ 'Stacked baggy jeans'."
    },
    {
      "shot_id": "S06_rule2_ok",
      "look_index": 2,
      "kind": "model_pose",
      "prompt": "Shared cast + style. Same character in clean straight-fit indigo jeans, hem at ankle, white sneakers visible, white tee, full body, 9:16.",
      "status": "prompt_ready",
      "notes": "Overlay: ✓ 'Straight-fit jeans'. Generic garment words only; no SKU claim."
    },
    {
      "shot_id": "S07_rule3_x",
      "look_index": 3,
      "kind": "model_pose",
      "prompt": "Shared cast + style. Same character in plain wide horizontal-blocked boxy shirt, black trousers, full body, 9:16.",
      "status": "prompt_ready",
      "notes": "Overlay: ✗ 'Wide horizontal blocks'."
    },
    {
      "shot_id": "S08_rule3_ok",
      "look_index": 3,
      "kind": "model_pose",
      "prompt": "Shared cast + style. Same character in slim vertical fine-striped shirt, black trousers, full body, 9:16.",
      "status": "prompt_ready",
      "notes": "Overlay: ✓ 'Vertical stripes'."
    },
    {
      "shot_id": "S09_rule4_x",
      "look_index": 4,
      "kind": "model_pose",
      "prompt": "Shared cast + style. Same character in white tee, straight jeans, very chunky bulky high-sole sneakers, full body shoes clearly visible, 9:16.",
      "status": "prompt_ready",
      "notes": "Overlay: ✗ 'Bulky chunky shoes'."
    },
    {
      "shot_id": "S10_rule4_ok",
      "look_index": 4,
      "kind": "model_pose",
      "prompt": "Shared cast + style. Same character, same outfit, slim flat white low-top sneakers, full body shoes clearly visible, 9:16.",
      "status": "prompt_ready",
      "notes": "Overlay: ✓ 'Flat sneakers or loafers'."
    },
    {
      "shot_id": "S11_end",
      "look_index": 0,
      "kind": "end_card",
      "prompt": "Shared cast + style. Same character in white shirt and black trousers giving thumbs-up, full body, empty space top centre, 9:16.",
      "status": "prompt_ready",
      "notes": "Editor overlay: 'Follow for more' + 'AI concept visuals' label."
    }
  ],
  "shot_order": ["S01_hook", "S02_title", "S03_rule1_x", "S04_rule1_ok", "S05_rule2_x", "S06_rule2_ok", "S07_rule3_x", "S08_rule3_ok", "S09_rule4_x", "S10_rule4_ok", "S11_end"],
  "compliance_flags": [
    "No height/face/body transformation promised — styling tips only.",
    "No brand names or prices inside AI images; any budget swaps must be separate Truth-row text cards with [VERIFIED] prices — none supplied, so UNKNOWN.",
    "✗/✓ marks and all text added by editor, never baked into images.",
    "AI-content label + caption disclosure required before publish."
  ],
  "escalations": []
}
```
