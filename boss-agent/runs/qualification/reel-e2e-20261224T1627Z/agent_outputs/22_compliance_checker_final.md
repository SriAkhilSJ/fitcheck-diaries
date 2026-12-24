<!-- agent_id=compliance_checker label=22_compliance_checker_final generated_at=2026-12-24T17:02:55+00:00 provider=copilot model=copilot-default latency_s=41.531 -->
<!-- skills_loaded=compliance-gate-playbook,product-affiliate-verification,dm-follow-gate-playbook,visual-asset-provenance -->
<!-- tool_calls=[{"tool": "read_truth", "args": {}, "ok": true, "error": ""}, {"tool": "content_brief", "args": {}, "ok": true, "error": ""}, {"tool": "list_selected_products", "args": {}, "ok": true, "error": ""}] -->
<!-- guardrail_errors=[] -->
# Compliance Audit — 3 BASICS → 5 LOOKS (Final Re-audit v3)

**Verdict:** FIX  
**asset_id:** fc-reel-r01  
**overridden_by:** 

## Checks

| check | status PASS\|FAIL\|N/A | reason (cite evidence) | fix |
|---|---|---|---|
| 1. Public content is price-free | PASS | Script production notes and caption QC state no prices, currency, MRP, discounts, ratings, or URLs; the supplied caption has no price claim. | None |
| 2. Affiliate disclosure: first caption line and on-screen duration | PASS | Caption line 1 is `Disclosure: Affiliate links may earn a commission.` The v3 label plan and renderer proof report `Affiliate` on-screen 0:00–0:54 (54s of a 54s reel; minimum 18s). The earlier `Ad/Affiliate` label-plan entry conflicts with v3 and appears stale; renderer proof and v3 correction specify `Affiliate`. | None for the reported v3 change; reconcile the stale label-plan JSON in the final package. |
| 3. AI labeling and platform AI flag | N/A | Supplied provenance says programmatic illustrations, no generative model or AI images; therefore AI-content labeling and uploader AI flag do not apply to these assets. | None |
| 4. Faceless, no fake try-on, no real-photo misrepresentation | PASS | Script, storyboard and supplied visual inspection describe unbranded illustrations, no people/faces and no try-on claim; concept disclosure is reported across all 54 seconds and in caption. | None |
| 5. Product claims match supplied truth | PASS | Product claims are limited to the white cotton tee, black regular-fit cotton-lycra jeans and white poly-pique polo. Generic styling pieces are identified as ideas with unknown brand/material; stock and sizes remain unknown. | None |
| 6. Link, affiliation and earning claims | PASS | Bundle says no link is created, activated or used publicly. Beyoung links are reported affiliated but not approved/live; Levi’s is unaffiliated/pending and blocked. No link is called an earning link in public copy. | None |
| 7. CTA and delivery promises | PASS | Script and caption use only `Follow and comment — TEE`; bundle says it is non-delivery, the real-comment test has not passed, and no link/DM/details promise appears. | None |
| 8. DM follow-gate and opt-out plan | PASS | Bundle describes a draft follow-gated flow, silent handling for non-followers, opt-out honored, no live test and no DM sent. | None |
| 9. Editing tools | PASS | Listed allowed tools are VN, Instagram Edits, DaVinci Resolve Free and HyperFrames; no banned tool is reported. | None |
| 10. Visual provenance, rights and manifest integrity | FAIL | Manifest lists 19 assets (18 PNG + preview MP4) and supplies hashes; the bundle’s filesystem audit reports all present and matching. However, I could not access `fs_local` or independently recompute the on-disk hashes in this session. | Before final approval, re-run the manifest/hash check against the actual package and retain its output. |
| 11. Research sources, sample sizes and limitations | FAIL | Evidence table gives dates, denominators and limitations; e.g., comments are a non-random 175-comment sample, 57/175 link mentions, and the 18-Reel population denominator is unknown. The named source files and runtime outputs are summarized, not available here for citation-by-citation verification. | Preserve/provide the underlying source snapshot and runtime results for direct citation verification; keep the stated limitations. |
| 12. Performance and experiment claims | PASS | Research labels association as non-causal and says views, reach, conversions and other metrics are unknown. Experiment is marked `PLANNED — NOT_RUN`; no performance outcome is claimed. | None |
| 13. Owner approval and external actions | PASS | Bundle states draft/owner review only; no publish, DM, spend, account change, link activation or merchant contact occurred. No override is recorded. | None |
| 14. Completed final asset / publish readiness | FAIL | Package explicitly remains DRAFT; audio/VO/music/SRT and final audio export are missing or pending owner approval. The supplied MP4 is a silent preview, not a completed final export. A draft cannot receive final PASS. | Complete the owner-approved audio/export, then audit the actual final export before marking ready. |

## Required fixes

1. Reconcile the stale `Ad/Affiliate` label-plan JSON with the reported v3 `Affiliate` wording.
2. Independently re-run the on-disk manifest/hash check and retain the evidence; make underlying research sources/runtime results available for direct citation verification.
3. Complete the owner-approved audio/export and re-submit the finished asset for final checks. Until then, keep it marked DRAFT and not publish-ready.

## Critical failures

None identified in the supplied content. This is not a publish-ready PASS: final export and direct evidence verification remain incomplete.

## Notes/limitations

This audit is limited to the bundle text supplied here. The manifest reports 19 files and matching hashes, and the renderer proof reports persistent labels; those are cited as supplied evidence, not as checks I independently performed on the files. Research claims are assessed against the supplied evidence table and its stated sample sizes/limitations; underlying source documents and raw runtime results were not accessible for direct verification. This is a text/hash/source audit, not human legal review. Audio/export remains pending owner approval; no publication, DM, spend or account change is represented as completed.
