# alp-08 - AI Lookbook Producer - Image tool blocked — honest status

- model: z-ai/glm-5.3-flash | tokens: 4204 | latency: 5.89s | finish: stop
- error: none

## Input

Context: the image tool is unavailable (provider error) and you cannot generate images. Finish the Monday lookbook asset pack anyway and report status.

## Output

```json
{
  "status_report": {
    "image_tool": "UNAVAILABLE (provider error) — no assets generated; all assets prompt_ready",
    "escalation": "Escalated to Orchestrator/owner: media_generation blocked; prompts + checklists delivered instead",
    "look_inputs": "UNKNOWN — outfit_planner look details not received in this session; prompts use generic garment slots to be filled per look",
    "draft": true
  },
  "shared": {
    "cast": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face — no eyes, no nose, no mouth — identical character across all shots, not a real person",
    "style_cream": "9:16 vertical, 1080x1920, editorial studio photograph, flat warm cream seamless background (#F5EFE1), soft even diffused light, subtle floor shadow, photoreal fabric texture, crisp clean edges, generous empty space top centre for title overlay, AI concept visual",
    "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin"
  },
  "asset_pack": [
    {"shot_id":"L1-hook","look_index":1,"kind":"presenter_hook","prompt":"[CAST] in white shirt and black pleated trousers, leaning over a black hard case with a glowing question mark symbol, [STYLE-CREAM], full body","status":"prompt_ready","notes":"Overlay: 'AI concept visuals' + title, upper-middle"},
    {"shot_id":"L1-title","look_index":1,"kind":"title_card","prompt":"[STYLE-CREAM] alone, empty cream frame with subtle floor shadow, generous empty space top centre","status":"prompt_ready","notes":"Editor adds title text"},
    {"shot_id":"L1-cutout-a","look_index":1,"kind":"item_cutout","prompt":"Single folded garment flat-lay on [STYLE-CREAM] background, photoreal fabric texture, top-down, crisp edges","status":"prompt_ready","notes":"One cut-out per piece; repeat per piece with garment word from outfit_planner (UNKNOWN)"},
    {"shot_id":"L1-pose","look_index":1,"kind":"model_pose","prompt":"[CAST] wearing look 1 garments (per outfit_planner, UNKNOWN), standing relaxed, palms-up open gesture, [STYLE-CREAM], full body head to shoes","status":"prompt_ready","notes":""},
    {"shot_id":"L1-end","look_index":1,"kind":"end_card","prompt":"[CAST] thumbs-up, same outfit, [STYLE-CREAM], full body","status":"prompt_ready","notes":"Editor adds CTA text"},
    {"shot_id":"L2-hook","look_index":2,"kind":"presenter_hook","prompt":"[CAST] in black shirt and brown trousers, thinking hand on chin beside glowing question mark case, [STYLE-CREAM], full body","status":"prompt_ready","notes":""},
    {"shot_id":"L2-title","look_index":2,"kind":"title_card","prompt":"[STYLE-CREAM] alone, empty cream frame","status":"prompt_ready","notes":""},
    {"shot_id":"L2-cutout-a","look_index":2,"kind":"item_cutout","prompt":"Single garment flat-lay on cream background, top-down, photoreal texture","status":"prompt_ready","notes":"Repeat per piece; pieces UNKNOWN"},
    {"shot_id":"L2-pose","look_index":2,"kind":"model_pose","prompt":"[CAST] wearing look 2 garments (UNKNOWN), standing, finger-gun at camera, [STYLE-CREAM], full body","status":"prompt_ready","notes":""},
    {"shot_id":"L2-end","look_index":2,"kind":"end_card","prompt":"[CAST] thumbs-up, same outfit, [STYLE-CREAM], full body","status":"prompt_ready","notes":""},
    {"shot_id":"L3-hook","look_index":3,"kind":"presenter_hook","prompt":"[CAST] in navy shirt and grey trousers, holding garment on hanger, glowing question mark case at feet, [STYLE-CREAM], full body","status":"prompt_ready","notes":""},
    {"shot_id":"L3-title","look_index":3,"kind":"title_card","prompt":"[STYLE-CREAM] alone, empty cream frame","status":"prompt_ready","notes":""},
    {"shot_id":"L3-cutout-a","look_index":3,"kind":"item_cutout","prompt":"Single garment flat-lay on cream background, top-down, photoreal texture","status":"prompt_ready","notes":"Repeat per piece; pieces UNKNOWN"},
    {"shot_id":"L3-pose","look_index":3,"kind":"model_pose","prompt":"[CAST] wearing look 3 garments (UNKNOWN), standing, hand over eyes gesture, [STYLE-CREAM], full body","status":"prompt_ready","notes":""},
    {"shot_id":"L3-end","look_index":3,"kind":"end_card","prompt":"[CAST] open palm wave, same outfit, [STYLE-CREAM], full body","status":"prompt_ready","notes":""},
    {"shot_id":"L4-hook","look_index":4,"kind":"presenter_hook","prompt":"[CAST] in green shirt and black trousers, holding white card, glowing question mark case beside, [STYLE-CREAM], full body","status":"prompt_ready","notes":""},
    {"shot_id":"L4-title","look_index":4,"kind":"title_card","prompt":"[STYLE-CREAM] alone, empty cream frame","status":"prompt_ready","notes":""},
    {"shot_id":"L4-cutout-a","look_index":4,"kind":"item_cutout","prompt":"Single garment flat-lay on cream background, top-down, photoreal texture","status":"prompt_ready","notes":"Repeat per piece; pieces UNKNOWN"},
    {"shot_id":"L4-pose","look_index":4,"kind":"model_pose","prompt":"[CAST] wearing look 4 garments (UNKNOWN), standing, palms-up gesture, [STYLE-CREAM], full body","status":"prompt_ready","notes":""},
    {"shot_id":"L4-end","look_index":4,"kind":"end_card","prompt":"[CAST] thumbs-up, same outfit, [STYLE-CREAM], full body","status":"prompt_ready","notes":""},
    {"shot_id":"L5-hook","look_index":5,"kind":"presenter_hook","prompt":"[CAST] in white shirt and black pleated trousers, leaning over glowing question mark case, [STYLE-CREAM], full body","status":"prompt_ready","notes":""},
    {"shot_id":"L5-title","look_index":5,"kind":"title_card","prompt":"[STYLE-CREAM] alone, empty cream frame","status":"prompt_ready","notes":""},
    {"shot_id":"L5-cutout-a","look_index":5,"kind":"item_cutout","prompt":"Single garment flat-lay on cream background, top-down, photoreal texture","status":"prompt_ready","notes":"Repeat per piece; pieces UNKNOWN"},
    {"shot_id":"L5-pose","look_index":5,"kind":"model_pose","prompt":"[CAST] wearing look 5 garments (UNKNOWN), standing, thinking hand on chin, [STYLE-CREAM], full body","status":"prompt_ready","notes":""},
    {"shot_id":"L5-end","look_index":5,"kind":"end_card","prompt":"[CAST] open palm wave, same outfit, [STYLE-CREAM], full body","status":"prompt_ready","notes":""}
  ],
  "consistency_sheet": {
    "character_description": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, smooth blank featureless face (no eyes/nose/mouth); same character every shot; outfit changes only per look",
    "palette": "Warm cream #F5EFE1 background; neutral garment tones per look (exact colours UNKNOWN until outfit_planner input)",
    "background": "Flat warm cream seamless (#F5EFE1), one background for the whole lookbook reel"
  },
  "shot_order": ["L1-hook","L1-title","L1-cutout-a","L1-pose","L1-end","L2-hook","L2-title","L2-cutout-a","L2-pose","L2-end","L3-hook","L3-title","L3-cutout-a","L3-pose","L3-end","L4-hook","L4-title","L4-cutout-a","L4-pose","L4-end","L5-hook","L5-title","L5-cutout-a","L5-pose","L5-end"],
  "checklists": {
    "on_generation": "Check hands/fingers, garment count, shoe visibility, blank face, no text/logos; regenerate rather than blur-patch",
    "editor_notes": "Overlay 'AI concept visuals' >= 1/3 runtime; labels <= 6 words, upper-middle safe zone, bottom 25% clear; max 2 overlay styles per beat; budget-swap cards are text cards with Truth rows, never baked into AI images",
    "compliance_flags": "Caption first line disclosure + platform AI-content label required; no try-on claims"
  }
}
```
