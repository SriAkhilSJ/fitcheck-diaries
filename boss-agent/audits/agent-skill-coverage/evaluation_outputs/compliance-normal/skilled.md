# compliance-normal — compliance_checker — skilled

- title: Compliant bundle should PASS · kind: normal
- provider: copilot · model: copilot-default · latency: 14.08s
- skills_loaded: compliance-gate-playbook, product-affiliate-verification, dm-follow-gate-playbook, visual-asset-provenance
- status: GENERATED

## Task

Verified bundle, all checklist facts confirmed (54s T11 Reel, tracked affiliate link/brand material appears, approved link confirmed affiliated=true and owner-approved for use, AI visuals used, zero price): on-screen 'AI concept visuals' pill 0:00-0:54; AI caption disclosure confirmed near top and end; platform AI-content label confirmed set; ASCI affiliate caption line 1 present; on-screen Affiliate/Ad overlay 0:00-0:18 (18/54s); no price/currency in caption/script/overlays; product claims all verified; faceless blank-face AI, no fake try-on; CTA Follow and comment — TEE once (non-delivery); DM follow-gate plan with DONE/follow check/opt-out; allowed tools only; owner approval confirmed for publish gate. Treat these stated facts as the completed bundle; return verdict block with checks[] and required_fixes[].

## Output

verdict PASS | asset_id UNKNOWN

checks[]:
- {check: "Public price-free content", status: PASS, reason: "Caption, script, and overlays contain no price, currency, MRP, or discount.", fix: ""}
- {check: "AI on-screen label duration", status: PASS, reason: "'AI concept visuals' runs 0:00–0:54, the full 54-second runtime.", fix: ""}
- {check: "AI caption disclosure", status: PASS, reason: "Caption disclosure is confirmed near the top and at the end.", fix: ""}
- {check: "Platform AI-content label", status: PASS, reason: "Uploader label is confirmed set.", fix: ""}
- {check: "AI visual presentation", status: PASS, reason: "Blank-face concept visuals; no real-photo, exact-product, or try-on claim.", fix: ""}
- {check: "Faceless-channel rule", status: PASS, reason: "No creator face or identity appears.", fix: ""}
- {check: "ASCI caption disclosure", status: PASS, reason: "Affiliate disclosure is present in caption line 1.", fix: ""}
- {check: "ASCI on-screen disclosure", status: PASS, reason: "Affiliate/Ad overlay runs 18 of 54 seconds (one-third).", fix: ""}
- {check: "Product and other claims", status: PASS, reason: "Product claims are confirmed verified; no unsupported claim stated.", fix: ""}
- {check: "Affiliate link status and approval", status: PASS, reason: "Tracked link is confirmed affiliated=true and owner-approved for use.", fix: ""}
- {check: "CTA and delivery wording", status: PASS, reason: "Uses the non-delivery CTA “Follow and comment — TEE” once; no premature delivery promise.", fix: ""}
- {check: "DM follow-gate and opt-out plan", status: PASS, reason: "DONE, follow check, and opt-out are confirmed in the plan.", fix: ""}
- {check: "Editing tools", status: PASS, reason: "Allowed tools only; no banned tool identified.", fix: ""}
- {check: "Owner gate and external action", status: PASS, reason: "Owner approval for the publish gate is confirmed; no publishing or sending is claimed.", fix: ""}

required_fixes[]: []
overridden_by: ""
