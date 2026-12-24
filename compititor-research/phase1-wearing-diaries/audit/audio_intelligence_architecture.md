# Audio Intelligence Architecture

**Implemented modules:** `boss-agent/boss_agent/audio_providers.py`, `boss-agent/boss_agent/reel_timeline.py`
**Derived outputs:** `compititor-research/phase1-wearing-diaries/derived/timelines/` (18 × audio evidence JSON + unified timeline JSON + Markdown = 54 files)
**History preservation:** all original Phase 1 evidence untouched; derived files are additive.

---

## 1. Provider layer

```
                      ┌─────────────────────────────────────────────┐
audio / video file ──►│  audio_providers.transcribe_audio(          │
                      │    provider = env AUDIO_PROVIDER or arg     │
                      │    local | elevenlabs | compare | auto)     │
                      └───────────────┬─────────────────────────────┘
                                      │
            ┌─────────────────────────┼─────────────────────────┐
            ▼                         ▼                         ▼
  LocalWhisperProvider      ElevenLabsScribeProvider      compare_results()
  (WatchReel CLI, local     (POST /v1/speech-to-text,      (both results +
   faster-whisper; free)     explicit opt-in + key)        similarity/limits)
            │                         │
            └────────────┬────────────┘
                         ▼
             normalized result dict
             {provider, model, language, language_probability,
              text, segments[{start,end,text,speaker,suspect,words}],
              words[], audio_events[], uncertain[], warnings[],
              billing{provider, may_charge, note}}
```

### Provider selection & billing policy

| Mode (`AUDIO_PROVIDER` or `--provider`) | Behaviour | Can spend money? |
|---|---|---|
| `local` (**default**) | WatchReel CLI `--transcript-only --format json --model $LOCAL_WHISPER_MODEL` (default `base`) on a local file; parses `report.json` | **No** — local CPU/GPU only |
| `elevenlabs` | Requires `ELEVENLABS_STT_ENABLED=true` **and** `ELEVENLABS_API_KEY`; otherwise `ProviderConfigurationError` before any HTTP request | Yes, explicit opt-in only |
| `compare` | Same opt-in requirement; runs local + ElevenLabs; returns both + comparison metrics | Yes (explicit) |
| `auto` | Tries local first; returns local on success. Only if local fails AND ElevenLabs explicitly enabled + key present → calls ElevenLabs, sets `fallback_from="local"`, adds warning, `billing.may_charge=true`. If disabled/missing key → re-raises local error with explanation; **never** falls back to paid silently | Yes only in explicit-enabled fallback |

- **No automatic retries** on paid errors. Quota/429/402/401-with-quota → `ProviderQuotaError`; auth 401/403 → `ProviderConfigurationError`; 400/422 → `ProviderRequestError`; network/timeout → `ProviderUnavailableError`.
- **Key safety:** key never appears in exceptions/results/logs (redacted); `provider_status()` reports only `elevenlabs_key_present: bool`.
- **Environment:** `AUDIO_PROVIDER=local`, `ELEVENLABS_STT_ENABLED=false`, `ELEVENLABS_API_KEY=`, `ELEVENLABS_STT_MODEL=scribe_v2`, `ELEVENLABS_API_BASE=https://api.elevenlabs.io`, optional `ELEVENLABS_SECONDARY_LANGUAGES`, `LOCAL_WHISPER_MODEL=base`, `WATCHREEL_BIN`; template in `boss-agent/.env.example`.

### ElevenLabs Scribe request details (verified against official docs, fetched 2026-12-24)

- Endpoint: `POST https://api.elevenlabs.io/v1/speech-to-text` (multipart/form-data), header `xi-api-key`.
- Docs: https://elevenlabs.io/docs/api-reference/speech-to-text/convert · https://elevenlabs.io/docs/overview/capabilities/speech-to-text
- Sent fields: `model_id` (default `scribe_v2`; override env), `file`, `timestamps_granularity=word`, `diarize` (default true), `tag_audio_events=true`, optional `language_code`, `num_speakers`, `secondary_language_codes`.
- Not sent by default because they carry surcharges/extra cost: `keyterms`, `transcript_edit`, `detect_speaker_roles`.
- Response handling: `language_code`, `language_probability`, `text`, `words` (`word`/`spacing`/`audio_event`; `start/end/logprob/speaker_id`), `transcription_id`, `audio_duration_secs`. Speaker labels present when `diarize=true`; audio events captured when `tag_audio_events=true`; words with `logprob < -1.0` flagged `uncertain` for manual review.
- Limits (docs): files up to 5 GB, duration up to 15 hours standard mode; supported audio/video formats include MP3, WAV, M4A, MP4, WebM etc.
- Pricing/quota (docs 2026-12-24): Scribe v3/v2 batch **$0.20 per audio hour** (billed per second, no minimum; silence counts); Scribe v3 Live/v2 Realtime $0.22/hr. **Free tier includes 4.5 hours of Scribe batch** (and separate realtime quota); check current plan before use; **no upgrade/billing activation performed by this code**.

### Uncertainty & comparison

- Local: words with `probability < LOCAL_UNCERTAIN_PROB` (0.55) and segments with `text_confidence < 0.6` or WatchReel `suspect=true` → `uncertain[]` + warning.
- ElevenLabs: low `logprob` words → `uncertain[]` + warning.
- `compare_results()` reports text similarity (character-level `SequenceMatcher`, **not WER/accuracy**), word/segment/uncertain counts, language match, and explicit note that disagreements need manual review.
- Normalized `segments` are derived by grouping word timestamps by speaker change / gap > 0.8 s / sentence punctuation; `save_transcript()` writes JSON + SRT (timestamps format `HH:MM:SS,mmm`).

---

## 2. Audio evidence pipeline (Task 5)

`reel_timeline.build_audio_evidence(report_json, provider_transcript=None, music_attribution=None)` consumes preserved WatchReel `report.json` and produces:

| Section | Contents | Honesty rules |
|---|---|---|
| `audio_summary.audio_class_shares` | WatchReel classifier ratios: speech / music / noise / silence | Labelled as classifier output, **not human listening** |
| `audio_summary.transcript` | source, model, language, mixed_language, speech segment count, total speech duration, first/last speech times | From existing WatchReel transcript |
| `audio_summary.pauses_summary` | WatchReel pause aggregates | Plus `speech_pause` events derived from transcript gaps ≥0.3 s (marked tool estimate) |
| `audio_summary.music` | `present_in_classifier` (share > 0.02), classifier share; `beat_changes: []`; `beat_detection: NOT_AVAILABLE`; `song_identity.status: NOT_DETECTED_BY_AUDIO_ANALYSIS`; page credit stored as `page_credit_unverified` only | **No song identity, genre, emotional intent or beat timing claimed**; no acoustic detector exists in pipeline |
| `audio_summary.sound_effects` | `sound_effect_tagged` events only if a provider returns `audio_event` tags | If none: status `NOT_DETECTED (requires audio-event tagging; absence is not proof of no SFX)` |
| `audio_events[]` | audio transitions (class changes), non-speech regions, speech pauses, speech segments (with suspect/low-confidence labels), provider sound effects | Every event has `start/end`, `event`, `source`, `status` (`tool_derived_estimate`), `confidence` |
| `uncertain_speech[]` | suspect/low-confidence segments | Flagged for manual review |
| `limitations[]` | Machine-only analysis; no human listening; classifier limits | Always included |

## 3. Unified multimodal timeline (Task 6)

`reel_timeline.build_unified_timeline(report, audio_evidence, analyst_annotations)` merges and sorts by timestamp:

- **Keyframes** (`key_frame` events, 40 per reel, WatchReel frames + reason)
- **Scene cuts** (`scene_cut_detected`, tool estimate; noted limitation for same-background outfit swaps)
- **OCR text** (`on_screen_text`, PP-OCRv5 draft with confidence)
- **Spoken words/segments** (`speech_segment`, ASR source/model, suspect flag)
- **Audio events** (transitions, music/silence regions, pauses, provider-tagged sound effects)
- **Analyst visual timeline rows** from the preserved `REPORT.md` table (visual, audio, text, action, transition; `status=analyst_observation`, `confidence=analyst_approximate_from_REPORT_timeline`, `timing_precision=approximate_range_from_REPORT_timeline`; includes `outfit_or_look_change` heuristic flag and original line source)
- **CTA mentions** (`cta_mention` derived from existing OCR/speech text occurrences of comment/follow/link/dm/etc.; timestamp inherited from the source span, not invented)
- Every row carries `nearest_frame` (nearest keyframe path), `source`, `status`, `confidence`; generate JSON + Markdown table (`Timestamp | Visual | Spoken audio | Music/sound | Text overlay | Event | Source | Confidence`).

Example downstream query: "Find the first CTA and what visual/audio happens around it" → filter `event_type=cta_mention`, read `nearest_frame`, nearby `speech_segment`/`on_screen_text`/`analyst_timeline_row`. Rows labelled `analyst_observation` vs `tool_derived_estimate` remain distinguishable; beat/song/SFX claims cannot be made unless explicitly present in a provider result.

### Derived timeline coverage (generated 2026-12-24)
- `python scripts/run_phase1.py --timelines` → 18/18 reels, 0 errors.
- Example `DhP7zZNRBG_`: 93 rows — keyframes 40, OCR spans 34, speech segments 9, scene cut 1, analyst timeline rows 5, CTA mentions 3, speech pause 1 (duplicate speech event rows de-duplicated against speech_segment).

## 4. Known limits (explicit)

1. Audio semantics are **machine-only** (WatchReel classifier + ASR/OCR); no human listening was done.
2. WatchReel's audio classifier reports speech/music/noise/silence shares; low detected music share does not mean no background music (music credits on reel pages exist for 11/18 reels), and exact song identity is never detected by this pipeline.
3. Beat detection, genre, emotional tone, exact sound-effect identity are **unavailable** unless a tool actually returns them. `tag_audio_events=true` can return ElevenLabs `audio_event` tags (e.g. laughter) — those are labelled provider-derived estimates, not verified SFX inventories.
4. WatchReel `cut` counts are scene-score estimates and can miss same-background outfit swaps (demonstrated on `DhP7zZNRBG_`, `Dg7P0xqTlDx`).
5. ASR/OCR remain drafts; uncertainty flags help manual review but are thresholds, not truth.
6. ElevenLabs comparison against local Whisper was tested only with mocked API responses (no configured key/OAuth); live real-media ElevenLabs comparison remains pending credentials + explicit opt-in.
