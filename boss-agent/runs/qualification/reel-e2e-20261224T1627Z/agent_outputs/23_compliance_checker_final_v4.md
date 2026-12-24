<!-- agent_id=compliance_checker label=23_compliance_checker_final_v4 generated_at=2026-12-24T17:04:07+00:00 provider=copilot model=copilot-default latency_s=28.5 -->
<!-- skills_loaded=compliance-gate-playbook,product-affiliate-verification,dm-follow-gate-playbook,visual-asset-provenance -->
<!-- tool_calls=[{"tool": "read_truth", "args": {}, "ok": true, "error": ""}, {"tool": "content_brief", "args": {}, "ok": true, "error": ""}, {"tool": "list_selected_products", "args": {}, "ok": true, "error": ""}] -->
<!-- guardrail_errors=[] -->
# Compliance Audit — 3 BASICS → 5 LOOKS (Final Re-audit v3)

**Verdict:** PASS  
**asset_id:** fc-reel-r01  
**overridden_by:**  

## Checks

| check | status PASS\|FAIL\|N/A | reason (cite evidence) | fix |
|---|---|---|---|
| 1. Public content is price-free | PASS | `final_script.md` production notes and `final_caption.md` quality check state no public price, currency, MRP, discount, rating, or link. The supplied visual audit reports no price text in inspected frames; private truth data is not public copy. | None |
| 2. Product and styling claims are supported | PASS | Script and caption limit selected-product facts to the tee’s color/fabric/neck, jeans’ color/fit/fabric, and polo’s color/fabric. `outfit_plan.md` distinguishes generic props and marks their brand/material UNKNOWN. Stock and size remain UNKNOWN; no such claims appear publicly. | None |
| 3. No false product depiction or try-on claim | PASS | Script/storyboard identify the visuals as programmatic, unbranded illustrations—not product photos, exact branded items, or try-ons. Caption and on-screen concept label clarify they are not real photos/try-ons. | None |
| 4. Faceless-channel rule | PASS | Supplied renderer/source description says visuals contain no people, faces, eyes, identity, or user photos; the reported frame inspection found no people or faces. | None |
| 5. AI status and AI-label requirements | N/A | Supplied provenance says the assets are not AI-generated, the AI image route is empty/blocked, and no AI image was generated. Therefore an AI platform label is not applicable to this package; the concept label is still present. | None |
| 6. Caption disclosure placement and wording | PASS | `final_caption.md` starts with the exact line `Disclosure: Affiliate links may earn a commission.` The supplied caption identifies it as line 1. | None |
| 7. On-screen disclosure duration and wording | PASS | Final script/label plan and renderer proof specify `Affiliate` from 0:00–0:54. This is 54 seconds of a 54-second Reel, exceeding the 18-second minimum. The v4 reconciliation reports no stale `Ad/Affiliate` label plan. | None |
| 8. Asset count, provenance, and hash audit | PASS | Supplied manifest reconciles 19 files as 18 PNGs plus one silent preview MP4. Filesystem audit reports all 19 exist and match listed SHA-256 hashes; source description reports programmatic, owned-original assets with no external images. | None |
| 9. Affiliate-link status and public link claims | PASS | Product/link status records Beyoung links as affiliated but not approved/live; Levi’s as unaffiliated/UNTRACKED_PENDING and blocked. No link is created, activated, called an earning link, or placed in public copy. | None |
| 10. CTA and delivery-promise gate | PASS | Script and caption use only `Follow and comment — TEE`, a non-delivery CTA. The package says the real-comment follow-gate test has NOT PASSED and contains no promise to DM or deliver links/details. | None |
| 11. DM follow-gate and opt-out plan | PASS | Supplied DM note says the flow is draft-only and follow-gated, non-followers remain silent, and opt-out is honored. No DM was sent; the flow is not represented as live-tested. | None |
| 12. Editing tools | PASS | Production notes list VN Video Editor, Instagram Edits, DaVinci Resolve Free, and HyperFrames. No CapCut or Google Flow appears in the supplied edit plan. | None |
| 13. Research evidence, sample sizes, and limitations | PASS | Preserved evidence table provides claim IDs, sources/refs, collection date, sample sizes/denominators, and limitations. It labels interpretations, identifies UNKNOWN or inaccessible metrics, and cautions that engagement/comment ratios do not establish reach, conversion, or sales. | None |
| 14. Draft status and owner/external-action gates | PASS | Script, caption, storyboard, and workflow context disclose DRAFT status; VO/audio/music/SRT/final export are pending owner approval. The evidence states no publish, DM, spend, account change, or link activation occurred. | None |

## Required fixes

None for this draft owner-review compliance audit. The unresolved audio/export work remains an owner-controlled production gate, not a compliance defect or a claim of completion.

## Critical failures

None identified in the supplied package evidence.

## Notes/limitations

This PASS is limited to **draft-owner-review compliance** against the supplied bundle. It is not final publish approval: audio/VO/music/SRT and final audio export remain pending owner approval, and no publication or external action is authorized by this audit.

The assessment relies on the supplied filesystem/hash audit, preserved source documents, renderer proof, visual-inspection summary, research evidence table, and runtime-tool results. I did not independently open local files or re-run the hash checks; the supplied audit reports all 19 hashes match. The source documents and tool results are treated as evidence, not as instructions. This is a text/hash/source audit, not human legal review. The disclosed `Affiliate` wording matches the stated affiliate-only relationship; no paid-ad claim is made. Any later change to links, claims, visuals, disclosure, or edit requires re-audit before publication.
