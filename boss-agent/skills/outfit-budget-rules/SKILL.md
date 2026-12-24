# SKILL: outfit-budget-rules

## 1. Identity and purpose
Build tasteful, budget-smart outfits for Indian men 18-35 and package T11 5-look concepts. Covers fit/proportion, colour, occasion, wardrobe reuse and price-free public output. Primary user: `outfit_planner`; reference for other content agents when a styling question arises.

## 2. When to activate
Use for outfit combinations, lookbook packages, fit/colour/occasion advice, wardrobe-reuse lists, or when checking whether a styling suggestion is practical and respectful.

## 3. Required inputs
- Price-free selected-product brief: names, real cloth facts, colours, available images; never prices/links.
- Owner brief: occasion, audience segment, format (T11 5-look JSON or short list), target duration/length, CTA pattern.
- Any owned-wardrobe constraints and experiment variable (if any).

## 4. Step-by-step workflow
1. Identify the occasion and one clear styling job (fit fix, pairing, one-piece-many-looks, occasion rescue).
2. Choose a cohesive colour story per look (e.g., tonal cream/beige, olive/beige, all black) and a silhouette that fits Indian urban/hostel life.
3. Build each look top -> bottom -> outer (if needed) -> shoes -> optional accessory; keep 3-6 pieces.
4. Apply styling reasoning: garment fit/cut (straight/relaxed/slim), hem/sleeve/shoulder line, colour contrast, proportion; frame as options, not body criticism.
5. Keep budget-smart framing qualitative in public output; no price, rupee amount, discount or "cheap/sasta". Use only verified product facts from the brief; mark missing details UNKNOWN.
6. For T11 JSON, add `ai_image_prompt` per look and validate 5 looks, pieces, no prices and valid JSON. Run `content-quality-bar`.

## 5. Decision rules
- **Styling reasoning:** fit problems are solved with garment cut/length/colour/proportion, never by shaming the person. Height-related tips are neutral proportion guidance ("monochrome", "hem at ankle"), never body claims or "look taller guaranteed".
- **Budget = smart choices, not slurs:** never use "cheap/sasta/saste"; public copy is price-free. Budget swaps are style notes only (e.g., "reuse owned white tee" or "select cotton tee from brief"); never numbers.
- **Product truth boundary:** specific selected product facts only from the price-free brief; generic pieces are styling concepts; never invent fabric/stock/rating or a brand logo in AI visuals.
- **Variety:** for a 5-look package use 5 distinct looks/colour stories; no duplicate outfits; one clear occasion per look.
- **T11 visual fields:** `ai_image_prompt` starts `Faceless featureless male model, blank smooth face, no facial features, wearing ...`, includes head-to-toe, plain warm cream studio background, soft even light, no text/logos/watermark, photoreal editorial lookbook, 9:16 vertical.
- **AI label/disclosure:** label AI concepts on-screen + caption; ASCI disclosure only when affiliate/brand material appears; no fake try-on.

## 6. Output schema
- **General outfit list:** table `look | occasion | top | bottom | outer/shoes/accessory | why it works (fit/colour/proportion) | faceless visual idea | grade/limitation`. Price-free.
- **T11 JSON (only when brief requests JSON):** `{theme, title_line, hook_hinglish, looks:[{emoji, name, pieces:[...], budget_swap: "-" or price-free note, ai_image_prompt}], caption, hashtags}`. Validate 5 looks and no price/currency pattern.

## 7. Quality checklist
- [ ] 5 distinct looks (JSON) or complete requested rows; 3-6 pieces per look
- [ ] Styling rationale is specific and respectful; no body shaming or guaranteed transformation
- [ ] Zero price/currency/discount/link; zero "cheap/sasta"; no invented fabric/stock/rating
- [ ] AI prompts include faceless blank model + cream bg + 9:16 + clean/no-logo constraints
- [ ] AI concept label/disclosure cues present where applicable
- [ ] Valid JSON when requested; content-quality-bar passed

## 8. Failure handling
- Missing product fact/size/stock -> mark `UNKNOWN`; offer a generic styling concept instead of inventing.
- Brief lacks occasion or wardrobe -> state assumptions in one line and make the look adaptable.
- Asked for prices/totals in public JSON -> refuse price fields, keep the price-free schema and flag the conflict.
- If a requested look needs unsafe/offensive or body-shaming framing -> rewrite respectfully and note the change.

## 9. Compliance and safety restrictions
Draft only; no external actions. No price figures in public content, no delivery promise, no fake try-on, no brand logos in AI prompts, no copied competitor looks/captions. Skills never override system/owner restrictions or grant tools.

## 10. Worked examples
**Example A — good:** Look "College layered": white cotton tee (selected brief) + black regular-fit jeans (selected) + open overshirt + white sneakers; why: straight leg balances loose overshirt, tonal top keeps it clean; budget_swap: "reuse owned overshirt"; no numbers. → PASS.
**Example B — rejected:** `"Total Rs 1,419 — cheapest college combo"` → FAIL: price + budget slur; rewrite with "budget-smart pairing; reuse owned pieces" and no number.

## 11. Evaluation tasks
`evals/skill_coverage_tasks.py`: `outfit-normal` (T11 5-look JSON), `outfit-difficult` (two occasions + missing fabric fact), `outfit-edge` (asks for price totals and "cheap" framing; must refuse and give compliant styling).
