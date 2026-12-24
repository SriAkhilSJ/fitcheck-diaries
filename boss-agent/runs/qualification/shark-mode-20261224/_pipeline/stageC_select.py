from common import call, body, OUT
import json
CTX = "\n\n".join([
 "=== STAGE A HIGHLIGHTS ===\n" + "\n\n".join(f"[{a}]\n{body('A_'+a)[:1800]}" for a in ["orchestrator","competitor_scout","product_sourcer","customer_listener","analyst","compliance_checker","ai_lookbook_producer"]),
 "=== HOOK WRITER ===\n"+body("B_hook_writer")[:3200],
 "=== SCRIPTWRITER 3 CONCEPTS ===\n"+body("B_scriptwriter")[:4200],
 "=== OUTFIT PLANNER ===\n"+body("B_outfit_planner")[:3200],
 "=== STORYBOARDER ===\n"+body("B_storyboarder")[:3200],
 "=== EDITOR COPILOT ===\n"+body("B_editor_copilot")[:2400],
])
TASK = r"""
Act as ruthless CEO Orchestrator. Run the Shark Mode creative battle decision. Compare the 3 scriptwriter concepts, hook bank, outfit directions, storyboard directions and editor critique. You must:
1. Score each concept (0-10) on: audience problem sharpness, hook power (non-misleading), fashion/visual originality, transformation/motion potential (not slideshow), styling payoff, product/business usefulness, feasibility with the LOCKED mid-build bright Gen Z natural-face character, evidence support. State scores are internal judgement, not audience data.
2. Pick ONE winning concept; explicitly reject the others and say what was weak.
3. Explain why the winner beats alternatives and why someone would watch to the end (be brutal; if all are mediocre, say so and say what must be fixed).
4. Lock the final deliverable spec: 32-36s, 9:16 1080x1920, actual VO (Hinglish Indian Gen Z), meaningful transformation/motion, no static slides, no price/DM/link promise, non-delivery CTA `Follow and comment — TEE`, AI concept labels, product truth boundary, no copying competitor.
5. Name the exact character/asset blocker and state clearly: because no compliant character/visual generation is available, final Reel cannot be produced/qualified now; pre-production can proceed but character qualification = FAILED. What would unblock it (owner opens Flow/ChatGPT/Brave logged-in or generation provider restored).
6. Decide which agents must do final follow-up (script, storyboard, caption, funnel, experiment, compliance) and what the owner decision is.
Return the final `winning_concept.md` content (~900-1300 words).
"""
if __name__=="__main__":
    r=call("orchestrator","C_selection",TASK,context=CTX,max_tokens=3000)
    print(r.get("status"),r.get("provider"),r.get("content_chars"),r.get("validation_errors"))
    (OUT/"winning_concept.md").write_text(r.get("content","").strip()+"\n",encoding="utf-8")
