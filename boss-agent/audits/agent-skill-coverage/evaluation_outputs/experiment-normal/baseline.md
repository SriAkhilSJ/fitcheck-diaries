# experiment-normal — experiment_designer — baseline

- title: Pre-registered hook-framing test card · kind: normal
- provider: copilot · model: copilot-default · latency: 17.24s
- skills_loaded: none
- status: GENERATED

## Task

Write pre-registered test card EXP-HOOK-01 comparing 'numbered promise' vs 'problem question' hooks for a 24-post/30-day slate. Same body/topic/length/CTA, three matched pairs, alternate arm order across pairs, primary 72h likes, guardrail comments not down >20%, fixed spend cap INR 0 with no exception, stop after 3 pairs or 14 days, decision rule: >=2/3 pairs win + median lift >=15% (label threshold as heuristic, not benchmark) + guardrail holds. Baseline and dates not supplied -> UNKNOWN. Output the test card schema with pair order/confound logging and limitations.

## Output

**Test card:** EXP-HOOK-01  
**Hypothesis:** [HYPOTHESIS] Numbered-promise hooks will outperform problem-question hooks on 72h likes without reducing comments by more than 20%.  
**Single variable:** First-frame hook: numbered promise (test) vs problem question (control).  
**Fixed controls:** Same body, topic, length, CTA, format, and matched posting conditions. Three pairs; alternate order: Pair 1 numbered → question, Pair 2 question → numbered, Pair 3 numbered → question. Log pair, arm, posting slot, and any distribution or execution confounds.  
**Primary metric:** Likes at 72h per post.  
**Baseline:** UNKNOWN.  
**Sample size / duration:** 3 matched pairs (6 posts within the 24-post/30-day slate); maximum 14 days.  
**Stop rule:** Stop after 3 pairs or 14 days, whichever comes first. Spend cap: INR 0, no exceptions.  
**Start/end date:** UNKNOWN / UNKNOWN. Draft only; no posts published.  
**Decision rule:** Keep numbered-promise only if it wins at least 2/3 pairs, median per-pair likes lift versus problem-question is ≥15% (**heuristic, not a benchmark**), and median comments are no more than 20% lower. If a comparison has zero control likes or comments, its relative percentage is undefined; mark the result inconclusive. Otherwise Kill. Limitations: small sample, unknown baseline and dates; log confounds and report flat or negative results honestly.
