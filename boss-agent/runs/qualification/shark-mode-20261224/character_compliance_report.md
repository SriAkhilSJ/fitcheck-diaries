# Character & Pre-Flight Compliance Report — Shark Mode

**Status:** **CHARACTER QUALIFICATION FAILED / BLOCKED.** No compliant mid-build bright Gen Z natural-non-oval-face assets exist. Face-visible direction conflicts with current faceless-channel rule; owner must resolve policy + provide non-banned generation access/owned assets. No final Reel produced.
**Post-audit correction:** Google Flow is a BANNED tool under repo compliance rules; earlier Flow attempt/status checks produced no asset and must not be pursued. Any unblock path must use an allowed generator (e.g., logged-in ChatGPT) or owned assets, and must follow the compliance skill's allowed tools (VN Video Editor, DaVinci Resolve Free, Instagram Edits, HyperFrames for editing). The locked face-visible character direction conflicts with the existing "blank featureless model" faceless-channel skill; owner resolution is required before generating.

## AI Lookbook Producer character audit & prompt pack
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

## Compliance Checker pre-flight red-team

**Verdict: BLOCK | asset_id: shark-mode-preflight (R&D draft)**

**Checks**
1. **Asset bundle — FAIL.** No script, storyboard, caption, edit, disclosure timing, or final assets were supplied. **Fix:** submit the complete draft for review.
2. **Character direction — FAIL.** The latest owner brief requests a natural, face-visible AI character, conflicting with the channel’s current no-face/featureless-model rule. The brief records creative direction, not an authorized change to that guardrail. **Fix:** use a featureless faceless concept model, or obtain a formal policy decision before changing the rule; do not present this version as compliant.
3. **AI disclosure — FAIL.** No generated character or confirmed label plan exists. **Fix:** if AI visuals are used, show “AI concept visuals” on-screen for at least one-third of runtime, disclose in the caption near the top and at the end, and have the uploader set the platform AI label.
4. **Likeness and identity — FAIL.** No compliant character assets exist to verify. **Fix:** exclude creator, celebrity, or other real-person likenesses; do not imply the AI depicts a real person.
5. **Product match / try-on — FAIL.** Product images are not saved, and no visuals were provided. **Fix:** use verified references only for visual guidance; label concepts honestly and make no exact-product, real-wear, or try-on claim.
6. **Price-free public content — FAIL.** The brief says no prices, but actual public copy and visuals are unavailable for inspection. **Fix:** remove all price, currency, MRP, discount, and rupee-amount references from every public surface.
7. **ASCI disclosure — FAIL.** Brand material is in scope; no disclosure copy or timing is supplied. **Fix:** put clear “Affiliate”/“Ad” disclosure in caption line one and on-screen for at least one-third of runtime when brand material or a tracked link appears. Escalate ambiguity over wording to the owner.
8. **Link readiness — FAIL.** Existing links are not approved/live; one is tracking-pending and unaffiliated. **Fix:** do not activate, use, or describe a link as earning/approved without verified status and owner approval.
9. **CTA / DM gate — FAIL.** The real-comment follow-gate test is NOT_RUN; no DM plan or opt-out plan is supplied. **Fix:** use only the non-delivery CTA “Follow and comment — KEYWORD”; no delivery promise. Submit a gated flow with opt-out handling for review.
10. **Product and other claims — FAIL.** No final claims or source ledger was supplied for verification. **Fix:** substantiate every factual product claim with current evidence or remove it.
11. **Metrics and transformation — FAIL.** No proposed copy was supplied to check for fabricated outcomes, causal claims, or misleading before/after framing. **Fix:** use only supported facts; avoid guaranteed transformations and causal performance claims.
12. **Body-shaming risk — FAIL.** The script is unavailable to inspect. **Fix:** avoid shaming language or implying a body type is defective; frame styling as optional fit and preference.
13. **Authority and external actions — PASS (current state only).** The supplied context reports no publish, DM, spend, link activation, or merchant action. **Fix:** keep all external actions disabled absent explicit owner approval.
14. **Rights, originality, tools, and VO — FAIL.** No asset provenance, script comparison, edit plan, or VO/tool record was provided. **Fix:** use original or permissioned assets/scripts; verify edit tools and VO claims. Do not use CapCut or Google Flow. If either appears in a plan, replace it with VN Video Editor, DaVinci Resolve Free, Instagram Edits, or HyperFrames.

**Required fixes, ordered:** 1) Resolve the face-visible character conflict against the faceless-channel rule. 2) Create compliant, rights-cleared assets; do not reuse the rejected old v0.2 assets or disguise them by cropping/grading. 3) Submit the full script/storyboard/caption/edit, with AI and ASCI disclosure timing, product-claim evidence, link status, DM/opt-out plan, and tool/asset provenance. 4) Remove public price references and unsupported claims; keep delivery promises out until the real-comment test passes and the owner approves. 5) Re-run the complete gate on the actual asset. **overridden_by:** (empty)

**Shark Mode red-team memo:** The central blocker is not merely that the new character differs from the earlier aesthetic. A face-visible AI model can still create an identity and authenticity impression; under the current channel rule, AI labeling does not by itself make face-visible content compliant. The supplied owner brief supports the creative intent, but does not establish that the faceless rule was formally changed. Do not resolve this contradiction by calling the character “faceless,” cropping the face, or reusing the noncompliant old assets. Live image generation is unavailable, the available routes did not produce an approved result, and no compliant character assets exist. Report that limitation plainly; do not imply a visual was generated or approved.

If a future policy decision permits a natural-faced AI character, label it as AI concept content, avoid any recognizable real-person or celebrity likeness, and never describe it as the creator, a real photograph, a real try-on, or proof that the creator wore the product. Do not show logos or SKU identifiers in generated imagery. The product reference images are not saved, so the proposed character cannot currently substantiate an exact branded-product match or specific fabric drape. A concept outfit is not evidence of product fit, construction, or performance.

Treat “transformation” as a high-risk framing: before/after imagery can imply guaranteed results or shame a body type, even without explicit insults. Prefer neutral styling comparisons and avoid claims that an outfit fixes someone’s body, height, or attractiveness. Avoid body-shaming terms such as “cheap/sasta.” Any product, stock, fabric, rating, or outcome claim needs appropriate verified evidence; otherwise remove it or mark it UNKNOWN internally. The competitor sample is limited and observational: likes and comments do not prove reach, retention, conversions, or causation. Do not turn those metrics into performance guarantees.

No public asset may contain a price, currency, MRP, discount, or rupee amount. Because branded products are in scope, disclosure must be planned whenever brand material or a tracked link appears; if AI is used, both disclosure requirements apply. Do not call a pending or unapproved link an earning link. There must be no DM, link, or details-delivery promise until a real-comment follow-gate test has passed and the owner approves the flow; an opt-out plan is required. No publishing, sending, spending, merchant outreach, link activation, or account change is authorized by this preflight. Finally, verify all scripts and visuals are original or permissioned, and do not claim a VO, tool, or production step that did not actually occur.

Final compliance PASS requires the resolved character policy, actual reviewable assets and copy, truthful verified claims, compliant AI/ASCI disclosures, price-free public content, permitted and approved links/actions, and an approved DM gate if delivery is promised. Any price leakage, unlabelled AI, prohibited face/identity, fake try-on or exact-product claim, missing disclosure, unsupported claim, unauthorized action, banned tool, copied asset, or premature delivery promise forces BLOCK.

## Attempt log

# Character Asset Attempts — Shark Mode

**Date:** 2026-12-24 · **Status: CHARACTER QUALIFICATION FAILED / BLOCKED. No compliant character asset exists. No fake generation.**
**Locked requirement:** mid/average male physique (not skinny/lean, not shredded/bodybuilder), bright modern Gen Z styling, natural proportions, contemporary Indian youth fashion, natural non-oval face with defined jawline, consistent identity across shots, believable fit/drape.

| Attempt | What was actually done | Result | Usable? |
|---|---|---|---|
| Harness `generate_image` (OpenRouter/sourceful riverflow-v2.7-pro) | Submitted fashion editorial prompt for bright Gen Z Indian male, mid build, natural non-oval face, white tee/black jeans/beige overshirt, 9:16, 2K; job `image_2a9179ac2001eL8R6KFKdspw7E` | Provider error: **`User not found.`** No file saved. | NO |
| Harness `generate_image` retry | Submitted second prompt focused on bright Gen Z mid-build natural-face character; job `image_2a93ed656001x4gvNCFjxqkcLF` | Same provider error: **`User not found.`** No file saved. | NO |
| Flow extension (`flow-auto doctor/status --site flow`) | Checked status/doctor | Extension connected + signed in, **plan free 0/40 images**, but **Tab visible FAIL (hidden/minimised)** and **Queue PAUSED (side panel not open)**; blocked per tool requirements. **NOTE: Google Flow is a BANNED tool under repo compliance rules — do not use it even if access is restored.** | NO |
| Playwright → Flow | Navigated `https://flow.google.com`, clicked Create with Google Flow | Redirected to **Google Accounts sign-in**; Playwright browser not logged in. **Banned tool per compliance rules.** | NO |
| Playwright → ChatGPT | Opened `https://chatgpt.com` | Page shows **Log in / Sign up**; not logged in. | NO |
| Windows browser ChatGPT/Brave attempt | Desktop inspection showed ChatGPT identity verification / Windows Security **passkey prompt**; desktop control hit `PHYSICAL_INPUT_HELD` / user-held state | Could not proceed; no passkey access, and agent must not fight user desktop control. | NO |
| Pollinations free image test | Generated test image via public Pollinations endpoint (`model=sana`, 576×1024) | Returned wrong outfit (cream sherwani), watermark `pollinations.ai`, stylized/low-res; **owner rejected with 🤮**. Not used. | NO — rejected by owner |
| Existing FitCheck v0.2 AI images (`runs/lookbook/20261223-v2-formatA/images/`) | Inspected actual files | Photoreal but **lean build + blank oval face**; explicitly conflicts with locked character and owner said do not silently reuse / no fake compliance via crop/grade. | NO — non-compliant |
| New generic/stock/AI alternatives | Not used | No licensed/owned mid-build natural-face character asset available; stock/real-person conflicts with AI labelling/faceless rules; no fake try-on. | NO |

**Conclusion:** the required character cannot be produced in this runtime. Character qualification = **FAILED**; final Reel/render = **NOT PRODUCED**. Current status: **BLOCKED BY REAL CAPABILITY** (image-generation access + face-policy conflict). **Google Flow is a banned tool** per the repo compliance skill, so it is not a permissible unblock path; the earlier Flow attempts were recorded and abandoned with no asset generated. Required owner action: (1) resolve in writing whether the locked face-visible AI character is permitted under the channel's faceless/blank-face rule; (2) if permitted, provide access to a non-banned authorized generator (e.g., logged-in ChatGPT) or supply owned/generated compliant character assets; do NOT use CapCut or Google Flow. Repo compliance also bans CapCut/Google Flow in edit/production.
