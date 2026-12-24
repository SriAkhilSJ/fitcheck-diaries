# alp-05 - AI Lookbook Producer - Rule-list reel prompts (short height) with ✗/✓ frames

- model: z-ai/glm-5.3-flash | tokens: 3950 | latency: 13.25s | finish: stop
- error: none

## Input

Asset pack for a faceless rule-list reel: 'Short height? Dress smarter and look taller' with 4 rules: ankle-length pants; straight-fit jeans; vertical-stripe shirts; avoid bulky shoes (flat sneakers/loafers). Frames show ✗ vs ✓ comparisons. Produce the shot prompts + overlay notes.

## Output

```json
{
  "draft_status": "DRAFT for human approval — nothing generated, published or sent",
  "reel": "Short height? Dress smarter and look taller — 4 rules, ✗ vs ✓ comparisons",
  "shared": {
    "cast": "AI concept Indian male, mid-20s, slim-athletic build, 5'6\"-looking proportions, wavy black hair, completely smooth blank featureless face — no eyes, no nose, no mouth — identical character across all shots, not a real person",
    "style": "9:16 vertical, 1080x1920, editorial studio photograph, flat warm cream seamless background (#F5EFE1), soft even diffused light, subtle floor shadow, photoreal fabric texture, crisp clean edges, generous empty space top centre for overlay, AI concept visual",
    "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin",
    "consistency_sheet": {
      "character_description": "Same AI concept male in every shot: slim-athletic, wavy black hair, blank featureless face, light skin tone",
      "palette": "cream background #F5EFE1; garments in neutral tones (white, black, grey, navy, light blue denim); ✗ looks slightly ill-fitting, ✓ looks well-fitted",
      "background": "flat warm cream seamless (rule-list format)"
    }
  },
  "assets": [
    {
      "shot_id": "S01",
      "look_index": 0,
      "kind": "presenter_hook",
      "prompt": "Shared cast + style. Presenter in white shirt and black pleated trousers leaning over a black hard case with a glowing question mark, open palm gesture, full body.",
      "negative_prompt": "shared negative (single exception: glowing '?' symbol allowed)",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "Overlay: 'Short height? Dress smarter' upper-middle. AI-concept label on-screen."
    },
    {
      "shot_id": "S02",
      "look_index": 0,
      "kind": "title_card",
      "prompt": "Shared style, no character. Flat cream background with soft floor shadow and one folded pair of dark trousers centre-low, large empty space above.",
      "negative_prompt": "shared negative",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "Overlay title: 'Look Taller: 4 Rules' upper-middle."
    },
    {
      "shot_id": "R1X",
      "look_index": 1,
      "kind": "model_pose",
      "prompt": "Shared cast + style. Full body, baggy pooled trousers bunching over sneakers, oversized long top, slouched stance.",
      "negative_prompt": "shared negative",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "Overlay: '✗ Pooled pants' upper-middle."
    },
    {
      "shot_id": "R1V",
      "look_index": 1,
      "kind": "model_pose",
      "prompt": "Shared cast + style. Full body, same trousers ankle-length showing a sliver of sock, fitted top, upright stance.",
      "negative_prompt": "shared negative",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "Overlay: '✓ Ankle-length' upper-middle."
    },
    {
      "shot_id": "R2X",
      "look_index": 2,
      "kind": "model_pose",
      "prompt": "Shared cast + style. Full body, baggy skinny-cuffed light blue jeans, heavy stacking at ankle, slouched stance.",
      "negative_prompt": "shared negative",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "Overlay: '✗ Baggy jeans' upper-middle."
    },
    {
      "shot_id": "R2V",
      "look_index": 2,
      "kind": "model_pose",
      "prompt": "Shared cast + style. Full body, straight-fit light blue jeans, clean straight leg line, upright stance.",
      "negative_prompt": "shared negative",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "Overlay: '✓ Straight-fit' upper-middle."
    },
    {
      "shot_id": "R3X",
      "look_index": 3,
      "kind": "model_pose",
      "prompt": "Shared cast + style. Full body, large horizontal-blocked wide-stripe shirt, boxy oversized fit.",
      "negative_prompt": "shared negative",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "Overlay: '✗ Wide stripes' upper-middle."
    },
    {
      "shot_id": "R3V",
      "look_index": 3,
      "kind": "model_pose",
      "prompt": "Shared cast + style. Full body, slim-fit white shirt with fine vertical pinstripes, tucked, upright stance.",
      "negative_prompt": "shared negative",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "Overlay: '✓ Vertical stripes' upper-middle."
    },
    {
      "shot_id": "R4X",
      "look_index": 4,
      "kind": "model_pose",
      "prompt": "Shared cast + style. Full body, straight-fit jeans with chunky bulky high-top sneakers, heavy soles.",
      "negative_prompt": "shared negative",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "Overlay: '✗ Bulky shoes' upper-middle."
    },
    {
      "shot_id": "R4V",
      "look_index": 4,
      "kind": "model_pose",
      "prompt": "Shared cast + style. Full body, same straight-fit jeans with slim flat white sneakers, low profile.",
      "negative_prompt": "shared negative",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "Overlay: '✓ Flat sneakers' upper-middle."
    },
    {
      "shot_id": "S03",
      "look_index": 0,
      "kind": "end_card",
      "prompt": "Shared cast + style. Presenter in white shirt and black trousers, thumbs-up gesture, full body, generous space above.",
      "negative_prompt": "shared negative",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "Overlay: 'Save these 4 rules' upper-middle. AI-concept label + caption disclosure."
    }
  ],
  "shot_order": ["S01","S02","R1X","R1V","R2X","R2V","R3X","R3V","R4X","R4V","S03"],
  "overlay_rules": "All labels <= 6 words with ✓/✗ mark, upper-middle safe zone, bottom 25% clear, readable at 360 px, max 2 overlay styles per beat; ✗/✓ marks added by editor, never baked into images.",
  "compliance_flags": [
    "No height/body transformation promised — rules are styling concepts only.",
    "'AI concept visuals' on-screen >= 1/3 runtime + caption disclosure + platform AI label.",
    "No brand names, prices or SKU claims in any image. Budget swaps (if any) = separate Truth-row text cards — UNKNOWN, none supplied."
  ],
  "escalations": "None. Image tool status UNKNOWN — all assets marked prompt_ready pending media_generation gate."
}
```
