# Initial State Audit — Baseline before Phase 1 Priority Fixes

**Audited:** 2026-12-24 (UTC) · **Repository:** https://github.com/SriAkhilSJ/fitcheck-diaries.git · **Local root:** `C:\Users\Administrator\Downloads\Affiliate-Marketting`
**Method:** read-only inspection/commands before any edit. This file is the baseline snapshot; later changes are intentionally not reflected here.

## 1. Git state

| Item | Baseline value |
|---|---|
| Branch | `main` (tracked `origin/main`) |
| Commit | `eac001b` — "Add repository README with Phase 1 entry points and open items" |
| Other branch | `phase-1` = `aaa48db` — "Phase 1: @wearing.diaries competitor intelligence (18 Reels analyzed)" |
| Commit graph | `13aaaaf` baseline → `aaa48db` phase-1 → `aab045e` merge → `eac001b` README |
| Working tree | clean before edits |
| Tracked files | 2,598 |
| Remote | `https://github.com/SriAkhilSJ/fitcheck-diaries.git` (public) |

## 2. Repository structure (top level)

```
Affiliate-Marketting/
├── .gitignore
├── README.md
├── boss-agent/                 # AI employee system (Telegram bot "Jerry" + agents + tools + tests)
└── compititor-research/        # market/competitor research library + course + Phase 1 workspace
    └── phase1-wearing-diaries/ # Phase 1 deliverables & evidence
```

Key `boss-agent/` modules in baseline (24 Python modules under `boss_agent/`): `agent_specs.py`, `agent_tools.py`, `tool_loop.py`, `skills.py`, `course_lessons.py`, `cycle.py`, `handlers.py`, `telegram.py`, `publisher.py`, `instagram.py`, `dm_flow.py`, `dm_cloud.py`, `products.py`, `affiliate_ops.py`, `cuelinks.py`, `supabase_storage.py`, `healthcheck.py`, `env.py`, `text_brain.py`, `velona.py`, `fasth3.py`, `image_gen.py`, `registry.py`, `reel_pipeline.py`.
`boss-agent/tests/` had **14 test files**. `boss-agent/skills/` had 8 skill packs. `boss-agent/agents/` had 19 agent cards.

## 3. Phase 1 workspace baseline (preserved)

`compititor-research/phase1-wearing-diaries/` — **987 files / 76.84 MB**:

| Artefact | Count / value |
|---|---:|
| `reel_inventory.csv` rows | **18** (18 unique `reel_id`, 18 unique URLs, 27 columns) |
| `reel_analysis/*/REPORT.md` | **18** |
| `reel_analysis/*/watchreel/report.md` + `report.json` | **18 + 18** |
| Extracted frames `reel_analysis/*/watchreel/frames/*.jpg` | **720** (40 per reel) |
| Contact sheets `visual_evidence/contact_sheets/*.jpg` | **18** |
| Keyframes `visual_evidence/key_frames/*/*.jpg` | **90** (5 per reel) |
| `audio_transcripts/*.srt` | **18** |
| `audio_transcripts/*_transcript.md` | **18** |
| Account evidence | `visual_evidence/account/profile_page.png`, `profile_page_extract.json` |
| Supporting data | `data/reel_metadata.json` (18 entries), `data/reel_digests.md`, `data/ytdlp/*.json` (18, sanitised), `data/profile_grid_items.json` (24 grid items), `data/queue_status.jsonl` |
| Scripts | `scripts/build_phase1_reports.py` only |
| Missing per-reel artifacts | **none** (`REPORT.md`, `report.md/json`, SRT, transcript md, contact sheet all present) |
| Views | marked `UNKNOWN (not publicly visible)` for all 18 |

**Known count issue found in baseline docs:** several narrative files used **125 older posts** (derived from `149 − 24 visible grid items`). The correct target-account arithmetic is **126 older own posts = 149 total posts − 23 own posts visible** (the 24th grid item is the sister-account reel `@lookwell.diaries/reel/DhFi3uBS3Us`, excluded from target-account posts). This was scheduled for correction in Task 8; baseline snapshot records the pre-fix state.

## 4. Baseline test & runtime status

| Check | Baseline result |
|---|---|
| `python -m unittest discover -s tests` (from `boss-agent/`) | **Ran 201 tests in 8.567s — OK** |
| Test files | 14 (`test_affiliate_products`, `test_boss_agent`, `test_clients_and_bot`, `test_course_tasks`, `test_fasth3`, `test_healthcheck`, `test_hiring_eval`, `test_image_gen`, `test_instagram`, `test_publisher`, `test_skills_and_tools`, `test_storage`, `test_text_brain`, `test_tool_loop`) |
| Python | 3.11.9 (hermes venv) |
| Git | 2.55.0.windows.5 |
| GitHub CLI | 2.98.0, authenticated `SriAkhilSJ` |
| OS | Windows 11 Pro |
| FFmpeg/ffprobe | 8.1.1-full_build on PATH |
| WatchReel | 0.8.1 (`~/.local/bin/watchreel.exe`, uv tool, Python 3.12.13; local CPU; models cached: `base`, `small`, `tiny`, OCR PP-OCRv5) |
| yt-dlp | 2026.12.12 |
| Node | v24.18.0 |
| OpenCode | desktop + CLI 2.6.4 |

## 5. Known blockers at baseline

1. **Competitor Scout tool mismatch:** `agent_specs.py` declared `tools=("web_search_fetch", "video_extract", "google_sheets (read)", "fs_local")` while `agent_tools.TOOL_ALLOWLIST["competitor_scout"] == ["read_truth"]`. The dispatcher gave only the private truth table — none of the declared research tools. No tool descriptions/tests existed for competitor research tools.
2. **No audio transcription provider abstraction:** only WatchReel's built-in ASR was used inside full Reel analysis; no ElevenLabs option, no provider selection, no compare/fallback policy, no explicit billing guard.
3. **No audio-event evidence pipeline / unified timeline:** WatchReel `report.json` and analyst `REPORT.md` timestamps existed separately; no combined audio event timeline or frame/OCR/speech/audio/CTA alignment output.
4. **No structured evidence traceability:** observations were prose with section citations; no claim-level schema/validator linking reel URL, reel ID, timestamp, evidence file, transcript/frame references, source type, confidence, observation vs interpretation.
5. **No automated Phase 1 validation:** no script checking duplicates, missing files, report sections, frame/contact-sheet counts, or coverage arithmetic.
6. **Coverage arithmetic wrong in docs:** 125 vs correct 126 older own posts (see §3).
7. **Reproducibility gap:** no single entry point; contact sheets were generated by a temporary queue script outside the repo; no documented setup/run guide.
8. **ElevenLabs MCP:** not investigated or documented; not configured.
9. **Platform blockers (unchanged):** @fitcheck_.diaries has 0 posts; Reel v0.2 parked (owner rejected TTS audio; `external_publish` gate not approved); Meta App Review Allowed usage screencasts pending; `instagram_manage_comments` request button still disabled; live comment→DM test not performed (inbox empty, `dm_events` 0); old exposed credentials rotation still pending outside the repo.

## 6. Files that must remain untouched (preservation contract)

- Every existing file under `compititor-research/phase1-wearing-diaries/` used as evidence: `reel_inventory.csv`, `reel_analysis/**`, `visual_evidence/**`, `audio_transcripts/**`, `data/reel_metadata.json`, `data/reel_digests.md`, `data/profile_grid_items.json`, `data/ytdlp/**`, and the 7 narrative deliverables (docs may be edited only for the explicit arithmetic correction and additive status pointers).
- All existing research under `compititor-research/` (market/competitor/audit docs, `course-wearing-diaries/`).
- Existing `boss-agent/` behaviour, gates, and tests; no secrets in tracked files; `.env` + `boss-agent/state/` stay local/ignored.
- Existing tests must keep passing (no weakening assertions).

## 7. Secrets/environment handling baseline

- `.gitignore` excludes `.env`, `boss-agent/.env`, `*.env`, `boss-agent/state/`, `__pycache__/`, `.playwright-mcp/`.
- Secret scan of 2,598 tracked files at baseline: **0 hits**; git history scan of 4 commits: **0 hits**. (Repeated after edits in `security_review.md`.)
