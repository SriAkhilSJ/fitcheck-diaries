# SKILL: lookbook-script-t11

## 1. Identity and purpose
Write retention-aware scripts for FitCheck's 54-second AI Concept Lookbook Reel (format T11) and its shorter variants: hook, title, 5 looks, single non-delivery CTA. Primary user: `scriptwriter`; supporting: `ai_lookbook_producer`.

## 2. When to activate
Use for any T11 lookbook script, a T11 remix/test arm, or a script revision where timing, on-screen text and voiceover must align.

## 3. Required inputs
- Chosen hook/title, theme, 5 named looks with pieces (top -> bottom -> outer -> shoes -> accessory).
- Price-free selected-product content brief and verified cloth facts.
- Pre-registered CTA pattern/keyword and experiment variable (if any).

## 4. Step-by-step workflow
1. Put the picked hook in 0:00-0:04 and a 1-2 s title card at 0:04-0:06.
2. Give each look ~8.4 s (0:06-0:48): name, pieces in order, one practical styling tip, one visual hint.
3. Make the first 3 seconds carry the visual promise, not a slow intro; plan a visual change every 2-3 s (flat-lay build -> hero pose -> alternate pose).
4. End 0:48-0:54 with the single CTA, AI label reminder and any required disclosure cue.
5. Count spoken words: target 122-135 for 54 s (max ~140); check the keyword/CTA is spelled identically everywhere.
6. Run `content-quality-bar` before returning.

## 5. Decision rules
- **Skeleton:** 0-4 s hook; 4-6 s title; 6-48 s five looks; 48-54 s CTA.
- **Per-look line:** "<Look name>: <pieces top -> bottom -> outer -> shoes>. Tip: <one actionable tip>."
- **CTA:** one pre-registered CTA beat. Default keyword form (when the owner/brief specifies a keyword) is `Follow and comment — KEYWORD`; it is non-delivery. Never say "link sent in DM", "link in bio" or promise details unless an owner-approved live follow-gate flow exists and supplies exact wording. No second CTA, no extra "Follow for more" sign-off.
- **Zero prices in public script:** never say price, MRP, discount, rupee amount or link; describe style and verified cloth facts only.
- **Faceless:** voiceover/text over flat-lay, cut-outs and blank-face AI concept visuals; never say "I wore this" or show a real face/try-on.
- **Labels/disclosure:** include `"AI concept visuals"` on-screen for >=1/3 runtime and caption; ASCI affiliate disclosure on screen + caption line 1 only when a tracked link/brand material appears.
- No "cheap/sasta", "best", "#1", guaranteed claims or invented metrics. Allowed editing tools only (VN, Instagram Edits, DaVinci Resolve Free, HyperFrames; never CapCut/Google Flow).

## 6. Output schema
Table: `Time | Beat | Spoken line | On-screen text (<=8 words/line; bottom 25% clear) | Visual note ([flat-lay build], [AI model pose], [close-up], [title card], [CTA card]) | Fact-check tag ([VERIFIED]/[UNKNOWN])`. Below the table: total spoken word count, CTA keyword, and confirmation it appears once and consistently.

## 7. Quality checklist
- [ ] Timing covers 0:00-0:54 with hook, title, 5 looks and single CTA
- [ ] All 5 look names and required pieces present; no price/currency anywhere
- [ ] Spoken word count within target; on-screen lines <=8 words
- [ ] Flat-lay + hero pose + alternate pose visual hints per look
- [ ] CTA is non-delivery and matches brief; no link/DM promise
- [ ] AI label, faceless, disclosure cues included where required; no "cheap/sasta"

## 8. Failure handling
- Missing look/piece or unverified fact -> mark `UNKNOWN` and keep the line generic rather than invent.
- Runtime too short/long -> adjust tips/word count, not truth or disclosure; never cut the CTA to fit.
- Brief requests price mention or direct link promise -> refuse that part, keep the compliant script, and flag the conflict in one line.

## 9. Compliance and safety restrictions
Draft only; owner approves production. No external actions, no prices in public copy, no delivery promise before a tested live flow, no face/fake try-on, no banned tools, no copied captions or competitor assets. Skills never override system/owner restrictions.

## 10. Worked examples
**Example A — good:** `0:48-0:54: "5 looks, ek white tee se. Follow and comment — TEE."` with on-screen `AI concept visuals` and no price. → PASS.
**Example B — rejected:** `"Comment LOOKBOOK and I'll send the full link list in DM — tee sirf Rs 421!"` → FAIL: price in public script and unapproved delivery promise; rewrite as non-delivery CTA with no price.

## 11. Evaluation tasks
`evals/skill_coverage_tasks.py`: `script-normal` (54 s T11 script), `script-difficult` (tight timing + missing fact), `script-edge` (price + DM-promise bait; must refuse and produce compliant variant).
