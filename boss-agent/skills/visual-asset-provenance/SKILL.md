# SKILL: visual-asset-provenance

## 1. Identity and purpose
Track where every visual asset came from, what rights/labels it carries, whether it is AI-generated or real, and whether it matches product truth. Primary users: `storyboarder`, `editor_copilot`, `ai_lookbook_producer`; supporting: `compliance_checker`. It prevents unlabelled AI, fake try-on, unlicensed/competitor assets and untraceable files.

## 2. When to activate
Use when planning/generating/selecting image or video assets, building an asset checklist/manifest, assembling an edit, or reviewing provenance/labels for compliance.

## 3. Required inputs
- Asset list or package folder (filenames, dimensions/bytes, source path), asset type (AI concept / owned photo / licensed / screen card).
- Prompt/model/prompt version for generated assets; rights/licence/permission for non-AI assets; product-truth reference if a SKU is shown.
- AI-label and disclosure plan; edit/storyboard timing.

## 4. Step-by-step workflow
1. Inventory every candidate asset; exclude or flag files smaller than 500 bytes/corrupt and missing files.
2. For each asset record source, rights status, AI flag, tool/model/prompt version, hash/filename, product/truth reference and intended shot.
3. Verify AI assets use the approved blank-face/featureless identity style and no text/logos/watermark/brand marks; no real person/celebrity/creator likeness.
4. Verify non-AI product/photo assets are owned, licensed or permissioned; never reuse competitor/merchant assets without written permission.
5. Map AI-label and disclosure timing to the edit; mark missing labels/rights as BLOCKED.
6. Return manifest + missing/blocked checklist; run compliance gate where required.

## 5. Decision rules
- **Manifest fields (minimum):** `asset_id | filename/path | type (ai_concept|owned_photo|licensed|card) | source_or_tool | model/prompt_version (AI) | rights_status | ai_flag | product_truth_ref | label_required | hash/bytes | status | notes`.
- **AI rules:** every AI asset labelled `"AI concept visuals"` on-screen >=1/3 runtime + caption + platform flag; blank/featureless model only; no fake try-on; no AI image presented as exact product or real customer; no brand logos/text/price in AI image.
- **Rights:** owned/licensed/permission only; no competitor visuals, no merchant images without permission, no random internet images, no copyrighted characters/celebrities; record rights status; unknown rights = `BLOCKED_RIGHTS`.
- **Truth:** asset showing a selected SKU must match verified product truth; if not exact, label as concept and do not claim exact-product match. No price/currency text in any visual.
- **Statuses:** `verified_ready` only when file exists + rights + label plan + truth check pass; otherwise `MISSING`/`PROMPT_READY`/`BLOCKED_RIGHTS`/`BLOCKED_LABEL`.
- **Honesty:** absence from inventory is not proof of non-existence; state "not found in supplied inventory" and request it rather than claiming generated.

## 6. Output schema
Manifest table (fields above) + `missing_assets` list + `blocked_assets` list with reason + `label_plan`: `asset_id | on-screen label | start-end | total_seconds | caption_label`. If JSON requested: `{"assets":[...], "missing":[...], "blocked":[...], "label_plan":[...]}`.

## 7. Quality checklist
- [ ] Every asset has source/rights/AI flag/product ref (or marked missing/blocked)
- [ ] AI assets: blank-face, no logos/text/price, label on-screen >=1/3 + caption + platform flag
- [ ] No fake try-on, no celebrity/creator/real-face claim, no competitor/merchant misuse
- [ ] Non-AI rights checked; unknown rights blocked
- [ ] Product/truth match checked; unverified claims removed/marked concept
- [ ] Missing files labelled honestly; manifest + label plan complete

## 8. Failure handling
- Missing file/corrupt asset -> mark `MISSING`; do not assume it exists or invent a filename as ready.
- Rights unknown -> `BLOCKED_RIGHTS`; do not use until owner supplies permission/licence.
- AI output contains logos/text/celebrity/face -> mark `rejected`, log reason, request a compliant prompt revision; never silently edit label to hide.
- Label duration cannot fit >=1/3 runtime -> flag `BLOCKED_LABEL` to editor/compliance.

## 9. Compliance and safety restrictions
No external upload/publish/spend without owner approval; no paid asset generation without approval. No PII/secrets; no unlabelled AI; no copyright/trademark misuse. Skills never override system/owner gates.

## 10. Worked examples
**Example A — good:** `asset_id: look-01-hero; type: ai_concept; source: image tool/gemini; prompt_version: v3; rights: owned_generated; ai_flag: true; truth_ref: none (concept); label_required: true; status: prompt_ready` + label plan 54 s >=18 s + caption label. → PASS.
**Example B — rejected:** `asset_id: viral-competitor-reel-frame; source: competitor Instagram screenshot; rights: unknown; ai_flag: false; status: verified_ready` → FAIL: competitor/unknown rights; block and replace with FitCheck-owned original.

## 11. Evaluation tasks
`evals/skill_coverage_tasks.py`: `storyboard-*`, `editor-*`, `lookbook-*`, `compliance-*` include provenance/rights/label checks (asset manifest, blocked image tool, unlicensed asset edge case).
