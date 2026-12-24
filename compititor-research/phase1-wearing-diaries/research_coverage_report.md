# Research Coverage Report — Phase 1 (@wearing.diaries)

**Research date/time:** 2026-12-24, ~08:40–09:35 UTC (plus follow-up report build).
**Research window (content):** profile snapshot 2026-12-24; visible posts dated 2026-12-09 → 2026-12-24 UTC + older public reel `DfojQYwxdpJ` (2026-11-12).
**Access:** public logged-out Instagram pages only (Playwright browser, no login, no cookies) + public reel metadata/video via yt-dlp and WatchReel 0.8.1 (MCP + CLI). **No login wall bypassed, no private content, no commenter usernames stored in deliverables.**

---

## 1. Discovery funnel

| Stage | Count | Detail |
|---|---:|---|
| Posts reported by profile meta | 149 | "98K Followers, 0 Following, 149 Posts" in page meta |
| Grid items rendered logged-out | **24** | After one "Show more posts" click: **23 @wearing.diaries posts + 1 @lookwell.diaries reel**; no "Show more" button remained |
| Own posts visible in grid | **23** | 17 reels + 6 carousels |
| Own reels visible in grid | **17** | All 17 collected |
| Older public reels added from prior share | **+1** | `DfojQYwxdpJ` (Nov 12; URL still public, verified) |
| **Total reels discovered (own)** | **18** | see `reel_inventory.csv` |
| Total reels collected (metadata + video downloaded for analysis) | **18** | media deleted after frame extraction; reports/frames kept |
| Total reels with WatchReel analysis (frames + OCR + ASR + metrics) | **18** | 40 keyframes each = **720 frames** extracted |
| Contact sheets reviewed by analyst (visual inspection) | **18 / 18** | every reel's sheet viewed; 90 keyframes copied to `visual_evidence/key_frames/` |
| Total reels with ASR transcript + audio classification/loudness | **18 / 18** | models: `small` on 2 reels, `base` on 16 |
| Individual reel reports | **18 / 18** | `reel_analysis/<id>/REPORT.md` (plus raw `report.md` + `report.json`) |
| Failed / blocked among 18 selected | **0** | transient errors resolved (see `failed_or_unavailable_reels.md`) |

### Excluded from reel analysis (not reels, or not @wearing.diaries)
- **6 carousels/photos** visible on @wearing.diaries (URLs in `data/profile_grid_items.json`): `DhNXL82EdwB`, `DhH8kp7ESYf`, `DhFvEO6EYBq`, `Dg9nNDjkfjc`, `Dg44LW2k9Cz`, `Dg2DEOTkZ9j`.
- **1 sister-account reel** appearing in the same logged-out grid: `https://www.instagram.com/lookwell.diaries/reel/DhFi3uBS3Us/` (not @wearing.diaries; not collected as a reel, but its appearance in the grid is recorded as evidence of the sister-account link).
- **126 older own posts** (149 total − 23 own posts visible in the 24-item grid, which also includes 1 sister-account reel) — behind Instagram login wall; not enumerated, not accessed.

---

## 2. Coverage percentages (honest denominators)

| Coverage measure | Result |
|---|---:|
| Reels visible in logged-out profile grid that were collected & analysed | **17 / 17 = 100%** |
| All discovered own reels (17 grid + 1 older public) analysed | **18 / 18 = 100%** |
| Visible grid items inspected at list level (own posts + sister) | 24 / 24 = 100% |
| Visible own posts covered as reels (23 own posts; 6 are carousels, excluded) | 17 / 23 = 73.9% of visible own posts (or 23/23 at list level) |
| Own posts visible vs account total posts (23 / 149) | **15.4%** of posts visible; ~84.6% (**126 own posts**) not observable logged-out |
| Total account reels coverage | **UNKNOWN denominator** — the platform does not show total reel count logged-out; cannot claim whole-account completeness |
| Older history (before 2026-12-09) | Not accessible without login — **0% observed** except one older URL (`DfojQYwxdpJ`) |
| Comment coverage | Top-of-comments samples only: **175 sampled comments across 16 reels** (9–12 per reel; 2 reels had 0 comments) out of **8,452 total comments** across the 18 reels (~2.1%) — not representative |
| View/reach/save/share data | **0% available** (not public) |

**Conclusion on coverage:** complete for the 18 publicly accessible reels discovered, including **100% of reel posts in the logged-out recent window (17/17)**; **not** a full-account archive — account-total coverage cannot be computed and is at most a small slice of 149 posts.

---

## 3. Methods & tools actually used

| Step | Tool | Notes |
|---|---|---|
| Profile + grid + links discovery | Playwright MCP (logged-out Chromium) | Screenshot `visual_evidence/account/profile_page.png`, DOM extract `profile_page_extract.json`, click "Links" dialog, click "Show more posts" once → 24 grid items; saved in `data/profile_grid_items.json` |
| Per-reel metadata | `yt-dlp` (public URL, no cookies) | `--skip-download --dump-json` per reel; captured likes, comments count, upload timestamp, full caption, hashtags; raw comments stripped/sanitised before saving |
| Audio/music attribution on reel page | Playwright page text extract | Observed "AI content" label + audio attribution line on logged-out reel pages where rendered |
| Video analysis | **WatchReel 0.8.1** (`watchreel.exe`, uv tool; local CPU) | `--mode reel --ocr --model base` (16 reels) / `small` (2 reels: `DfojQYwxdpJ`, `DhP7zZNRBG_`), `--format md`; 40 keyframes per reel, local faster-whisper ASR, PP-OCRv5 eslav OCR, scene cuts, loudness, loop similarity, speech/music/noise/silence timeline |
| Contact sheets | Python + PIL | 16 of 40 keyframes per sheet, labelled timestamps; saved to `visual_evidence/contact_sheets/` |
| Analyst visual pass | Manual review of every contact sheet (plus keyframes where needed) | Outfit, styling, props, colours, poses, transitions, end cards recorded in `reel_analysis/<id>/REPORT.md` and `data/reel_digests.md` |
| Transcript pack | Generated from WatchReel report JSON | `audio_transcripts/<id>.srt` + `<id>_transcript.md` (speech + OCR + warnings) |
| Cross-reel synthesis | Scripted aggregation + analyst notes | `content_category_database.md`, `observed_patterns.md` |

**Hardware:** Windows 11, Intel i5-1145G7 (4c/8t), 16 GB RAM, no CUDA GPU → all ASR/OCR on CPU.
**OCR model bootstrap:** RapidOCR's built-in downloader failed with SSL EOF from Python; models (det/rec/cls) manually fetched with PowerShell/curl into `~/.cache/watchreel/rapidocr/` and **SHA-256 verified** — both are the official PP-OCRv5 model URLs from RapidOCR 3.10.1's config.

---

## 4. Evidence inventory (files)

- Per reel: `reel_analysis/<id>/REPORT.md`; raw WatchReel `report.md`, `report.json`, `run.log`; `frames/` 40 JPGs; `transcript.srt`.
- Transcripts: `audio_transcripts/<id>.srt` (18) and `<id>_transcript.md` (18).
- Visual evidence: `visual_evidence/contact_sheets/<id>_contact_sheet.jpg` (18); `visual_evidence/key_frames/<id>/` (5 JPGs each = 90); `visual_evidence/account/profile_page.png` + `profile_page_extract.json`.
- Data: `reel_inventory.csv`; `data/reel_metadata.json` (structured, sanitised); `data/ytdlp/<id>.json` (sanitised metadata — comments/images removed); `data/reel_digests.md`; `data/queue_status.jsonl`; `data/profile_grid_items.json`.
- Synthesis: 10 required deliverables in this folder + `README.md`.

---

## 5. Reliability & limitations

| Evidence type | Reliability | Limitation |
|---|---|---|
| Account header facts (followers 98,801, following 0, 149 posts, bio, links) | **High** (page DOM + meta) | Counts change; follower count rounded in meta; captured 2026-12-24 |
| Reel URLs, dates, captions, likes, comments | **High** (yt-dlp + WatchReel) | Dynamic counts, captured once; comment counts can change; exact count sources differ by 1–10 between tools/time |
| Duration, cuts, WPM, loudness, audio class ratios, OCR share, loop similarity | **Medium–High** as machine measurements | WatchReel scene-change detector can miss same-background outfit swaps (proven on `DhP7zZNRBG_`, `Dg7P0xqTlDx`); WPM depends on ASR words; loudness tool values show >0 dBFS true peaks on several files (reported as measured, not validated) |
| ASR transcript | **Medium** (`base`/`small`) with **low** stretches on some reels | Hinglish/Hindi automatic speech recognition errors; `DhILyMnxm7e` mid-section and `DhUCCkDhMT7` 28.7–44.5 s contain gibberish; `DhC6yqxBxLo` tail after ~47 s garbled; `DhSLaBjxbuf` language tagged `en` despite Hinglish. Not verbatim quotes. |
| OCR on-screen text | **Medium (draft)** | Machine read of keyframes; truncated/merged labels; e.g., 'Lenin pants' for 'Linen pants', 'wasied'; exact claims checked against keyframes where possible |
| Visual analysis (outfits, angles, expressions) | **Medium** | Based on 40 sampled keyframes + contact sheets (5 keyframes copied), **not continuous frame-by-frame**; motion/expressions between frames can be missed; contact sheet shows 16 evenly sampled of 40 frames |
| Audio semantics / music | **Low–Medium** | No human listening; audio claims from machine classification + speech transcript + page credit; background music identity/mix cannot be verified aurally; music credit not observed for 4 reels |
| Views, reach, saves, shares | **None / UNKNOWN** | Not publicly visible logged-out; not fabricated |
| Audience demographics/intent | **None / UNKNOWN** | Only caption/theme inference and tiny comment samples; not representative |
| Monetization outcome (DMs, clicks, sales, commission) | **None / UNKNOWN** | Not observable publicly |

---

## 6. Duplicates & overlaps

- **No duplicate reel IDs or URLs** among 18.
- **Concept repetition (distinct videos):** New Year 5-look concept ×3 (`DgxC4Onx5cY`, `Dg2JeeORkXk`, `Dg36Xx4TAgY`); hygiene/LookWell template ×4; different hooks/outfits. Recorded as variants, not duplicates.
- **Overlap in categories:** documented in `content_category_database.md`; no reel counted twice in primary category counts.
