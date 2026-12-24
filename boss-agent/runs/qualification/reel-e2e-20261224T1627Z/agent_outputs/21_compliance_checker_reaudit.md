<!-- agent_id=compliance_checker label=21_compliance_checker_reaudit generated_at=2026-12-24T16:59:52+00:00 provider=copilot model=copilot-default latency_s=90.656 -->
<!-- skills_loaded=compliance-gate-playbook,product-affiliate-verification,dm-follow-gate-playbook,visual-asset-provenance -->
<!-- tool_calls=[{"tool": "read_truth", "args": {}, "ok": true, "error": ""}, {"tool": "content_brief", "args": {}, "ok": true, "error": ""}, {"tool": "list_selected_products", "args": {}, "ok": true, "error": ""}] -->
<!-- guardrail_errors=[] -->
# Compliance Audit — 3 BASICS → 5 LOOKS (Re-audit v2)

**Verdict:** FIX  
**asset_id:** fc-reel-r01  
**overridden_by:**  

## Checks

| check | status | reason (cite manifest/source/evidence) | fix |
|---|---|---|---|
| 1. Product authenticity/claims | PASS | Script and caption limit product descriptions to the listed basics: white tee, black regular-fit jeans, white polo. Supplied product truth supports these descriptions; size and stock remain UNKNOWN. Generic outfit pieces are identified as styling ideas, not verified products. No exact-product image or personal-use claim is made. The Levi’s live recheck is BLOCKED/TIMEOUT, so its prior truth record is not a live availability check. | None for the current copy. Keep fit, sizes, stock, and availability claims out unless verified. |
| 2. Visual provenance/rights/no-face/no-try-on/no-logos/labels | PASS | Manifest lists 18 PNGs as `programmatic_illustration`, `owned_original_generated`, `ai_flag=False`, labels required, `verified_ready`; the preview is separately listed as owned. Supplied filesystem audit reports existence and matching SHA-256 for each listed file. Renderer source says it uses Pillow shapes and fonts, no external images or user photos, and all six layouts call `draw_persistent`; dispatch routes each asset through a layout. Supplied visual inspection reports no faces, logos, prices, or try-ons in inspected frames. | None based on the supplied provenance and source evidence. |
| 3. AI disclosure | PASS | Renderer and manifest evidence describe original programmatic, non-AI illustrations; the AI image route is reported blocked/empty and no AI image generated. Therefore AI-specific labeling and platform AI-content labeling are not triggered. The concept disclaimer accurately states these are not real photos or try-ons. | None unless AI visuals are later introduced; then re-audit caption, on-screen label duration, and platform label. |
| 4. Affiliate disclosure caption + on-screen ≥18s | FIX | Caption line 1 is `Disclosure: Affiliate links may earn a commission.` Renderer proof shows `Ad/Affiliate` drawn persistently; provenance label plan reports 0:00–0:54 (54 seconds), exceeding 18 seconds. The disclosure is present, but the combined `Ad/Affiliate` wording leaves the ad-versus-affiliate characterization to confirm under the required escalation rule. | Owner/compliance reviewer to confirm the exact on-screen wording for this campaign; retain the caption disclosure and at least 18 seconds of approved overlay. |
| 5. Copyright/copying | PASS | Renderer proof describes original programmatic drawings with no network or external-image inputs. The supplied visual inspection reports no competitor or merchant imagery; no copied asset is identified in the provenance summary. | None indicated by the supplied evidence. |
| 6. Misleading representations | PASS | Script, caption, and storyboard call the visuals concepts/illustrations and explicitly deny real-photo or try-on status. Generic garments and accessories are described as styling ideas; no creator-wore-it, endorsement, exact branded appearance, or delivery claim appears. | None for current copy. Preserve the concept distinction in the final export. |
| 7. CTA truthfulness, single non-delivery CTA | PASS | Script and caption use one CTA: `Follow and comment — TEE`. Script specifies it is the only CTA beat; caption quality check says it appears once. No link, details, or DM delivery promise is made. | None. |
| 8. Brand/audience | PASS | The five looks are framed for college, internship, evening, and weekend styling. Supplied copy contains no body-shaming or “cheap/sasta” claim and no unsupported brand claim for generic props. | None indicated. |
| 9. Price-free public content | PASS | Supplied script and caption state no public price, currency, MRP, discount, rating, or URL; the listed public text contains none. Private truth results include prices, but those are not placed in the public script, caption, or visual plan. | Keep private truth details out of the public edit and copy. |
| 10. Unauthorized actions | PASS | Bundle reports no publishing, commenting, DM, spend, account configuration, link activation, merchant contact, or owner-gate change. Materials remain drafts; audio approval is pending. | Owner approval is required before any external action. |
| 11. Product-claim/link status | PASS | Beyoung links are reported affiliated=true and social-allowed, but not approved/live; no link is created or used. Levi’s is affiliated=false/`UNTRACKED_PENDING` and blocked. No link is called an earning link and no public link claim appears. | Do not activate or describe any link as approved/earning without its required status and owner approval. |
| 12. Editing/visual package honesty | FIX | Supplied ffprobe reports a 54.000-second, 1080×1920, 30-fps silent H.264 preview with 1,620 frames; it is correctly marked preview-only, not publish-ready. Audio/VO/music and final export are pending. Also, the request describes a “36-file” manifest, but the supplied manifest contains 18 PNG rows plus one MP4 row (19 listed files); provenance summary also says 19 assets. | Reconcile the stated file count with the manifest/audit scope. Complete and review audio and final export before any publish-ready status. |
| 13. Research/claims QA | PASS | Evidence table identifies sources, collection date, sample sizes, and limitations. Count ratios are consistent: 57/175 = 32.6%; 52/175 = 29.7%; 16/175 = 9.1%; 50/175 = 28.6%. It labels competitor engagement as association, not reach or sales, and marks unavailable views/conversions/commission UNKNOWN. C01–C08 cite the preserved inventory, coding, and Phase 1/2 documents. | Keep these caveats and UNKNOWN labels if research is reused; do not imply causal performance or sales. |
| 14. DM follow-gate/opt-out | PASS | CTA is non-delivery and the bundle explicitly says the real-comment follow-gate test has NOT PASSED. No public delivery promise or DM was made. DM plan is draft-only, with follow-gating, silent non-follower handling, and opt-out honored. | No delivery wording until the real-comment test passes and the owner approves. |

## Required fixes

1. Have the owner/compliance reviewer resolve whether `Ad/Affiliate` is the appropriate on-screen disclosure wording for this campaign; preserve the first-line caption disclosure and required overlay duration.
2. Reconcile the “36-file” description against the 19 files listed and audited.
3. Keep the asset in draft status until owner audio approval, audio/export completion, and final-export review.

## Critical failures

None identified in the supplied bundle. No written override was supplied or recorded.

## Notes/limitations

This is a text-file/hash/source audit based on the supplied manifest, filesystem audit results, renderer excerpts, ffprobe result, provenance summary, truth records, and research evidence table. It is not a human legal review; the disclosure-wording question remains for owner/compliance confirmation. Audio and final export are still pending. No claim is made that this audit published, sent, spent, independently opened the local files, or approved an external action.
