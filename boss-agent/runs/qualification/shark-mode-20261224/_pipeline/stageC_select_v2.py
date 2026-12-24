from common import call, body, OUT
import json

CTX = "\n\n".join([
 "=== ORIGINAL TASK (owner direction) ===\nBuild FitCheck Diaries (@fitcheck_.diaries) into a fashion-first Indian men's affiliate content system. Locked character: mid/average male build (NOT skinny/lean, NOT shredded/bodybuilder), bright modern Gen Z styling, natural non-oval face with jawline, consistent identity, believable clothing fit/drape. AI-labelled; no real-person/celebrity likeness; no fake exact-product/try-on claims. Fashion-first actual Reel: outfit transformations/garment swaps, dynamic poses/camera motion, fast readable rhythm; no slideshows/static image zoom. Actual Indian Gen Z Hinglish VO. Benchmark @wearing.diaries. Safety: no publish/DM/comment/spend/link activation/merchant outreach/merge main.",
 "=== COMPETITOR EVIDENCE (original) ===\n"+body("A_competitor_scout")[:2200],
 "=== PRODUCT TRUTH ===\n"+body("A_product_sourcer")[:1800],
 "=== COMPLIANCE RED LINES ===\n"+body("A_compliance_checker")[:1800],
 "=== HOOK WRITER ===\n"+body("B_hook_writer")[:3500],
 "=== SCRIPTWRITER 3 CONCEPTS (FULL, UNTRUNCATED — all three are present) ===\n"+body("B_scriptwriter"),
 "=== OUTFIT PLANNER ===\n"+body("B_outfit_planner")[:3600],
 "=== STORYBOARDER ===\n"+body("B_storyboarder")[:3200],
 "=== EDITOR COPILOT ===\n"+body("B_editor_copilot")[:2600],
])

TASK = r"""
Act as ruthless CEO Orchestrator. Run the Shark Mode creative battle decision. IMPORTANT: the full Scriptwriter output is included above; it contains THREE complete concepts: (1) One Tee, Three Scenes, (2) Black Jeans, New Rhythm, (3) Polo: Three Plans, One Base. You MUST score all three actual scripts — do NOT use a hook-only proxy and do NOT claim any concept is missing. If you use proxy scores, mark them provisional.
You must:
1. Score each of the 3 actual concepts (0-10) on: audience problem sharpness, hook power (non-misleading), fashion/visual originality, transformation/motion potential (not slideshow), styling payoff, product/business usefulness, feasibility with the LOCKED mid/average-build bright Gen Z natural-non-oval-face character, evidence support. State scores are internal judgement, not audience data.
2. Pick ONE winning concept; explicitly reject the other two and say what was weaker.
3. Explain why the winner beats the alternatives and why someone would watch to the end. Be brutal; if all are mediocre, say so and what must be fixed.
4. Lock the final deliverable spec: 32-36s, 9:16 1080x1920, actual Hinglish Indian Gen Z VO, meaningful transformation/motion, no static slides, no price/DM/link promise, non-delivery CTA `Follow and comment — TEE`, AI concept labels, product truth boundary, no copying competitor.
5. State the exact character/asset blocker: no compliant character/visual generation available; final Reel cannot be produced/qualified now; pre-production can proceed but character qualification = FAILED. What would unblock it.
6. Decide which agents must do final follow-up and owner decisions.
Return the final `winning_concept.md` content (~900-1300 words). Include a clear line: "Scored all three complete scripts from B_scriptwriter; no proxy/missing-concept caveat."
"""
if __name__ == "__main__":
    r = call("orchestrator", "C_selection", TASK, context=CTX, max_tokens=3200)
    print(r.get("status"), r.get("provider"), r.get("content_chars"), r.get("validation_errors"))
    if r.get("content"):
        (OUT/"winning_concept.md").write_text(r["content"].strip()+"\n", encoding="utf-8")
