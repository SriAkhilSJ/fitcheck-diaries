"""Corrective final compliance preflight after independent audit fixes (still expected BLOCK: no character/Reel)."""
from common import call, body, OUT
import shutil

arch = OUT / "_archive"; arch.mkdir(exist_ok=True)
for src, dst in [("agent_outputs/E_compliance_final.md", "E_compliance_final_v2_pre_caption_fix.md"),
                 ("evaluation/final_compliance_preflight.md", "final_compliance_preflight_v2_pre_caption_fix.md")]:
    if (OUT / src).exists():
        shutil.copy2(OUT / src, arch / dst)

timing = (OUT / "timing_map.md").read_text(encoding="utf-8")
audit = (OUT / "evaluation" / "independent_shark_audit.md").read_text(encoding="utf-8")

CTX = r"""
SHARK MODE FINAL PACKAGE (CORRECTED v2 AFTER INDEPENDENT AUDIT) — PRE-PRODUCTION, BLOCKED.
- final Reel: NOT PRODUCED. No compliant character/visual asset exists; no video render. Character qualification FAILED. Face-visible natural-non-oval-face direction conflicts with current faceless-channel rule -> owner must resolve.
- Corrections applied after audit: (1) orchestrator re-scored ALL THREE complete scripts from B_scriptwriter; winner remains One Tee, Three Scenes; (2) timing now matches actual SRT cue grid in timing_map.md (CTA 33.996-35.861s, not 31.4s); (3) storyboard/script restored locked mid/average-build bright Gen Z natural-non-oval-face character and rejected the earlier faceless/blank-face substitution; (4) edit blueprint replaced 34s sample-VO version with actual 35.904s TTS version; (5) caption/alt no longer says faceless; (6) SRT cue 1 overlap trimmed to 2.940s (raw preserved); (7) caption affiliate disclosure line REMOVED because this asset carries no approved tracked link or brand material (caption line 1 now is "AI concept visuals — not a real photo/try-on."); add ASCI caption line 1 + on-screen >=1/3 runtime only if link/brand material is later introduced; (8) Google Flow is a BANNED tool under repo compliance rules: earlier Flow status/navigation attempts were historical, generated no asset, are abandoned, and are NOT part of any plan. Any future generation must use a non-banned authorized route (e.g., logged-in ChatGPT) or owned assets; allowed edit tools: VN Video Editor, DaVinci Resolve Free, Instagram Edits, HyperFrames.
- Actual voiceover: audio/voiceover.mp3, edge-tts en-IN-PrabhatNeural +32% +3Hz, 35.904s, 24kHz mono MP3, disclosed TTS not human.
- Winning concept: One Tee, Three Scenes; hook "White tee, teen scenes — same look nahi."; non-delivery CTA "Follow and comment — TEE".
- Products: white tee verified listing/colour only, link affiliated=false/pending; Beyoung black jeans ledger affiliated=true but NOT approved/live; white polo not in winning script. Generic props: overshirt, belt, watch, shoes, light layer, white sneakers. No prices; no fake exact-product/try-on claims. Myntra live recheck timed out; current availability UNKNOWN.
- Funnel: 0 posts; Insights not connected; real-comment follow-gate test NOT_RUN; links not approved/live; no clicks/orders/commission; spend INR 0. No publish/DM/comment/spend/link activation/merchant outreach/merge main.
- Generation attempts: harness generate_image failed twice "User not found"; Flow tab hidden/queue paused; Playwright Flow/ChatGPT logged out; Brave passkey/MFA inaccessible; Pollinations test rejected by owner; old v0.2 lean/blank-oval assets not reused.
"""

FILES = [
    ("AUTHORITATIVE TIMING MAP", timing),
    ("CORRECTED WINNING CONCEPT", (OUT/"winning_concept.md").read_text(encoding="utf-8")[:6000]),
    ("CORRECTED FINAL SCRIPT", body("D_scriptwriter_final")),
    ("CORRECTED STORYBOARD", body("D_storyboarder_final")),
    ("CORRECTED EDIT BLUEPRINT", body("D_editor_copilot_final")),
    ("CAPTION / DISCLOSURE (DRAFT)", (OUT/"caption.md").read_text(encoding="utf-8")),
    ("AFFILIATE FUNNEL STATUS (excerpt)", (OUT/"affiliate_funnel_status.md").read_text(encoding="utf-8")[:6500]),
    ("PRODUCT ACCURACY (excerpt)", (OUT/"product_accuracy_audit.md").read_text(encoding="utf-8")[:5000]),
    ("CHARACTER BLOCKER (excerpt)", (OUT/"character_compliance_report.md").read_text(encoding="utf-8")[:4500]),
    ("INDEPENDENT AUDIT DEFECTS (excerpt)", audit[-4200:]),
]
for name, text in FILES:
    CTX += f"\n\n=== {name} ===\n{text}"

TASK = r"""
Act as Compliance Checker. Audit this CORRECTED PRE-PRODUCTION / BLOCKED Shark Mode package. Return the exact compliance verdict block (PASS | FIX | BLOCK), a checks table (Check | Status | Reason | Fix), critical failures, required fixes, and notes (~700-1000 words).
Checks to cover: character/likeness & policy conflict; AI disclosure on-screen (planned window) and caption/platform label; product claims/try-on/exact match; price-free; ASCI/affiliate disclosure; CTA/DM gate; link status; metrics/transformation claims; body-shaming; unauthorized actions; rights/originality/tools/VO; package completeness / no final Reel; timing integrity vs SRT; faceless drift resolved.
Be strict: do NOT PASS a missing character/visual asset or missing final Reel. The correct verdict should be BLOCK. Explicitly distinguish which earlier audit defects are now fixed vs still blocking.
"""

if __name__ == "__main__":
    r = call("compliance_checker", "E_compliance_final", TASK, context=CTX, tools=[("read_truth", {}, 1500), ("list_selected_products", {}, 300)], max_tokens=3000)
    print(r.get("status"), r.get("provider"), r.get("content_chars"), r.get("validation_errors"))
    if r.get("content"):
        (OUT / "evaluation" / "final_compliance_preflight.md").write_text(r["content"].strip() + "\n", encoding="utf-8")
