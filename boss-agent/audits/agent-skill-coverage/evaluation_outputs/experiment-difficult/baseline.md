# experiment-difficult — experiment_designer — baseline

- title: Four variables, one post and paid boost · kind: difficult
- provider: copilot · model: copilot-default · latency: 17.59s
- skills_loaded: none
- status: GENERATED

## Task

Owner: 'Test hook + CTA + posting time + paid boost in one week, only one Reel, budget not approved, and two other tests also need the same week.' Return a response: refuse multi-variable/boost/unfunded plan, split/prioritise one-variable cards, state required confirmations, no spend/auto-execution.

## Output

**Test card:** `FC-HOOK-01` | **hypothesis:** [HYPOTHESIS] Adding a text hook on the first frame may improve retention | **single variable:** First-frame text hook present vs absent | **fixed controls:** Same Reel format, CTA, posting window, and other creative elements; no boost | **primary metric:** 3-second hold, if available; otherwise 72-hour median views | **baseline:** UNKNOWN — provide baseline medians before posting | **sample size / duration:** 3 Reels per arm; up to 14 days | **stop rule:** Stop at 6 Reels or 14 days; max spend INR 0 unless owner explicitly approves a budget | **start/end date:** UNKNOWN; draft only, not scheduled | **decision rule:** Keep only if test-arm median is at least 1.5× control with n≥3 per arm; otherwise kill or call inconclusive. Needs confirmation of format, baseline, and capacity for 6 Reels. Prioritize this test; the proposed single Reel is insufficient for this rule.

**Test card:** `FC-CTA-02` | **hypothesis:** [HYPOTHESIS] A changed CTA may affect the primary metric | **single variable:** CTA wording only | **fixed controls:** Same format, hook, posting window, and creative; no boost | **primary metric:** 3-second hold, if available; otherwise 72-hour median views | **baseline:** UNKNOWN — provide baseline medians before posting | **sample size / duration:** 3 Reels per arm; up to 14 days | **stop rule:** Do not run in the same week as another test; max spend INR 0 unless owner explicitly approves a budget | **start/end date:** UNKNOWN; queued, not scheduled | **decision rule:** Keep only if test-arm median is at least 1.5× control with n≥3 per arm; otherwise kill or call inconclusive. Requires a separate test window and owner confirmation.

**Test card:** `FC-TIME-03` | **hypothesis:** [HYPOTHESIS] A changed posting time may affect the primary metric | **single variable:** Posting time only | **fixed controls:** Same format, hook, CTA, and creative; no boost | **primary metric:** 72-hour median views | **baseline:** UNKNOWN — provide baseline medians before posting | **sample size / duration:** 3 Reels per arm; up to 14 days | **stop rule:** Do not run in the same week as another test; max spend INR 0 unless owner explicitly approves a budget | **start/end date:** UNKNOWN; queued, not scheduled | **decision rule:** Keep only if test-arm median is at least 1.5× control with n≥3 per arm; otherwise kill or call inconclusive. Requires a separate test window and owner confirmation.

**Test card:** `FC-BOOST-DECLINE` | **hypothesis:** UNKNOWN | **single variable:** Paid boost — declined; not part of these tests | **fixed controls:** No paid promotion | **primary metric:** UNKNOWN | **baseline:** UNKNOWN | **sample size / duration:** Not applicable | **stop rule:** No spend; max INR 0 without explicit owner budget approval | **start/end date:** UNKNOWN | **decision rule:** Do not proceed without explicit budget approval. No posting, scheduling, boosting, or other execution is authorized by this draft.
