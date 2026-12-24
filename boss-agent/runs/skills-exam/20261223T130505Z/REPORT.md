# Content-pod skill exam — Wave 1 (20261223T130505Z)

- Scope: hook_writer, scriptwriter, storyboarder, outfit_planner, editor_copilot, caption_seo, ai_lookbook_producer
- Baseline = agent system prompt only. Skilled = prompt + SKILL.md packs (`boss-agent/skills/`) + live tool results (`boss_agent/agent_tools.py`).
- Same brain for both: `TextBrain.for_agent` (Copilot CLI first, OpenCode fallback). Deterministic rubric checks; score = 10 x passed/total.
- Draft only — nothing published, sent or spent.

## Score table

| Agent | Baseline | Skilled | Delta | Checks passed (skilled) |
|---|---:|---:|---:|---|
| hook_writer | nan | nan | +nan |  |
| scriptwriter | nan | nan | +nan |  |
| storyboarder | nan | nan | +nan |  |
| outfit_planner | nan | nan | +nan |  |
| editor_copilot | nan | nan | +nan |  |
| caption_seo | nan | 10.0 | +nan | 9/9 |
| ai_lookbook_producer | nan | nan | +nan |  |

**Average score — baseline: 0.0 / 10  →  skilled: 10.0 / 10**

## Per-check detail (skilled vs baseline)

## Run notes

- Outputs saved in `C:\Users\Administrator\Downloads\Affiliate-Marketting\boss-agent\runs\skills-exam\20261223T130505Z` (per-task markdown: `<mode>-<agent>.md`).
- Timeouts/failures are visible in the saved files; fallback chain handled provider errors automatically.
