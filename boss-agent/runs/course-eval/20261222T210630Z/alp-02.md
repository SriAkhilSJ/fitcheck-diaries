# alp-02 - AI Lookbook Producer - Presenter hook with '?' briefcase

- model: z-ai/glm-5.3-flash | tokens: 3025 | latency: 6.3s | finish: stop
- error: none

## Input

Write the prompt(s) and notes for the 0–4s presenter hook shot of a lookbook reel: the AI presenter (white shirt, black pleated trousers, watch) leans over a black hard case glowing with a big question mark, then palms-up. 9:16, cream background.

## Output

```json
{
  "asset_pack": [
    {
      "shot_id": "hook_00_04_poseA",
      "look_index": 0,
      "kind": "presenter_hook",
      "prompt": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face, no eyes, no nose, no mouth, not a real person, wearing crisp white shirt, black pleated trousers, silver watch, leaning over a black hard case glowing with a large neon question mark, 9:16 vertical, 1080x1920, editorial studio photograph, flat warm cream seamless background #F5EFE1, soft even diffused light, subtle floor shadow, photoreal fabric texture, crisp clean edges, generous empty space top centre, AI concept visual",
      "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "0-2s beat. Question mark glow is the only allowed symbol exception. Title overlay (editor-added, upper-middle, <=6 words e.g. '5 Monsoon Looks?') in top safe zone; bottom 25% clear."
    },
    {
      "shot_id": "hook_00_04_poseB",
      "look_index": 0,
      "kind": "presenter_hook",
      "prompt": "Same character, same white shirt, black pleated trousers, watch, same cream background, same scale and floor line, second pose: standing palms-up open gesture toward camera, black hard case with glowing question mark on floor beside him, 9:16 vertical, editorial studio photograph, flat warm cream seamless background #F5EFE1, soft diffused light, subtle floor shadow, AI concept visual",
      "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "2-4s beat. Generate poseA first, feed as character reference for poseB. Check hands/fingers after generation; regenerate rather than blur-patch."
    }
  ],
  "consistency_sheet": {
    "character_description": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face (no eyes, nose, mouth), white shirt, black pleated trousers, silver watch",
    "palette": "white shirt, black trousers, black case, warm cream background #F5EFE1, soft warm glow on question mark",
    "background": "flat warm cream seamless (#F5EFE1), soft even diffused light, subtle floor shadow"
  },
  "shot_order": [
    {"order": 1, "file": "hook_00_04_poseA.png", "timing": "0-2s"},
    {"order": 2, "file": "hook_00_04_poseB.png", "timing": "2-4s"}
  ],
  "compliance_flags": [
    "'AI concept visuals' on-screen >= 1/3 runtime, in caption, and platform AI label required (flag to compliance_checker)",
    "No brand names, prices, or claims inside AI images; question mark glow is the sole symbol exception"
  ],
  "status_note": "DRAFT for human approval; media_generation gate pending. Image tool not invoked in this draft — all assets prompt_ready, none generated. UNKNOWN: final timing fit to storyboarder beat map."
}
```
