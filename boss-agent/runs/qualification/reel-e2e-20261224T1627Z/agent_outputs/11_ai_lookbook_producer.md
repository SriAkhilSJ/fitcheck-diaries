<!-- agent_id=ai_lookbook_producer label=11_ai_lookbook_producer generated_at=2026-12-24T16:45:54+00:00 provider=copilot model=copilot-default latency_s=44.11 -->
<!-- skills_loaded=content-quality-bar,ai-lookbook-visual-prompts,lookbook-script-t11,visual-asset-provenance -->
<!-- tool_calls=[{"tool": "image_tool_status", "args": {}, "ok": true, "error": ""}, {"tool": "asset_inventory", "args": {"package_dir": "runs/qualification/reel-e2e-20261224T1627Z"}, "ok": true, "error": ""}, {"tool": "content_brief", "args": {}, "ok": true, "error": ""}] -->
<!-- guardrail_errors=[] -->
```json
{
  "visual_system": {
    "canvas": "1080x1920",
    "palette": {
      "bg": "#F5EFE1",
      "ink": "#252525",
      "accent": "#D9822B",
      "muted": "#8B8175",
      "card": "#FFFDF8"
    },
    "typography": "Bold condensed sans headlines; uppercase on-screen, except the exact CTA.",
    "persistent_labels": [
      "Ad/Affiliate",
      "CONCEPT VISUALS — NOT A REAL PHOTO/TRY-ON"
    ],
    "label_rule": "Visible from 0:00–0:54; no labels inside garment art; no prices, logos, or brand names.",
    "art_style": "Flat editorial vector-like illustrations with subtle paper texture; unbranded; no faces or people."
  },
  "assets": [
    {
      "shot": "S01",
      "filename": "00_hook.png",
      "timecode": "0:00-0:04",
      "kind": "hook",
      "look_index": 0,
      "look_name": "Opening",
      "headline": "3 BASICS → 5 LOOKS",
      "pieces": ["white tee", "black jeans", "white polo"],
      "accent_prop": "five empty look-card outlines",
      "layout": "hook",
      "status": "PLANNED_PROGRAMMATIC_ILLUSTRATION",
      "notes": "Three garment icons central, five cards fanned behind; cream ground, ink outlines, saffron accent; no people or logos."
    },
    {
      "shot": "S02",
      "filename": "01_title.png",
      "timecode": "0:04-0:06",
      "kind": "title",
      "look_index": 0,
      "look_name": "Opening",
      "headline": "3 VERIFIED BASICS → 5 LOOKS",
      "pieces": ["white tee", "black jeans", "white polo"],
      "accent_prop": "three-basics motif",
      "layout": "title",
      "status": "PLANNED_PROGRAMMATIC_ILLUSTRATION",
      "notes": "Centered title and small garment motif; retain both persistent labels; no people or logos."
    },
    {
      "shot": "S03",
      "filename": "look-01-flatlay.png",
      "timecode": "0:06-0:08.8",
      "kind": "look_flatlay",
      "look_index": 1,
      "look_name": "College Layer",
      "headline": "COLLEGE LAYER",
      "pieces": ["white round-neck tee", "black regular-fit jeans", "beige overshirt", "white sneakers", "backpack"],
      "accent_prop": "none",
      "layout": "flatlay",
      "status": "PLANNED_PROGRAMMATIC_ILLUSTRATION",
      "notes": "Top-down full garment card build; arrange pieces vertically on cream; generic accessories, no people or logos."
    },
    {
      "shot": "S04",
      "filename": "look-01-styled.png",
      "timecode": "0:08.8-0:11.6",
      "kind": "look_styled",
      "look_index": 1,
      "look_name": "College Layer",
      "headline": "LAYER OPEN",
      "pieces": ["white round-neck tee", "black regular-fit jeans", "beige overshirt", "white sneakers", "backpack"],
      "accent_prop": "beige overshirt",
      "layout": "styled",
      "status": "PLANNED_PROGRAMMATIC_ILLUSTRATION",
      "notes": "Complete flat-lay outfit; emphasize open layer, sneakers, and backpack; no human silhouette or logos."
    },
    {
      "shot": "S05",
      "filename": "look-01-detail.png",
      "timecode": "0:11.6-0:14.4",
      "kind": "look_detail",
      "look_index": 1,
      "look_name": "College Layer",
      "headline": "LIGHT LAYER",
      "pieces": ["beige overshirt", "white sneakers", "backpack"],
      "accent_prop": "none",
      "layout": "detail",
      "status": "PLANNED_PROGRAMMATIC_ILLUSTRATION",
      "notes": "Detail panel with small full-look thumbnail; highlight the light layer against the base; no logos."
    },
    {
      "shot": "S06",
      "filename": "look-02-flatlay.png",
      "timecode": "0:14.4-0:17.2",
      "kind": "look_flatlay",
      "look_index": 2,
      "look_name": "Clean Internship",
      "headline": "CLEAN INTERNSHIP",
      "pieces": ["white polo", "beige chinos", "black overshirt", "black loafers", "watch"],
      "accent_prop": "none",
      "layout": "flatlay",
      "status": "PLANNED_PROGRAMMATIC_ILLUSTRATION",
      "notes": "Top-down full garment card build; polo above chinos, layer and accessories spaced clearly; no logos."
    },
    {
      "shot": "S07",
      "filename": "look-02-styled.png",
      "timecode": "0:17.2-0:20",
      "kind": "look_styled",
      "look_index": 2,
      "look_name": "Clean Internship",
      "headline": "CALM BASE",
      "pieces": ["white polo", "beige chinos", "black overshirt", "black loafers", "watch"],
      "accent_prop": "black overshirt",
      "layout": "styled",
      "status": "PLANNED_PROGRAMMATIC_ILLUSTRATION",
      "notes": "Complete flat-lay outfit; emphasize neat layer, loafers, and watch; no people or logos."
    },
    {
      "shot": "S08",
      "filename": "look-02-detail.png",
      "timecode": "0:20-0:22.8",
      "kind": "look_detail",
      "look_index": 2,
      "look_name": "Clean Internship",
      "headline": "LIGHT BASE, DARK LAYER",
      "pieces": ["white polo", "beige chinos", "black overshirt"],
      "accent_prop": "none",
      "layout": "detail",
      "status": "PLANNED_PROGRAMMATIC_ILLUSTRATION",
      "notes": "Detail card shows the light base framed by the dark layer; styling concept only, no logos."
    },
    {
      "shot": "S09",
      "filename": "look-03-flatlay.png",
      "timecode": "0:22.8-0:25.6",
      "kind": "look_flatlay",
      "look_index": 3,
      "look_name": "Evening Date",
      "headline": "EVENING DATE",
      "pieces": ["white round-neck tee", "black regular-fit jeans", "olive overshirt", "black loafers", "watch"],
      "accent_prop": "none",
      "layout": "flatlay",
      "status": "PLANNED_PROGRAMMATIC_ILLUSTRATION",
      "notes": "Top-down full garment card build; muted evening-toned card, not a photographed scene; no logos."
    },
    {
      "shot": "S10",
      "filename": "look-03-styled.png",
      "timecode": "0:25.6-0:28.4",
      "kind": "look_styled",
      "look_index": 3,
      "look_name": "Evening Date",
      "headline": "OLIVE CONTRAST",
      "pieces": ["white round-neck tee", "black regular-fit jeans", "olive overshirt", "black loafers", "watch"],
      "accent_prop": "olive overshirt",
      "layout": "styled",
      "status": "PLANNED_PROGRAMMATIC_ILLUSTRATION",
      "notes": "Complete flat-lay outfit; emphasize open olive layer, loafers, and watch; no logos."
    },
    {
      "shot": "S11",
      "filename": "look-03-detail.png",
      "timecode": "0:28.4-0:31.2",
      "kind": "look_detail",
      "look_index": 3,
      "look_name": "Evening Date",
      "headline": "WHITE + OLIVE",
      "pieces": ["white round-neck tee", "olive overshirt", "black loafers"],
      "accent_prop": "none",
      "layout": "detail",
      "status": "PLANNED_PROGRAMMATIC_ILLUSTRATION",
      "notes": "Palette/detail card highlights muted olive contrast with the white base; no logos."
    },
    {
      "shot": "S12",
      "filename": "look-04-flatlay.png",
      "timecode": "0:31.2-0:34",
      "kind": "look_flatlay",
      "look_index": 4,
      "look_name": "Weekend Ease",
      "headline": "WEEKEND EASE",
      "pieces": ["white polo", "beige chinos", "olive overshirt", "white sneakers", "backpack"],
      "accent_prop": "none",
      "layout": "flatlay",
      "status": "PLANNED_PROGRAMMATIC_ILLUSTRATION",
      "notes": "Top-down full garment card build; relaxed spacing and light palette; no people or logos."
    },
    {
      "shot": "S13",
      "filename": "look-04-styled.png",
      "timecode": "0:34-0:36.8",
      "kind": "look_styled",
      "look_index": 4,
      "look_name": "Weekend Ease",
      "headline": "RELAXED LAYER",
      "pieces": ["white polo", "beige chinos", "olive overshirt", "white sneakers", "backpack"],
      "accent_prop": "olive overshirt",
      "layout": "styled",
      "status": "PLANNED_PROGRAMMATIC_ILLUSTRATION",
      "notes": "Complete flat-lay outfit; emphasize olive layer, sneakers, and backpack; no logos."
    },
    {
      "shot": "S14",
      "filename": "look-04-detail.png",
      "timecode": "0:36.8-0:39.6",
      "kind": "look_detail",
      "look_index": 4,
      "look_name": "Weekend Ease",
      "headline": "LIGHT + RELAXED",
      "pieces": ["white polo", "beige chinos", "white sneakers"],
      "accent_prop": "none",
      "layout": "detail",
      "status": "PLANNED_PROGRAMMATIC_ILLUSTRATION",
      "notes": "Palette/detail card emphasizes the light base and relaxed shoe swap; no logos."
    },
    {
      "shot": "S15",
      "filename": "look-05-flatlay.png",
      "timecode": "0:39.6-0:42.4",
      "kind": "look_flatlay",
      "look_index": 5,
      "look_name": "Monochrome Minimal",
      "headline": "MONOCHROME MINIMAL",
      "pieces": ["white round-neck tee", "black regular-fit jeans", "black overshirt", "black loafers", "brown belt"],
      "accent_prop": "none",
      "layout": "flatlay",
      "status": "PLANNED_PROGRAMMATIC_ILLUSTRATION",
      "notes": "Top-down full garment card build; strong white-on-black contrast; no people or logos."
    },
    {
      "shot": "S16",
      "filename": "look-05-styled.png",
      "timecode": "0:42.4-0:45.2",
      "kind": "look_styled",
      "look_index": 5,
      "look_name": "Monochrome Minimal",
      "headline": "DARK LAYERS",
      "pieces": ["white round-neck tee", "black regular-fit jeans", "black overshirt", "black loafers", "brown belt"],
      "accent_prop": "black overshirt",
      "layout": "styled",
      "status": "PLANNED_PROGRAMMATIC_ILLUSTRATION",
      "notes": "Complete flat-lay outfit; emphasize dark layers and brown belt; no logos."
    },
    {
      "shot": "S17",
      "filename": "look-05-detail.png",
      "timecode": "0:45.2-0:48",
      "kind": "look_detail",
      "look_index": 5,
      "look_name": "Monochrome Minimal",
      "headline": "WHITE + BLACK BASE",
      "pieces": ["white round-neck tee", "black overshirt", "brown belt"],
      "accent_prop": "none",
      "layout": "detail",
      "status": "PLANNED_PROGRAMMATIC_ILLUSTRATION",
      "notes": "Detail card highlights white tee framed by dark layers; styling concept only, no logos."
    },
    {
      "shot": "S18",
      "filename": "cta.png",
      "timecode": "0:48-0:54",
      "kind": "cta",
      "look_index": 0,
      "look_name": "Closing",
      "headline": "Follow and comment — TEE",
      "pieces": [],
      "accent_prop": "three-basics motif",
      "layout": "cta",
      "status": "PLANNED_PROGRAMMATIC_ILLUSTRATION",
      "notes": "Centered exact CTA; keep bottom 25% clear and both persistent labels visible; no delivery promise."
    }
  ],
  "label_plan": [
    {
      "label": "Ad/Affiliate",
      "start": "0:00",
      "end": "0:54",
      "total_seconds": 54,
      "caption_required": true
    },
    {
      "label": "CONCEPT VISUALS — NOT A REAL PHOTO/TRY-ON",
      "start": "0:00",
      "end": "0:54",
      "total_seconds": 54,
      "caption_required": true
    }
  ]
}
```

```markdown
## Future AI prompt pack (PROMPT_READY — IMAGE GENERATION BLOCKED)

**Consistency lock:** AI concept Indian male, mid-20s, slim-athletic build, medium-brown skin, short wavy black hair, completely smooth blank featureless face with no eyes, nose, or mouth; same character throughout, not a real person. Vertical 9:16 editorial studio image, flat warm cream background (#F5EFE1), soft even light, subtle floor shadow, photoreal fabric texture, no text, logos, brand marks, or watermark. Negative prompt: realistic face, facial features, eyes, nose, mouth, celebrity likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin.

1. **College Layer:** Same character, white round-neck tee, black regular-fit jeans, open beige overshirt, white sneakers and backpack; full-body relaxed pose.
2. **Clean Internship:** Same character, white polo, beige chinos, open black overshirt, black loafers and simple watch; full-body relaxed pose.
3. **Evening Date:** Same character, white round-neck tee, black regular-fit jeans, open olive overshirt, black loafers and simple watch; full-body relaxed pose.
4. **Weekend Ease:** Same character, white polo, beige chinos, open olive overshirt, white sneakers and backpack; full-body relaxed pose.
5. **Monochrome Minimal:** Same character, white round-neck tee, black regular-fit jeans, open black overshirt, black loafers and plain brown belt; full-body relaxed pose.

Prompts only; no images were generated. If later generated, label “AI concept visuals” on-screen for at least one-third of runtime, in the caption, and with the platform AI-content flag. Blank featureless model only; no fake try-on, exact-SKU claim, brand logos, text, or prices.

## Asset checklist

All are `PLANNED_PROGRAMMATIC_ILLUSTRATION` (not generated by AI tool):

`00_hook.png`, `01_title.png`, `look-01-flatlay.png`, `look-01-styled.png`, `look-01-detail.png`, `look-02-flatlay.png`, `look-02-styled.png`, `look-02-detail.png`, `look-03-flatlay.png`, `look-03-styled.png`, `look-03-detail.png`, `look-04-flatlay.png`, `look-04-styled.png`, `look-04-detail.png`, `look-05-flatlay.png`, `look-05-styled.png`, `look-05-detail.png`, `cta.png`.

## Honesty note

OpenCode image generation is blocked by empty workspace balance; Copilot CLI has no image tool. No paid image generation was attempted or authorized. Local programmatic rendering is the safe fallback.
```
