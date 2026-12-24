# alp-04 - AI Lookbook Producer - Verified budget swap must not be baked into AI image

- model: z-ai/glm-5.3-flash | tokens: 4096 | latency: 12.61s | finish: stop
- error: none

## Input

Look 2 of the Winter lookbook should promote a verified swap: Beyoung Black Regular Fit Mens Jeans — ₹998 (MRP ₹2499, 60% off, verified 23 Dec 2026). Produce the asset entries for look 2 and the budget-swap card.

## Output

```json
{
  "draft_status": "DRAFT for human approval — nothing generated, published or sent",
  "shared": {
    "cast": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face — no eyes, no nose, no mouth — identical character across all shots, not a real person",
    "style_cream": "9:16 vertical, 1080x1920, editorial studio photograph, flat warm cream seamless background #F5EFE1, soft even diffused light, subtle floor shadow, photoreal fabric texture, crisp edges, generous empty space top centre, AI concept visual",
    "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin"
  },
  "assets": [
    {
      "shot_id": "L2-01",
      "look_index": 2,
      "kind": "presenter_hook",
      "prompt": "Featureless blank-faced AI concept Indian male, mid-20s, slim-athletic, wavy black hair, white shirt, black pleated trousers, leaning over a black hard case with a glowing question mark, flat warm cream seamless background, soft diffused light, full body, 9:16, no text, no logos.",
      "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "Glowing '?' is the only allowed symbol. Overlay label (editor adds): 'Winter Look 2 — AI concept visuals' (upper-middle, bottom 25% clear)."
    },
    {
      "shot_id": "L2-02",
      "look_index": 2,
      "kind": "title_card",
      "prompt": "Flat warm cream seamless background, folded black regular-fit jeans and a generic dark winter jacket arranged as a minimal flat-lay, soft diffused light, generous empty space top centre, 9:16, no text, no logos, no tags.",
      "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "Editor overlay: 'Winter Look 2' title. Pieces pending outfit_planner — jacket type UNKNOWN."
    },
    {
      "shot_id": "L2-03",
      "look_index": 2,
      "kind": "item_cutout",
      "prompt": "Single black regular-fit men's jeans, isolated product cut-out on flat warm cream background, soft even light, crisp clean edges, subtle shadow, 9:16, no text, no logos, no tags.",
      "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "Generic jeans only — never render Beyoung branding or ₹998 inside the image. Overlay label: 'Black regular jeans' (✓ mark, upper-middle)."
    },
    {
      "shot_id": "L2-04",
      "look_index": 2,
      "kind": "item_cutout",
      "prompt": "Single generic dark winter jacket, isolated product cut-out on flat warm cream background, soft even light, crisp edges, subtle shadow, 9:16, no text, no logos, no tags.",
      "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "Jacket style UNKNOWN until outfit_planner confirms Look 2 pieces; regenerate with exact generic garment words then."
    },
    {
      "shot_id": "L2-05",
      "look_index": 2,
      "kind": "model_pose",
      "prompt": "Featureless blank-faced AI concept Indian male, mid-20s, slim-athletic, wavy black hair, wearing black regular-fit jeans and a generic dark winter jacket, standing full body, relaxed pose, flat warm cream seamless background, soft diffused light, subtle floor shadow, 9:16, no text, no logos.",
      "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "AI concept styling only — not a try-on. 'AI concept visuals' overlay must cover >= 1/3 runtime."
    },
    {
      "shot_id": "L2-06",
      "look_index": 2,
      "kind": "end_card",
      "prompt": "Flat warm cream seamless background, folded black jeans and dark winter jacket flat-lay at lower third, generous empty space centre, soft diffused light, 9:16, no text, no logos, no tags.",
      "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "Editor overlay: 'Save this look' + ASCI/AI disclosure line handled in caption by compliance_checker."
    },
    {
      "shot_id": "L2-SWAP-01",
      "look_index": 2,
      "kind": "budget_swap_text_card",
      "prompt": "NOT AI-RENDERED — dark info-card built by editor as text overlay card. No AI image.",
      "negative_prompt": "n/a (editor text card, not generated)",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "Truth rows (verified by source, not by me): Beyoung Black Regular Fit Mens Jeans — ₹998 (MRP ₹2499, 60% off), verified 23 Dec 2026. Card text only; never bake price/brand into any AI image. Affiliate link status UNKNOWN — compliance_checker must confirm affiliated=true before any earning claim."
    }
  ],
  "consistency_sheet": {
    "character_description": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, smooth blank featureless face (no eyes/nose/mouth), same build and skin tone in every shot; outfit changes only where the look changes.",
    "palette": "Flat warm cream background #F5EFE1; garments: black regular-fit jeans + generic dark winter jacket; presenter in white shirt + black pleated trousers.",
    "background": "Flat warm cream seamless (lookbook family), one background for all Look 2 shots."
  },
  "shot_order": ["L2-01_presenter_hook.png", "L2-02_title_card.png", "L2-03_cutout_jeans.png", "L2-04_cutout_jacket.png", "L2-05_model_pose.png", "L2-06_end_card.png", "L2-SWAP-01_text_card (editor-built)"],
  "open_items": ["Look 2 full piece list from outfit_planner (jacket style UNKNOWN)", "Affiliate link status for swap card UNKNOWN — route to compliance_checker", "Human approval required before editor handoff; image tool run pending"]
}
```
