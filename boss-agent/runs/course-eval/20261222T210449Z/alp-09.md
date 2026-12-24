# alp-09 - AI Lookbook Producer - Editorial studio-gradient variant (10 jackets style)

- model: z-ai/glm-5.3-flash | tokens: 2777 | latency: 3.74s | finish: stop
- error: none

## Input

Write one prompt for an editorial variant: AI model in white tee + light blue baggy jeans wearing a brown suede jacket, on a soft beige-pink studio gradient background with warm light and subtle shadow. 9:16, top of frame kept clear for a title.

## Output

```json
{
  "shared": {
    "cast": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face — no eyes, no nose, no mouth — not a real person, identical character across shots",
    "style_gradient": "9:16 vertical, 1080x1920, editorial studio photograph, seamless studio gradient backdrop from warm beige to soft blush pink, directional key light from upper left, long soft floor shadow, photoreal fabric texture, crisp clean edges, generous empty space top centre for title overlay, AI concept visual",
    "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin"
  },
  "assets": [
    {
      "shot_id": "editorial_jacket_model_pose_01",
      "look_index": null,
      "kind": "model_pose",
      "prompt": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face — no eyes, no nose, no mouth — not a real person, wearing plain white tee, light blue baggy jeans, white sneakers, brown suede jacket, standing relaxed full body, one hand in pocket, 9:16 vertical 1080x1920, editorial studio photograph, seamless warm beige to soft blush pink gradient backdrop, directional key light from upper left, long soft floor shadow, photoreal fabric texture, generous empty space top centre for title overlay, AI concept visual",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "Editorial variant. Generic garment words only — no brand names. Title overlay added by editor, never baked in. On-screen 'AI concept visuals' label required >= 1/3 runtime + caption disclosure. UNKNOWN: whether image tool available; asset not generated yet, human gate pending."
    }
  ],
  "consistency_sheet": {
    "character_description": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, smooth blank featureless face (no eyes/nose/mouth), white tee + light blue baggy jeans + white sneakers base outfit, brown suede jacket as the changing layer",
    "palette": "warm beige to soft blush pink gradient, brown suede accent, white/light blue base outfit",
    "background": "soft beige-pink studio gradient, directional upper-left key light, long soft floor shadow"
  },
  "shot_order": [
    { "order": 1, "file_name": "editorial_jacket_model_pose_01.png" }
  ]
}
```
