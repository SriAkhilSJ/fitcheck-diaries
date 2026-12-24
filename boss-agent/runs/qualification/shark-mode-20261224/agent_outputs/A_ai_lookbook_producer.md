<!-- agent=ai_lookbook_producer label=A_ai_lookbook_producer provider=copilot model=copilot-default skills=content-quality-bar,ai-lookbook-visual-prompts,lookbook-script-t11,visual-asset-provenance tools=[] guardrails=[] -->
## Character qualification: **FAILED / BLOCKED**

**Does any existing asset meet all three locked criteria—mid/average build, natural non-oval face, and bright Gen Z Indian look? No.** The supplied blocker evidence says the old v0.2 photoreal assets are lean and have a blank oval face; they do not qualify and must not be reused, cropped, or graded to imply compliance. No newer compliant character assets are reported.

I could not independently inspect repository files in this run: the provided workspace exposed no matching files and is not a Git repository. The v0.2 assessment and attempt history below therefore reflect the supplied blocker evidence, not an independent file-level audit.

**Generation attempt record:** harness `generate_image` returned provider error **“User not found”**; no image was generated. The Flow extension was connected, but its tab was hidden and its queue paused; no output was generated there. Playwright Flow opened Google sign-in while logged out; Playwright ChatGPT was also logged out. Windows Brave/ChatGPT reached an MFA passkey prompt that was inaccessible. A Pollinations free test produced the wrong outfit and a watermark; the owner rejected it. It is not an approved asset. Do not treat any attempt as a successful generation.

## Character bible — locked for future generation

One fictional AI character: Indian man in his mid-20s, mid/average build with natural proportions—not skinny, lean, shredded, or bodybuilder-like. Bright, contemporary Gen Z styling. Natural masculine face with a defined jawline and believable features; avoid a generic oval mannequin look. Use the same hair, complexion, facial structure, and body proportions in every look. No resemblance to a real person, celebrity, creator, or customer; no claim that this is a real try-on.

**Visual system:** vertical 9:16, full-body editorial fashion image, bright flat warm-cream studio background, soft even light, subtle floor shadow, realistic cloth texture and natural garment drape. Keep camera distance, framing, lighting, and floor line consistent. Leave upper-middle space for editor-added overlays; keep the bottom 25% clear. Images are AI concepts, not representations of exact products.

**Identity lock and reference strategy:** Once generation is restored, create and review one full-body anchor image and a separate face/character reference sheet. Use that same approved reference for every outfit; preserve hair, face, build, complexion, camera, and lighting. Reuse a fixed seed if the provider supports it, but do not rely on seed alone. Keep provider, seed, prompt version, and reference filename/hash with each output. Change only the outfit between these shots. If identity drifts, reject and regenerate from the approved reference rather than patching by crop or grading.

**Shared negative prompt for every shot:** `oval blank face, featureless mannequin face, distorted or changing identity, celebrity likeness, real person, creator likeness, text, letters, captions, logos, brand marks, watermark, price tag, extra or deformed fingers, cropped head, cropped shoes, cluttered background, plastic skin, painted-on clothing, implausible fit, stiff fabric`

## Prompt pack — proposed only; all status `prompt_ready`

Append this same shared lock to each outfit prompt: “Same fictional Indian male character, mid-20s, mid/average natural build, consistent defined-jaw face, hair and complexion from approved reference; bright warm-cream studio, soft even light, full-body vertical 9:16 editorial image, realistic fabric drape, AI concept visual, no text or marks.” Apply the shared negative prompt above to every shot. These are generic styling concepts, not exact SKU depictions.

| Shot | Outfit prompt |
|---|---|
| `look-01-white-tee` | White crew-neck tee, relaxed black straight jeans, clean white low-top sneakers; natural stance, hands relaxed. |
| `look-02-tee-layer` | White crew-neck tee under an open lightweight olive overshirt, black straight jeans, white sneakers. |
| `look-03-tee-denim` | White crew-neck tee, open generic mid-blue denim overshirt, dark straight jeans, neutral sneakers. |
| `look-04-black-jeans` | Muted blue casual shirt, untucked over black straight jeans, white sneakers; easy everyday proportions. |
| `look-05-black-jeans-layer` | White crew-neck tee, lightweight neutral zip jacket, black straight jeans, simple sneakers. |
| `look-06-white-polo` | White short-sleeve polo, charcoal straight trousers, clean white sneakers; understated, youthful styling. |
| `look-07-polo-layer` | White polo beneath an open lightweight sand overshirt, dark straight jeans, neutral sneakers. |
| `look-08-polo-jacket` | White polo, open casual deep-green jacket, black straight jeans, clean sneakers; relaxed posture. |

Suggested private filenames: `ai-concept-look-01-white-tee.png` through `ai-concept-look-08-polo-jacket.png`. These are planned names, not existing files. Keep any overlays out of generated images; editor-added label text: **“AI concept visuals”**, placed upper-middle with the bottom 25% clear.

## Qualification checks and evidence that would change the result

Review actual generated files—not prompt wording—for: (1) visibly mid/average build and natural proportions; (2) a consistent, natural, angular face rather than blank, oval, or mannequin-like features; (3) the same identity across all eight looks; (4) plausible hands and finger count; (5) believable garment fit, folds, and drape; and (6) no text, logos, watermark, or brand marks. Reject failures and regenerate; do not disguise them through edits.

Qualification flips only when an actual approved anchor and the required look images exist, pass those checks, and are reviewed by the human owner. Restored access, a prompt, or an unreviewed output alone does not qualify the character. Until then: **FAILED / BLOCKED; prompt pack only, no generated compliant assets.** Any eventual reel using these visuals must keep “AI concept visuals” on-screen for at least one-third of runtime, include “AI concept visuals - not a real photo/try-on” in the caption, and use the platform AI-content label.
