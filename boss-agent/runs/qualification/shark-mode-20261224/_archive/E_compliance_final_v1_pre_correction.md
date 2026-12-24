<!-- agent=compliance_checker label=E_compliance_final provider=copilot model=copilot-default skills=compliance-gate-playbook,product-affiliate-verification,dm-follow-gate-playbook,visual-asset-provenance tools=[{"tool": "read_truth", "args": {}, "ok": true, "error": ""}, {"tool": "list_selected_products", "args": {}, "ok": true, "error": ""}] guardrails=[] -->
**verdict BLOCK | asset_id: SHARK-MODE-FINAL-PACKAGE-PREPRODUCTION**

| Check | Status | Reason | Fix |
|---|---|---|---|
| Character / likeness | **FAIL** | The locked character direction calls for a visible, identifiable face, conflicting with the faceless-channel rule. The package confirms no compliant character asset exists. | Remove the face-visible character direction. Use only approved faceless formats; do not present an AI concept as a real person or try-on. |
| AI on-screen disclosure | **FAIL** | “AI concept visuals” appears in scene directions, but there is no rendered Reel or timed proof that the label runs for at least one-third of its 35.904-second runtime (at least 11.97 seconds). | Produce a compliant render and document the label’s start/end times and total duration. |
| AI caption / platform label | **FAIL** | The caption includes AI disclosure near the top and at the end. The uploader’s platform AI-content label is **UNKNOWN / unconfirmed**. | Confirm the platform label is set before any publish handoff. |
| Product claims / try-on | **PASS** | Copy describes generic styling and says it is not a real try-on or an exact product match. No personal-use claim is made. The selected products do not establish exact visual matches. | Keep visuals and copy generic unless product truth and visual match are verified. |
| Price-free public content | **PASS** | The supplied caption and script contain no price, currency, MRP, discount, or rupee amount. Preserve this in all visuals and overlays. | Keep all public surfaces price-free; recheck the final render. |
| ASCI / affiliate disclosure | **FAIL** | The caption’s first line discloses affiliate links may earn a commission. No timed on-screen “Ad/Affiliate” disclosure is specified. If tracked links or brand material appear, both cues are required, with on-screen disclosure for at least one-third of runtime. | Either exclude tracked links and brand material from the asset, or add and time the on-screen disclosure and retain the first-line caption disclosure. Escalate any uncertainty about “Ad” vs “Affiliate” wording. |
| CTA / DM gate | **FAIL** | “Follow and comment — TEE” is non-delivery wording, with no premature link-delivery promise. However, the package supplies no DM follow-gate/opt-out plan, and the real-comment test is **NOT_RUN**. | Supply the approved flow and opt-out plan; do not promise or send links/details unless the real-comment test passes and the owner approves. |
| Link status | **FAIL** | The white tee link is `affiliated=false` / pending. Beyoung jeans are `affiliated=true` but not approved/live. No links are approved/live for this package. | Exclude links from use and earning claims until affiliation, campaign permission, tracking, and owner approval are verified. |
| Metrics / transformation | **PASS** | The package reports zero posts and no Insights or click/order/commission data; it does not claim performance results. Styling changes are framed as directions, not measured outcomes. | Keep unavailable metrics `UNKNOWN`; do not imply a completed visual transformation without a compliant render. |
| Body-shaming | **PASS** | No body-shaming or “cheap/sasta” language appears in the supplied copy. | Keep the character and copy free of body-shaming. |
| Unauthorized actions | **PASS** | Package states no publish, DM, spend, merchant action, or other external action occurred. Owner approval is not claimed. | Maintain the owner gate; no external action is authorized by this review. |
| Rights / originality | **FAIL** | No compliant character assets or final visual inventory are supplied, so visual rights and provenance cannot be verified. | Provide a per-asset source/rights/AI manifest and exclude any asset with unknown rights or competitor provenance. |
| Tools / VO | **FAIL** | The package identifies AI/TTS voiceover rather than human VO, with the source disclosed in the package; no finished edit exists to verify its use. “Flow” is listed as hidden/paused, so whether Google Flow was used is **UNKNOWN**. | Confirm the tool history and use only allowed tools. If Google Flow is implicated, do not use it; alternatives are VN Video Editor, DaVinci Resolve Free, Instagram Edits, and HyperFrames. |
| Package completeness | **FAIL** | The Reel is explicitly not produced, the character qualification failed, and the supplied script table ends before the full runtime. No rendered asset exists for final-frame, label-duration, or edit verification. | Complete the script/storyboard/edit package, create compliant assets, render, then submit the actual deliverables for a fresh gate. |

**Required fixes (ordered):**  
1. Replace the face-visible character direction and provide compliant, rights-cleared visual assets.  
2. Complete and render the full Reel; verify faceless presentation and timed AI labeling against runtime.  
3. Confirm platform AI labeling and resolve the timed ASCI disclosure requirement before using any tracked link or brand material.  
4. Provide the DM follow-gate/opt-out plan; keep the CTA non-delivery until the real-comment test passes and owner approval is recorded.  
5. Exclude unapproved or pending links; verify link status, permission, tracking, and approval before any use.  
6. Complete provenance/tool records and the missing script/edit details; resubmit the actual package for review.

**Critical failures:** No compliant character asset; face-visible direction conflicts with the faceless rule; no final Reel; platform AI label unconfirmed; no timed on-screen ASCI disclosure plan if tracked links/brand material appear; missing DM gate/opt-out plan; link approval/status blockers.

**Notes:** This is a **BLOCK**, not a publish-ready pass. No written owner override was supplied. `overridden_by: ""`.
