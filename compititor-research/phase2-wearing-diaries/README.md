# Phase 2 — Evidence-Backed Competitor Reverse Engineering & Affiliate Growth Strategy

**Target competitor:** `@wearing.diaries` · **For:** FitCheck `@fitcheck_.diaries`  
**Completed:** 2026-12-24 (UTC) · **Status:** COMPLETE WITH LIMITATIONS — design/analysis only. No publish, DM, spend, account, connector or configuration change.  
**Evidence base:** preserved Phase 1 pack only (`../phase1-wearing-diaries/`): 18 public Reels, snapshot 2026-12-24. **No new external data was collected for Phase 2, and no Phase 1 evidence was modified.**

## Start here

1. **`phase2_final_report.md`** — executive verdict, strongest evidence-backed findings, strategy summary, experiment summary, gaps, owner decisions.
2. **`reel_by_reel_reverse_engineering.md`** — 18 per-Reel reverse-engineering sections with exact timestamped citations and limits (machine-readable source: `data/reel_reverse_engineering.json`).
3. **`cross_reel_pattern_database.md`** — 13 patterns P01–P13, evidence vs counter-evidence, confidence, linked hypotheses.
4. **`audience_problem_database.md`** — 8 problem themes AP-01–AP-08 and three jobs-to-be-done.
5. **`affiliate_funnel_analysis.md`** — observed competitor funnel, honest metric limits, FitCheck target funnel and gates.
6. **`fitcheck_content_strategy.md`** — FitCheck content system, formats, hook/CTA banks, caption formula and compliance checklist.
7. **`30_day_experiment_plan.csv`** — 30 day rows: 24 planned test Reels (4 blocks × 3 matched pairs) + 4 analysis days + 2 synthesis days.
8. **`hypothesis_database.json`** — 12 hypotheses H01–H12, experiment map, measurement rules, pre-registered decision heuristic.
9. **`ai_automation_requirements.md`** — design requirements AR-01–AR-33 for research, content, approval, DM, measurement and safety (not implemented here).
10. **`pinterest_content_strategy.md`** — optional manual-only Pinterest design; zero Pinterest data; all platform effects labelled hypothesis.
11. **`evidence_coverage_report.md`** — coverage arithmetic, field availability, reliability, validation summary, gaps.
12. **`phase2_limitations.md`** — full sampling, causal, transfer, execution, compliance and decision limits.

## Required deliverables checklist

| Required file | Present |
|---|---|
| `phase2_final_report.md` | yes |
| `reel_by_reel_reverse_engineering.md` | yes |
| `cross_reel_pattern_database.md` | yes |
| `audience_problem_database.md` | yes |
| `affiliate_funnel_analysis.md` | yes |
| `hypothesis_database.json` | yes |
| `fitcheck_content_strategy.md` | yes |
| `30_day_experiment_plan.csv` | yes |
| `pinterest_content_strategy.md` | yes |
| `ai_automation_requirements.md` | yes |
| `evidence_coverage_report.md` | yes |
| `phase2_limitations.md` | yes |

**Supporting additive files:** `data/reel_reverse_engineering.json`, `scripts/validate_phase2.py`, this `README.md`.

## Label semantics

- `[VERIFIED]` — observed in the preserved public snapshot/caption/frame or exact measurement recorded in Phase 1; snapshot-bounded.
- `[TOOL ESTIMATE]` — machine-derived (WatchReel/ASR/OCR/cuts/loudness); draft, not verbatim truth.
- `[INTERPRETATION]` — analyst inference; not proven.
- `[HYPOTHESIS]` — untested, falsifiable proposition.
- `[UNKNOWN]` — not observable / not collected (views, reach, retention, saves, shares, clicks, orders, commission, demographics, DM delivery).

## Validate

Run from this folder (`compititor-research/phase2-wearing-diaries/`):

```powershell
python scripts\validate_phase2.py
```

The validator checks all deliverables, the 18-Reel citation set against exact Phase 1 derived-timeline intervals, snapshot counts in `data/reel_reverse_engineering.json`, hypothesis/experiment cross-references, the 30-day balanced one-variable CSV with **per-experiment changed-field rules** (E1 hook only; E2 CTA only; E3 CTA-repetition only; E4 arm-only format assignment), price/slur absence across every public-copy CSV column, **no DM/link/delivery implication in E2/E3 public wording**, fabricated-metric scans across Markdown and structured JSON, runs the Phase 1 read-only validator, checks Phase 1 working-tree cleanliness **and** `git diff main...HEAD -- compititor-research/phase1-wearing-diaries/`.

## Hard limits (short version)

- 18 Reels only: 17 in the logged-out Dec 9–24, 2026 grid + 1 older public Reel (Nov 12). **126 older own posts** (149 − 23 visible own; 24 grid items = 23 own + 1 sister) were not accessible; visible own posts = 15.4% of 149. Total Reel denominator `[UNKNOWN]`.
- No views/reach/retention/saves/shares/follows/clicks/orders/commission for any competitor Reel; comment evidence is 175 sampled comments (~2.1% of 8,452), not random.
- Keyword-CTA Reels occupy the top six comment/like ratios in this snapshot, but that is association, not causation, delivery, purchases or revenue.
- `DfojQYwxdpJ` (141,041 likes) is an older November outlier; not a like-for-like benchmark.
- FitCheck side: 0 posts at last check; Reel v0.2 parked (owner rejected TTS audio); `external_publish` not approved; `instagram_manage_insights` not connected; auto-DM backend verified with signed synthetic events only, not yet a real comment; 3 selected SKUs, 2 links `affiliated=true` and 1 link tracking pending.
- Nothing in Phase 2 authorizes publishing, DMs, spending, plan upgrades, account changes or connector changes. Owner approval and the existing gates are required.
