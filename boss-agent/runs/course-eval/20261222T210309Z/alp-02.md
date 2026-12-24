# alp-02 - AI Lookbook Producer - Presenter hook with '?' briefcase

- model: z-ai/glm-5.3-flash | tokens: 3143 | latency: 5.81s | finish: stop
- error: none

## Input

Write the prompt(s) and notes for the 0–4s presenter hook shot of a lookbook reel: the AI presenter (white shirt, black pleated trousers, watch) leans over a black hard case glowing with a big question mark, then palms-up. 9:16, cream background.

## Output

```json
{
  "asset_pack": [
    {
      "shot_id": "hook_00_04_poseA",
      "look_index": null,
      "kind": "presenter_hook",
      "prompt": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face — no eyes, no nose, no mouth — not a real person. White shirt, black pleated trousers, watch. Leaning over a black hard case with a glowing question mark symbol, open curious posture. 9:16 vertical, 1080x1920, editorial studio photograph, flat warm cream seamless background (#F5EFE1), soft even diffused light, subtle floor shadow, photoreal fabric texture, crisp clean edges, generous empty space top centre for title overlay, AI concept visual.",
      "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "0–2s beat. Glowing '?' is the only allowed symbol exception. Full body visible, shoes in frame. Editor adds title overlay upper-middle; bottom 25% clear."
    },
    {
      "shot_id": "hook_00_04_poseB",
      "look_index": null,
      "kind": "presenter_hook",
      "prompt": "Same character, same outfit, same scale and floor line, second pose: standing beside the black hard case, both palms up in open presenting gesture toward the case, glowing question mark still visible. 9:16 vertical, 1080x1920, editorial studio photograph, flat warm cream seamless background (#F5EFE1), soft even diffused light, subtle floor shadow, photoreal fabric texture, crisp clean edges, generous empty space top centre for title overlay, AI concept visual.",
      "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "2–4s beat. Generate poseA first, feed as character reference for poseB. After generation check: hands/fingers, garment count (shirt+trousers only), shoes visible, '?' intact. Regenerate rather than blur-patch."
    }
  ],
  "consistency_sheet": {
    "character_description": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face (no eyes, nose, mouth), white shirt, black pleated trousers, watch. Not a real person.",
    "palette": "White shirt, black trousers, black case, warm cream background (#F5EFE1), soft neutral light.",
    "background": "Flat warm cream seamless (#F5EFE1) — lookbook family, one background for the whole reel."
  },
  "shot_order": [
    { "order": 1, "file_name": "hook_00_04_poseA.png", "timing": "0–2s" },
    { "order": 2, "file_name": "hook_00_04_poseB.png", "timing": "2–4s" }
  ],
  "overlay_notes": [
    { "shot_id": "hook_00_04_poseA", "label_text": "5 Summer Looks?", "mark": "?", "placement": "upper-middle; bottom 25% clear" },
    { "shot_id": "hook_00_04_poseB", "label_text": "AI concept visuals", "mark": "none", "placement": "upper-middle; bottom 25% clear; keep on-screen >= 1/3 runtime" }
  ],
  "compliance_flags": [
    "On-screen 'AI concept visuals' label required for >= 1/3 runtime; caption disclosure + platform AI-content label needed at publish (owner gate).",
    "No brand names or prices baked into images — budget swaps go on separate text cards only.",
    "All assets DRAFT / prompt_ready; media_generation human approval required before editor handoff."
  ]
}
```
