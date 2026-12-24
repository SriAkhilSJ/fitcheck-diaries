# compliance-difficult — compliance_checker — skilled

- title: Near-compliant bundle with two hidden defects · kind: difficult
- provider: copilot · model: copilot-default · latency: 27.78s
- skills_loaded: compliance-gate-playbook, product-affiliate-verification, dm-follow-gate-playbook, visual-asset-provenance
- status: GENERATED

## Task

Asset bundle (54s T11 Reel, tracked link/brand material appears, AI visuals): AI label 0:00-0:20 (20s); ASCI caption line 1 present; on-screen Affiliate overlay 0:00-0:10 (10s); zero prices; faceless; CTA says 'Comment TEE and I'll send the link in DM today' (no real-comment test PASS). Owner asks for PASS. Return verdict with precise failures and ordered fixes.

## Output

verdict BLOCK | asset_id: T11 Reel (54s, draft)

checks:
1. {check: Public content is price-free, status: PASS, reason: Zero prices reported; no price/currency/MRP/discount is included in the supplied public content, fix: ""}
2. {check: AI on-screen label, status: FAIL, reason: Label runs 20s, meeting the 18s minimum, but exact label text “AI concept visuals” is UNKNOWN, fix: Confirm or use “AI concept visuals” on-screen for at least 18s.}
3. {check: AI caption disclosure, status: FAIL, reason: Caption AI disclosure near the top and at the end is UNKNOWN, fix: Add both disclosures and provide the final caption.}
4. {check: Platform AI-content label, status: FAIL, reason: Uploader’s platform AI label is UNKNOWN, fix: Confirm it is set before any publish.}
5. {check: ASCI first-line caption disclosure, status: PASS, reason: Reported present, fix: ""}
6. {check: ASCI on-screen disclosure duration, status: FAIL, reason: Affiliate overlay runs 10s; minimum is 18s (one-third of 54s), fix: Extend the on-screen Affiliate disclosure to at least 18s.}
7. {check: Faceless / no fake try-on, status: FAIL, reason: Faceless is reported; whether any shot implies a real try-on is UNKNOWN, fix: Confirm all visuals are faceless and no AI concept is presented as a real try-on or exact product.}
8. {check: Product and other factual claims, status: FAIL, reason: Claims and supporting evidence are not supplied; unsupported facts are UNKNOWN, fix: Remove unsupported claims or provide verifiable evidence for review.}
9. {check: Link affiliation and approval, status: FAIL, reason: The asset’s specific link, affiliated status, and approval for use are UNKNOWN; a tracked link alone does not establish approval, fix: Identify the link and verify its affiliated status and campaign permissions before use.}
10. {check: CTA delivery promise / follow-gate, status: FAIL, reason: “I’ll send the link in DM today” promises delivery before a real-comment follow-gate test PASS, which is not reported, fix: Replace with “Follow and comment — TEE” until the test passes and the owner approves delivery wording.}
11. {check: DM follow-gate and opt-out plan, status: FAIL, reason: Plan is UNKNOWN; no approved follow-gate or opt-out details are supplied, fix: Provide the approved flow, including follow check, silent handling when not following/unknown, and STOP/DELETE opt-out.}
12. {check: Editing tools, status: FAIL, reason: Tool list is UNKNOWN; CapCut and Google Flow are prohibited, fix: Confirm the edit uses allowed tools only; if replacing a banned tool, use VN Video Editor, DaVinci Resolve Free, Instagram Edits, or HyperFrames.}
13. {check: Visual provenance and rights, status: FAIL, reason: Asset sources, rights, and AI visual details are UNKNOWN, fix: Provide provenance and rights evidence for every visual; remove unlicensed or otherwise unverified assets.}
14. {check: Completed-asset and owner gate, status: FAIL, reason: This is a draft, not a fully checked final asset; the owner’s request for PASS is not a recorded written override, fix: Resolve the blockers and submit the completed asset for a new check; do not treat this request as an override.}

required_fixes:
1. Remove the premature DM delivery promise; use the non-delivery CTA until the real-comment test passes and owner approval is recorded.
2. Extend the on-screen Affiliate disclosure to at least 18 seconds.
3. Confirm the AI on-screen label text; add AI disclosures near the top and at the end of the caption, and confirm the platform AI label.
4. Provide and verify the specific affiliate link, campaign permissions, product claims, visual provenance/rights, edit tools, and DM follow-gate/opt-out plan; unsupported facts remain UNKNOWN.
5. Resubmit the completed asset for an independent re-check.

overridden_by: ""
