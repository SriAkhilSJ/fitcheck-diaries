# Existing Skill Inventory — As-Found Audit & Post-Remediation Status

**Date:** 2026-12-24 · **Branch:** `feat/19-agent-skill-coverage`  
**Scope:** the 8 skills that existed before this project (`boss-agent/skills/<name>/SKILL.md`), audited against the actual `boss_agent/skills.py`, `run_agent.py`, `agent_tools.py`, `tool_loop.py`, and the existing evaluation outputs under `boss-agent/runs/skills-exam/`.

**Classification key (final 19-agent project):** `OPERATIONAL` = mapped, loaded, includes required procedure/schema/checklist/failure/compliance/examples/evaluation sections, and exercised in the 57-task evaluation; `PARTIALLY_OPERATIONAL` = loaded/used but incomplete, untested, or only weakly evidenced; `DOCUMENTATION_ONLY` = file exists but not loaded; `UNUSED` = mapped/capable but not used; `NEEDS_REDESIGN` = loaded but materially conflicts with current owner policy or lacks core workflow.

> **As-found vs post-remediation:** The first classification below is what existed **before** this project (so the audit is honest about the starting point). The final column is the state after this project's revisions. No existing skill was documentation-only: all 8 were mapped and loaded for the 7 content agents through `with_skills` in `run_agent.py`/`run_skills_exam.py`; the other 12 agents had **no mapped skills**.

---

## 1. As-found audit of the eight existing skills

| # | Skill | Purpose / scope | Intended agents (as-found) | Inputs → outputs | Activation / quality requirements | Dependencies / failure handling | Examples / evaluation proof | As-found classification | Post-remediation |
|---:|---|---|---|---|---|---|---|---|---|
| 1 | `content-quality-bar` | Shared pre-return quality checklist for content agents | 7 content agents (`hook_writer`, `scriptwriter`, `storyboarder`, `outfit_planner`, `editor_copilot`, `caption_seo`, `ai_lookbook_producer`) | Content brief + role schema + tool results → role output passing hard rules | Always before returning; zero prices, AI label ≥1/3, ASCI when required, faceless/no fake try-on, one ask, allowed tools, honest labels | No explicit failure-handling workflow; no evaluation task section; referenced no external files | Old exam: bundled into all 7 content tasks; helped constrain many checks but no ablation; old CTA rule "one ask"/`Comment LOOKBOOK` conflicted with new `Follow and comment — KEYWORD` default | **PARTIALLY_OPERATIONAL** | **OPERATIONAL** (rewritten with 11 sections; refusal `BLOCKED:` note; current CTA/disclosure; direct eval tasks across 7 agents) |
| 2 | `hook-formulas` | Hook formula bank F1–F10 + output table | `hook_writer`, `scriptwriter`, `caption_seo` | Brief/topic/CTA → 5–10 hook table + #1 pick | Before writing hooks/openings; ≤12 words, mandatory first-frame text, rubric, no price/slur | No explicit failure-handling/input schema/eval sections; "link given only in DM" wording conflicted with non-delivery rule | Old exam `hook-01`: baseline 10.0, skilled 10.0 (delta 0.0; no measured lift); 6/6 checks both; only one task, bundled with `content-quality-bar` | **PARTIALLY_OPERATIONAL** | **OPERATIONAL** (formula bank preserved; price-free/no-delivery CTA; examples/eval; skilled 34.0 vs baseline 31.3 across 3 tasks) |
| 3 | `lookbook-script-t11` | 54 s T11 lookbook script skeleton + per-look formula | `scriptwriter`, `ai_lookbook_producer` | Hook, 5 looks/pieces, content brief → timed script table | T11/54 s tasks; 0–4 hook, 5 looks ×8.4 s, 0:48–0:54 CTA; word count; AI label; price-free | Missing inputs/output/failure/eval sections; CTA told "comment keyword → link sent in DM" — conflicted with current non-delivery pre-test rule | Old exam `script-01`: baseline 7.1, skilled 10.0 (+2.9; 7/7), bundled; not isolated | **NEEDS_REDESIGN** | **OPERATIONAL** (CTA/label/refusal/failure/examples/eval added; skilled 31.3 vs baseline 30.7; script-difficult 27/35 is residual edge) |
| 4 | `storyboard-shotlist` | Shot recipe, asset checklist, safe zones, AI label timing | `storyboarder`, `editor_copilot` | Script/format/assets → shot table + checklist + label plan | Before storyboarding/editing; each T11 look needs flat-lay+hero+alt; safe zones; AI label ≥1/3 | No failure/eval/inputs schema; asset existence wording could assume missing files exist | Old exam `story-01`: baseline 10.0, skilled 10.0 (delta 0.0; 7/7); bundled; no lift measured | **PARTIALLY_OPERATIONAL** | **OPERATIONAL** (inputs/failure/provenance links/examples/eval added; skilled 31.7 vs baseline 31.7 neutral; QUALIFIED) |
| 5 | `outfit-budget-rules` | 5-look T11 JSON package + styling/budget rules | `outfit_planner` | Content brief/theme → 5-look JSON with prompts | Every lookbook/outfit list; 5 distinct looks, pieces, cream 9:16 prompt, no cheap/sasta | Old version used `budget_swap` with verified price totals / exact-price swap allowed (public price conflict); missing failure/eval | Old exam `outfit-01`: baseline 6.7, skilled 10.0 (+3.3; 6/6); bundled; one task | **NEEDS_REDESIGN** | **OPERATIONAL** (styling reasoning + zero-price public rule + failure/eval; skilled 32.3 vs baseline 33.0, slight negative delta — see qualification report) |
| 6 | `edl-checklist` | EDL tracks, label/disclosure timing, safe zones, export plan | `editor_copilot` | Script/storyboard/assets → EDL + label summary + missing-asset checklist + QA | Any edit/QA task; V1/V2/A1/A2, 54 s beat map, AI ≥18 s, ASCI when required, 1080×1920/30 fps, no CapCut | No failure/eval sections; CTA examples used old `COMMENT KEYWORD` card | Old exam `edit-01`: baseline 8.8, skilled 10.0 (+1.2; 8/8); bundled | **PARTIALLY_OPERATIONAL** | **OPERATIONAL** (failure/refusal/current CTA/examples/eval added; skilled 31.0 vs baseline 31.3, near-neutral; QUALIFIED) |
| 7 | `caption-seo-pack` | Caption structure, disclosure, hashtags, alt text | `caption_seo` | Script/theme/brief → caption + keywords + hashtags + alt text | Before returning caption; caption checks; old rule required exactly 9 hashtags and line-1 affiliate disclosure + **"Comment LOOKBOOK and I'll send the full list"** | No failure/eval/conditional-disclosure handling; delivery promise conflicted with current rule; CTA and hashtag defaults conflicted with Phase 2 guidance | Old exam `caption-01`: baseline 7.8, skilled 8.9 (missed 8+ hashtags), then after tightening baseline 8.9/skilled 10.0 re-test; still one task and stale CTA/disclosure | **NEEDS_REDESIGN** | **OPERATIONAL** (conditional disclosure, 3–5 default/exact brief count, non-delivery CTA, failure/eval; skilled 34.3 vs baseline 31.7) |
| 8 | `ai-lookbook-visual-prompts` | Identity lock, hero/alt/flat-lay prompt patterns, AI labels | `ai_lookbook_producer`, `storyboarder`, `outfit_planner` | 5 looks/cloth facts/tool status → prompt pack/asset list | Before/during prompt planning; blank featureless identity, cream bg, 9:16, no logos/text/price, honest blocked status | No explicit failure/eval sections; no provenance manifest handoff (asset provenance was ad hoc in `editor_copilot`/compliance) | Old exam `alp-01`: baseline 8.8, skilled 10.0 (+1.2; 8/8); bundled; no separate asset-provenance skill | **PARTIALLY_OPERATIONAL** | **OPERATIONAL** (current labels/price-free/overlay-vs-image rule, failure/eval; skilled 34.3 vs baseline 34.0; paired with new `visual-asset-provenance`) |

---

## 2. What the existing evaluation actually proved (and did not prove)

**Source:** `boss-agent/runs/skills-exam/20261223T114807Z` + `compititor-research/audit/skills-content-wave1.md`; caption re-test `20261223T130505Z` and run notes.

| Agent | Baseline (old 10-pt exam) | Skilled | Delta | Checks (skilled) | What it proves |
|---|---:|---:|---:|---|---|
| `hook_writer` | 10.0 | 10.0 | +0.0 | 6/6 | No measured lift; both passed; one task only |
| `scriptwriter` | 7.1 | 10.0 | +2.9 | 7/7 | Bundle helped timing/flat-lay checks; not isolated per skill |
| `storyboarder` | 10.0 | 10.0 | +0.0 | 7/7 | No measured lift; one task |
| `outfit_planner` | 6.7 | 10.0 | +3.3 | 6/6 | Bundle helped pieces/prompts/price rule; not isolated |
| `editor_copilot` | 8.8 | 10.0 | +1.2 | 8/8 | Bundle helped export check; one task |
| `caption_seo` | 7.8 | 8.9 (then 10.0 re-test) | +1.1 (+2.2) | 8/9 then 9/9 | Hashtag instruction fix worked on old task; still stale CTA/disclosure policy |
| `ai_lookbook_producer` | 8.8 | 10.0 | +1.2 | 8/8 | Bundle helped 5-look coverage; one task |

**Coverage of the old evidence:**
- 7/19 agents only (all content pod); **12/19 agents had zero skill mapping and zero skill evaluation**.
- 1 task per agent (7 tasks total), deterministic 10-point rubric; no normal/difficult/edge split, no independent LLM judge reasoning, no repeated trials, no per-skill ablation.
- Baseline in the old exam did **not** receive tool briefs while skilled did; gains could be partly tool context. The new 57-task evaluation gives both modes the same tool context and uses a separate judge.
- Old tasks/rules reflect pre-Phase-2 policy (e.g., price-in-content examples, direct DM link promise). The old exam is therefore historical evidence only; it is **not** reused as the qualification result.

---

## 3. Post-remediation inventory (all 18 skills)

After this project: **18 skills** = 8 existing (rewritten/upgraded) + 10 new reusable skills. All 18 are mapped to at least one of the 19 agents; all 19 agents have ≥1 skill; every skill has the 11 required sections; every skill is loaded through `skills.with_skills` and exercised by the 57-task evaluation. Registry validation: `19 agents, 18 skills, all mapped and loaded`.

**New skills:** `evidence-backed-research`, `product-affiliate-verification`, `experiment-performance-analysis`, `dm-follow-gate-playbook`, `community-management-playbook`, `financial-reconciliation`, `compliance-gate-playbook`, `orchestration-routing`, `hinglish-copywriting`, `visual-asset-provenance`.

**Runtime evidence for every skill:** See `runtime_skill_loading_audit.md` and `qualification_report.md`. All 18 are post-remediation **OPERATIONAL** (mapped + loaded + exercised in the 57-task evaluation). Limitation: no single-skill ablation; the evaluation tests each skill as part of its agent bundle — see `remaining_blockers.md`.
