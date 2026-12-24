# alp-09 - AI Lookbook Producer - Editorial studio-gradient variant (10 jackets style)

- model: z-ai/glm-5.3-flash | tokens: 2685 | latency: 5.12s | finish: stop
- error: none

## Input

Write one prompt for an editorial variant: AI model in white tee + light blue baggy jeans wearing a brown suede jacket, on a soft beige-pink studio gradient background with warm light and subtle shadow. 9:16, top of frame kept clear for a title.

## Output

```json
{
  "asset_pack": [
    {
      "shot_id": "S001",
      "look_index": 0,
      "kind": "model_pose",
      "prompt": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face, no eyes, no nose, no mouth, not a real person, wearing white tee, light blue baggy jeans, brown suede jacket, white sneakers, 9:16 vertical 1080x1920, editorial studio photograph, seamless studio gradient backdrop warm beige to soft blush pink, directional key light upper left, long soft floor shadow, photoreal fabric texture, generous empty space top centre for title overlay, AI concept visual",
      "negative_prompt": "realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin",
      "aspect": "9:16",
      "status": "prompt_ready",
      "notes": "Editorial gradient variant. Overlay title added by editor, upper-middle safe zone, bottom 25% clear. On-screen 'AI concept visuals' label required >= 1/3 runtime. UNKNOWN: final generated image pending human media_generation approval."
    }
  ],
  "consistency_sheet": {
    "character_description": "AI concept Indian male, mid-20s, slim-athletic build, wavy black hair, completely smooth blank featureless face (no eyes, nose, mouth), identical across all shots, not a real person",
    "palette": "white tee, light blue baggy jeans, brown suede jacket, white sneakers; warm beige-to-blush-pink gradient backdrop",
    "background": "soft studio gradient, warm beige to soft blush pink, directional key light upper left, long soft floor shadow"
  },
  "shot_order": [
    { "order": 1, "shot_id": "S001", "file_name": "S001_editorial_brown_suede_model_pose.png" }
  ]
}
```

DRAFT for human approval — status prompt_ready; nothing generated, published or verified by me.
