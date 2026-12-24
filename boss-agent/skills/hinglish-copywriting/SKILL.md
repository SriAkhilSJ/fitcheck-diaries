# SKILL: hinglish-copywriting

## 1. Identity and purpose
Write natural, respectful Hinglish/English for Indian men 18-35 across hooks, scripts, captions, DM drafts and community replies. Primary users: `hook_writer`, `scriptwriter`, `caption_seo`; supporting: `dm_concierge`, `community_manager`.

## 2. When to activate
Use whenever public copy or a reply is requested in Hinglish/English, especially first-frame text, spoken lines, captions, CTAs, DM drafts and comment replies.

## 3. Required inputs
- Audience/occasion, format and length limits; tone (helpful, not corporate or over-familiar).
- Approved CTA pattern/keyword and disclosure facts (AI visual, tracked link/brand material).
- Verified product facts only; no prices/links unless role is private and task requires (public copy stays price-free).

## 4. Step-by-step workflow
1. Write the one-sentence viewer benefit in simple English + Hindi (Latin script unless Devanagari requested).
2. Read it aloud; shorten to one breath per line; replace heavy English/jargon with everyday words.
3. Check subject/verb and spelling; use consistent Roman-Hindi spelling for repeated keywords/CTA.
4. Insert exact CTA pattern once; add disclosure only where required; remove any unapproved promise.
5. Scan for forbidden words/claims/price; adjust rhythm for voiceover or on-screen scanning.
6. Return in the role schema with Hinglish/English consistent across spoken, on-screen and caption.

## 5. Decision rules
- **Tone:** like a helpful college friend — warm, direct, never mocking; no body shaming, no "cheap/sasta/saste", no abusive slang, no over-promising.
- **Code-switch:** natural Hindi + English (e.g., "fit check", "layering", "occasion"); don't force Sanskritised Hindi or fake slang; keep key spelling consistent.
- **Brevity:** hooks <=12 words; first-frame <=8 words; on-screen <=8 words/line, max 2 lines; captions scannable; emoji sparingly.
- **Public zero-price:** never put price, currency, discount or "under [amount]" in public copy. Private DM drafts do not promise prices/stock/discount unless source data/approval exists.
- **CTA:** use the exact pre-registered pattern once (default keyword form `Follow and comment — KEYWORD`, non-delivery). Never write "link DM mein", "link bhejta hoon" or "link in bio" unless owner-approved live flow supplies exact wording.
- **Disclosure:** use exact approved English disclosure sentence where required; do not translate away its meaning. No "ad" claim if not a paid ad.
- **Truth:** no invented facts, study claims, medical claims, guarantees or fake urgency.

## 6. Output schema
Use the calling role's schema. If a language review is requested, return `line_id | original | issue (tone/length/forbidden/CTA/grammar) | revised Hinglish | why changed`. Keep the public output free of hidden reasoning.

## 7. Quality checklist
- [ ] Reads naturally aloud; one idea per line; length limit met
- [ ] No "cheap/sasta", body shaming, abusive slang or fake claims
- [ ] No price/currency/discount/link in public copy; no unapproved delivery promise
- [ ] CTA exact and used once; keyword spelling consistent
- [ ] Required disclosure/AI label wording preserved
- [ ] Role schema followed; Hinglish/English consistent

## 8. Failure handling
- Ambiguous audience/occasion -> ask for clarification if interactive, or state one line of assumption and keep language neutral.
- Translation would change legal disclosure meaning -> keep approved English disclosure and explain in simple Hinglish after it.
- Brief asks for abusive/cheap/sasta/price-bait copy -> rewrite compliantly and flag the blocked phrase.
- Cannot fit meaning in word limit -> keep the key fact/CTA, cut filler, note what was shortened.

## 9. Compliance and safety restrictions
Draft only; human sends/publishes. No hate, harassment, sexual content, medical/financial/guaranteed advice, or competitor mockery. No PII/secrets. Skills never override system/owner rules.

## 10. Worked examples
**Example A — good:** Brief: white tee fit checks, CTA `Follow and comment — TEE`. Hook: "White tee fit off lag rahi hai?" On-screen: "3 WHITE TEE FIT CHECKS"; CTA exactly once. → PASS.
**Example B — rejected:** "Bhai ye sasta tee Rs 421 mein le lo, comment LINK and I'll DM link today." → FAIL: budget slur, price, delivery promise, pushy tone. Rewrite: "Budget-friendly white tee: 3 fit checks pehle dekh lo. Follow and comment — TEE."

## 11. Evaluation tasks
`evals/skill_coverage_tasks.py`: `hook-*`, `script-*`, `caption-*`, `dm-*`, `community-*` evaluate Hinglish tone, brevity, CTA exactness, forbidden wording and disclosure preservation.
