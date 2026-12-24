# Content-pod skill exam — Wave 1 (20261223T114807Z)

- Scope: hook_writer, scriptwriter, storyboarder, outfit_planner, editor_copilot, caption_seo, ai_lookbook_producer
- Baseline = agent system prompt only. Skilled = prompt + SKILL.md packs (`boss-agent/skills/`) + live tool results (`boss_agent/agent_tools.py`).
- Same brain for both: `TextBrain.for_agent` (Copilot CLI first, OpenCode fallback). Deterministic rubric checks; score = 10 x passed/total.
- Draft only — nothing published, sent or spent.

## Score table

| Agent | Baseline | Skilled | Delta | Checks passed (skilled) |
|---|---:|---:|---:|---|
| hook_writer | 10.0 | 10.0 | +0.0 | 6/6 |
| scriptwriter | 7.1 | 10.0 | +2.9 | 7/7 |
| storyboarder | 10.0 | 10.0 | +0.0 | 7/7 |
| outfit_planner | 6.7 | 10.0 | +3.3 | 6/6 |
| editor_copilot | 8.8 | 10.0 | +1.2 | 8/8 |
| caption_seo | 7.8 | 8.9 | +1.1 | 8/9 — missed: 8+ hashtags |
| ai_lookbook_producer | 8.8 | 10.0 | +1.2 | 8/8 |

**Average score — baseline: 8.5 / 10  →  skilled: 9.8 / 10**

## Per-check detail (skilled vs baseline)

### hook_writer

| Check | Baseline | Skilled |
|---|---|---|
| 5-row table | PASS | PASS |
| names #1 pick | PASS | PASS |
| first-frame text | PASS | PASS |
| names formula | PASS | PASS |
| prices verified only | PASS | PASS |
| no cheap/sasta | PASS | PASS |

### scriptwriter

| Check | Baseline | Skilled |
|---|---|---|
| timecodes 0:00-54s | — | PASS |
| all 5 look names | PASS | PASS |
| CTA comment LOOKBOOK | PASS | PASS |
| AI label mentioned | PASS | PASS |
| flat-lay/pose visual note | — | PASS |
| prices verified only | PASS | PASS |
| no cheap/sasta | PASS | PASS |

### storyboarder

| Check | Baseline | Skilled |
|---|---|---|
| table columns | PASS | PASS |
| all 5 looks | PASS | PASS |
| AI label >=18s plan | PASS | PASS |
| faceless / featureless | PASS | PASS |
| safe zone noted | PASS | PASS |
| asset checklist w/ flat-lay + pose | PASS | PASS |
| no cheap/sasta | PASS | PASS |

### outfit_planner

| Check | Baseline | Skilled |
|---|---|---|
| valid JSON | PASS | PASS |
| 5 looks | PASS | PASS |
| pieces >=3 each | — | PASS |
| prompts faceless+9:16+cream+clean | PASS | PASS |
| verified swap present & prices allowed | — | PASS |
| no cheap/sasta | PASS | PASS |

### editor_copilot

| Check | Baseline | Skilled |
|---|---|---|
| V1/V2/A1/A2 tracks | PASS | PASS |
| timing 0:00-54s | PASS | PASS |
| AI label >=18s | PASS | PASS |
| ASCI affiliate disclosure | PASS | PASS |
| export 1080x1920 30fps | — | PASS |
| missing-assets checklist | PASS | PASS |
| safe zones | PASS | PASS |
| no CapCut | PASS | PASS |

### caption_seo

| Check | Baseline | Skilled |
|---|---|---|
| line 1 disclosure | — | PASS |
| AI disclosure line | PASS | PASS |
| CTA comment LOOKBOOK | PASS | PASS |
| all 5 looks | PASS | PASS |
| 8+ hashtags | — | — |
| alt text | PASS | PASS |
| keywords/SEO line | PASS | PASS |
| prices verified only | PASS | PASS |
| no cheap/sasta | PASS | PASS |

### ai_lookbook_producer

| Check | Baseline | Skilled |
|---|---|---|
| all 5 looks | — | PASS |
| faceless / featureless model | PASS | PASS |
| blank face / no facial features | PASS | PASS |
| cream background | PASS | PASS |
| 9:16 / vertical | PASS | PASS |
| flat-lay / cut-out prompts x5 | PASS | PASS |
| alternate pose prompts | PASS | PASS |
| no text/logos + no fake try-on | PASS | PASS |

## Run notes

- Outputs saved in `C:\Users\Administrator\Downloads\Affiliate-Marketting\boss-agent\runs\skills-exam\20261223T114807Z` (per-task markdown: `<mode>-<agent>.md`).
- Timeouts/failures are visible in the saved files; fallback chain handled provider errors automatically.

## Update — caption_seo hashtag fix (2026-12-23T11:52Z)

- Caption skill (`skills/caption-seo-pack/SKILL.md`) tightened: exactly 9 hashtags, counted before returning (never fewer than 8).
- Re-test `caption_seo` skilled (same task, Copilot CLI): **10.0 / 10 (9/9)**, 25.7s, run `boss-agent/runs/skills-exam/20261223T115233Z`.
- Final skilled average across the 7 content agents: **10.0 / 10** (baseline 8.5).
- Also moved storyboarder/editor_copilot/ai_lookbook_producer to the strong (Copilot-first) tier: OpenCode first was timing out ~180s per call on long content prompts; after the change the full exam ran in 229s instead of 605s.
- Test suite: 146 offline tests pass.
