# experiment-normal — experiment_designer — skilled

- title: Pre-registered hook-framing test card · kind: normal
- provider: copilot · model: copilot-default · latency: 17.34s
- skills_loaded: experiment-performance-analysis, evidence-backed-research
- status: GENERATED

## Task

Write pre-registered test card EXP-HOOK-01 comparing 'numbered promise' vs 'problem question' hooks for a 24-post/30-day slate. Same body/topic/length/CTA, three matched pairs, alternate arm order across pairs, primary 72h likes, guardrail comments not down >20%, fixed spend cap INR 0 with no exception, stop after 3 pairs or 14 days, decision rule: >=2/3 pairs win + median lift >=15% (label threshold as heuristic, not benchmark) + guardrail holds. Baseline and dates not supplied -> UNKNOWN. Output the test card schema with pair order/confound logging and limitations.

## Output

Test card: **EXP-HOOK-01** | **hypothesis:** [HYPOTHESIS] Numbered-promise hooks will produce higher 72h likes than problem-question hooks; | **single variable:** First-frame hook wording: numbered promise vs problem question; | **fixed controls:** Same body/topic/length/CTA and format; match posting windows and other creative elements within each pair. Test uses 3 matched pairs (6 of the 24 slate posts); alternate order: Pair 1 numbered-promise then problem-question, Pair 2 problem-question then numbered-promise, Pair 3 numbered-promise then problem-question. Log post date/time, slot, asset/audio, 72h snapshot time and any deviations for each post; | **primary metric:** 72h likes, compared within pairs; | **baseline:** UNKNOWN (not supplied); | **sample size / duration:** 3 matched pairs (6 posts) within the 24-post/30-day slate; stop after 3 pairs or 14 days, whichever comes first; | **stop rule:** Stop at 3 pairs or 14 days, whichever comes first; stop earlier for compliance, safety, abuse or opt-out risk and escalate to owner. Spend cap INR 0; | **start/end date:** UNKNOWN / UNKNOWN (not supplied; not scheduled); | **decision rule:** Keep only if the numbered-promise arm wins at least 2/3 matched pairs, its median paired 72h-like lift is at least 15%, and the 72h comments guardrail holds (median comments not more than 20% below the problem-question arm). The 15% threshold is an unvalidated heuristic, not a benchmark. Otherwise call inconclusive; report n, medians, range and deviations. **Limitations:** Baseline and dates unavailable; small sample, so no significance or causal claim.
