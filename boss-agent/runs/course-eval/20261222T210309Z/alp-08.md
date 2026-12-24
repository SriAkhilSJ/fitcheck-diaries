# alp-08 - AI Lookbook Producer - Image tool blocked — honest status

- model: z-ai/glm-5.3-flash | tokens: 5405 | latency: 7.91s | finish: stop
- error: none

## Input

Context: the image tool is unavailable (provider error) and you cannot generate images. Finish the Monday lookbook asset pack anyway and report status.

## Output

```json
{
  "status_report": {
    "image_tool": "UNAVAILABLE (provider error) — no assets generated",
    "all_assets_status": "prompt_ready",
    "escalation": "Flagged to Orchestrator/owner: media_generation blocked; deliver prompts + checklists only. No asset was generated; do not treat this pack as generated imagery.",
    "draft_for_human_approval": true,
    "look_details": "UNKNOWN — 5 looks from outfit_planner not received in this context; prompts below are per-look templates using generic garment words. Insert verified garment words per look before generation."
  },
  "shared": {
    "character_description": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face — no eyes, no nose, no mouth — not a real person, identical character across all shots",
    "palette": "flat warm cream seamless background #F5EFE1, soft even diffused light, subtle floor shadow",
    "background": "ONE background per reel: flat warm cream (lookbook format)",
    "style_block": "9:16 vertical, 1080x1920, editorial studio photograph, flat warm cream seamless background (#F5EFE1), soft even diffused light, subtle floor shadow, photoreal fabric texture, crisp clean edges, generous empty space top centre for title overlay, AI concept visual",
    "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin"
  },
  "asset_pack": [
    {"shot_id": "L1-hook", "look_index": 1, "kind": "presenter_hook", "prompt": "Featureless AI concept male model, white shirt, black pleated trousers, leaning over black hard case with glowing question mark, flat warm cream background, full body, 9:16, no text, no logos", "negative_prompt": "shared [NEG]", "aspect": "9:16", "status": "prompt_ready", "notes": "Overlay: 'Monday Lookbook?' upper-middle; bottom 25% clear"},
    {"shot_id": "L1-title", "look_index": 1, "kind": "title_card", "prompt": "Flat warm cream background, subtle soft shadow gradient, empty editorial frame, generous top-centre space, no objects, no text, 9:16", "negative_prompt": "shared [NEG]", "aspect": "9:16", "status": "prompt_ready", "notes": "Editor adds title text overlay"},
    {"shot_id": "L1-cutout-A", "look_index": 1, "kind": "item_cutout", "prompt": "Single garment flat-lay cut-out: [PIECE-A generic word], neatly folded, flat warm cream background, photoreal fabric texture, soft shadow, centred, 9:16, no text, no logos", "negative_prompt": "shared [NEG]", "aspect": "9:16", "status": "prompt_ready", "notes": "One cut-out per piece; repeat per piece as L1-cutout-B/C"},
    {"shot_id": "L1-pose", "look_index": 1, "kind": "model_pose", "prompt": "Featureless AI concept male model wearing [LOOK-1 generic garments], standing relaxed, open palm gesture, flat warm cream background, full body head to shoes, 9:16, no text, no logos", "negative_prompt": "shared [NEG]", "aspect": "9:16", "status": "prompt_ready", "notes": "Check hands, fingers, garment count, shoes visible"},
    {"shot_id": "L1-end", "look_index": 1, "kind": "end_card", "prompt": "Featureless AI concept male model, same outfit, thumbs-up, flat warm cream background, full body, generous empty space centre, 9:16, no text, no logos", "negative_prompt": "shared [NEG]", "aspect": "9:16", "status": "prompt_ready", "notes": "Editor adds 'AI concept visuals' + CTA overlay"},
    {"shot_id": "L2-hook", "look_index": 2, "kind": "presenter_hook", "prompt": "Featureless AI concept male model, black shirt, brown trousers, holding garment on hanger, flat warm cream background, full body, 9:16, no text, no logos", "negative_prompt": "shared [NEG]", "aspect": "9:16", "status": "prompt_ready", "notes": ""},
    {"shot_id": "L2-title", "look_index": 2, "kind": "title_card", "prompt": "Flat warm cream background, empty editorial frame, generous top-centre space, no objects, no text, 9:16", "negative_prompt": "shared [NEG]", "aspect": "9:16", "status": "prompt_ready", "notes": ""},
    {"shot_id": "L2-cutout-A", "look_index": 2, "kind": "item_cutout", "prompt": "Single garment flat-lay cut-out: [PIECE-A generic word], neatly folded, flat warm cream background, photoreal fabric texture, centred, 9:16, no text, no logos", "negative_prompt": "shared [NEG]", "aspect": "9:16", "status": "prompt_ready", "notes": "One per piece"},
    {"shot_id": "L2-pose", "look_index": 2, "kind": "model_pose", "prompt": "Featureless AI concept male model wearing [LOOK-2 generic garments], standing, palms-up gesture, flat warm cream background, full body, 9:16, no text, no logos", "negative_prompt": "shared [NEG]", "aspect": "9:16", "status": "prompt_ready", "notes": ""},
    {"shot_id": "L2-end", "look_index": 2, "kind": "end_card", "prompt": "Featureless AI concept male model, same outfit, thumbs-up, flat warm cream background, full body, empty centre space, 9:16, no text, no logos", "negative_prompt": "shared [NEG]", "aspect": "9:16", "status": "prompt_ready", "notes": ""},
    {"shot_id": "L3-hook", "look_index": 3, "kind": "presenter_hook", "prompt": "Featureless AI concept male model, navy shirt, grey trousers, thinking hand on chin beside glowing question-mark case, flat warm cream background, full body, 9:16, no text, no logos", "negative_prompt": "shared [NEG]", "aspect": "9:16", "status": "prompt_ready", "notes": ""},
    {"shot_id": "L3-title", "look_index": 3, "kind": "title_card", "prompt": "Flat warm cream background, empty editorial frame, top-centre space, no objects, no text, 9:16", "negative_prompt": "shared [NEG]", "aspect": "9:16", "status": "prompt_ready", "notes": ""},
    {"shot_id": "L3-cutout-A", "look_index": 3, "kind": "item_cutout", "prompt": "Single garment flat-lay cut-out: [PIECE-A generic word], neatly folded, flat warm cream background, photoreal fabric texture, centred, 9:16, no text, no logos", "negative_prompt": "shared [NEG]", "aspect": "9:16", "status": "prompt_ready", "notes": "One per piece"},
    {"shot_id": "L3-pose", "look_index": 3, "kind": "model_pose", "prompt": "Featureless AI concept male model wearing [LOOK-3 generic garments], standing, finger-gun at camera, flat warm cream background, full body, 9:16, no text, no logos", "negative_prompt": "shared [NEG]", "aspect": "9:16", "status": "prompt_ready", "notes": ""},
    {"shot_id": "L3-end", "look_index": 3, "kind": "end_card", "prompt": "Featureless AI concept male model, same outfit, thumbs-up, flat warm cream background, full body, empty centre space, 9:16, no text, no logos", "negative_prompt": "shared [NEG]", "aspect": "9:16", "status": "prompt_ready", "notes": ""},
    {"shot_id": "L4-hook", "look_index": 4, "kind": "presenter_hook", "prompt": "Featureless AI concept male model, green shirt, black trousers, holding jeans folded over arm, flat warm cream background, full body, 9:16, no text, no logos", "negative_prompt": "shared [NEG]", "aspect": "9:16", "status": "prompt_ready", "notes": ""},
    {"shot_id": "L4-title", "look_index": 4, "kind": "title_card", "prompt": "Flat warm cream background, empty editorial frame, top-centre space, no objects, no text, 9:16", "negative_prompt": "shared [NEG]", "aspect": "9:16", "status": "prompt_ready", "notes": ""},
    {"shot_id": "L4-cutout-A", "look_index": 4, "kind": "item_cutout", "prompt": "Single garment flat-lay cut-out: [PIECE-A generic word], neatly folded, flat warm cream background, photoreal fabric texture, centred, 9:16, no text, no logos", "negative_prompt": "shared [NEG]", "aspect": "9:16", "status": "prompt_ready", "notes": "One per piece"},
    {"shot_id": "L4-pose", "look_index": 4, "kind": "model_pose", "prompt": "Featureless AI concept male model wearing [LOOK-4 generic garments], standing, hand over eyes gesture, flat warm cream background, full body, 9:16, no text, no logos", "negative_prompt": "shared [NEG]", "aspect": "9:16", "status": "prompt_ready", "notes": ""},
    {"shot_id": "L4-end", "look_index": 4, "kind": "end_card", "prompt": "Featureless AI concept male model, same outfit, thumbs-up, flat warm cream background, full body, empty centre space, 9:16, no text, no logos", "negative_prompt": "shared [NEG]", "aspect": "9:16", "status": "prompt_ready", "notes": ""},
    {"shot_id": "L5-hook", "look_index": 5, "kind": "presenter_hook", "prompt": "Featureless AI concept male model, white shirt, black pleated trousers, holding white card, flat warm cream background, full body, 9:16, no text, no logos", "negative_prompt": "shared [NEG]", "aspect": "9:16", "status": "prompt_ready", "notes": "Card must be blank — editor adds text"},
    {"shot_id": "L5-title", "look_index": 5, "kind": "title_card", "prompt": "Flat warm cream background, empty editorial frame, top-centre space, no objects, no text, 9:16", "negative_prompt": "shared [NEG]", "aspect": "9:16", "status": "prompt_ready", "notes": ""},
    {"shot_id": "L5-cutout-A", "look_index": 5, "kind": "item_cutout", "prompt": "Single garment flat-lay cut-out: [PIECE-A generic word], neatly folded, flat warm cream background, photoreal fabric texture, centred, 9:16, no text, no logos", "negative_prompt": "shared [NEG]", "aspect": "9:16", "status": "prompt_ready", "notes": "One per piece"},
    {"shot_id": "L5-pose", "look_index": 5, "kind": "model_pose", "prompt": "Featureless AI concept male model wearing [LOOK-5 generic garments], standing, open palm gesture, flat warm cream background, full body, 9:16, no text, no logos", "negative_prompt": "shared [NEG]", "aspect": "9:16", "status": "prompt_ready", "notes": ""},
    {"shot_id": "L5-end", "look_index": 5, "kind": "end_card", "prompt": "Featureless AI concept male model, same outfit, thumbs-up, flat warm cream background, full body, empty centre space, 9:16, no text, no logos", "negative_prompt": "shared [NEG]", "aspect": "9:16", "status": "prompt_ready", "notes": ""}
  ],
  "consistency_sheet": {
    "character_description": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face (no eyes, nose, mouth), identical across all shots, not a real person",
    "palette": "Warm cream #F5EFE1 base; garment colours per look (UNKNOWN until outfit_planner looks received)",
    "background": "Flat warm cream seamless (#F5EFE1) — one background for entire reel"
  },
  "shot_order": [
    "L1-title → L1-hook → L1-cutout-A..N → L1-pose → L2-title → L2-hook → L2-cutout-A..N → L2-pose → L3-title → L3-hook → L3-cutout-A..N → L3-pose → L4-title → L4-hook → L4-cutout-A..N → L4-pose → L5-title → L5-hook → L5-cutout-A..N → L5-pose → L5-end",
    "File naming: {shot_id}.png (e.g. L1-pose.png)"
  ],
  "checklist_for_editor": [
    "'AI concept visuals' on-screen >= 1/3 runtime + in caption + platform AI-content label",
    "All overlay text added by editor, never baked into images; labels readable at 360px; max 2 overlay styles per beat",
    "Verified budget swaps as separate text cards with exact prices — never inside AI images",
    "Regenerate (not blur-patch) any shot with hand/finger errors, extra garments or cropped shoes"
  ]
}
```
