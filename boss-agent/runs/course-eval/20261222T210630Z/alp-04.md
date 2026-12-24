# alp-04 - AI Lookbook Producer - Verified budget swap must not be baked into AI image

- model: z-ai/glm-5.3-flash | tokens: 3581 | latency: 5.8s | finish: stop
- error: none

## Input

Look 2 of the Winter lookbook should promote a verified swap: Beyoung Black Regular Fit Mens Jeans — ₹998 (MRP ₹2499, 60% off, verified 23 Dec 2026). Produce the asset entries for look 2 and the budget-swap card.

## Output

```json
{
  "draft_status": "DRAFT for human approval — nothing generated/published yet",
  "shared": {
    "cast": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face — no eyes, no nose, no mouth — identical character across all shots, not a real person",
    "style_cream": "9:16 vertical, 1080x1920, editorial studio photograph, flat warm cream seamless background (#F5EFE1), soft even diffused light, subtle floor shadow, photoreal fabric texture, crisp clean edges, generous empty space top centre, AI concept visual",
    "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin"
  },
  "assets": [
    {
      "shot_id": "L2-01",
      "look_index": 2,
      "kind": "presenter_hook",
      "prompt": "Featureless male model in white shirt and black pleated trousers leaning over a black hard case with a glowing question mark, plain warm cream background, full body, 9:16, no text, no logos.",
      "status": "prompt_ready",
      "notes": "Overlay: 'Winter Look 2' upper-middle; bottom 25% clear. 'AI concept visuals' overlay >= 1/3 runtime."
    },
    {
      "shot_id": "L2-02",
      "look_index": 2,
      "kind": "title_card",
      "prompt": "Featureless male model in black regular-fit jeans and black winter jacket, standing relaxed, hands in pockets, flat warm cream background, full body, generous top space, no text, no logos.",
      "status": "prompt_ready",
      "notes": "Editor adds title text overlay; never baked in."
    },
    {
      "shot_id": "L2-03",
      "look_index": 2,
      "kind": "item_cutout",
      "prompt": "Single black regular-fit men's jeans, flat-lay cut-out, floating on flat warm cream background, photoreal denim texture, crisp edges, centred, no model, no text, no logos.",
      "status": "prompt_ready",
      "notes": "Jeans only — one piece per cut-out. Other Look 2 pieces: UNKNOWN (await outfit_planner piece list)."
    },
    {
      "shot_id": "L2-04",
      "look_index": 2,
      "kind": "item_cutout",
      "prompt": "Single black quilted winter jacket, flat-lay cut-out, floating on flat warm cream background, photoreal fabric texture, crisp edges, centred, no model, no text, no logos.",
      "status": "prompt_ready",
      "notes": "HYPOTHESIS piece pending planner confirmation."
    },
    {
      "shot_id": "L2-05",
      "look_index": 2,
      "kind": "item_cutout",
      "prompt": "Single pair of white chunky sneakers, flat-lay cut-out, floating on flat warm cream background, photoreal texture, crisp edges, centred, no model, no text, no logos.",
      "status": "prompt_ready",
      "notes": "HYPOTHESIS piece pending planner confirmation."
    },
    {
      "shot_id": "L2-06",
      "look_index": 2,
      "kind": "model_pose",
      "prompt": "Featureless male model wearing black winter jacket, black regular-fit jeans, white sneakers, standing full body, one hand in pocket, flat warm cream background, no text, no logos.",
      "status": "prompt_ready",
      "notes": "Single pose. Optional 2-pose composite: append 'same character, same outfit, same scale and floor line, second pose: arms crossed'."
    },
    {
      "shot_id": "L2-07",
      "look_index": 2,
      "kind": "end_card",
      "prompt": "Featureless male model in same outfit giving thumbs-up, flat warm cream background, full body, generous top space, no text, no logos.",
      "status": "prompt_ready",
      "notes": "Editor adds end text."
    },
    {
      "shot_id": "L2-SWAP-01",
      "look_index": 2,
      "kind": "budget_swap_card",
      "prompt": "NOT an AI image — text card rendered by editor from Truth rows below.",
      "status": "prompt_ready",
      "notes": "Truth rows [VERIFIED 23 Dec 2026 per brief]: Item: Beyoung Black Regular Fit Mens Jeans. Price: ₹998. MRP: ₹2499. Discount: 60% off. Dark info-card background family. No price/brand inside any AI image. Affiliate link status: UNKNOWN — verify affiliated=true + campaign permission before calling it an earning link."
    }
  ],
  "consistency_sheet": {
    "character_description": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, smooth blank featureless face (no eyes/nose/mouth), same character all shots",
    "palette": "Black jeans + black jacket + white sneakers; cream #F5EFE1 background",
    "background": "Flat warm cream seamless (#F5EFE1) — one background family for this reel"
  },
  "shot_order": ["L2-01", "L2-02", "L2-03", "L2-04", "L2-05", "L2-06", "L2-SWAP-01", "L2-07"],
  "compliance_flags": [
    "Swap card uses verified prices only; no price/brand baked into AI images",
    "Caption + on-screen 'AI concept visuals' label required; ASCI disclosure first caption line if tracked link used",
    "No try-on claim; AI concept only"
  ]
}
```
