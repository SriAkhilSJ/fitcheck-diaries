# alp-05 - AI Lookbook Producer - Rule-list reel prompts (short height) with ✗/✓ frames

- model: z-ai/glm-5.3-flash | tokens: 3496 | latency: 5.11s | finish: stop
- error: none

## Input

Asset pack for a faceless rule-list reel: 'Short height? Dress smarter and look taller' with 4 rules: ankle-length pants; straight-fit jeans; vertical-stripe shirts; avoid bulky shoes (flat sneakers/loafers). Frames show ✗ vs ✓ comparisons. Produce the shot prompts + overlay notes.

## Output

```json
{
  "draft_status": "DRAFT for human approval — nothing generated, published or verified",
  "reel": "Short height? Dress smarter and look taller — 4 rules",
  "format": "rule-list",
  "background_family": "textured off-white paper",
  "shared": {
    "cast": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face — no eyes, no nose, no mouth — not a real person, identical character across all shots",
    "style": "9:16 vertical, 1080x1920, editorial studio photograph, textured off-white paper backdrop, soft even diffused light, subtle floor shadow, photoreal fabric texture, full body head to shoes, generous empty space top centre, AI concept visual",
    "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin",
    "consistency_sheet": {
      "character_description": "mid-20s Indian male, slim-athletic, wavy black hair, blank featureless face",
      "palette": "neutral base (white/black/grey) + light blue denim; rule-specific garments per shot",
      "background": "textured off-white paper, one background for entire reel"
    }
  },
  "assets": [
    {"shot_id":"S01","look_index":0,"kind":"presenter_hook","prompt":"Shared cast + style. Same character in white shirt and black trousers, leaning over a black hard case with a glowing question mark, palms-up open gesture, full body.","status":"prompt_ready","notes":"Hook frame. Overlay: 'Short? Dress taller' upper-middle. AI-concept label starts here."},
    {"shot_id":"S02","look_index":0,"kind":"title_card","prompt":"Shared style only, no character. Textured off-white paper backdrop with soft shadow, clean empty centre space.","status":"prompt_ready","notes":"Editor overlays title text: '4 rules to look taller'. No baked text."},
    {"shot_id":"S03","look_index":1,"kind":"model_pose","prompt":"Shared cast + style. Same character in long baggy trousers pooling over shoes, ankles hidden, standing straight, full body head to shoes.","status":"prompt_ready","notes":"Rule 1 ✗. Overlay: '✗ Pants cover ankles' upper-middle."},
    {"shot_id":"S04","look_index":1,"kind":"model_pose","prompt":"Shared cast + style. Same character in crisp ankle-length tapered trousers showing socks and shoes clearly, standing straight, full body head to shoes.","status":"prompt_ready","notes":"Rule 1 ✓. Overlay: '✓ Ankle-length pants' upper-middle. Side-by-side pair with S03."},
    {"shot_id":"S05","look_index":2,"kind":"model_pose","prompt":"Shared cast + style. Same character in baggy skinny-taper jeans stacked at ankles, standing straight, full body head to shoes.","status":"prompt_ready","notes":"Rule 2 ✗. Overlay: '✗ Baggy stacked jeans'."},
    {"shot_id":"S06","look_index":2,"kind":"model_pose","prompt":"Shared cast + style. Same character in straight-fit light blue jeans, clean straight leg line, standing straight, full body head to shoes.","status":"prompt_ready","notes":"Rule 2 ✓. Overlay: '✓ Straight-fit jeans'."},
    {"shot_id":"S07","look_index":3,"kind":"model_pose","prompt":"Shared cast + style. Same character in plain dark shirt, hands relaxed, standing straight, full body.","status":"prompt_ready","notes":"Rule 3 ✗. Overlay: '✗ Plain wide shirts'."},
    {"shot_id":"S08","look_index":3,"kind":"model_pose","prompt":"Shared cast + style. Same character in vertical-striped shirt (thin generic stripes), standing straight, full body.","status":"prompt_ready","notes":"Rule 3 ✓. Overlay: '✓ Vertical stripes'. Regenerate if stripes render wavy or as text."},
    {"shot_id":"S09","look_index":4,"kind":"model_pose","prompt":"Shared cast + style. Same character in straight-fit outfit wearing chunky bulky high-sole sneakers, full body head to shoes, shoes clearly visible.","status":"prompt_ready","notes":"Rule 4 ✗. Overlay: '✗ Bulky sneakers'. Check shoe visibility; regenerate if cropped."},
    {"shot_id":"S10","look_index":4,"kind":"model_pose","prompt":"Shared cast + style. Same character in same outfit wearing flat minimal white sneakers, full body head to shoes, shoes clearly visible.","status":"prompt_ready","notes":"Rule 4 ✓. Overlay: '✓ Flat sneakers / loafers'."},
    {"shot_id":"S11","look_index":0,"kind":"end_card","prompt":"Shared cast + style. Same character in white shirt and black trousers, thumbs-up gesture, full body, clean empty top space.","status":"prompt_ready","notes":"Overlay: 'Save for later'. AI-concept label must cover >=1/3 runtime total."}
  ],
  "shot_order": ["S01","S02","S03","S04","S05","S06","S07","S08","S09","S10","S11"],
  "compliance_flags": [
    "No verified height/claim facts stated — style tips are generic [HYPOTHESIS] styling advice; no body-transformation promises in overlays",
    "Every prompt forbids text/logos/price tags; overlays added by editor only",
    "Caption + platform AI-content label + on-screen 'AI concept visuals' >= 1/3 runtime required before publish"
  ],
  "handoff": "Owner approves -> media_generation gate -> editor_copilot assembles"
}
```
