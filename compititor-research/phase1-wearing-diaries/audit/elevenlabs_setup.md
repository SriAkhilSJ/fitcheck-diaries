# ElevenLabs Setup Guide (Optional Audio Intelligence)

**Research date:** 2026-12-24 (UTC) — official docs fetched live; nothing here relies on memory.
**Status:** REST provider implemented and unit-tested with mocked API; **no ElevenLabs credentials configured, no paid call made, no plan upgrade performed**. Always optional; local WatchReel/faster-whisper remains the default.

---

## 1. Official docs checked

| Topic | URL |
|---|---|
| Speech to Text capability | https://elevenlabs.io/docs/overview/capabilities/speech-to-text |
| API reference — Create transcript | https://elevenlabs.io/docs/api-reference/speech-to-text/convert |
| Hosted ElevenLabs MCP server | https://elevenlabs.io/docs/eleven-api/resources/mcp-server |
| API pricing / free tier | https://elevenlabs.io/pricing/api |

### Quota & pricing facts (as published on the pricing page on 2026-12-24 — verify again before use)
- **Scribe v3 / Scribe v2 / Scribe v2 Medical (batch):** **$0.20 per audio hour** — billed per second with no minimum; silence counts.
- **Scribe v3 Live / Scribe v2 Realtime:** **$0.22 per audio hour**.
- **Add-ons:** keyterm prompting **$0.050/hr**; transcript editing **$0.066/hr**; keyterm library $0.050/hr (realtime); detect speaker roles +10%; keyterms +20% etc. Our provider **does not send** keyterms/transcript_edit/detect_speaker_roles.
- **Free tier:** includes **4.5 hours of Scribe batch** (and 2.5 hours realtime on Scribe v3 Live/v2 Realtime); free TTS/characters separate. Quotas/limits change — check the live pricing/dashboard before running batch jobs.
- **File limits:** up to 5 GB; batch standard mode up to 15 hours; formats include MP3, WAV, M4A, FLAC, OGG, MP4, WebM, MOV, etc.
- **Billing behavior in code:** no automatic retries on failure; quota/429/402 → `ProviderQuotaError`; no auto-upgrade/billing activation; default mode `local` never calls ElevenLabs.

---

## 2. REST provider configuration (recommended path)

In `boss-agent/.env` (never commit; template in `boss-agent/.env.example`):

```dotenv
# Default is local/free — keep unless you intentionally opt in
AUDIO_PROVIDER=local
# Explicit opt-in for any ElevenLabs call (provider=elevenlabs/compare, or auto fallback)
ELEVENLABS_STT_ENABLED=false
ELEVENLABS_API_KEY=
# Optional overrides
ELEVENLABS_STT_MODEL=scribe_v2          # API examples use scribe_v2; override e.g. scribe_v3 if your workspace supports it
ELEVENLABS_API_BASE=https://api.elevenlabs.io
ELEVENLABS_SECONDARY_LANGUAGES=en,hi    # optional multilingual hint (Scribe v3; docs: secondary_language_codes)
LOCAL_WHISPER_MODEL=base
WATCHREEL_BIN=
```

**To enable intentionally:** set `ELEVENLABS_STT_ENABLED=true`, add `ELEVENLABS_API_KEY` from your ElevenLabs dashboard, and either pass `--provider elevenlabs/compare` or set `AUDIO_PROVIDER=elevenlabs|compare|auto`. Verify quota first (free tier is limited).

**Generate a key:** ElevenLabs dashboard → Developers / API Keys → create a key scoped to Speech-to-Text if available. Never paste keys into chat, issues, logs, or this repo.

### Commands
```powershell
cd boss-agent

# status only (never prints the key)
python -m boss_agent.audio_providers --status

# local (free) transcription of a media file inside the Phase 1 research root
python -m boss_agent.audio_providers --audio ..\compititor-research\phase1-wearing-diaries\derived\audio_test\clip.mp4 --provider local --output ..\compititor-research\phase1-wearing-diaries\derived\audio_test\clip_local.json

# ElevenLabs explicit (requires enabled + key)
python -m boss_agent.audio_providers --audio ..\compititor-research\phase1-wearing-diaries\derived\audio_test\clip.mp4 --provider elevenlabs --output ..\compititor-research\phase1-wearing-diaries\derived\audio_test\clip_eleven.json

# compare local vs ElevenLabs (requires enabled + key; returns comparison report)
python -m boss_agent.audio_providers --audio ..\compititor-research\phase1-wearing-diaries\derived\audio_test\clip.mp4 --provider compare --output ..\compititor-research\phase1-wearing-diaries\derived\audio_test\clip_compare.json
```

**What the provider sends:** multipart file + `model_id`, `timestamps_granularity=word`, `diarize=true`, `tag_audio_events=true` (plus optional `language_code`, `num_speakers`, `secondary_language_codes`). It does not send extra-cost keyterms/transcript_edit. Speaker labels (`speaker_0`, …), language detection (`language_code`, `language_probability`), word timestamps (`start`/`end`/`logprob`), and audio-event tags (`audio_event` words such as `(laughter)`) are normalized into a common result schema.
**Hinglish/multilingual:** ElevenLabs automatically detects language when `language_code` is omitted; Scribe v3 adds `secondary_language_codes` for mixed-language audio (experimental configuration; not accuracy-guaranteed — compare mode is provided to measure your own audio against local Whisper). **No Hinglish accuracy claim is made until tested on real audio with credentials.**

**Uncertainty flags:** ElevenLabs words with `logprob < -1.0` → `uncertain[]` (`low_logprob`) + warning. Local words with probability < 0.55 / suspect segments → `uncertain[]`.

---

## 3. Hosted ElevenLabs MCP (optional coding-agent integration)

### Live probe (2026-12-24, no credentials)
- `POST https://api.elevenlabs.io/v1/mcp` → **HTTP 401** with header:
  `WWW-Authenticate: Bearer resource_metadata="https://api.elevenlabs.io/.well-known/oauth-protected-resource"`.
- `GET https://api.elevenlabs.io/.well-known/oauth-protected-resource/v1/mcp` → **HTTP 200** JSON:
  resource `https://api.elevenlabs.io/v1/mcp`, authorization server `https://api.us.elevenlabs.io`, scopes incl. `convai_read`, `convai_write`, `text_to_speech`, `flows`, `image_video_generation`, `voice_generation`, `workspace_members_*`, etc.
- Official docs: server URL `https://api.elevenlabs.io/v1/mcp`, OAuth login/choose workspace, no API keys copied to client, generation uses workspace credits. Docs state the server offers **creative tools incl. transcribe audio**, speech, image/video, sound/music, voice design, plus agent tools. Exact tool names are **not verified until OAuth sign-in**.

### Compatibility with OpenCode 2.6.4
- OpenCode docs (fetched 2026-12-24) support remote MCP Streamable HTTP with OAuth default, including CIMD/DCR discovery, `mcp.servers.<name>` with `"type": "remote"` + `"url"`, `opencode mcp auth <name>`, and `/mcps`. So the hosted server format is compatible.
- Optional project-level example: repository root **`opencode.elevenlabs.example.json`** (copy block into your project/global `opencode.json` under `mcp.servers`; **not activated** in repo or global config by this task).
- **OAuth procedure:**
  1. Copy the `mcp.servers.elevenlabs` block from `opencode.elevenlabs.example.json` into your config (or run `opencode mcp add elevenlabs --url https://api.elevenlabs.io/v1/mcp`).
  2. Restart OpenCode / open a new session; run `/mcps` and select **elevenlabs → Connect/Authenticate**, or `opencode mcp auth elevenlabs`; sign in with your ElevenLabs account, choose workspace, approve permissions.
  3. Verify the connected tool list in `/mcps` or tool catalog; record the actual available tools (expected to include transcription/creative tools, unverified here because no account OAuth was performed).
  4. **Restrict access:** do not enable on shared/shared-session environments without permission controls; in OpenCode use server `codemode:false` or permission deny rules to limit which agents/tools can call it; only research agents (Competitor Scout / audio workflow) need audio tools. MCP grants workspace-level tools incl. generation that spend workspace credits — treat as billing-sensitive.
- **Not installed:** the deprecated archived local ElevenLabs MCP repository is intentionally **not** used as default. The hosted server is preferred where OAuth can be completed.
- If hosted MCP auth is unavailable for your setup, the REST provider above (Task 3) works independently and is the fallback.

---

## 4. Verification status (honest)

| Item | Status |
|---|---|
| REST provider implementation | Done (`boss_agent/audio_providers.py`) |
| REST provider mocked tests | ✅ passed (success, missing key/disabled, quota/429/402, auth/400, compare, auto no silent cloud, redaction, multipart shape) |
| Local provider real-media test | ✅ `Dgznha8R9YS` public Reel downloaded temporarily → local transcript 15.6 s (6 segments, 57 words, 14 uncertain, SRT written), media deleted |
| ElevenLabs live REST call | ❌ **NOT RUN** — no API key configured, `ELEVENLABS_STT_ENABLED=false`; no paid call |
| Hosted MCP endpoint reachability | ✅ HTTP 401 + OAuth metadata verified |
| Hosted MCP OAuth sign-in / actual tools | ❌ **NOT RUN** — requires your ElevenLabs account/workspace approval; tools list unverified until then |
| Plan/billing changes | ❌ None made |
