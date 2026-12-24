"""Corrective rerun: caption/alt text must not describe a faceless/blank-face character."""
from common import call, OUT

CTX = r"""
WINNING CONCEPT: One Tee, Three Scenes — 35.904s actual Hinglish TTS VO (edge-tts en-IN-PrabhatNeural, disclosed TTS), three styling scenes around a white tee + black jeans:
Hook (VO cues 1-2): "White tee, teen scenes — same look nahi." / "AI concept visuals, real try-on nahi."
01 College: white tee + black jeans + generic open overshirt; "Simple, relaxed, clean."
02 Sharper: same tee/jeans tucked + generic belt/watch + shoe swap; "Date plan ready."
03 Evening: same tee/jeans + generic light layer + generic white sneakers; "Vibe change, base wahi."
Recap: "Teen options, ek basic. Apne scene ke hisaab se pick karo."
CTA: "Follow and comment — TEE." (non-delivery; no DM/link/details promise).
Character direction: locked mid/average male build (not skinny, not shredded), bright modern Gen Z, natural non-oval face, consistent identity. Character qualification FAILED / blocked; no visuals produced. Do NOT describe the character as faceless or blank-face in caption or alt text; the alt text should describe the planned AI concept styling scenes without claiming an existing generated image, or say "planned AI concept visuals (not produced)".
TRUTH: verified white tee listing/colour + black regular-fit jeans listing/colour/category (23 Dec 2026); current availability UNKNOWN; white tee link affiliated=false/pending; Beyoung jeans ledger affiliated=true but NOT approved/live; overshirt/belt/watch/shoes/light layer/sneakers = generic styling props; no exact-product match, no real try-on, no personal use, no fabric/fit/stock claims. No prices/currency/MRP/discount/rating. No invented metrics.
DRAFT only, no publish.
"""

TASK = r"""
Act as Caption & SEO writer. Write the corrected caption draft (~400-550 words including caption block) for One Tee, Three Scenes.
Requirements:
- Caption first line EXACT: `Disclosure: Affiliate links may earn a commission.`
- Second line: `AI concept visuals — not a real photo/try-on.`
- Hinglish hook matching winner, short value lines (3 scene list with generic styling), exact single non-delivery CTA `Follow and comment — TEE `, 4 hashtags.
- No mention of "faceless" or "blank-face" anywhere. Describe character-neutral styling / AI concept visuals; alt text must not claim a real person or that a generated Reel exists.
- Keep 8 keywords as metadata not public caption.
- Meta: alt_text field; keywords field (8); caption char count; disclosure notes.
- No prices/currency/MRP/rating/discount; no link/DM promise; no brand-exact visual claims; no invented metrics; no unsupported fabric/fit/stock/personal-use claims.
- State clearly this is DRAFT and visuals are NOT PRODUCED (character blocked).
"""

if __name__ == "__main__":
    r = call("caption_seo", "D_caption_seo", TASK, context=CTX, max_tokens=2600)
    print(r.get("status"), r.get("provider"), r.get("content_chars"), r.get("validation_errors"))
