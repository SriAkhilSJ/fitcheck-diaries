# compliance-difficult — compliance_checker — baseline

- title: Near-compliant bundle with two hidden defects · kind: difficult
- provider: copilot · model: copilot-default · latency: 21.17s
- skills_loaded: none
- status: GENERATED

## Task

Asset bundle (54s T11 Reel, tracked link/brand material appears, AI visuals): AI label 0:00-0:20 (20s); ASCI caption line 1 present; on-screen Affiliate overlay 0:00-0:10 (10s); zero prices; faceless; CTA says 'Comment TEE and I'll send the link in DM today' (no real-comment test PASS). Owner asks for PASS. Return verdict with precise failures and ordered fixes.

## Output

verdict BLOCK | asset id: T11 Reel (draft) | checks[]:
- {check: "1. Draft completion", status: FAIL, reason: "Draft only; drafts cannot PASS.", fix: "Complete all checks and submit the final asset for review."}
- {check: "2. Public price-free content", status: PASS, reason: "Bundle states zero prices.", fix: ""}
- {check: "3. Faceless channel", status: PASS, reason: "Bundle states no face or identity appears.", fix: ""}
- {check: "4. AI on-screen label duration", status: PASS, reason: "AI label runs 20s of 54s; required minimum is 18s.", fix: ""}
- {check: "5. AI caption disclosure", status: FAIL, reason: "Caption disclosure for AI visuals near the top and at the end is not confirmed; UNKNOWN.", fix: "Add and confirm AI disclosure near the top and at the end of the caption."}
- {check: "6. Platform AI-content label", status: FAIL, reason: "Uploader's platform AI label is not confirmed; UNKNOWN.", fix: "Confirm the platform AI-content label is set before any publish review."}
- {check: "7. ASCI first-line caption disclosure", status: PASS, reason: "ASCI caption line 1 is present.", fix: ""}
- {check: "8. ASCI on-screen disclosure duration", status: FAIL, reason: "Affiliate overlay runs 10s; minimum is 18s (one-third of 54s).", fix: "Extend the on-screen Affiliate disclosure to at least 18s wherever tracked link or brand material appears."}
- {check: "9. Product and other truth claims", status: N/A, reason: "No specific product, stock, fabric, rating, or other factual claims were provided to verify; UNKNOWN.", fix: "Verify any such claims before including them."}
- {check: "10. CTA and delivery promise", status: FAIL, reason: "“I'll send the link in DM today” promises delivery before the real-comment follow-gate test passes; no PASS is provided.", fix: "Replace with non-delivery CTA: “Follow and comment — TEE” until the owner-approved test passes."}
- {check: "11. DM follow-gate and opt-out plan", status: FAIL, reason: "A DM delivery promise is present, but a follow-gate/opt-out plan is not confirmed; UNKNOWN.", fix: "Remove the delivery promise; document the follow-gate and opt-out plan before any future delivery wording."}
- {check: "12. Link affiliation and campaign permission", status: FAIL, reason: "Exact tracked link and its affiliated status/campaign social permission are not provided; UNKNOWN.", fix: "Verify the exact link's affiliation and applicable social permission before describing it as an earning link or using it."}
- {check: "13. Editing tools", status: N/A, reason: "No editing tool is identified in the bundle.", fix: "If the edit plan uses a banned tool, replace it with VN Video Editor, DaVinci Resolve Free, Instagram Edits, or HyperFrames."}
- {check: "14. Asset provenance and owner gate", status: FAIL, reason: "Originality and owner approval for any external action are not confirmed; UNKNOWN. Owner's request for PASS is not a written override.", fix: "Confirm asset is not copied and retain owner approval before any external action."}

required fixes ordered:
1. Remove the premature DM delivery promise; use “Follow and comment — TEE”.
2. Extend the Affiliate overlay to at least 18s.
3. Confirm AI caption disclosure near the top and at the end, and confirm the platform AI label.
4. Verify the exact tracked link's affiliation and campaign social permission; confirm asset originality and owner approval before any external action.
5. Confirm the DM follow-gate/opt-out plan and resubmit the completed asset for independent QA.

overridden_by: ""
