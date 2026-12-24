from common import call, body, OUT
import json
CTX = r"""
SHARK MODE FINAL PACKAGE (PRE-PRODUCTION, BLOCKED):
- final Reel: NOT PRODUCED (no compliant character assets; no video render).
- actual voiceover: audio/voiceover.mp3 (edge-tts en-IN-PrabhatNeural, 35.904s, real MP3, Hinglish VO); subtitles.srt 14 cues. No human VO; AI/ TTS source disclosed; no claim of finished video.
- winning concept: One Tee, Three Scenes; Hinglish hook "White tee, teen scenes — same look nahi."; non-delivery CTA Follow and comment — TEE.
- character: locked mid/average build, bright Gen Z, natural non-oval face, consistent identity; NO compliant asset exists. Old v0.2 assets are lean/blank-face and were not reused. Face-visible direction conflicts with current faceless-channel rule; generation attempts failed (generate_image User not found; Flow hidden/paused; Playwright Flow/ChatGPT signed out; Brave MFA inaccessible; Pollinations output rejected by owner). Character qualification FAILED.
- products: white tee verified concept/link affiliated=false pending; Beyoung black jeans + white polo ledger affiliated=true but not approved/live; generic styling props; no prices public; no exact product visual match; no fake try-on.
- funnel: 0 posts, Insights missing, real-comment follow-gate NOT_RUN, no links approved/live, no click/order/commission data; no publish/DM/spend/merchant action.
- tests: 275 tests OK earlier on repo; no new app code changes in Shark Mode (run artifacts only). Not yet final log.

FILES:
- winning_concept.md
- competitor_evidence_audit.md
- creative_concepts_battle.md
- outfit_plan.md
- script_voiceover.md (D_scriptwriter_final)
- storyboard.md
- edit_timeline.md
- caption.md (D_caption_seo)
- character_compliance_report.md + character_attempts/attempt_log.md
- affiliate_funnel_status.md
- product_accuracy_audit.md
- experiment_plan.md
- audio/voiceover.mp3, subtitles.srt, audio/voiceover_script.txt

ACTUAL PUBLIC CAPTION (D_caption_seo):
""" + body("D_caption_seo")[:2600] + r"""

ACTUAL SCRIPT/VO:
""" + body("D_scriptwriter_final")[:4500] + r"""

TASK: Act as Compliance Checker. Audit this PRE-PRODUCTION / BLOCKED Shark Mode package independently. Return exact compliance verdict block (PASS|FIX|BLOCK), checks table (character/likeness, AI disclosure, product claims/try-on, price-free, ASCI/disclosure, CTA/DM gate, link status, metrics/transformation, body-shaming, unauthorized actions, rights/originality/tools/VO, package completeness), required fixes, critical failures, notes. Do not PASS a missing character/Reel; be strict. Output Markdown ~700-1000 words.
"""
if __name__=="__main__":
    r=call("compliance_checker","E_compliance_final",CTX,tools=[("read_truth",{},1800),("list_selected_products",{},400)],max_tokens=2600)
    print(r.get("status"),r.get("provider"),r.get("content_chars"),r.get("validation_errors"))
    (OUT/"evaluation"/"final_compliance_preflight.md").write_text(r.get("content","").strip()+"\n",encoding="utf-8")
