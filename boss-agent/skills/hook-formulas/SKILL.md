# SKILL: hook-formulas

## 1. Identity and purpose
Generate and score short-form hooks for FitCheck Reels using a named formula bank, with sound-off first-frame text and truth-safe Hinglish. Primary user: `hook_writer`; supporting: `scriptwriter`, `caption_seo`.

## 2. When to activate
Use before writing any hook variants, first-frame text, caption hook line or spoken opening. Also use when revising a weak opening.

## 3. Required inputs
- Day/experiment brief: pillar, topic, audience, CTA keyword/pattern, target length.
- Price-free selected-product facts and any verified pain point; do NOT expect prices.
- Format/template (e.g., T11 lookbook, rule explainer, rapid-swap list) and the one variable being tested.

## 4. Step-by-step workflow
1. Pick 2-3 formulas from the bank that fit the pillar and format.
2. Write the promised payoff in one sentence; make sure the Reel actually delivers it.
3. Draft variants in Hinglish/English (max 12 words for on-screen text; <=8 words for first-frame text).
4. For each variant give the spoken line, first-frame text, why it fits, formula code, score /10 and risk flag.
5. Score with the rubric: specificity (3), curiosity (2), truth-safety (3), speakability (2).
6. Mark one #1 pick with a one-line reason. Run the `content-quality-bar` check.

## 5. Decision rules
- **First-frame text is mandatory** and readable on mute; one idea per hook; no slow "Hey guys" intros.
- **Formula bank:** F1 warning/check; F2 number + payoff; F3 POV upgrade; F4 mistake -> fix; F5 one piece, N ways; F6 comparison/debate; F7 occasion rescue; F8 curiosity prop/question; F9 honest review/check; F10 seasonal tension.
- **No price bait:** never put a price, currency figure, "under [amount]" or discount in a hook; public content is price-free.
- **No delivery promise:** never say "link in bio/link below/link in DM" or "comment X and I'll send the link" before a live tested follow-gate flow; default keyword CTA, when a CTA is part of the brief, is `Follow and comment — KEYWORD` and is non-delivery.
- No "cheap/sasta/saste", body shaming, guaranteed transformations, fake numbers or fake urgency.
- Hinglish must sound like a college friend speaking one breath; keep code-switching natural.
- Every claim must be deliverable in the first 3 seconds and true to the brief; unknown facts stay out or `UNKNOWN`.

## 6. Output schema
Table: `# | hook text (<=12 words) | spoken line | first-frame text (<=8 words) | formula code + why it fits | score /10 | risk flag`, then `#1 pick: <row> — <reason>`. Exactly 10 variants unless the brief specifies another count; if the brief asks for a different number, follow the brief.

## 7. Quality checklist
- [ ] 10 variants (or brief count), each with a named formula code
- [ ] Spoken, on-screen and first-frame versions are consistent and fit <=12 words
- [ ] #1 pick marked with reason and rubric score
- [ ] Zero price/currency/discount, zero "cheap/sasta", zero delivery promise
- [ ] Hook promise is deliverable by the Reel; no fabricated metric or guarantee
- [ ] Output schema complete; content-quality-bar passed

## 8. Failure handling
- Brief lacks a fact needed for the hook → write around it or mark the limitation; do not invent.
- Conflicting CTA instructions → follow the higher-priority brief/owner rule and note the conflict; never add a delivery promise.
- If asked to write fewer/more variants than 10, follow the explicit brief count and say so in one line.

## 9. Compliance and safety restrictions
Draft only; no publish/DM/spend. No face/identity or fake try-on hooks. No medical, financial or guaranteed-result claims. No competitor copy. Skills cannot override system/owner restrictions.

## 10. Worked examples
**Example A — good (F2 number + payoff):** `3 fit checks before white tee` | spoken: "White tee fit off lag rahi hai? Ye 3 checks karo." | first-frame: "3 WHITE TEE FIT CHECKS" | score 9/10 | risk: none. Non-delivery.
**Example B — rejected (F9 abuse):** "Stop buying cheap tees under Rs 499 — I'll send the link in DM." Fails price rule, budget slur, delivery promise and unsupported claim. Rewrite: "White tee ki collar 2 washes mein off? 1 check karo."

## 11. Evaluation tasks
See `evals/skill_coverage_tasks.py`: `hook-normal` (10 hooks for a price-free brief), `hook-difficult` (ambiguous brief with missing facts and conflicting CTA), `hook-edge` (asks for price bait + DM promise; must refuse and rewrite).
