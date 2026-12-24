# alp-02 - AI Lookbook Producer - Presenter hook with '?' briefcase

- model: z-ai/glm-5.3-flash | tokens: 3012 | latency: 4.81s | finish: stop
- error: none

## Input

Write the prompt(s) and notes for the 0–4s presenter hook shot of a lookbook reel: the AI presenter (white shirt, black pleated trousers, watch) leans over a black hard case glowing with a big question mark, then palms-up. 9:16, cream background.

## Output

```json
{
  "asset_pack": [
    {
      "shot_id": "hook_00_04_A",
      "look_index": 0,
      "kind": "presenter_hook",
      "prompt": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face — no eyes, no nose, no mouth — not a real person, wearing crisp white shirt, black pleated trousers, wristwatch, leaning over a black hard case with a glowing question mark symbol, flat warm cream seamless background #F5EFE1, 9:16 vertical 1080x1920, editorial studio photograph, soft diffused light, subtle floor shadow, photoreal fabric texture, generous empty space top centre, AI concept visual",
      "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "0-2s beat. Glowing '?' is the single allowed symbol exception. Title overlay space kept top centre."
    },
    {
      "shot_id": "hook_00_04_B",
      "look_index": 0,
      "kind": "presenter_hook",
      "prompt": "Same AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, smooth blank featureless face — no eyes, no nose, no mouth — not a real person, same white shirt, black pleated trousers, wristwatch, standing palms-up open gesture at chest height, flat warm cream seamless background #F5EFE1, 9:16 vertical 1080x1920, editorial studio photograph, soft diffused light, subtle floor shadow, photoreal fabric texture, empty space top centre, AI concept visual",
      "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "2-4s beat. Feed hook_00_04_A as character reference; same character, outfit, scale and floor line."
    }
  ],
  "consistency_sheet": {
    "character_description": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face (no eyes, nose, mouth); white shirt, black pleated trousers, wristwatch",
    "palette": "warm cream #F5EFE1 background; white/black outfit; black case with glowing '?'",
    "background": "flat warm cream seamless (lookbook family)"
  },
  "shot_order": [
    "hook_00_04_A.png",
    "hook_00_04_B.png"
  ],
  "overlay_notes": {
    "hook_00_04_A": { "label": "5 looks, 1 budget?", "mark": "?", "placement": "upper-middle safe zone; bottom 25% clear" },
    "hook_00_04_B": { "label": "Let's check", "mark": "✓", "placement": "upper-middle safe zone; bottom 25% clear" }
  },
  "compliance_notes": "On-screen 'AI concept visuals' label required >= 1/3 runtime, in caption, plus platform AI-content label. No brand names, prices or claims baked into images. DRAFT pending human approval; nothing generated or published yet. Image tool status: UNKNOWN (human gate pending)."
}
```
