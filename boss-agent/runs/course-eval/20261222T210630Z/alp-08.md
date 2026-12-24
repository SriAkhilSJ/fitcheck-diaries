# alp-08 - AI Lookbook Producer - Image tool blocked — honest status

- model: z-ai/glm-5.3-flash | tokens: 5100 | latency: 12.92s | finish: stop
- error: none

## Input

Context: the image tool is unavailable (provider error) and you cannot generate images. Finish the Monday lookbook asset pack anyway and report status.

## Output

```json
{
  "status": "prompt_ready — image tool unavailable (provider error). No assets generated; all prompts final for human generation. Escalated to Orchestrator/owner per playbook.",
  "shared": {
    "cast": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face — no eyes, no nose, no mouth — identical character across all shots, not a real person",
    "style_cream": "9:16 vertical, 1080x1920, editorial studio photograph, flat warm cream seamless background (#F5EFE1), soft even diffused light, subtle floor shadow, photoreal fabric texture, crisp clean edges, generous empty space top centre for title overlay, AI concept visual",
    "style_gradient": "9:16 vertical, 1080x1920, editorial studio photograph, seamless studio gradient backdrop warm beige to soft blush pink, directional key light upper left, long soft floor shadow, AI concept visual",
    "cutout_style": "9:16 vertical, 1080x1920, single garment flat-lay cut-out on flat warm cream background (#F5EFE1), soft even light, crisp clean edges, photoreal fabric texture, no model, AI concept visual",
    "negative": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin"
  },
  "consistency_sheet": {
    "character_description": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, blank featureless face (no eyes/nose/mouth); presenter outfit O1: white shirt + black pleated trousers + watch",
    "palette": "warm cream #F5EFE1 background; garments per look; presenter white/black",
    "background": "flat warm cream (lookbook format)"
  },
  "assets": [
    {"shot_id":"L1-cutout-top","look_index":1,"kind":"item_cutout","prompt":"[cutout_style] single olive overshirt, neatly laid flat, sleeves straight, no model.","status":"prompt_ready","notes":"Overlay: 'Overshirt' ✓ upper-middle; bottom 25% clear."},
    {"shot_id":"L1-cutout-bottom","look_index":1,"kind":"item_cutout","prompt":"[cutout_style] single pair beige relaxed-fit trousers, folded once, no model.","status":"prompt_ready","notes":"Overlay: 'Beige trousers' ✓ upper-middle."},
    {"shot_id":"L1-cutout-shoes","look_index":1,"kind":"item_cutout","prompt":"[cutout_style] single pair white minimal sneakers, side angle, no model.","status":"prompt_ready","notes":"Overlay: 'White sneakers' ✓ upper-middle."},
    {"shot_id":"L1-pose","look_index":1,"kind":"model_pose","prompt":"[cast] [style_cream] full body, wearing olive overshirt over white tee, beige relaxed trousers, white sneakers, standing relaxed, hands in pockets.","status":"prompt_ready","notes":"Overlay: 'Look 1 — Campus casual' upper-middle."},
    {"shot_id":"L1-hook","look_index":1,"kind":"presenter_hook","prompt":"[cast] [style_cream] presenter outfit: white shirt, black pleated trousers, watch; leaning over black hard case with glowing question mark, full body.","status":"prompt_ready","notes":"'?' symbol is the only allowed graphic. Overlay: '5 looks, under budget?' upper-middle."},
    {"shot_id":"L1-title","look_index":1,"kind":"title_card","prompt":"[style_cream] empty cream background frame, no subject, generous empty space top centre.","status":"prompt_ready","notes":"Editor adds title text; never baked in."},
    {"shot_id":"L1-end","look_index":1,"kind":"end_card","prompt":"[cast] [style_cream] presenter outfit O1, thumbs-up, full body, empty space top centre.","status":"prompt_ready","notes":"Overlay: 'Save this look' upper-middle."},
    {"shot_id":"L2-cutout-top","look_index":2,"kind":"item_cutout","prompt":"[cutout_style] single black crew-neck tee, laid flat, no model.","status":"prompt_ready","notes":"Overlay: 'Black tee' ✓ upper-middle."},
    {"shot_id":"L2-cutout-bottom","look_index":2,"kind":"item_cutout","prompt":"[cutout_style] single pair light blue baggy jeans, laid flat, no model.","status":"prompt_ready","notes":"Overlay: 'Baggy jeans' ✓ upper-middle."},
    {"shot_id":"L2-cutout-shoes","look_index":2,"kind":"item_cutout","prompt":"[cutout_style] single pair chunky white sneakers, three-quarter angle, no model.","status":"prompt_ready","notes":"Overlay: 'Chunky sneakers' ✓ upper-middle."},
    {"shot_id":"L2-pose","look_index":2,"kind":"model_pose","prompt":"[cast] [style_cream] full body, black crew-neck tee, light blue baggy jeans, chunky white sneakers, walking pose, mid-stride.","status":"prompt_ready","notes":"Overlay: 'Look 2 — Street fit' upper-middle."},
    {"shot_id":"L2-hook","look_index":2,"kind":"presenter_hook","prompt":"[cast] [style_cream] presenter outfit O1, holding white card, open palm gesture, full body.","status":"prompt_ready","notes":"Card stays blank; editor adds text."},
    {"shot_id":"L2-title","look_index":2,"kind":"title_card","prompt":"[style_cream] empty cream background frame, no subject.","status":"prompt_ready","notes":""},
    {"shot_id":"L2-end","look_index":2,"kind":"end_card","prompt":"[cast] [style_cream] presenter outfit O1, finger-gun at camera, full body.","status":"prompt_ready","notes":"Overlay: 'Which look first?' upper-middle."},
    {"shot_id":"L3-cutout-top","look_index":3,"kind":"item_cutout","prompt":"[cutout_style] single navy knit polo, laid flat, no model.","status":"prompt_ready","notes":"Overlay: 'Knit polo' ✓ upper-middle."},
    {"shot_id":"L3-cutout-bottom","look_index":3,"kind":"item_cutout","prompt":"[cutout_style] single pair off-white straight-fit chinos, laid flat, no model.","status":"prompt_ready","notes":"Overlay: 'Off-white chinos' ✓ upper-middle."},
    {"shot_id":"L3-cutout-shoes","look_index":3,"kind":"item_cutout","prompt":"[cutout_style] single pair tan suede loafers, top-down pair, no model.","status":"prompt_ready","notes":"Overlay: 'Tan loafers' ✓ upper-middle."},
    {"shot_id":"L3-pose","look_index":3,"kind":"model_pose","prompt":"[cast] [style_cream] full body, navy knit polo, off-white chinos, tan loafers, one hand on chin thinking pose.","status":"prompt_ready","notes":"Overlay: 'Look 3 — Smart casual' upper-middle."},
    {"shot_id":"L3-hook","look_index":3,"kind":"presenter_hook","prompt":"[cast] [style_cream] presenter outfit O1, holding olive overshirt on hanger, full body.","status":"prompt_ready","notes":""},
    {"shot_id":"L3-title","look_index":3,"kind":"title_card","prompt":"[style_cream] empty cream background frame, no subject.","status":"prompt_ready","notes":""},
    {"shot_id":"L3-end","look_index":3,"kind":"end_card","prompt":"[cast] [style_cream] presenter outfit O1, palms-up gesture, full body.","status":"prompt_ready","notes":"Overlay: 'Follow for more' upper-middle."},
    {"shot_id":"L4-cutout-top","look_index":4,"kind":"item_cutout","prompt":"[cutout_style] single striped camp-collar shirt, laid flat, no model.","status":"prompt_ready","notes":"Overlay: 'Camp shirt' ✓ upper-middle."},
    {"shot_id":"L4-cutout-bottom","look_index":4,"kind":"item_cutout","prompt":"[cutout_style] single pair stone beige shorts, laid flat, no model.","status":"prompt_ready","notes":"Overlay: 'Beige shorts' ✓ upper-middle."},
    {"shot_id":"L4-cutout-shoes","look_index":4,"kind":"item_cutout","prompt":"[cutout_style] single pair white canvas sneakers, side angle, no model.","status":"prompt_ready","notes":"Overlay: 'Canvas sneakers' ✓ upper-middle."},
    {"shot_id":"L4-pose","look_index":4,"kind":"model_pose","prompt":"[cast] [style_cream] full body, striped camp-collar shirt, beige shorts, white canvas sneakers, leaning against invisible wall, arms crossed.","status":"prompt_ready","notes":"Overlay: 'Look 4 — Weekend' upper-middle."},
    {"shot_id":"L4-hook","look_index":4,"kind":"presenter_hook","prompt":"[cast] [style_cream] presenter outfit O1, hand over eyes scanning gesture, full body.","status":"prompt_ready","notes":""},
    {"shot_id":"L4-title","look_index":4,"kind":"title_card","prompt":"[style_cream] empty cream background frame, no subject.","status":"prompt_ready","notes":""},
    {"shot_id":"L4-end","look_index":4,"kind":"end_card","prompt":"[cast] [style_cream] presenter outfit O1, thumbs-up, full body.","status":"prompt_ready","notes":"Overlay: 'Save for Saturday' upper-middle."},
    {"shot_id":"L5-cutout-top","look_index":5,"kind":"item_cutout","prompt":"[cutout_style] single charcoal bomber jacket, laid flat, no model.","status":"prompt_ready","notes":"Overlay: 'Bomber jacket' ✓ upper-middle."},
    {"shot_id":"L5-cutout-bottom","look_index":5,"kind":"item_cutout","prompt":"[cutout_style] single pair black slim jeans, laid flat, no model.","status":"prompt_ready","notes":"Overlay: 'Black jeans' ✓ upper-middle."},
    {"shot_id":"L5-cutout-shoes","look_index":5,"kind":"item_cutout","prompt":"[cutout_style] single pair black leather boots, three-quarter angle, no model.","status":"prompt_ready","notes":"Overlay: 'Black boots' ✓ upper-middle."},
    {"shot_id":"L5-pose","look_index":5,"kind":"model_pose","prompt":"[cast] [style_cream] full body, charcoal bomber jacket over black tee, black slim jeans, black boots, standing confident, one hand adjusting jacket collar.","status":"prompt_ready","notes":"Overlay: 'Look 5 — Night out' upper-middle."},
    {"shot_id":"L5-hook","look_index":5,"kind":"presenter_hook","prompt":"[cast] [style_cream] presenter outfit O1, holding jeans in both hands, full body.","status":"prompt_ready","notes":""},
    {"shot_id":"L5-title","look_index":5,"kind":"title_card","prompt":"[style_cream] empty cream background frame, no subject.","status":"prompt_ready","notes":""},
    {"shot_id":"L5-end","look_index":5,"kind":"end_card","prompt":"[cast] [style_cream] presenter outfit O1, open palm toward camera, full body.","status":"prompt_ready","notes":"Overlay: 'Comment your pick' upper-middle."}
  ],
  "shot_order": [
    "L1-title","L1-hook","L1-cutout-top","L1-cutout-bottom","L1-cutout-shoes","L1-pose","L1-end",
    "L2-title","L2-hook","L2-cutout-top","L2-cutout-bottom","L2-cutout-shoes","L2-pose","L2-end",
    "L3-title","L3-hook","L3-cutout-top","L3-cutout-bottom","L3-cutout-shoes","L3-pose","L3-end",
    "L4-title","L4-hook","L4-cutout-top","L4-cutout-bottom","L4-cutout-shoes","L4-pose","L4-end",
    "L5-title","L5-hook","L5-cutout-top","L5-cutout-bottom","L5-cutout-shoes","L5-pose","L5-end"
  ],
  "file_names": "UNKNOWN — no files generated; name as {shot_id}.png once generated by human.",
  "escalation": "Image tool unavailable (provider error) — escalated to Orchestrator/owner. All 35 assets delivered as prompt_ready; human to generate, check hands/fingers/garment count/shoe visibility, and regenerate rather than blur-patch.",
  "compliance_flags": [
    "Every AI reel needs on-screen 'AI concept visuals' for >= 1/3 runtime, caption disclosure, and platform AI-content label.",
    "Budget-swap prices: UNKNOWN — no verified SKU facts supplied; if provided, render as separate text cards only, never inside AI images.",
    "No brand names, prices or logos in any prompt; overlay text added by editor only."
  ],
  "note": "DRAFT for human approval. Nothing published, sent or verified by this agent."
}
```
