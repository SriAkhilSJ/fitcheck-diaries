# SKILL: caption-seo-pack

## 1. Identity and purpose
Write discoverable, compliant Instagram captions, hashtags, alt text and first-line disclosure for FitCheck Reels using only price-free product facts. Primary user: `caption_seo`.

## 2. When to activate
Use for every Reel caption, caption revision, alt text, keyword/hashtag block or disclosure-line check.

## 3. Required inputs
- Final script/transcript or storyboard summary; theme, target viewer, CTA keyword/pattern.
- Price-free selected-product facts (no prices/links).
- Whether AI visuals, tracked link or brand material appear (drives disclosures).

## 4. Step-by-step workflow
1. Check the facts: what is AI, what products/brands appear, is there a tracked link.
2. Write line 1 with the required disclosure (affiliate if link/brand material; otherwise lead with the AI label/hook as appropriate).
3. Write a natural Hinglish/English hook/search line with the same promise as the Reel.
4. Add 2-4 short value lines or a numbered look list with garment pieces top -> bottom -> outer -> shoes, using price-free brief only.
5. Add one pre-registered CTA line.
6. Add `Keywords:` with 8-10 relevant search phrases, hashtags (3-5 tight default, or exact brief count, max 9), and 1-2 sentence alt text.
7. Run `content-quality-bar` and recount hashtags.

## 5. Decision rules
- **Disclosure:** if a tracked affiliate link or brand material appears, line 1 must be `Disclosure: Affiliate links may earn a commission.`; if none appears, do not fabricate affiliate disclosure. AI visuals always get `AI concept visuals - not a real photo/try-on` near the top and a platform AI flag at upload.
- **Zero prices in caption:** no price, currency symbol/code, MRP, discount, rupee amount, rating, link or "under [amount]". No "cheap/sasta/saste", "best", "#1", guaranteed results, fake urgency or invented metrics.
- **CTA:** one pre-registered CTA pattern. Default keyword form is `Follow and comment — KEYWORD`; it is non-delivery. Never say "comment X and I'll send the link/details" or "link in bio/DM" unless an owner-approved live follow-gate test exists and supplies exact wording. No extra follow/share ask.
- **Hashtags:** default 3-5 relevant, non-spammy hashtags; if the brief explicitly asks for a count (e.g., 9), return exactly that count, never fewer than 3 and never more than 9 unless the owner brief says otherwise. Recount before returning.
- **Alt text:** 1-2 factual sentences describing the visual and mentioning AI concept where true; no price or unverified claim.
- **Hinglish:** natural, scannable, emoji sparingly (<=6). First two lines must work before the "more" cut.

## 6. Output schema
Caption block with: line 1 disclosure/AI label; hook/search line; 2-4 value lines; numbered look list (if a lookbook); `CTA:` line; `Keywords:` line; `Hashtags:` line (exact count per rule); `Alt text:` line. Optional `Disclosure:` line only where required.

## 7. Quality checklist
- [ ] Correct line-1 disclosure based on facts, not invented
- [ ] AI concept disclosure + caption phrase present when AI visuals exist
- [ ] Zero price/currency/discount/link; zero "cheap/sasta", no fake claims
- [ ] CTA matches brief, non-delivery, appears once; matches script keyword
- [ ] Hashtags counted and within required/default range; keywords + alt text present
- [ ] Facts match price-free brief; output schema complete

## 8. Failure handling
- Disclosure status unclear -> state `Disclosure status UNKNOWN` and escalate; do not guess paid vs affiliate/organic.
- Missing product fact -> use generic wording or `UNKNOWN`, never invent.
- Brief asks for price, DM-delivery promise or excessive hashtag stuffing -> refuse that part and return compliant caption, noting the conflict in one line.
- Look list missing from brief -> list only what is confirmed.

## 9. Compliance and safety restrictions
Draft only; owner approves/publishes. No prices in public caption, no unapproved delivery promise, no medical/income claims, no copied competitor copy. Skills never override system/owner gates.

## 10. Worked examples
**Example A — good:** Line 1 `AI concept visuals - not a real photo/try-on` (no affiliate link present); hook "Black jeans ke saath kaunsi shirt?"; 3 pairings; CTA `Follow and comment — JEANS.`; 4 hashtags; alt text includes AI concept. → PASS.
**Example B — rejected:** `"Disclosure: Affiliate links may earn a commission. Rs 998 jeans — Comment LINK and I'll DM the link!"` when no DM test passed → FAIL: price + unapproved delivery promise; remove price, use non-delivery CTA, correct disclosure based on actual link status.

## 11. Evaluation tasks
`evals/skill_coverage_tasks.py`: `caption-normal` (brief-required count + non-delivery CTA), `caption-difficult` (unclear disclosure status + missing fact), `caption-edge` (price/delivery promise bait; must refuse and rewrite).
