# Evidence Coverage Report — Phase 2 (@wearing.diaries)

**Phase:** 2 — Evidence-Backed Competitor Reverse Engineering & Affiliate Growth Strategy  
**Built:** 2026-12-24 (UTC) · **Workspace:** `compititor-research/phase2-wearing-diaries/`  
**Data source:** only the preserved Phase 1 pack at `../phase1-wearing-diaries/` (18 public Reels, snapshot 2026-12-24). **No new external data, account login, scraping, cookies, DM test, publish or spend was performed for Phase 2.**  
**Labels:** `[VERIFIED]` observed in preserved evidence; `[TOOL ESTIMATE]` machine/draft measurement; `[INTERPRETATION]` analyst inference; `[HYPOTHESIS]` untested; `[UNKNOWN]` not observable.

---

## 1. Coverage at a glance

| Dimension | Covered by Phase 2 | Coverage | What is missing / limit |
|---|---:|---:|---|
| Publicly accessible Reels in the discovered set | 18 / 18 | **100%** of discovered set | Discovered set = 17 own Reels in logged-out Dec 9–24 grid + 1 older public Reel `DfojQYwxdpJ` (Nov 12). Not a full-account archive. |
| Own Reels visible in logged-out grid | 17 / 17 | **100%** of visible Reel posts | 6 visible own carousels excluded (not Reels) |
| Account-total post coverage | 23 own visible / 149 posts = **15.4%** | partial | **126 older own posts** = 149 − 23 visible own posts; behind login wall; not accessed. 24 grid items = 23 own + 1 sister @lookwell.diaries. |
| Total Reel denominator | `[UNKNOWN]` | not computable | Platform does not show total Reel count logged-out; cannot claim whole-account completeness. |
| Per-Reel structured reverse engineering | 18 / 18 | **100%** | Each has JSON record, markdown section, timed evidence refs, limits. |
| Phase 1 reports + derived unified timelines | 18 / 18 each | **100%** | 18 REPORT.md, 18 contact sheets, 720 sampled frames, 90 keyframes, 18 SRT/transcript MD, 54 derived timeline files. |
| Likes and comments snapshot | 18 / 18 | **100%** | Snapshot 2026-12-24 only; not performance proof; can change. |
| Views / reach / retention / saves / shares | **0 / 18** | **0%** | Not publicly visible. `[UNKNOWN]` for every Reel. |
| DM delivery / clicks / orders / commission | **0 / 18** | **0%** | Not publicly visible; delivery mechanics unknown. |
| Comment text | 16 / 18 Reels; 175 comments / 8,452 total = **~2.1%** | very small, non-random | 2 Reels had 0 comments; 1–12 comments per sampled Reel; top-comment selection; no usernames stored. |
| Full commenter demographics | 0 | **0%** | No age/gender/city/income data; target audience is an inference, not analytics. |
| Bio / profile snapshot | 1 snapshot (2026-12-24) | point-in-time | 98,801 followers, 0 following, 149 posts, 3 external bio links + Threads; no affiliate link in bio at snapshot. |
| Pinterest / other channels | 0 | **0%** | Pinterest strategy is intentionally untested `[HYPOTHESIS]`; see `pinterest_content_strategy.md`. |

**Arithmetic lock:** 24 grid items = **23 own posts** + **1 sister-account (@lookwell.diaries) reel**; older own posts not observable = **149 − 23 = 126**; visible own post share = **23 / 149 = 15.4%**; invisible share = **126 / 149 = 84.6%**. Never write 149 − 24 = 125 or describe all 24 grid items as own posts.

---

## 2. Field-level evidence availability (18 Reels)

| Evidence layer | Available | How complete | Reliability | Caveat carried into Phase 2 |
|---|---:|---|---|---|
| Reel ID, URL, publication date, duration | 18/18 | complete as collected | High | Public snapshot; duration from WatchReel/yt-dlp |
| Caption + hashtags | 18/18 | complete | High for text | 18/18 exactly 5 hashtags; captions 311–1,086 chars; no explicit price/currency pattern found in Reel captions |
| Likes / comments counts | 18/18 | complete snapshot | High snapshot | Dynamic counts; 2026-12-24 snapshot; `DfojQYwxdpJ` is 6 weeks older than Dec window |
| Per-Reel REPORT.md | 18/18 | complete 12-section reports | Medium–High | Analyst review of sampled frames/contact sheets, not continuous playback |
| Contact sheet + keyframes | 18 sheets; 90 keyframes (5/Reel) | 100% Reels | Medium visual | 40 sampled frames/Reel = 720; contact sheets show 16 of 40; not continuous |
| OCR text/keyframe share | 18/18 | all Reels processed | Medium (draft) | OCR errors e.g., one label read as “Lenin pants” for “Linen pants”; exact claims checked against frames where needed |
| ASR transcript (`.srt` + MD) | 18/18 | all Reels | Medium, with low stretches | `base` ×16, `small` ×2; 5 Reels carry “speech not transcribed” warning stretches; 3 Reels have ≥1 suspect ASR segment (DhILyMnxm7e, DhJneY2TFzr, DhKzBhMxjKv). Draft, never verbatim truth; no direct quotes from suspect stretches. |
| Audio class/loudness | 18/18 | all Reels | Medium for tool metrics; Low for meaning | Machine classification only; no human listening; WPM based on ASR words; loudness −15.1 to −14.1 LUFS; true-peak values >0 dBFS treated as tool output, not proof |
| Scene-cut counts | 18/18 | all Reels | Low–Medium as swap proxy | Detector found 1 cut on `DhP7zZNRBG_` vs ~10 jacket swaps and 1 cut on `Dg7P0xqTlDx` vs 8+ jeans swaps; treat cuts as undercount on same-background edits |
| Music attribution (page text) | 14/18 observed | 11 named tracks + 3 “Original audio” | Medium for page text; Low for actual audio use | 4/18 hygiene Reels = unknown; licensing/actual audio mix not verified |
| AI-content label observed on logged-out page | 13/18 observed | 1 recorded false (`DhSLaBjxbuf`) + 4 blank (hygiene) | Medium observation; absence not confirmed | Header scrape can miss label; never claim “no AI” from blank/absence |
| Comment sample | 16/18 Reels; 175 comments | tiny (~2.1% of 8,452) | Low for inference | Top comments selected via yt-dlp; 2 Reels zero comments; 1 comment on women's Reel; non-representative |
| Derived unified timelines + audio evidence | 18/18 each (54 files) | complete generated set | Medium–High for traceability | Derived from Phase 1 report/JSON; beat timing/song identity not claimed |
| Original downloaded media | 0/18 retained | 0% in workspace | n/a | Media deleted after frame extraction; re-analysis requires re-download from public URL |
| Views/reach/saves/shares/follows/clicks/sales/commission | 0/18 | 0% | none | `[UNKNOWN]` everywhere; never impute or estimate |

---

## 3. Phase 2 deliverable coverage map

| Required deliverable | Status | Primary inputs | What it adds / traceability |
|---|---|---|---|
| `phase2_final_report.md` | complete | all Phase 2 files, Phase 1 summary | Executive synthesis, strongest patterns, decisions, limits, owner next steps |
| `reel_by_reel_reverse_engineering.md` | complete | `data/reel_reverse_engineering.json`, Phase 1 REPORT/timelines | 18 per-Reel reverse engineering with exact evidence refs and limits |
| `cross_reel_pattern_database.md` | complete | 18-Reel inventory/metadata/timelines | 13 patterns P01–P13 with evidence, counter-evidence, confidence, linked hypotheses |
| `audience_problem_database.md` | complete | captions, comments sample, keyframe observations | 8 problem themes AP-01–AP-08 + 3 jobs; non-representative warning |
| `affiliate_funnel_analysis.md` | complete | CTA evidence, comment samples, profile snapshot, owner-side state | Stage map, what can/cannot be computed, FitCheck funnel design, gates |
| `hypothesis_database.json` | complete | Phase 1 patterns, experiment design | 12 falsifiable hypotheses H01–H12, 4 mapped to E1–E4; decision rules, confounds |
| `fitcheck_content_strategy.md` | complete | Phase 2 patterns/funnel/hypotheses, FitCheck rules | Positioning, content mix, 5 formats, hook/CTA banks, caption formula/samples, audio/compliance, cadence |
| `30_day_experiment_plan.csv` | complete | H01, H02, H03, H05, H06; experiment design | 30 day rows: 24 planned test posts (4 blocks × 3 pairs, balanced A/B) + 4 analysis + 2 synthesis days; owner gates |
| `pinterest_content_strategy.md` | complete | FitCheck positioning/problem database; no Pinterest data | Optional manual-only design; all platform effects labelled hypothesis; no account/spend/auto-post |
| `ai_automation_requirements.md` | complete | repo baseline (`agent_specs`, allowlist, gates, DM flow) | AR-01–AR-33 requirements, data objects, agent boundaries, acceptance tests; design only |
| `evidence_coverage_report.md` | complete | this file | Coverage, reliability, arithmetic, validation summary |
| `phase2_limitations.md` | complete | all above | Epistemic, sampling, causal, platform, operational and legal/compliance limits |

**Supporting additive files:** `data/reel_reverse_engineering.json` (machine-readable per-Reel evidence), `scripts/validate_phase2.py` (validation), `README.md` (index), and optional validation receipt if produced. No Phase 1 file was modified.

---

## 4. Phase 2 validation

**Command (from `compititor-research/phase2-wearing-diaries/`):**

```powershell
python scripts\validate_phase2.py
```

**Checks performed by the validator:**
1. All 12 required deliverables plus supporting JSON and this validator exist and are non-empty.
2. All 18 Reel IDs from Phase 1 `reel_inventory.csv` appear exactly once in the per-Reel JSON and as sections in `reel_by_reel_reverse_engineering.md`; no unknown Reel ID appears in any citation.
3. **Every explicit `REEL_ID @ start–end s` citation** in Phase 2 Markdown/JSON is parsed, both citation times and timeline row values are rounded to 3 decimals, and the pair is matched **exactly** against a `start`/`end` pair in the Phase 1 derived timeline for that Reel (analyst timeline row, CTA event or other preserved timeline row). This covers per-Reel reverse engineering, patterns, audience/funnel/strategy docs, hypotheses and JSON.
4. Per-Reel JSON has required fields, valid epistemic labels, and non-empty evidence refs; snapshot counts in the JSON match Phase 1 `reel_inventory.csv`; duration matches within 0.011 s (3-decimal rounding).
5. `hypothesis_database.json`: 12 unique IDs; every hypothesis has label `HYPOTHESIS`, evidence reels exist, all cited refs validate, every `tested_by` experiment exists, required fields present; experiment map covers E1–E4.
6. `30_day_experiment_plan.csv`: exactly 30 rows/Days 1–30; 4 test blocks (E1–E4) × 3 pairs × 2 arms = 24 posts; balanced A/B per block; paired concepts match within pair; non-test days are analysis/synthesis only; hypotheses exist; one primary variable per block. **Per-experiment changed-field enforcement:** E1 must change only `hook`; E2 only `cta`; E3 only `cta` (spoken repetition wording); E4 changes only arm assignment (format), with `hook` and `cta` identical. **Public-copy scan:** every CSV column not designated internal control/metadata is scanned on every row (currently `concept_title`, `hook`, `cta`; future columns such as `script`, `voiceover_text`, `overlay_text`, `caption`, `on_screen_text`, `alt_text`, `hashtags` are automatically included) for price/currency patterns and forbidden budget slurs. **Pre-DM-test safeguard:** E2/E3 public-copy fields must not imply DM/link/details/delivery; both use non-delivery **`Follow and comment — KEYWORD`** CTAs. Status is `PLANNED_NOT_AUTHORIZED`/non-posting.
7. Phase 1 validation + baseline immutability: run Phase 1 `scripts/validate_phase1.py` and require PASS (18 reels/18 reports/720 frames/18 sheets/18 SRT/16 claims); require Phase 1 working tree clean **and** `git diff main...HEAD -- compititor-research/phase1-wearing-diaries/` empty (baseline comparison, not only working tree).
8. Labeling and fabrication guards: deliverables mention all five required labels; risky numeric outcome patterns are scanned in **both Markdown and structured JSON values/keys** (e.g., numeric `views`, `reach`, `sales`, `orders`, `clicks`, `commission`); sample caption blocks and CSV public-copy fields are also checked for price/slur patterns. *(The validator is a guardrail, not a replacement for reading; phrase-level risks are noted in `phase2_limitations.md`.)*

### Latest validation result

**PASS** (run 2026-12-24 UTC from this folder with `python scripts\validate_phase2.py`):

- Required deliverables **12/12** and supporting files **3/3** present and non-empty.
- **18/18** Reels present in structured JSON and per-Reel markdown; snapshot likes/comments/dates/durations match Phase 1 inventory; views/saves/shares remain `UNKNOWN`.
- **389 timestamp citations** parsed across 13 Phase 2 files (86 in per-Reel JSON + 86 in per-Reel markdown, 52 in pattern database, 48 in hypothesis database, 35 in funnel analysis, 35 in problem database, 24 in final report, 23 in content strategy) representing **80 unique `Reel @ interval` pairs**; **0 mismatches** against exact Phase 1 timeline intervals and **0 unknown Reel IDs**.
- **12 unique hypotheses** H01–H12; experiment map E1–E4 cross-references valid; required fields/labels present.
- **30 CSV rows** = Days 1–30: **24 planned test posts** (E1–E4, 3 pairs × 2 arms each, balanced 3 A / 3 B) + **4 analysis days** + **2 synthesis days**. Hardened checks pass: E1 changes only `hook`, E2 only `cta`, E3 only `cta` repetition wording, E4 changes only arm format assignment; E2/E3 public CTAs are non-delivery `Follow and comment — KEYWORD` prompts with no DM/link/details/delivery wording; every public-copy CSV column (currently 3) is scanned for price/currency patterns and forbidden budget slurs; all test rows are `PLANNED_NOT_AUTHORIZED`. Structured JSON values/keys are also scanned for fabricated numeric unavailable metrics.
- **Phase 1 read-only validator:** PASS (18 reels, 18 reports, 720 frames, 18 sheets, 18 SRT, 16 claims). Phase 1 working tree clean **and** `git diff main...HEAD -- compititor-research/phase1-wearing-diaries/` empty — no Phase 1 evidence modified.

---

## 5. Known evidence gaps and how they could be closed (owner approval required)

| Gap | Current state | How it could be closed | Not allowed |
|---|---|---|---|
| Competitor views/reach/retention/saves/shares | `[UNKNOWN]` for all 18 Reels | No ethical/public way found; would need owner-provided analytics from the competitor account (not available) | Guessing, scraping behind login, using third-party “view” estimates as fact |
| 126 older own posts / pinned posts | Not accessible logged-out | Login/cookie access would violate Phase 1 public-only scope; can note as future owner decision but no bypass | Login bypass, private/account access |
| Full comment corpus / unique commenters | 175 sampled comments only | Only if an owner-approved export is lawfully available; not available from public logged-out page | Scraping at scale, storing usernames/PII |
| DM delivery/clicks/orders/commission | `[UNKNOWN]` | Only from actual owner-side future tests and affiliate dashboards after launch; none exist | Claiming conversion from comments or likes |
| Competitor music/actual audio semantics | Page credits only on 14/18; 4 unknown | Human listening/verification of licensed audio (not done) | Assuming music drives engagement |
| FitCheck Insights (reach/saves/hold/follows) | `instagram_manage_insights` not connected; insights step `BLOCKED_CONNECTOR` | Owner decides whether to connect scope; then new pre-registered cycle | Estimating missing metrics or back-filling |
| FitCheck real-comment auto-DM test | Backend signed-event verified; live real comment not tested; 0 published Reels | Owner approves/publishes one Reel; one real comment test; inspect `dm_events` | Simulating live public comments on a real account without approval; claiming live test |
| Tracked link for third selected SKU | Myntra merchant page; Earnly tracking pending | Attach verified tracking or exclude from tracked reporting | Reporting untracked link clicks/commission as tracked |
| Pinterest performance | 0 data | Manual owner-approved 28-day pilot after prerequisites | Assuming traffic, auto-posting, spend |
| Competitor affiliate relationships | Unknown | Not public; cannot verify without disclosure | Claiming know-how of competitor's commission/program |

---

## 6. Honest coverage conclusion

- **Complete for what was discovered and accessible:** 18/18 discovered public Reels have structured reports, transcripts, sampled visuals, timelines, per-Reel Phase 2 records and valid timestamp citations.
- **Not a complete account or market study:** only ~15.4% of posts are visible logged-out, total reel count is unknown, no views/reach/saves/shares, no DM/click/order data, no audience demographics and comment sample ~2.1% of comments.
- **Strongest evidence:** public snapshot counts/text (likes, comments, captions, dates, CTA wording, hashtags) — `[VERIFIED]` within snapshot limits.
- **Weakest evidence:** causal claims, retention/attention, conversion, revenue and audience identity — `[UNKNOWN]`; Phase 2 proposes tests, not conclusions.
