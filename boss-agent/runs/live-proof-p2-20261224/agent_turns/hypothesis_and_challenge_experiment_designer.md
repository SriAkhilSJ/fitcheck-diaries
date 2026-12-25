<!-- agent=experiment_designer stage=hypothesis_and_challenge provider=opencode model=opencode:default live=True upstream=competitor_scout patterns=E7,E1,B2,B5,B6,E2 -->
## Challenge to Competitor Scout synthesis — confounders & weak assumptions

1. **E1 comment/like ratios are self-fulfilling** — the CTA *instructs* viewers to comment the keyword, so a high ratio measures instruction-following, not organic interest or conversion. n=2 cited, list incomplete, views UNKNOWN → no true engagement rate. Cannot label "high engagement."

2. **B2 numeral-led titles confounded with topic/structure** — list reels may win because structured content is inherently more shareable, not because of the numeral. Counts inconsistent (3/4/5/7/10); no control for audio, thumbnail, first-frame visual, or posting slot. Seasonal timing (B5) overlaps, so numeral effect is not isolated.

3. **B5 seasonal timing is not a testable single variable** — New Year content peaks by nature; "post ahead of event" bundles topic + timing + audience mood. No control arm posted off-season with same content.

4. **B6 repost lift confounded by timing/algorithm** — Dec 12 repost (2,784 likes) vs Dec 10 original (1,589) differs in slot, algorithm state, and accumulated audience; "same concept with variants" means multiple variables changed, so the lift is not attributable to reposting.

5. **A2 faceless adaptation is an unverified leap** — "recurring presenter/outfit rotation" almost certainly shows a visible person; FitCheck is faceless (no face on camera). Claiming a "repeatable faceless visual setup" achieves parity is [HYPOTHESIS], not [VERIFIED]. Direct replication is impossible.

6. **C4 price-free is association, not a tested strategy** — 18/18 no explicit prices, but "kam price" vague wording still communicates price indirectly. Absence of prices may be a platform/ASCI/category norm, not a performance choice. No price-hook vs no-price-hook comparison exists.

7. **C5 multi-surface CTA has small n and ambiguous active ingredient** — only 3 cited Reels; consistency across surfaces may not be the driver (the keyword itself, topic, or account size could be). Views UNKNOWN.

8. **All performance claims lack a denominator** — views/reach/saves/shares/follows/clicks/sales are UNKNOWN. Comment/like ratio is the only derived metric and it's confounded (see #1). Any "win" is association only; no causality.

9. **Incomplete data** — A2 and E1 lists explicitly incomplete; cannot generalize to "dominates" or "recurring."

10. **Monetization unverified** — "link DM mein" + Flipkart URLs visible, but DM delivery and sales are UNKNOWN; competitor funnel may not convert. Copying the surface without the verified outcome is unsafe.

---

## Test card — FC-LAYER-HOOK-01

| Field | Value |
|---|---|
| **id** | FC-LAYER-HOOK-01 |
| **hypothesis** | For faceless, price-free Reels on affordable college winter layering, a numeral-led first-frame hook ("5 layered looks") increases 72h median likes vs a descriptive hook ("college winter layering"), holding format/CTA/posting window constant. [HYPOTHESIS] |
| **single variable** | On-screen first-frame text hook style — Control (A): descriptive hook ("college winter layering"); Test (B): numeral-led hook ("5 layered looks"). Only this text differs. |
| **fixed controls** | Same 3 outfits (each <INR 1499 private; price-free public), same faceless framing (hanger or chin-down, identical camera distance/background), same audio track, same CTA "Follow and comment — LAYER" on-screen ≥1/3 runtime + caption first line, same caption structure (price-free; ASCI disclosure if any tracked link/brand material), same duration 30–45s, same posting window (e.g. Mon/Wed/Fri 19:00 IST), same editor. |
| **primary metric** | 72h median likes (views/reach INACCESSIBLE; no views claim). |
| **baseline** | FitCheck own baseline not supplied → UNKNOWN / to-be-established from first 3 control Reels. Competitor reference (not FitCheck baseline): wearing.diaries Reels like counts 1,589 / 2,784 for reposted New Year concept [VERIFIED competitor, n=2] — do not use as FitCheck baseline. |
| **sample size / duration** | n=3 per arm = 6 Reels; paired alternation (A,B,A,B,A,B) over max 14 days; same-age snapshot 72h ±1h. |
| **stop rule** | Stop after 6 Reels or 14 days (whichever first); stop immediately on compliance/safety/abuse/opt-out signal; max spend INR 0 (no boost). If a confounder changes (posting slot, audio, framing), pause and log deviation. |
| **start/end date** | UNKNOWN / not scheduled — to be set by orchestrator in content calendar (no invented dates). |
| **decision rule** | If test arm (numeral hook) wins ≥2/3 matched pairs AND 72h median likes lift ≥ +15% vs control, with guardrail (comment/like ratio) not worse than −20% → Keep numeral hook. Otherwise Kill / inconclusive. Thresholds are unvalidated heuristics, not benchmarks. Label outcome supported-directional / not supported / inconclusive. No "viral"/"significant" claims. |
| **spend cap** | INR 0. |
| **escalation** | Needs boosted posts/budget or conflicts with another test same week → escalate to Orchestrator/owner. |

**Confounder logging required:** posting slot, audio track, first-frame visual, outfit, and any deviation from pre-registration recorded per Reel. If confounders change, downgrade the call to inconclusive. Views/reach/saves/shares/follows/clicks/orders remain INACCESSIBLE throughout; no DM/link delivery promise (non-delivery CTA only).
