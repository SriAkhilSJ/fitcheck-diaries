# FitCheck — AI Employee System + Phase 1 Competitor Intelligence

Public working repo for **FitCheck (`@fitcheck_.diaries`)**, an India-focused faceless men's fashion Instagram affiliate business being built as a self-running "AI employee system" with a Telegram boss bot ("Jerry") + 19 specialist agents.

**Repo:** https://github.com/SriAkhilSJ/fitcheck-diaries (public)
**Phase 1 status:** ✅ completed 2026-12-24 — `@wearing.diaries` competitor research, 18 Reels analyzed (WatchReel 0.8.1: frames + OCR + ASR + metrics), 10 deliverables.

---

## Start here

### 1) Phase 1 — Instagram competitor intelligence (`@wearing.diaries`)
All deliverables and evidence live in [`compititor-research/phase1-wearing-diaries/`](compititor-research/phase1-wearing-diaries/README.md):

- [`competitor_profile.md`](compititor-research/phase1-wearing-diaries/competitor_profile.md)
- [`reel_inventory.csv`](compititor-research/phase1-wearing-diaries/reel_inventory.csv) — 18 reels
- [`reel_analysis/`](compititor-research/phase1-wearing-diaries/reel_analysis/) — one `REPORT.md` per reel + raw WatchReel outputs (`report.md/json`, 40 frames, transcript)
- [`visual_evidence/`](compititor-research/phase1-wearing-diaries/visual_evidence/) — 18 contact sheets, 90 keyframes, profile screenshot
- [`audio_transcripts/`](compititor-research/phase1-wearing-diaries/audio_transcripts/) — 18 SRT + 18 timestamped markdown transcripts
- [`content_category_database.md`](compititor-research/phase1-wearing-diaries/content_category_database.md)
- [`observed_patterns.md`](compititor-research/phase1-wearing-diaries/observed_patterns.md)
- [`research_coverage_report.md`](compititor-research/phase1-wearing-diaries/research_coverage_report.md)
- [`failed_or_unavailable_reels.md`](compititor-research/phase1-wearing-diaries/failed_or_unavailable_reels.md)
- [`phase_1_final_report.md`](compititor-research/phase1-wearing-diaries/phase_1_final_report.md)

**Headline coverage:** 18 discovered, 18 collected, 18 visually/audio analyzed, 18 reports, 18 transcripts; 100% of visible logged-out reel posts (17/17) + 1 older public reel. Views/reach are not public → marked UNKNOWN. Older ~125 posts behind Instagram's login wall were not accessed.

### 2) FitCheck AI employee system (`boss-agent/`)
- [`boss-agent/README.md`](boss-agent/README.md) — architecture, commands, connector status, current state
- [`boss-agent/SYSTEM_FLOWCHART.md`](boss-agent/SYSTEM_FLOWCHART.md) — how the Telegram bot, agents, content pipeline, publisher, auto-DM webhook and DM flow work
- `boss-agent/boss_agent/` — 24 modules (cycle, handlers, publisher, Instagram client, DM flow, products, skills, healthcheck, etc.)
- `boss-agent/supabase/functions/ig-dm-webhook/index.ts` — deployed auto-DM edge function (follow-gated DONE flow)
- `boss-agent/agents/` — 19 generated agent cards

**Auto-DM logic (deployed / verified with signed test events):** viewer comments → one private reply with a single DONE button → DONE/postback → `is_user_follow_business` → links only if following; unknown/not following = silent `blocked_not_following`; STOP/DELETE opt-out, START opt-in; ordinary DMs ignored.

### 3) Earlier competitor research (`compititor-research/`)
Market/competitor/affiliate research library + the `course-wearing-diaries` lesson packs + audits. See `compititor-research/00-executive-summary-and-index.md`.

---

## Not in this repo (by design)

- `boss-agent/.env` — API keys/tokens/secrets (local only; `.gitignore`d)
- `boss-agent/state/` — runtime state, tokens, logs, website deployment source, Meta App Review pack with owner PII (local only; `.gitignore`d)
- Media downloads for Reels (deleted after frame extraction; extracted frames/reports/transcripts are included)
- `.playwright-mcp/` and `__pycache__/`

## Live blockers / open items (24 Dec 2026)

- @fitcheck_.diaries has **0 posts**; Reel v0.2 is parked (owner rejected its TTS audio) → live comment→DM test and Meta App Review screencasts remain blocked.
- Meta App Review: Verification / App settings / Data handling / Reviewer instructions done; **Allowed usage pending screencasts**; `instagram_manage_comments` request button still disabled (retry after 24h from 23 Dec test call).
- Key rotation for previously exposed credentials pending.
