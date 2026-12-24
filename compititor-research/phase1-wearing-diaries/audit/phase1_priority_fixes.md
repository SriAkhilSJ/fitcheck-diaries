# Phase 1 Priority Fixes — Implemented Changes & Verification

**Date:** 2026-12-24 (UTC) · **Repo:** `SriAkhilSJ/fitcheck-diaries` · This file records what was actually changed and tested; no feature is claimed without a test or command output.

## 1. Competitor Scout tool wiring (Task 2)

### Actual runtime architecture (as found)
- `boss-agent/boss_agent/agent_specs.py` describes each agent's declared tools (prompt/card layer).
- `boss-agent/boss_agent/tool_loop.py` runs a two-phase LLM planner → `agent_tools.run_tool(agent_id, name, args)` → tool results injected back into the agent task.
- `agent_tools.TOOL_ALLOWLIST` + `_TOOL_FUNCS` is the **actual dispatcher**. OpenCode MCP servers (Playwright, WatchReel, Supabase, Sheets, …) live in the OpenCode session, not inside the boss-agent Python dispatcher.
- **Mismatch found:** competitor_scout declared `web_search_fetch`, `video_extract`, `google_sheets (read)`, `fs_local` but dispatcher allowed only `read_truth`; none of the declared tools existed in `_TOOL_FUNCS`.

### Fix
- Added `boss_agent/research_tools.py` with seven explicit, validated tools:
  `reel_discovery`, `research_evidence`, `video_extract`, `inspect_frames`, `audio_transcribe`, `save_research_report`, `web_search_fetch`.
- Updated `agent_tools.TOOL_ALLOWLIST["competitor_scout"]` to exactly those seven tools + added descriptions to `TOOL_DESCRIPTIONS` + registered `_TOOL_FUNCS`.
- Updated `agent_specs.py` competitor_scout `tools` tuple to the same seven names and added explicit honesty/evidence rules; regenerated all 19 `agents/*.md` cards (incl. `agents/02-competitor_scout.md`).
- Other agents unchanged: none receive the competitor tools (no blanket access).
- Added `tool_failures.log` recording in `run_tool` for disallowed/blocked/failed/unknown tool calls (JSONL: timestamp, agent, tool, error; **no argument values or secrets**); default `boss-agent/state/tool_failures.log` (git-ignored), overridable with `FITCHECK_TOOL_LOG`.
- No fake success: unavailable `watchreel`/`yt-dlp` or bad provider config raises a clear `ok:false` outcome; the agent prompt gets the honest error (`If the tool failed, say the data is UNKNOWN`).
- Safety: reel_id regex `^[A-Za-z0-9_-]{5,40}$`, URL pattern restricted to public `https://www.instagram.com/reel/<id>/`, output paths resolved inside `FITCHECK_RESEARCH_ROOT` (default Phase 1 workspace), `video_extract` refuses to overwrite existing reports unless `force=true`, `save_research_report` writes only under `derived/agent_reports/<reel_id>/`, `web_search_fetch` blocks private/loopback/link-local IPs + `file://` + credential-bearing URLs + unsafe redirects, treats fetched content as untrusted.

### Regression tests
`boss-agent/tests/test_competitor_tools.py` — 13 tests covering spec/dispatcher agreement, no tool leak to other agents, discovery (local + mocked yt-dlp), evidence retrieval, frame/OCR inspection, report save/no-overwrite/path traversal, video_extract skip-preserve/success/failure/missing binary, web fetch SSRF blocking + mocked success, failure logging, and full `run_with_tools` planner→dispatcher integration.

## 2. Audio provider architecture + ElevenLabs (Tasks 3, 4, 5, 6, 10)

- Added `boss_agent/audio_providers.py`:
  - `AudioTranscriptionProvider` interface; `LocalWhisperProvider` (free local WatchReel/faster-whisper CLI); `ElevenLabsScribeProvider` (REST `POST https://api.elevenlabs.io/v1/speech-to-text`, `xi-api-key`, multipart file + `model_id`, `timestamps_granularity=word`, `diarize`, `tag_audio_events`, optional language/num_speakers/secondary languages; no extra-cost keyterm/transcript-edit params sent).
  - Modes: `local` (default, no cloud), `elevenlabs` (explicit), `compare` (local + ElevenLabs + similarity/uncertainty comparison), `auto` (local first; explicit-enabled cloud fallback only with warning and `may_charge=True`; never silent paid fallback).
  - Config: `AUDIO_PROVIDER`, `ELEVENLABS_STT_ENABLED`, `ELEVENLABS_API_KEY`, `ELEVENLABS_STT_MODEL`, `ELEVENLABS_API_BASE`, `ELEVENLABS_SECONDARY_LANGUAGES`, `LOCAL_WHISPER_MODEL`, `WATCHREEL_BIN`; `.env.example` added with placeholders.
  - Error handling: auth vs quota/rate-limit vs validation/network; quota/429/402 never retried automatically; key redacted from errors/results.
  - `extract_audio` (ffmpeg mono 16 kHz WAV helper), `save_transcript` (JSON + SRT under allowed root), `result_to_srt`, `provider_status` (never exposes key).
- Added `boss_agent/reel_timeline.py`:
  - `build_audio_evidence` — audio-class regions/transitions, speech segment timing, speech pauses, loudness, classifier music presence, provider audio-event tags, uncertain speech/words; explicitly reports beat timing / song identity as `NOT_AVAILABLE` / `NOT_DETECTED_BY_AUDIO_ANALYSIS`.
  - `build_unified_timeline` — merges keyframes, scene cuts, OCR, speech, audio events, analyst REPORT.md timeline rows, CTA timings into one sorted timeline with source/status/confidence; marks analyst ranges as approximate; JSON + Markdown renderer.
  - `parse_report_timeline` parses the existing preserved `REPORT.md` timeline tables (no fabrication).
- Generated derived (not overwriting original) output for all 18 reels via `scripts/run_phase1.py --timelines`:
  `derived/timelines/<id>_audio_evidence.json`, `<id>_timeline.json`, `<id>_timeline.md` (54 files, 18 each).
- Real-media local test: downloaded public Reel `Dgznha8R9YS` to `derived/audio_test/` temporarily, ran `python -m boss_agent.audio_providers --audio … --provider local --output derived/audio_test/Dgznha8R9YS_local.json` → **OK in 15.6 s**: provider `local-whisper`, model `base`, language `hi`, 6 segments, 57 words, 14 uncertain tokens flagged, `billing.may_charge=false`; JSON + SRT saved; media mp4 deleted. ElevenLabs live call was **not** attempted (no API key/opt-in).

## 3. ElevenLabs MCP (Task 4)
- Official hosted MCP `https://api.elevenlabs.io/v1/mcp` probed: unauthenticated POST returns **401** with `WWW-Authenticate: Bearer resource_metadata="https://api.elevenlabs.io/.well-known/oauth-protected-resource"`; protected-resource metadata returns 200 with authorization server `https://api.us.elevenlabs.io` and scopes.
- OpenCode 2.6.4 supports remote MCP + OAuth (`type: "remote"`, `url`, OAuth via `/mcps` or `opencode mcp auth`), so an optional project-level example config is provided (`opencode.elevenlabs.example.json`) and OAuth steps documented in `elevenlabs_setup.md`.
- **Not enabled in the active config; no credentials/OAuth login performed; tool list after auth not verified** (honestly marked pending). Local REST provider works independently and is the default fallback design; deprecated archived local ElevenLabs MCP not installed.

## 4. Evidence traceability (Task 7)
- Added `boss_agent/evidence.py`: statuses (`VERIFIED_OBSERVATION`, `TOOL_DERIVED_ESTIMATE`, `AI_INTERPRETATION`, `HYPOTHESIS`, `UNKNOWN`), required claim fields (reel URL, reel ID, timestamp, evidence file, transcript ref, frame ref, source type, confidence, observation/interpretation kind), strict validation (inventory membership, canonical URL match, file existence inside research root, path escape rejection, duplicate IDs, status/kind consistency).
- Added `evidence_claims.json` with 16 ledger claims covering all statuses including UNKNOWN gaps and a HYPOTHESIS; validated by CLI and Phase 1 validator: **16/16 valid** (8 non-blocking warnings where no transcript/frame ref applies or on UNKNOWN gap).

## 5. Correct coverage arithmetic + validator (Task 8)
- Fixed stale `125 older posts` / `149 − 24` language in:
  `competitor_profile.md`, `content_category_database.md`, `failed_or_unavailable_reels.md`, `observed_patterns.md`, `phase_1_final_report.md` (3 places), `README.md` (phase 1, 2 places), `research_coverage_report.md` (2 places), root `README.md`.
- Consistent arithmetic now used everywhere: **149 total posts; 24 logged-out grid items = 23 own posts + 1 sister-account reel; older own posts = 149 − 23 = 126; own post visibility = 23/149 = 15.4%; 126/149 = 84.6% not observable logged-out.**
- Added `boss_agent/phase1_validation.py` + `scripts/validate_phase1.py` (read-only): checks required files, 18 inventory rows, unique IDs/URLs, required columns, date/duration/likes/comments/status/views-UNKNOWN, every referenced file, REPORT.md sections, raw report metadata consistency, frame/keyframe/contact-sheet/SRT/transcript counts, coverage arithmetic in docs (forbidden old arithmetic regex), and evidence claims ledger.
- Current result: **PASS** — reels=18 reports=18 frames=720 contact_sheets=18 keyframes=90 srt=18 claims=16; 0 errors (8 non-blocking claims warnings).

## 6. Reproducibility (Task 9)
- Added `scripts/run_phase1.py` + `boss_agent/phase1_pipeline.py`:
  - default / `--timelines` / `--contact-sheets` / `--force-contact-sheets` / `--build-reports` / `--input reels.csv --audio-provider local` / `--validate`; `--skip-validate`.
  - preserve existing evidence: `make_contact_sheet` skips existing sheets unless forced; `analyze_input` uses `video_extract` (skip unless force); derived outputs only under `derived/`.
  - `audit/reproducibility_guide.md` documents OS/Python/FFmpeg/WatchReel/yt-dlp/env/commands/troubleshooting/access limits.
- Contact sheet generation now reproducible (tested on synthetic frames in `test_timeline_and_validation.py`).

## 7. Tests (Task 10)
Added 47 offline tests across 3 new files; total suite later documented in `test_results.md`. All external APIs mocked; no ElevenLabs credentials required; no network in unit tests.

## 8. Files changed / added / preserved
**Added:** `boss-agent/boss_agent/{audio_providers,evidence,phase1_pipeline,phase1_validation,reel_timeline,research_tools}.py`; `boss-agent/tests/{test_audio_providers,test_competitor_tools,test_timeline_and_validation}.py`; `boss-agent/.env.example`; `compititor-research/phase1-wearing-diaries/{evidence_claims.json,scripts/run_phase1.py,scripts/validate_phase1.py}`, `audit/*.md`, `opencode.elevenlabs.example.json`, `derived/timelines/*` (54), `derived/audio_test/*` (JSON+SRT only).
**Modified:** `boss-agent/boss_agent/{agent_tools.py,agent_specs.py}`, `boss-agent/agents/*.md` (regenerated 19; only competitor card content changed meaningfully), `README.md`, and the 7 Phase 1 narrative docs for arithmetic/cross-links; `boss-agent/README.md` and `SYSTEM_FLOWCHART.md` audio/provider notes.
**Preserved byte-for-byte:** all existing Phase 1 evidence (inventory rows/URLs/dates/likes/comments, 18 raw reports, 720 frames, 18 contact sheets, 90 keyframes, 18 SRT, 18 transcript MD, `data/reel_metadata.json`, `data/reel_digests.md`, yt-dlp metadata) — verified by validator and git diff (only narrative docs edited where required).
