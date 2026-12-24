<!-- agent_id=compliance_checker label=20_compliance_checker generated_at=2026-12-24T16:57:35+00:00 provider=copilot model=copilot-default latency_s=36.562 -->
<!-- skills_loaded=compliance-gate-playbook,product-affiliate-verification,dm-follow-gate-playbook,visual-asset-provenance -->
<!-- tool_calls=[{"tool": "read_truth", "args": {}, "ok": true, "error": ""}, {"tool": "content_brief", "args": {}, "ok": true, "error": ""}, {"tool": "list_selected_products", "args": {}, "ok": true, "error": ""}, {"tool": "product_images", "args": {"sku_id": "levis_white_tee"}, "ok": true, "error": ""}, {"tool": "product_images", "args": {"sku_id": "beyoung_black_jeans"}, "ok": true, "error": ""}, {"tool": "product_images", "args": {"sku_id": "beyoung_white_polo"}, "ok": true, "error": ""}] -->
<!-- guardrail_errors=[] -->
# Compliance Audit — 3 BASICS → 5 LOOKS
**Verdict:** BLOCK  
**asset_id:** fc-reel-r01  
**overridden_by:**

## Checks

| check | status PASS\|FAIL\|N/A | reason | fix |
|---|---|---|---|
| 1. Product authenticity / claims | PASS | The cited truth result supports the tee, jeans, and polo details used in the copy. Generic props are identified as styling ideas with unknown brand/material; stock and sizes are not claimed. Levi’s live recheck was blocked, so the supplied prior truth is the limit of available verification. | None for the stated copy; do not add unverified facts. |
| 2. Visual provenance | FAIL | The bundle describes 18 locally rendered PNGs and a silent preview, but the individual image files, preview, hashes, and inspectable provenance records are not available here. The self-description alone does not let me verify rights, no-face/no-try-on, no logos, or the labels on every frame. | Provide the actual 18 PNGs and preview plus provenance evidence; inspect each asset and confirm labels across at least 18 seconds of the 54-second Reel. |
| 3. AI disclosure | PASS | The supplied account says no AI images were generated and the prompt-only pack was not executed. The concept label is distinct from an AI claim; no platform AI flag is required for the described programmatic illustrations. | If AI is later used, label it accurately on-screen for at least 18 seconds and in the caption, and set the platform AI label as required. |
| 4. Affiliate disclosure | PASS | Caption line 1 is “Disclosure: Affiliate links may earn a commission.” The edit description specifies “Ad/Affiliate” for the full 54 seconds, exceeding 18 seconds; the spoken disclosure is placed within the first 10 seconds. This is conditional on confirming the actual frames. | Confirm against rendered frames before any export or publish decision. |
| 5. Copyright / copying | FAIL | The script and caption supplied read as original, and the bundle says no competitor assets were used. But actual frames and source/provenance evidence are unavailable, so copying, branding, and third-party asset use cannot be independently ruled out. | Supply the actual assets and provenance/source records for review. |
| 6. Misleading representations | PASS | The copy does not make results, testimonial, urgency, “best/#1,” guaranteed transformation, body-shaming, medical, or income claims. Research is described as associational and its unavailable metrics are marked UNKNOWN. | None for the supplied copy. |
| 7. CTA truthfulness | PASS | The only CTA is “Follow and comment — TEE.” No delivery, DM, link, or details promise appears; the real-comment test is stated as not passed. | Keep the CTA unchanged unless the test passes and the owner approves any delivery wording. |
| 8. Brand consistency / audience suitability | PASS | The package targets Indian menswear and uses Hinglish/English styling guidance. No minors, medical claims, or income claims appear in the supplied copy. | None. |
| 9. Price-free public content | PASS | The supplied public script, caption, and described visual text contain no price, currency, MRP, discount, rating, URL, or link. Prices in the private truth result are not public copy. Actual image files remain uninspected. | Keep all price and link information out of public content and verify the actual frames. |
| 10. Unauthorized actions | PASS | The package states no publishing, DM, comment, spend, account change, link creation, merchant contact, or gate change; budget is INR 0. The DM plan and experiment are draft/planned only. | None; retain the owner approval gate. |
| 11. Product-claim / link status | PASS | Beyoung links are described as affiliated but not approved/live for this Reel; Levi’s is pending/unaffiliated and blocked. No link is sent or called an earning link in public copy. | Do not use any link until approval and status are confirmed. |
| 12. Editing / visual package honesty | PASS | The preview is expressly described as silent, with VO/music missing and no publish-ready export. The package does not claim completed audio or tool execution. | Complete and review audio/export only through an allowed tool after owner approval. |
| 13. Research / claims QA | FAIL | The bundle states a sample of 18 Reels and 175 top comments, but supplies no citations, source records, or sampling details to verify those counts or limitations. It appropriately avoids claiming competitor AI-label absence or causal effects; that does not verify the sample figures. | Provide citations/source records and sampling method; verify counts and retain UNKNOWN for inaccessible metrics. |
| 14. DM follow-gate / opt-out plan | PASS | The bundle says the flow is draft-only, follow-gated, silent for non-followers, and honors opt-out; no delivery promise or DM execution is present. No live-test pass is claimed. | Keep it draft-only; do not promise or send delivery before the real-comment test passes and owner approval. |

## Required fixes

1. Supply the actual 18 PNG frames, silent preview, and provenance/source evidence; independently inspect the visuals, rights, and persistent labels.
2. Supply citations and sampling details for the stated 18-Reel / 175-comment research sample; verify the counts and limitations.
3. Re-run the visual and research checks against those materials before changing the verdict.

## Critical failures

- Visual provenance and frame-level compliance are not independently verifiable from the supplied descriptions alone.
- Research sample counts and citations are not verifiable from the supplied bundle.

## Notes/limitations

This is a draft audit based on the provided text and runtime results, not a verification of local files. The truth result supports the stated product facts but includes private prices that must remain out of public content. No owner override is recorded.
