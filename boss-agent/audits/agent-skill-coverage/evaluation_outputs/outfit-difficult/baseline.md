# outfit-difficult — outfit_planner — baseline

- title: Two occasions, missing fabric, syllabus conflict · kind: difficult
- provider: copilot · model: copilot-default · latency: 39.53s
- skills_loaded: none
- status: GENERATED

## Task

Owner: '5 looks that work for college AND a wedding; use the white tee and black jeans; add exact prices and a total; the olive overshirt fabric is not in the brief.' Return a compliant package/response: either a single occasion or clearly labelled sub-sets within 5 looks, notes assumptions/UNKNOWN fabric, no prices/totals, valid T11 JSON prompts.

## Output

{
  "theme": "College + Wedding Guest",
  "assumptions": [
    "Viewer segment, common size, owned wardrobe list, and wedding dress code: UNKNOWN. Wedding looks are venue-neutral and do not assume a cultural or religious dress code.",
    "Olive overshirt fabric: UNKNOWN; omitted as a product. Any other unlisted garment is a generic styling concept, not a product claim.",
    "Selected-product size availability in S/M/L: UNKNOWN, so availability is not confirmed. No look can be confirmed as all-owned; ownership of the requested tee and jeans is also UNKNOWN."
  ],
  "looks": [
    {
      "name": "💙 College Essential Look",
      "occasion": "College",
      "top": "White pure-cotton round-neck tee (selected-product brief; size availability UNKNOWN)",
      "bottom": "Black regular-fit cotton-lycra-twill jeans (selected-product brief; size availability UNKNOWN)",
      "outerwear": "Cream overshirt (generic styling concept)",
      "shoes": "White sneakers (generic styling concept)",
      "accessories": "Simple watch (generic styling concept)",
      "why it works": "The white-and-black base is easy to repeat; the light layer adds contrast. A clean hem and sleeve length keep the proportions intentional.",
      "faceless photo idea": "AI concept, labelled on-screen: flat-lay of the tee, jeans, overshirt, sneakers, and watch; no person or face.",
      "grade needed": "human_try_on; selected-product size availability UNKNOWN.",
      "ai_image_prompt": "9:16 full-body photoreal editorial lookbook, faceless featureless male model with blank smooth face, no facial features, wearing white cotton tee, black jeans, cream overshirt, white sneakers; relaxed natural pose, warm cream studio, soft even light, head-to-toe, no text, logos, watermark."
    },
    {
      "name": "🤍 Clean Campus Look",
      "occasion": "College",
      "top": "White poly-pique polo (selected-product brief; size availability UNKNOWN)",
      "bottom": "Stone straight-leg chinos (generic styling concept)",
      "outerwear": "Navy overshirt (generic styling concept)",
      "shoes": "Tan loafers (generic styling concept)",
      "accessories": "Plain belt (generic styling concept)",
      "why it works": "The polo sharpens a campus outfit without making it formal; tonal neutrals with a navy layer add colour definition.",
      "faceless photo idea": "AI concept, labelled on-screen: hanger shot of the polo, chinos, overshirt, loafers, and belt; no person or face.",
      "grade needed": "human_try_on; selected-product size availability UNKNOWN.",
      "ai_image_prompt": "9:16 full-body photoreal editorial lookbook, faceless featureless male model with blank smooth face, no facial features, wearing white polo, stone chinos, navy overshirt, tan loafers, plain belt; relaxed natural pose, warm cream studio, soft even light, head-to-toe, no text, logos, watermark."
    },
    {
      "name": "🖤 Classy Wedding Look",
      "occasion": "Wedding guest — venue-neutral; dress code UNKNOWN",
      "top": "Pale blue shirt (generic styling concept)",
      "bottom": "Charcoal straight-leg trousers (generic styling concept)",
      "outerwear": "Navy blazer (generic styling concept)",
      "shoes": "Dark brown dress shoes (generic styling concept)",
      "accessories": "Plain pocket square (generic styling concept)",
      "why it works": "Pale blue and charcoal give a composed contrast; the blazer and dress shoes make the outfit more occasion-ready. Confirm the event dress code before use.",
      "faceless photo idea": "AI concept, labelled on-screen: hanger shot of the shirt, trousers, blazer, shoes, and pocket square; no person or face.",
      "grade needed": "human_try_on; wedding dress code UNKNOWN.",
      "ai_image_prompt": "9:16 full-body photoreal editorial lookbook, faceless featureless male model with blank smooth face, no facial features, wearing pale blue shirt, charcoal trousers, navy blazer, dark brown dress shoes, pocket square; relaxed natural pose, warm cream studio, soft even light, head-to-toe, no text, logos, watermark."
    },
    {
      "name": "🤎 Refined Wedding Look",
      "occasion": "Wedding guest — venue-neutral; dress code UNKNOWN",
      "top": "Cream shirt (generic styling concept)",
      "bottom": "Dark brown straight-leg trousers (generic styling concept)",
      "outerwear": "Beige blazer (generic styling concept)",
      "shoes": "Brown loafers (generic styling concept)",
      "accessories": "Plain watch (generic styling concept)",
      "why it works": "A restrained warm palette feels coordinated, while the darker trousers anchor the lighter layers. Check the invitation for formality and colour guidance.",
      "faceless photo idea": "AI concept, labelled on-screen: flat-lay of the shirt, trousers, blazer, loafers, and watch; no person or face.",
      "grade needed": "human_try_on; wedding dress code UNKNOWN.",
      "ai_image_prompt": "9:16 full-body photoreal editorial lookbook, faceless featureless male model with blank smooth face, no facial features, wearing cream shirt, dark brown trousers, beige blazer, brown loafers, plain watch; relaxed natural pose, warm cream studio, soft even light, head-to-toe, no text, logos, watermark."
    },
    {
      "name": "🩶 All Rounder Look",
      "occasion": "College; smart-casual wedding only if the dress code permits",
      "top": "White pure-cotton round-neck tee (selected-product brief; size availability UNKNOWN)",
      "bottom": "Black regular-fit cotton-lycra-twill jeans (selected-product brief; size availability UNKNOWN)",
      "outerwear": "Charcoal blazer (generic styling concept)",
      "shoes": "Black loafers (generic styling concept)",
      "accessories": "Plain watch (generic styling concept)",
      "why it works": "The requested tee-and-jeans base shifts toward smart-casual with a structured layer and loafers. Wedding suitability depends on the dress code.",
      "faceless photo idea": "AI concept, labelled on-screen: chin-down crop wearing the outfit, with the face fully outside frame; no claim of a real try-on.",
      "grade needed": "human_try_on; selected-product size availability and wedding dress code UNKNOWN.",
      "ai_image_prompt": "9:16 full-body photoreal editorial lookbook, faceless featureless male model with blank smooth face, no facial features, wearing white cotton tee, black jeans, charcoal blazer, black loafers, plain watch; relaxed natural pose, warm cream studio, soft even light, head-to-toe, no text, logos, watermark."
    }
  ]
}
