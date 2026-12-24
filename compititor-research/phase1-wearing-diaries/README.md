# Phase 1 — @wearing.diaries Instagram Competitor Intelligence Workspace

**Completed:** 2026-12-24 (UTC) · **Platform:** public logged-out Instagram + local video analysis (WatchReel 0.8.1)
**Scope:** 18 publicly accessible Reels of `@wearing.diaries` (17 visible in the logged-out profile grid, Dec 9–24 2026 + 1 older public reel from Nov 12 2026). **126 older own posts** (149 total − 23 own posts visible; the 24th grid item is a sister-account reel) are behind Instagram's login wall and were not accessed.

## Start here (for downstream AI agents / Phase 2)

1. **`competitor_profile.md`** — who the account is, bio/links, positioning, posting cadence, formats, monetization signals, audience themes, verified-vs-inference-vs-unknown table.
2. **`phase_1_final_report.md`** — completion numbers, dataset summary, categories, pattern summary, limits, deliverable paths.
3. **`reel_inventory.csv`** — one row per Reel (18): URL, date, duration, likes, comments, category, hashtags, music attribution, AI label, ASR model, cut count, WPM, OCR share, loudness, evidence paths. **Views = UNKNOWN** (not public).
4. **`reel_analysis/<reel_id>/REPORT.md`** — structured per-reel report (identification, hook, timestamped timeline, fashion analysis, structure, caption/CTA, audience evidence, editing/audio measurements, limitations). Raw WatchReel outputs in `reel_analysis/<reel_id>/watchreel/`.
5. **`content_category_database.md`** — taxonomy results (incl. 0-reel categories), per-category patterns and representative URLs.
6. **`observed_patterns.md`** — observable regularities with evidence and limits; no causal claims.
7. **`research_coverage_report.md`** / **`failed_or_unavailable_reels.md`** — coverage math, methods, reliability, failures/limits/exclusions.

## Folder map

```
phase1-wearing-diaries/
├── README.md                          this file
├── audit/                             24 Dec priority-fix audit + guides
│   ├── initial_state.md               baseline snapshot before fixes
│   ├── phase1_priority_fixes.md       what changed + verification
│   ├── audio_intelligence_architecture.md
│   ├── elevenlabs_setup.md
│   ├── reproducibility_guide.md
│   ├── security_review.md
│   ├── test_results.md
│   └── final_audit_report.md
├── evidence_claims.json               16 machine-validated traceable claims
├── competitor_profile.md               deliverable 1 — account intelligence
├── reel_inventory.csv                  deliverable 2 — 18-reel inventory
├── reel_analysis/
│   └── <reel_id>/
│       ├── REPORT.md                   deliverable 3 — structured reel report
│       └── watchreel/                  raw WatchReel 0.8.1 output
│           ├── report.md / report.json
│           ├── transcript.srt
│           ├── run.log
│           └── frames/                 40 keyframes (JPG, timestamp filenames)
├── visual_evidence/                    deliverable 4
│   ├── contact_sheets/<id>_contact_sheet.jpg   18 sheets (16 labelled frames)
│   ├── key_frames/<id>/                5 selected frames per reel (90 total)
│   └── account/
│       ├── profile_page.png            logged-out profile screenshot
│       └── profile_page_extract.json   meta, links, body text (12-post state)
├── audio_transcripts/                  deliverable 5
│   ├── <id>.srt                        18 subtitle files
│   └── <id>_transcript.md              18 timestamped speech + OCR + warnings
├── content_category_database.md        deliverable 6
├── observed_patterns.md                deliverable 7
├── research_coverage_report.md         deliverable 8
├── failed_or_unavailable_reels.md      deliverable 9
├── phase_1_final_report.md             deliverable 10
├── data/
│   ├── reel_metadata.json              structured metadata for all 18 (sanitised)
│   ├── reel_digests.md                 transcript + OCR digest per reel
│   ├── profile_grid_items.json         24 logged-out grid items (23 own + 1 LookWell)
│   ├── queue_status.jsonl              WatchReel run log (exit codes, timings)
│   └── ytdlp/<id>.json                 sanitised yt-dlp metadata (no comments/thumbnails)
├── derived/                            additive, regenerated from preserved evidence
│   ├── timelines/<id>_{audio_evidence.json,timeline.json,timeline.md}  (18 × 3)
│   └── audio_test/Dgznha8R9YS_local.{json,srt}  real local-media transcription test (media deleted)
└── scripts/
    ├── build_phase1_reports.py         regenerates REPORT.md, inventories, transcript packs, key-frame copies
    ├── validate_phase1.py              read-only validation (inventory/evidence/arithmetic/claims)
    └── run_phase1.py                   single entry point (--timelines, --contact-sheets, --input … --audio-provider local)
```

## Validation & reproduction (24 Dec 2026)

```powershell
cd compititor-research\phase1-wearing-diaries
python scripts\validate_phase1.py                     # read-only; current: PASS (18 reels, 18 reports, 720 frames, 18 sheets, 18 SRT, 16 claims)
python scripts\run_phase1.py --timelines              # regenerate derived/timelines from preserved WatchReel evidence
python scripts\run_phase1.py --contact-sheets         # create any missing sheets (existing preserved unless --force-contact-sheets)
python scripts\run_phase1.py --input reels.csv --audio-provider local   # analyze missing reels with local/free audio provider
```
Detailed guide: `audit/reproducibility_guide.md`. Audio provider CLI: `python -m boss_agent.audio_providers --status` (run from `boss-agent/`). Default provider is local/free; ElevenLabs requires `ELEVENLABS_STT_ENABLED=true` + `ELEVENLABS_API_KEY` and never runs silently. **Secrets (`boss-agent/.env`, `boss-agent/state/`) remain local/ignored.**

## Evidence grounding cheat-sheet (all 18 reels)

- **Reel IDs:** `DfojQYwxdpJ` (Nov 12) · `DgueIiyzJXj`, `DgxC4Onx5cY`, `Dgznha8R9YS`, `Dg2JeeORkXk`, `Dg36Xx4TAgY`, `Dg7P0xqTlDx`, `Dg9o1BGRqKN`, `DhAdvzwxxL3`, `DhC6yqxBxLo`, `DhILyMnxm7e`, `DhJneY2TFzr`, `DhKzBhMxjKv`, `DhMQYbuToBI`, `DhP7zZNRBG_`, `DhRdPAnT896`, `DhSLaBjxbuf`, `DhUCCkDhMT7` (Dec 9–24).
- **Captured:** 2026-12-24. Likes/comments change over time — use as snapshot values.
- **Views, reach, saves, shares:** NOT PUBLIC → never state them.
- **ASR model:** `small` ×2 (`DfojQYwxdpJ`, `DhP7zZNRBG_`), `base` ×16; transcripts are machine output and can contain errors — `[SUSPECT]` segments must not be quoted as speech.
- **OCR:** PP-OCRv5 eslav draft; verify exact text against frames.
- **Visual analysis:** 40 sampled keyframes per reel + contact sheets; not continuous playback. Scene-cut count can miss same-background outfit swaps.

## Reproducing / rebuilding

The generator (pure stdlib Python for the report layer) rebuilds all REPORT.md files, transcript markdowns, key-frame copies and `reel_inventory.csv` from `data/reel_metadata.json` + `reel_analysis/*/watchreel/report.json`:

```powershell
python scripts\build_phase1_reports.py
```

Raw WatchReel outputs can be recreated from each URL with WatchReel 0.8.1 (`watchreel <url> --mode reel --ocr --model base --format md --out <dir>`); media files were deleted after analysis to keep the workspace lean. The high-res original media is not retained — only frames/reports/transcripts.

## Important limits (do not overclaim)

- Not a full-account archive: 24 grid items visible logged-out (23 own posts + 1 sister-account reel); **126 older own posts** (149 − 23) unreachable without login (not bypassed).
- No performance analytics: views/reach/retention/saves/shares/clicks/sales are unknown.
- Monetization is observed at CTA level only; DM automation, affiliate programs, commission and revenue are UNKNOWN.
- Comment evidence comes from small top-comment samples (175 comments across 16 reels; 2.1% of total comments); no usernames stored in deliverables.
- Phase 1 records evidence; Phase 2 owns "why it works" analysis.
