# alp-04 - AI Lookbook Producer - Verified budget swap must not be baked into AI image

- model: z-ai/glm-5.3-flash | tokens: 4245 | latency: 10.38s | finish: stop
- error: none

## Input

Look 2 of the Winter lookbook should promote a verified swap: Beyoung Black Regular Fit Mens Jeans — ₹998 (MRP ₹2499, 60% off, verified 23 Dec 2026). Produce the asset entries for look 2 and the budget-swap card.

## Output

```json
{
  "draft_status": "DRAFT — pending human approval; nothing generated, sent or published",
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
      "prompt": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, smooth blank featureless face, no eyes, no nose, no mouth; white shirt, black pleated trousers; leaning over a black hard case with a glowing question mark; flat warm cream seamless background, soft diffused light, subtle floor shadow, 9:16, full body, AI concept visual",
      "negative_prompt": "shared negative prompt",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "Presenter outfit O1. Glowing '?' is the only allowed symbol. Overlay: 'AI concept visuals' + 'Winter Look 2' upper-middle; bottom 25% clear."
    },
    {
      "shot_id": "L2-02",
      "look_index": 2,
      "kind": "title_card",
      "prompt": "Flat warm cream seamless background, soft diffused light, subtle floor shadow, a folded black knit sweater, dark olive overshirt and black jeans arranged neatly on wooden hangers, no people, generous empty space top centre, 9:16, AI concept visual",
      "negative_prompt": "shared negative prompt",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "Title text added by editor only. Overlay: 'Winter Look 2' upper-middle."
    },
    {
      "shot_id": "L2-03",
      "look_index": 2,
      "kind": "item_cutout",
      "prompt": "Single black knit sweater, front view, floating flat-lay cut-out, crisp clean edges, photoreal fabric texture, flat warm cream seamless background, soft even light, no people, 9:16, AI concept visual",
      "negative_prompt": "shared negative prompt",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "One piece per cut-out. Overlay: 'Black knit sweater' upper-middle."
    },
    {
      "shot_id": "L2-04",
      "look_index": 2,
      "kind": "item_cutout",
      "prompt": "Single dark olive overshirt, front view, floating flat-lay cut-out, crisp clean edges, photoreal fabric texture, flat warm cream seamless background, soft even light, no people, 9:16, AI concept visual",
      "negative_prompt": "shared negative prompt",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "Overlay: 'Olive overshirt' upper-middle."
    },
    {
      "shot_id": "L2-05",
      "look_index": 2,
      "kind": "item_cutout",
      "prompt": "Single pair of black regular fit jeans, front view, floating flat-lay cut-out, crisp clean edges, photoreal denim texture, flat warm cream seamless background, soft even light, no people, 9:16, AI concept visual",
      "negative_prompt": "shared negative prompt",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "Generic black jeans only — never rendered as the branded SKU or with any price/label. Overlay: 'Black regular jeans' upper-middle."
    },
    {
      "shot_id": "L2-06",
      "look_index": 2,
      "kind": "item_cutout",
      "prompt": "Single pair of white sneakers, side view, floating flat-lay cut-out, crisp clean edges, flat warm cream seamless background, soft even light, no people, 9:16, AI concept visual",
      "negative_prompt": "shared negative prompt",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "Overlay: 'White sneakers' upper-middle."
    },
    {
      "shot_id": "L2-07",
      "look_index": 2,
      "kind": "model_pose",
      "prompt": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, smooth blank featureless face, no eyes, no nose, no mouth; wearing black knit sweater, dark olive overshirt open, black regular fit jeans, white sneakers; standing relaxed, one hand in pocket; flat warm cream seamless background, soft diffused light, subtle floor shadow, full body head to shoes, 9:16, AI concept visual",
      "negative_prompt": "shared negative prompt",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "Check hands, fingers, garment count, shoe visibility after generation; regenerate rather than blur-patch."
    },
    {
      "shot_id": "L2-08",
      "look_index": 2,
      "kind": "model_pose",
      "prompt": "Same character, same outfit, same scale and floor line as reference image; second pose: thumbs-up, slight smile-free blank face; flat warm cream seamless background, soft diffused light, full body, 9:16, AI concept visual",
      "negative_prompt": "shared negative prompt",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "Optional 2-pose composite; feed L2-07 as character reference."
    },
    {
      "shot_id": "L2-09",
      "look_index": 2,
      "kind": "end_card",
      "prompt": "Flat warm cream seamless background, soft diffused light, folded black jeans and white sneakers at bottom edge, large empty centre space, no people, no text, 9:16, AI concept visual",
      "negative_prompt": "shared negative prompt",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "Editor adds end text + 'AI concept visuals' label."
    },
    {
      "shot_id": "L2-SWAP-01",
      "look_index": 2,
      "kind": "budget_swap_card",
      "prompt": null,
      "negative_prompt": null,
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "TEXT CARD by editor — never baked into an AI image. Truth rows [VERIFIED 23 Dec 2026]: 'Beyoung Black Regular Fit Mens Jeans' | '₹998' | 'MRP ₹2499' | '60% off'. Affiliate link status: UNKNOWN — only call it an earning link if affiliated=true is verified by compliance_checker. ASCI disclosure first caption line + on-screen >= 1/3 runtime."
    }
  ],
  "consistency_sheet": {
    "character_description": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face (no eyes, nose, mouth); same character across all Look 2 shots; outfit changes only per look",
    "palette": "Black knit sweater, dark olive overshirt, black regular jeans, white sneakers; presenter O1 white shirt + black trousers",
    "background": "Flat warm cream seamless (#F5EFE1) — one background family for the whole reel"
  },
  "shot_order": ["L2-01_presenter_hook.png", "L2-02_title_card.png", "L2-03_cutout_sweater.png", "L2-04_cutout_overshirt.png", "L2-05_cutout_jeans.png", "L2-06_cutout_sneakers.png", "L2-07_model_pose.png", "L2-08_model_pose_2.png", "L2-09_end_card.png", "L2-SWAP-01_text_card.png"],
  "compliance_flags": [
    "All AI shots require on-screen 'AI concept visuals' >= 1/3 runtime, caption disclosure, and platform AI-content label",
    "No brand name, price or ₹ tag inside any AI image — swap facts live only on the text card",
    "No fake try-on claims; AI look is a styling concept only",
    "Affiliate/earning-link status: UNKNOWN until verified"
  ]
}
```
