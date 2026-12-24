# Security Review — Phase 1 Priority Fixes

**Date:** 2026-12-24 (UTC) · **Scope:** tracked repo files, git history (4 commits), new tool/provider code, agent allowlists, logs, external API usage.
**Rule:** never print secret values in this report; locations/kinds only.

## 1. Secret & credential scan results (actual)

| Check | Command / method | Result |
|---|---|---|
| Tracked files vs `.env`/state | `git ls-files` filtered for `(^|/)\.env$|boss-agent/state/|__pycache__|\.playwright-mcp` | **0 tracked matches** |
| Ignore rules | `git check-ignore -v boss-agent/.env boss-agent/state/meta_app_review/app-review-pack.md` | Both ignored via `.gitignore` (`*.env`, `boss-agent/state/`) |
| Secret pattern scan on tracked text files | Script across `git ls-files` (patterns: OpenAI `sk-`, GitHub `gho_/ghp_/github_pat_`, Supabase `sb_secret_/sbp_`, Meta `EAA…`, JWT `eyJ…`, Telegram bot `\d+:[A-Za-z0-9_-]{30,}`, AWS `AKIA…`, `fc_verify_…`, PEM private key headers, generic API-key/token/secret/password assignment ≥12 chars) | **0 hits** across 2,598 tracked files at baseline; repeated after edits: **0 hits** (new tests use obvious fake strings like `xi-secret-key-value` only inside test files; they are not real credentials and are redacted/not asserted in outputs) |
| Git history scan | `git grep -I -E` across all 4 commits (`git rev-list --all`) for key patterns; path scan of all history for `.env`/state/tokens/meta_app_review/udyam/brave_audit | **0 secret pattern hits; 0 sensitive paths in history** |
| New `.env.example` | placeholder values only | ✅ no real values |
| Logs | `tool_failures.log` records only timestamp, agent_id, tool, error (no argument values); `audio_providers` redacts key from error messages and `provider_status` exposes only boolean `elevenlabs_key_present` | ✅ verified in tests (`test_status_never_exposes_key`, `test_quota_rate_limit_and_auth_errors`) |

**Previously known exposure (outside this repo):** the earlier workspace cleanup removed scratch scripts that contained API keys; the repository/history is clean, but **those old keys should still be rotated in their dashboards** (as noted before; no values repeated here). No new credential was added anywhere.

## 2. New-code security review

### Path traversal / file write safety
- `research_tools.py`:
  - `reel_id` validated against `^[A-Za-z0-9_-]{5,40}$` before building any path.
  - Reel URLs restricted to `^https://www\.instagram\.com/reel/<id>/?$` before running yt-dlp/WatchReel (list-form subprocess, `shell=False`).
  - Every output path (`out_dir`, `audio_path`, `save_to`, report files) resolved and required to stay within `FITCHECK_RESEARCH_ROOT`; symlink/`..` escapes rejected (`_safe_under`, `validate_media_path`).
  - `save_research_report`: filename restricted to `[A-Za-z0-9][A-Za-z0-9._-]{0,80}\.md`, rejects `..`; writes only under `derived/agent_reports/<reel_id>/`; no-overwrite by default.
  - `audio_providers.save_transcript` / `extract_audio` reject outputs or media escaping the provided root.
  - `video_extract` refuses to overwrite existing WatchReel evidence unless `force=true`; writes only inside research root.
- `phase1_pipeline.py`: contact sheets read frames under `reel_analysis/<id>/watchreel/frames`; timelines write only `derived/timelines/`; existing sheets preserved unless `--force-contact-sheets` explicitly passed.

### Unsafe downloads / untrusted media handling
- `video_extract`: uses public Reel URL regex + local WatchReel subprocess with `shell=False`, timeout ≤1800 s; no cookies/login bypass; stdout/stderr appended to `run.log` inside research root.
- `reel_discovery --url`: yt-dlp `--skip-download --dump-json --no-playlist`, timeout 60 s, drops comments/author fields/thumbnails; no personal data stored.
- `web_search_fetch`: only http/https; blocks `localhost`, `127.0.0.1`, `::1`, `*.localhost`; resolves host via `socket.getaddrinfo` and blocks private/loopback/link-local/reserved/multicast/unspecified addresses; rejects URLs with embedded credentials (`user:pass@`); custom `HTTPRedirectHandler` re-validates each redirect target; `file://` rejected; response capped (default 200 KB) and returned as **untrusted content** with warning. Unit tests cover localhost/file/private blocking and untrusted HTML stripping.
- `audio_providers.validate_media_path`: rejects empty/null-byte/missing/empty-file/>5 GB paths; restrictable to root.

### API / billing abuse
- Default `AUDIO_PROVIDER=local` never calls ElevenLabs.
- ElevenLabs requires **both** `ELEVENLABS_STT_ENABLED=true` and API key; otherwise fails before HTTP (`ProviderConfigurationError`).
- `auto` never falls back to cloud unless explicitly enabled + key present; fallback is recorded (`fallback_from=local`, warning, `billing.may_charge=true`).
- **No automatic retries** on paid errors; quota/429/402 → `ProviderQuotaError`; no auto-upgrade/billing action exists in code.
- Extra-cost params (`keyterms`, `transcript_edit`, `detect_speaker_roles`) are not sent.
- `compare` requires explicit opt-in and returns billing note; tests cover disabled/no-key/no-HTTP-call behavior.

### MCP permission overreach
- Hosted ElevenLabs MCP (`https://api.elevenlabs.io/v1/mcp`) is **not enabled** in repo/global config; only an optional example (`opencode.elevenlabs.example.json`) + docs provided. It uses OAuth workspace permissions and can include generation tools that spend workspace credits — docs recommend restricting via client permissions / not enabling by default. Probe confirmed OAuth required (401); no credentials stored.
- Boss-agent's new competitor tools are explicit per-agent allowlist only (`competitor_scout`); no other agent gets audio/web/video/save tools (tested). Tool dispatcher still denies anything not in allowlist; failures logged.
- Local tools require no MCP server; missing WatchReel/yt-dlp fail honestly (`ok:false`) and log.

### Agent access & claims integrity
- `TOOL_ALLOWLIST` explicit; test asserts other agents do not inherit competitor tools and spec == allowlist.
- `run_tool` returns `ok:false` for disallowed/unknown/gated/failed calls and logs; `tool_loop` only injects TOOL RESULTS when a planner-selected tool was actually invoked (or attempted, including its error).
- Competitor spec rules now forbid claiming tool success without `ok=true` and forbid unsolicited song/genre/beat/emotion claims.

### Environment handling
- `.env` / `boss-agent/.env` / `*.env` ignored; `boss-agent/state/` ignored; `.env.example` contains placeholders only; no secrets in logs/tests/reports.
- Tool log default is `boss-agent/state/tool_failures.log` (ignored). Tests use temp log paths.

## 3. Residual risks / recommendations
1. **Rotate previously exposed keys** (separate from repo; old scratch-script keys).
2. ElevenLabs MCP, if enabled later, grants broad workspace tools via OAuth — restrict client-side permissions and use a dedicated workspace/key; monitor credits.
3. `web_search_fetch` SSRF guard resolves DNS then connects (DNS-rebinding theoretical TOCTOU window); acceptable for research use, do not expose as an open public proxy. Reviewers/agents should treat fetched content as untrusted.
4. `video_extract`/`reel_discovery` download public media; respect platform terms/copyright; existing pipeline does not use login cookies.
5. Git history/working tree scans are pattern-based; run a dedicated secret scanner (e.g., gitleaks) in CI for defense in depth if repo grows.
