# Course: "The wearing.diaries Method" — turning one Instagram channel into a PhD for our 19 agents

**Source dossier:** `01-channel-data.md` (12 newest posts of @wearing.diaries, 7 fashion posts + 2 off-niche hygiene, 3 carousel captions; 6 reels studied by contact sheet, reference reel by 1 fps) · **Date:** 2026-12-23.
**Goal:** learn the channel's content system → divide into a synopsis → sub-agents tear down each module into a lesson pack → inject lessons into our agents → exam (10 tasks per agent, pass = 9/10 on 3 runs).
**Status note:** the IG login wall hides older posts; the course is built from the 12 newest posts + the shared reel. Re-audit later if more posts become visible.

## Synopsis — 6 modules

| Module | Title | What it teaches | Lesson-pack owner | Main agent(s) taught |
|---|---|---|---|---|
| **M1** | Visual system & AI image prompt library | AI cast (blank-face presenter + models), outfits, poses, props ("?" briefcase, red circle, ✗/✓, No.X), backgrounds, typography, shot grammar, copyable image-prompt templates | Subagent A | AI Lookbook Producer (#19), Storyboarder, Outfit Planner, Editor Copilot |
| **M2** | Format library | 7 reel templates + 3 carousel templates with timed beats, overlays, end cards, CTA and when to use each | Subagent B | Storyboarder, Hook Writer, Editor Copilot, Outfit Planner |
| **M3** | Writing system | Hinglish hook formulas, caption anatomy, look naming, keyword block, hashtags, overlay copy, CTA phrasing | Subagent C | Hook Writer, Scriptwriter, Caption/SEO |
| **M4** | Funnel, cadence & distribution | Reach lane vs conversion lane, 1/day rhythm, "Comment link" → DM, keyword CTAs, "WD updates" channel, profile end card, sister account | Subagent D | DM Concierge, Community Manager, Analyst, Orchestrator |
| **M5** | Guardrails & what not to copy | AI-content label, ASCI disclosure, real celebrity photos, price truth, "auto dm", hygiene claims, our faceless + no-cheap rules | Subagent E | Compliance Checker + all agents |
| **M6** | Agent curriculum & exam | Map each module to the 19 agents, add lesson rules to prompts, 10-question viva per agent + 10-task practical exam | Orchestrator (main agent) | all 19 |

## Module outputs
Each subagent writes its lesson pack to `modules/M<k>-*.md` containing: key concepts · exact recipes/templates (copyable) · good/bad examples · rules for our agents · 10 quiz questions with answers.

## Delivery log (2026-12-23)
- **Modules written (5/5)** by subagents → `modules/M1-visual-system.md`, `M2-format-library.md`, `M3-writing-system.md`, `M4-funnel-cadence.md`, `M5-guardrails.md`.
- **Taught:** `boss-agent/boss_agent/course_lessons.py` — lesson rules injected into 12 agent prompts + cards (`orchestrator`, `ai_lookbook_producer`, `outfit_planner`, `storyboarder`, `editor_copilot`, `hook_writer`, `scriptwriter`, `caption_seo`, `dm_concierge`, `community_manager`, `analyst`, `compliance_checker`). New role **AI Lookbook Producer** added → **19 agents** (`boss-agent/agents/` regenerated, `HUMAN_REFERENCES` + `agents/` refs updated).
- **Exam:** `boss-agent/evals/course_tasks.py` — 40 tasks (ai_lookbook_producer, outfit_planner, storyboarder, caption_seo × 10). Runner: `python evals/run_hiring_eval.py --suite course --workers 4 --max-tokens 6500`. Runs in `boss-agent/runs/course-eval/`.
- Results write-up: `compititor-research/audit/course-viva-results.md` (see that file for the scorecard and retrain loop).

## Exam ("PhD viva")
For each agent: 10 practical tasks in the wearing.diaries style (using our guardrails) → judged pass/fail (binary criteria) → hired at 9/10, stable at 3 consecutive runs. Plus one end-to-end "thesis": a full 54 s AI Lookbook Reel package (5 looks, image prompts, edit plan, caption, funnel) produced by the chain of agents.
