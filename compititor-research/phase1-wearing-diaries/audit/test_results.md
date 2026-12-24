# Test Results — Phase 1 Priority Fixes

**Run date:** 2026-12-24 (UTC) · **Environment:** Windows 11, boss-agent Python 3.11.9 (hermes venv), no ElevenLabs credentials, no network used by unit tests.
**Baseline before changes:** 201 tests OK (14 files).
**Final after changes:** **248 tests OK** (17 files; 47 new tests, 0 existing tests modified/removed).

## 1. Full suite (actual output)

Command (from `boss-agent/`):
```powershell
python -m unittest discover -s tests
```
Result:
```
Ran 248 tests in 4.239s
OK
```
Exit code: 0.

## 2. New test files & coverage map

| Test file | Tests | What is verified |
|---|---:|---|
| `tests/test_competitor_tools.py` | 12 | Spec ↔ dispatcher allowlist agreement; other agents do not inherit tools; local reel discovery; yt-dlp mocked metadata (comments stripped); research evidence reel/query; frame & OCR inspection; safe report saving/no-overwrite/traversal rejection; video extract preserve-existing / mocked success / missing binary error logged / non-zero exit failure; SSRF-blocked URLs + mocked web fetch untrusted content; missing-args logged (`ok:false`); disallowed tool logged; full `run_with_tools` planner→dispatcher integration |
| `tests/test_audio_providers.py` | 19 | Default local/paid_calls_possible=false; invalid provider/base; status never exposes key; local normalized transcript + uncertainty flags + billing.may_charge=false; local failure/unavailable binary; missing/empty/outside-root media rejection; `extract_audio` success/failure (mocked ffmpeg); transcript JSON+SRT saving + escape rejection; ElevenLabs missing enable/key makes no HTTP call; ElevenLabs success multipart shape/fields/diarization/speaker/audio events/uncertainty/redaction/no extra-cost fields; quota 429/402/401-quota vs auth 401 vs 400 mapping; network unavailable; auto prefers local (no cloud call); auto fallback only when explicitly enabled (warning + fallback_from + may_charge); compare opt-in + comparison; default local ignores key; SRT from compare |
| `tests/test_timeline_and_validation.py` | 16 | Timestamp parsing; audio evidence events + honest NOT_AVAILABLE beat/song + SFX status; provider audio_event integration; REPORT.md timeline parser marks analyst approximate + outfit flag; unified timeline merge/sort/CTA/status labels + Markdown render; nearest frame; evidence validator valid/invalid claims/duplicate/escape/status mismatch/UNKNOWN gap/real 16 claims valid; real Phase 1 validation PASS (counts + arithmetic 126 + claims 16); bad-root/stale-arithmetic detection; validator read-only; contact sheet create/skip/force; derived timeline generation (original report bytes unchanged); `analyze_input` honest per-row errors |
| existing 14 files | 201 | All existing boss-agent behaviour preserved (unchanged tests still pass) |

**Test categories from the brief → where covered**
- Competitor Scout tool permissions → `test_spec_and_dispatcher_agree_for_competitor_scout`, `test_disallowed_tool_for_other_agent_logged`
- Dispatcher integration → `test_tool_loop_competitor_can_call_approved_tool`, `test_missing_args_logged_not_claimed`
- Video extraction success and failure → `test_video_extract_success_and_failure_paths`, `test_video_extract_preserves_existing_evidence`
- Audio extraction → `test_extract_audio_success_and_failure`
- Local transcription → `test_local_transcription_normalizes_and_flags_uncertainty` (+ real media run below)
- ElevenLabs transcription provider → `test_elevenlabs_success_normalization_and_request_shape`
- Missing API key → `test_missing_opt_in_or_key_fails_without_http_call`
- Quota/rate-limit error handling → `test_quota_rate_limit_and_auth_errors`
- Provider fallback behavior → `test_auto_prefers_local_and_never_calls_cloud`, `test_auto_fallback_only_when_explicitly_enabled`
- Timestamp alignment → `test_unified_timeline_merges_all_sources_with_status_labels`, `test_parse_time_range`
- Transcript storage → `test_save_transcript_json_and_srt_safely`
- Evidence traceability → `EvidenceTests.*`
- Reel inventory validation → `test_real_phase1_evidence_passes`, `test_bad_root_and_stale_arithmetic_are_reported`
- Report generation → `test_unified_timeline_merges_all_sources_with_status_labels` (Markdown render), `test_generate_timelines_writes_derived_only`
- MCP unavailable behavior → `test_video_extract_success_and_failure_paths` (WatchReel missing), `test_local_missing_binary_unavailable`, `test_elevenlabs` disabled tests (no external MCP dependency; optional hosted MCP documented separately)
- No paid fallback without explicit consent → `test_auto_fallback_only_when_explicitly_enabled`, `test_default_local_never_touches_elevenlabs_even_if_key_present`

## 3. Other verification commands (actual)

| Check | Command | Result |
|---|---|---|
| Phase 1 validation | `python scripts/validate_phase1.py` (from phase1 root) | **PASS** — reels=18 reports=18 frames=720 contact_sheets=18 keyframes=90 srt=18 claims=16; 0 errors; 8 non-blocking warnings (claims with no transcript/frame ref or UNKNOWN gap) |
| Evidence ledger | `python -m boss_agent.evidence --claims …\evidence_claims.json --root …` | **ok: true**, count 16, 0 errors |
| Derived timelines | `python scripts/run_phase1.py --timelines` | **ok: true**, count 18, 0 errors; 54 derived files written |
| Contact sheets (skip preserve) | `python scripts/run_phase1.py --contact-sheets --skip-validate` | created=0 skipped=18 ok=True (existing 18 sheets preserved) |
| Single entry point with existing reel | `python scripts/run_phase1.py --input <tmp reels.csv with Dgznha8R9YS> --audio-provider local --skip-validate` | ok=True; `extract.skipped=true reason="existing WatchReel evidence preserved"` |
| `py_compile` new/changed modules | `python -m py_compile boss_agent\{audio_providers,evidence,research_tools,reel_timeline,phase1_validation,phase1_pipeline,agent_tools}.py` | exit 0 |
| Real local-media transcription | downloaded public Reel `Dgznha8R9YS` into `derived/audio_test/` temporarily; ran `python -m boss_agent.audio_providers --audio … --provider local --output derived/audio_test/Dgznha8R9YS_local.json` | **OK in 15.6 s** — provider `local-whisper`, model `base`, language `hi`, 6 segments, 57 words, 14 uncertain tokens, `billing.may_charge=false`; JSON (22.6 KB) + SRT (0.6 KB) saved; mp4 (1.9 MB) deleted after test |
| Audio provider status | `python -m boss_agent.audio_providers --status` | mode local, elevenlabs_enabled false, key_present false, local_available true, paid_calls_possible false, default_will_spend false |
| Agent cards | `write_agent_docs('agents')` | 19 cards regenerated; competitor card updated |
| Secret scan | tracked files + 4 git commits | 0 secret-pattern hits; 0 sensitive paths in history (see `security_review.md`) |

## 4. Not tested live (explicit)

| Item | Status / reason |
|---|---|
| ElevenLabs live REST transcription | **NOT RUN** — `ELEVENLABS_STT_ENABLED=false`, no API key; mocked tests only. No paid call made; no quota consumed. |
| ElevenLabs hosted MCP OAuth and post-auth tool list | **NOT RUN** — requires user OAuth login in OpenCode/ElevenLabs workspace; endpoint reachability + OAuth metadata verified (401). |
| `compare` with real local+cloud audio | **NOT RUN live** — comparison logic mocked; local side tested with real media; cloud side requires opt-in credentials. |
| Phase 2 "why it works" analysis | Out of Phase 1 scope — next phase. |
