# Stage 2 Code & Repository Change Log

**Branch:** `feat/stage2-fashion-reel` (created from `feat/19-agent-skill-coverage` @ `3d79655`) · **Not merged into `main`.**
**Scope:** minimal modular creative validation capability + Stage 2 run artifacts. Existing 19-agent architecture, skill registry, safety gates, publishing/DM/finance/affiliate code and credentials were not modified.

## Files changed / added (application code & tests)

| File | Change | Why |
|---|---|---|
| `boss-agent/boss_agent/creative_pipeline.py` | **NEW** module: `normalize_timecode`, `format_srt_time`, `build_srt`, `validate_timeline`, `validate_asset_manifest`, `validate_public_copy`, `validate_video_probe`, `validate_video_file`, `parse_blackdetect`, `detect_black_frames`, `ffprobe_video`, `validate_creative_package`, `sha256_file`. | The baseline Stage 1 package had no reusable validation for 9:16 assets/hashes/provenance, contiguous shot coverage, SRT generation, video metadata or black-frame detection; this adds modular, testable guardrails without new frameworks or agents. |
| `boss-agent/tests/test_creative_pipeline.py` | **NEW** 13 tests. | Regression coverage for SRT, timeline gaps/overlaps/max duration, asset existence/dimensions/hash/provenance/AI flags, price-free/disclosure/delivery-promise/CTA checks, video probe validation, blackdetect parsing, package-level validation. |
| `boss-agent/runs/qualification/stage2-fashion-reel-20261224/**` | **NEW** Stage 2 run outputs, assets, provenance, evaluation, docs, scripts under `_pipeline/`. | Actual Stage 2 Reel production, audit trail, and owner handoff; not application code. |

**Iterations 2-3 updated the Stage 2 renderer/assets/docs only (no additional application code beyond `creative_pipeline.py` + tests): 30s pacing, hard cuts, bright Gen Z grade, faceless neck-down crops, moving CTA, fixed SRT/provenance.  No changes to:** `agent_specs.py`, `skills.py`, `agent_tools.py`, `telegram.py`, `publisher.py`, `instagram.py`, `dm_flow.py`, `supabase/`, `cuelinks.py`, `products.py`, `links.json`, `selected.json`, `.env`, `state/`, or existing tests. No existing test was weakened or deleted.

## New capability details

- **Creative asset manifest validation:** requires asset id/filename-type source/rights/AI flag/label/hash/status/notes; verifies file existence, 1080×1920 dimensions for stills, SHA-256 match, allowed types, boolean AI/label flags and rejects missing/rejected/blocked assets.
- **Timeline validation:** contiguous coverage, no overlap/gap, positive durations, max shot length, exact total duration tolerance.
- **SRT:** deterministic cue formatting and validation; used to generate the delivered `subtitles.srt`.
- **Public copy validation:** price/currency, budget slurs, delivery promise, excluded tools, required affiliate disclosure, AI concept label, CTA repetition.
- **Video validation:** ffprobe H.264/9:16/30fps/duration/audio checks + ffmpeg blackdetect; used on actual `final_reel.mp4` and `silent_preview.mp4`.
- **Package validation:** combined manifest + timeline + caption + video check; run output saved in `workflow_logs/package_validation.json`.

## Tests executed

| Command | Result |
|---|---|
| `python -m unittest tests.test_creative_pipeline -v` (from `boss-agent/`) | **13 tests OK** |
| `python -m unittest discover -s tests` (from `boss-agent/`) | **275 tests OK** (262 baseline + 13 new) |
| `validate_creative_package` on Stage 2 package | **ok: true, errors: []** |
| `validate_video_file` silent preview | **ok** |
| `ffprobe` final | 1080x1920, H.264, 30/1 fps, 900 frames, 30.000s, AAC audio |
| `ffmpeg blackdetect` final | no black spans |
| `ffmpeg volumedetect` final | mean -15.5 dB, max -2.0 dB (no clipping; music-only bed) |

## Why no larger refactor

- The existing 19-agent pipeline already has safe tool allowlists, output validation, skill loading, provenance ideas and owner gates; no new agent/framework was needed.
- Stage 2's bottleneck was creative asset quality and validation, not missing orchestration; reusing existing assets + adding a small validation module was the minimal honest change.
- Live image generation was unavailable (documented), so adding generative-provider code would be speculative and could violate spend/provider constraints.

## Remaining code-level limitations

- `creative_pipeline.py` is validation/SRT only; it does not generate images/videos or call paid providers.
- `validate_public_copy` uses regex heuristics (same family as `output_validation.py`); human/agent review remains required for context and legal disclosure.
- No automated perceptual aesthetic scoring; independent creative evaluation is a separate review (see `evaluation/`).
- No live social/affiliate integration added; existing gates remain authoritative.
