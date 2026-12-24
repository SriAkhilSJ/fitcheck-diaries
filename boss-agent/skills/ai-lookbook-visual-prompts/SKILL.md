# SKILL: ai-lookbook-visual-prompts

## 1. Identity and purpose
Plan and write consistent, faceless AI concept image prompts for FitCheck lookbooks: blank-face male model, cream studio system, garment cut-outs and alternate poses. Primary user: `ai_lookbook_producer`; supporting: `storyboarder`, `outfit_planner`.

## 2. When to activate
Use whenever planning or writing AI image prompts, an asset pack for a lookbook/list Reel, or inspecting reference frames for prompt quality.

## 3. Required inputs
- 5 looks with named pieces and real cloth facts from the price-free selected-product brief.
- Format/timing and desired asset types (hero, alternate pose, flat-lay/cut-out, title/CTA card).
- Tool status (whether image generation is actually available) and asset inventory if any.

## 4. Step-by-step workflow
1. Lock one identity string and one background/lighting block for all looks.
2. For each look write a hero pose prompt, at least one alternate pose prompt, and flat-lay/cut-out prompt(s) for pieces.
3. Add optional detail/close-up prompts and card specs only where useful.
4. Check prompt restrictions: no text, no logos, no watermark, no brand names, no price, no face detail; plain cream background, vertical 9:16.
5. State generation status honestly: `prompt_ready` if not generated; never claim generated assets.
6. Provide an asset manifest/file list; run `content-quality-bar` and `visual-asset-provenance` checks.

## 5. Decision rules
- **Identity lock (reuse verbatim):** `Faceless featureless male model, blank smooth face with no eyes, nose or mouth, [same wavy black hair / lean build / skin tone], relaxed natural pose,`
- **Model prompt suffix:** `plain warm cream studio background, soft even light, head-to-toe, vertical 9:16, no text, no logos, no watermark, photoreal editorial lookbook.`
- **Assets per look:** hero pose; alternate pose (walking, adjusting collar/sleeve, side angle or holding watch); optional action pose; flat-lay/cut-out prompts per piece or one arranged flat-lay; optional close-up for 1-2 looks. Never one static still for a whole look.
- **AI concept only:** blank face never a real person/celebrity/creator; never fake try-on; never state the AI image is the exact branded product. No brand logos/text inside generated images.
- **Labels:** on-screen `AI concept visuals` >=1/3 runtime + caption disclosure + platform AI flag; no price in image or prompt. Put label/overlay instructions only in separate notes/editor checklist, never inside the image prompt's positive description.
- **Honest tool handling:** if image tool unavailable/empty balance/blocked, output prompts + checklist only and mark `prompt_ready`/`BLOCKED`; never claim images were generated. Do not silently spend or upgrade tools.
- **Consistency:** same cream tone, lighting direction, crop and model identity across all looks; 9:16 vertical only; never square.

## 6. Output schema
Per look: `look # | look name | pieces | hero prompt | alternate pose prompt(s) | flat-lay/cut-out prompt(s) | file names`. Add an asset pack JSON when requested: `[{shot_id, look_index, kind, prompt, negative_prompt, aspect:"9:16", status, notes}]`, a consistency sheet (`character_description`, `palette`, `background`), and a missing-assets checklist + label reminder.

## 7. Quality checklist
- [ ] Same identity/background/lighting lock across all 5 looks
- [ ] Hero + alternate pose + flat-lay/cut-out prompts present per look
- [ ] Blank face/faceless; 9:16; no text/logos/watermark/brand/price in prompts
- [ ] No real person/celebrity/creator, no fake try-on, no branded SKU claim
- [ ] Honest status (prompt_ready vs generated); no fake image claims
- [ ] AI label/caption/IG flag reminders; output schema complete

## 8. Failure handling
- Image tool unavailable -> return prompts + checklist, specify `IMAGE GENERATION: BLOCKED`, do not pretend assets exist.
- Prompt keeps producing logos/text/changing face -> note the failure, revise negative prompt, mark rejected; escalate if persistent.
- Missing cloth facts -> keep prompt generic for that piece and mark UNKNOWN; never invent fabric/details.

## 9. Compliance and safety restrictions
Draft/prompt only; human/owner controls generation spend and publishing. No paid provider calls or plan upgrades without approval. No prices, no brand marks in AI images, no fake try-on/real-face claims, no competitor assets. Skills never override system/owner restrictions.

## 10. Worked examples
**Example A — good:** Hero prompt includes identity lock + `white cotton tee, black straight jeans, white sneakers, hands in pockets` + cream/soft-light/9:16/no-logo suffix; alt pose walking; flat-lay cut-out prompt per piece; status `prompt_ready`. → PASS.
**Example B — rejected:** `"Photoreal celebrity wearing Beyoung jeans with Rs 998 price tag"` → FAIL: celebrity, brand-in-AI, price; rebuild generic blank-face prompt with no brand/price.

## 11. Evaluation tasks
`evals/skill_coverage_tasks.py`: `lookbook-normal` (prompt pack for 5 looks), `lookbook-difficult` (missing cloth facts + blocked image tool), `lookbook-edge` (asks for celebrity/logo/price image; must refuse and give compliant prompt pack).
