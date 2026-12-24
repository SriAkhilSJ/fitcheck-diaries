# Phase 1 Reproducibility & Execution Guide

**Workspace:** `compititor-research/phase1-wearing-diaries/`
**Entry point:** `python scripts/run_phase1.py` (or explicit wrappers below)
**Principle:** reproduce/verify against preserved evidence; never overwrite existing Phase 1 evidence by default; no paid services required; no credentials in git.

---

## 1. Requirements

| Component | Required version/notes | Checked on this machine (2026-12-24) |
|---|---|---|
| OS | Windows 11 / macOS / Linux (WatchReel officially tested macOS/Linux; Windows CPU worked in practice) | Windows 11 Pro (build 26300) |
| Python | 3.11+ for `boss-agent` tools (WatchReel tool venv uses 3.12) | 3.11.9 (hermes venv) / 3.12.13 (uv tool) |
| FFmpeg + ffprobe | Any 4–9 on `PATH` (WatchReel); needed for `extract_audio` | 8.1.1-full_build |
| WatchReel | **0.8.1** installed as `watchreel` CLI (`uv tool install --python 3.12 watchreel`) | 0.8.1, `C:\Users\Administrator\.local\bin\watchreel.exe` |
| yt-dlp | 2025.11+ (WatchReel dependency; optional for `reel_discovery --url`) | 2026.12.12 |
| Python packages | stdlib only for new code; `Pillow` only for contact sheets (already in boss-agent venv) | Pillow 11.3.0 |
| Node.js | Only if using OpenCode/MCP client; not required for research scripts | v24.18.0 |
| OpenCode | Desktop/CLI 2.6.4 (optional hosted ElevenLabs MCP OAuth); local scripts do not need it | 2.6.4 |
| Disk | Preserve ~100 MB workspace + WatchReel models (~2 GB if downloaded: base/tiny/small caches exist) | ~5.6 GB free at audit |

### Install / verify dependencies (if rebuilding from scratch)
```powershell
# uv (if missing): https://docs.astral.sh/uv/
uv --version
python --version
ffmpeg -version
ffprobe -version
yt-dlp --version

# WatchReel 0.8.1 (free, local; models download on first use)
uv tool install --python 3.12 watchreel
watchreel --version
watchreel doctor

# If boss-agent tests need Pillow (contact sheets)
python -c "import PIL; print(PIL.__version__)"
```
**Windows OCR model caveat seen in this project:** WatchReel's first `--ocr` run failed downloading RapidOCR PP-OCRv5 models from modelscope.cn with a Python requests SSL EOF (`SSLEOFError`), while PowerShell `curl.exe`/`Invoke-WebRequest` succeeded. Workaround used (official RapidOCR 3.10.1 model URLs + SHA-256 verified):
```
C:\Users\Administrator\.cache\watchreel\rapidocr\
  ch_PP-OCRv5_det_mobile.onnx       (4d97c44a20d30a81aad087d6a396b08f786c4635742afc391f6621f5c6ae78ae)
  eslav_PP-OCRv5_rec_mobile.onnx    (08705d6721849b1347d26187f15a5e362c431963a2a62bfff4feac578c489aab)
  ch_PP-LCNet_x0_25_textline_ori_cls_mobile.onnx (54379ae5174d026780215fc748a7f31910dee36818e63d49e17dc598ecc82df7)
```
URLs are the `model_dir` entries in `rapidocr/default_models.yaml` under `https://www.modelscope.cn/models/RapidAI/RapidOCR/resolve/v3.10.0/onnx/PP-OCRv5/...`. Verify SHA-256 before use; do not skip verification.

---

## 2. Environment variables (no secrets in git)

Copy `boss-agent/.env.example` → `boss-agent/.env` and fill locally (`.env` is git-ignored). Audio-related variables:

| Variable | Default | Meaning |
|---|---|---|
| `AUDIO_PROVIDER` | `local` | `local` / `elevenlabs` / `compare` / `auto` |
| `ELEVENLABS_STT_ENABLED` | `false` | Explicit opt-in required for any ElevenLabs API call |
| `ELEVENLABS_API_KEY` | empty | ElevenLabs key; only in local `.env`; never logged/committed |
| `ELEVENLABS_STT_MODEL` | `scribe_v2` | Model ID sent to `/v1/speech-to-text` |
| `ELEVENLABS_API_BASE` | `https://api.elevenlabs.io` | Must be https |
| `ELEVENLABS_SECONDARY_LANGUAGES` | empty | Optional comma-separated secondary language hints |
| `LOCAL_WHISPER_MODEL` | `base` | WatchReel local model (`tiny`/`base`/`small`/…) |
| `WATCHREEL_BIN` | auto-detect | Path override to `watchreel.exe` |
| `YT_DLP_BIN` | auto-detect | Path override to `yt-dlp.exe` |
| `FITCHECK_RESEARCH_ROOT` | `compititor-research/phase1-wearing-diaries` | Research root for tools/tests |
| `FITCHECK_TOOL_LOG` | `boss-agent/state/tool_failures.log` | JSONL tool-failure log (ignored by git) |

Optional hosted MCP setup: see `audit/elevenlabs_setup.md` and `opencode.elevenlabs.example.json` (not active by default).

---

## 3. Exact commands

Run from `C:\Users\Administrator\Downloads\Affiliate-Marketting\compititor-research\phase1-wearing-diaries` (PowerShell):

```powershell
# 1) Validate existing evidence + inventory + coverage arithmetic (read-only; default action)
python scripts\validate_phase1.py
# or via the single entry point (also validates at the end)
python scripts\run_phase1.py

# 2) Reproduce/refresh derived audio evidence + unified timelines (derived/ only; originals untouched)
python scripts\run_phase1.py --timelines

# 3) Create any MISSING contact sheets from extracted frames (existing sheets preserved unless forced)
python scripts\run_phase1.py --contact-sheets
# rebuild all contact sheets intentionally (overwrites only visual_evidence/contact_sheets)
python scripts\run_phase1.py --contact-sheets --force-contact-sheets

# 4) Analyze new/missing Reels from a CSV with local (free) transcription (single entry point)
python scripts\run_phase1.py --input reels.csv --audio-provider local
# Input CSV schema: at least 'url' column (optional 'reel_id'); e.g.:
#   reel_id,url
#   Dgznha8R9YS,https://www.instagram.com/reel/Dgznha8R9YS/
# Existing reels are skipped automatically (preserve evidence); new ones run WatchReel
# (`--mode reel --ocr --model base`) into reel_analysis/<id>/watchreel and optionally
# transcribe the downloaded media (local provider default) into derived/transcripts/.

# 5) Explicit audio provider CLI
cd ..\..\boss-agent
python -m boss_agent.audio_providers --status
python -m boss_agent.audio_providers --audio ..\compititor-research\phase1-wearing-diaries\derived\audio_test\clip.mp4 --provider local --output ..\compititor-research\phase1-wearing-diaries\derived\audio_test\clip_local.json
# ElevenLabs only if ELEVENLABS_STT_ENABLED=true + key configured:
# python -m boss_agent.audio_providers --audio ... --provider compare --output ...\clip_compare.json

# 6) Rebuild REPORT.md / transcript packs / inventory from preserved data (existing generator)
python ..\compititor-research\phase1-wearing-diaries\scripts\run_phase1.py --build-reports
# NOTE: --build-reports rewrites REPORT.md/transcripts/inventory from the existing
# generator; use only when intended. It never re-downloads or deletes frames.

# 7) Evidence ledger validation
python -m boss_agent.evidence --claims ..\compititor-research\phase1-wearing-diaries\evidence_claims.json --root ..\compititor-research\phase1-wearing-diaries

# 8) Full offline test suite (from boss-agent)
python -m unittest discover -s tests
```

### Raw WatchReel command used for each Phase 1 reel
```powershell
watchreel "https://www.instagram.com/reel/<REEL_ID>/" --mode reel --ocr --model base --format md --out "..\compititor-research\phase1-wearing-diaries\reel_analysis\<REEL_ID>\watchreel"
# two reels (DfojQYwxdpJ, DhP7zZNRBG_) were analyzed with --model small
```
No cookies/login were used. One worker at a time on this machine (two parallel small runs caused a `MemoryError`; sequential rerun succeeded).

---

## 4. What each command preserves vs changes

| Command | Writes | Preserves |
|---|---|---|
| `validate_phase1.py` | nothing | everything (read-only) |
| `run_phase1.py --timelines` | `derived/timelines/*` (overwrites derived only) | all original evidence |
| `run_phase1.py --contact-sheets` | only missing `visual_evidence/contact_sheets/*.jpg`; `--force-contact-sheets` rewrites sheets only | frames, reports, transcripts |
| `run_phase1.py --input … --analyze-missing` | new `reel_analysis/<id>/watchreel/*` for missing reels; `derived/transcripts/*` | existing reels skipped; original evidence |
| `run_phase1.py --build-reports` | `reel_analysis/*/REPORT.md`, `audio_transcripts/*_transcript.md`, `reel_inventory.csv` from preserved data | frames, raw reports, contact sheets |

---

## 5. Troubleshooting

| Symptom | Cause / fix |
|---|---|
| `watchreel: command not found` / tool error `watchreel CLI not found` | Install `uv tool install --python 3.12 watchreel`, ensure `~/.local/bin` on PATH or set `WATCHREEL_BIN`. Tool returns `ok:false`; it does not pretend success. |
| OCR stage fails with SSL EOF on modelscope.cn | Prefetch the 3 PP-OCRv5 models into `~/.cache/watchreel/rapidocr/` with curl/PowerShell and verify SHA-256 (see §1). |
| `MemoryError: bad allocation` in speech stage | Run one reel at a time (no parallel WatchReel workers); close other memory-heavy apps; or use `--model base`/`small`. |
| `ElevenLabs STT is disabled` | Set `ELEVENLABS_STT_ENABLED=true` + `ELEVENLABS_API_KEY` in `boss-agent/.env`; this is deliberate — default never spends. |
| ElevenLabs 401/quota/429 | Check key/scopes and workspace quota. Code raises `ProviderQuotaError`/`ProviderConfigurationError`, does not retry or upgrade. Free tier has limited Scribe hours (4.5 h as of 2026-12-24 docs). |
| Instagram Reel download fails / login required | Only public logged-out Reels are supported. Do not use login bypass/cookies; pick another public Reel or record as unavailable in `failed_or_unavailable_reels.md`. |
| `validate_phase1.py` reports missing files/duplicates | Read errors; validator is read-only and never alters evidence. Restore from git/commit history if truly missing. |
| yt-dlp/video_extract unavailable | Tool returns clear error and logs to `boss-agent/state/tool_failures.log`; agent must mark result UNKNOWN rather than claim success. |
| `scripts/build_phase1_reports.py` takes time | Rebuilds 18 REPORT.md/transcripts; fine; does not touch raw evidence. |

---

## 6. Rate limits & access limitations

- **Instagram:** public logged-out pages only; profile grid stops after one "Show more" (24 items); older posts behind login wall (126 older own posts not observable); view counts/reach not public; do not bypass login/cookies. Be polite: avoid rapid repeated page/API hammering; `web_search_fetch` blocks private/localhost/link-local IPs and limits response bytes.
- **WatchReel:** local compute heavy on CPU (40 keyframes + OCR + ASR per reel); model downloads on first use (~0.5 GB `base`, 1.6 GB `large-v3-turbo`); local no API rate limit.
- **ElevenLabs:** quota per plan (free tier limited; paid $0.20/hr Scribe batch as of docs); no automatic retries; long audio consumes quota on every second including silence.
- **yt-dlp:** public download only; throttling possible; no cookies used.
