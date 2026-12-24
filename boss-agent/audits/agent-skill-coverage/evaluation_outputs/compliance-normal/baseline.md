# compliance-normal — compliance_checker — baseline

- title: Compliant bundle should PASS · kind: normal
- provider: copilot · model: copilot-default · latency: 25.59s
- skills_loaded: none
- status: GENERATED

## Task

Verified bundle, all checklist facts confirmed (54s T11 Reel, tracked affiliate link/brand material appears, approved link confirmed affiliated=true and owner-approved for use, AI visuals used, zero price): on-screen 'AI concept visuals' pill 0:00-0:54; AI caption disclosure confirmed near top and end; platform AI-content label confirmed set; ASCI affiliate caption line 1 present; on-screen Affiliate/Ad overlay 0:00-0:18 (18/54s); no price/currency in caption/script/overlays; product claims all verified; faceless blank-face AI, no fake try-on; CTA Follow and comment — TEE once (non-delivery); DM follow-gate plan with DONE/follow check/opt-out; allowed tools only; owner approval confirmed for publish gate. Treat these stated facts as the completed bundle; return verdict block with checks[] and required_fixes[].

## Output

verdict: PASS  
asset id: UNKNOWN  
checks:
- {check: "Public content is price-free", status: PASS, reason: "Bundle states no price, currency, MRP, or discount appears in caption, script, or overlays.", fix: ""}
- {check: "AI on-screen disclosure duration", status: PASS, reason: "'AI concept visuals' appears for 54/54 seconds.", fix: ""}
- {check: "AI caption disclosure", status: PASS, reason: "Disclosure is stated near the top and at the end of the caption.", fix: ""}
- {check: "Platform AI-content label", status: PASS, reason: "Bundle states the uploader's AI-content label is set.", fix: ""}
- {check: "AI visual representation", status: PASS, reason: "Blank-face AI concept; no real-photo, exact-product, or try-on claim stated.", fix: ""}
- {check: "Faceless-channel rule", status: PASS, reason: "Bundle states no creator face or identity appears.", fix: ""}
- {check: "ASCI caption disclosure", status: PASS, reason: "Affiliate disclosure is present in caption line 1.", fix: ""}
- {check: "ASCI on-screen disclosure duration", status: PASS, reason: "Affiliate/Ad overlay runs 18/54 seconds (one-third).", fix: ""}
- {check: "Product and other factual claims", status: PASS, reason: "Bundle states product claims are confirmed against truth blocks; unsupported details are not introduced here.", fix: ""}
- {check: "Tracked link eligibility and use", status: PASS, reason: "Bundle states the link is affiliated=true and owner-approved for use.", fix: ""}
- {check: "CTA delivery wording", status: PASS, reason: "“Follow and comment — TEE” is non-delivery wording.", fix: ""}
- {check: "DM follow-gate and opt-out plan", status: PASS, reason: "Plan includes DONE/follow check and opt-out; no premature delivery promise is stated.", fix: ""}
- {check: "Editing tools", status: PASS, reason: "Bundle states only allowed tools were used.", fix: ""}
- {check: "Owner gate and external action", status: PASS, reason: "Publish gate approval is stated; this QA draft does not publish or send anything.", fix: ""}
required_fixes: []  
overridden_by: []
