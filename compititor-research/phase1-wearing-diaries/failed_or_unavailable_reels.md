# Failed / Unavailable / Excluded Reels & Data — Phase 1

**Bottom line:** **No reel among the 18 selected failed in the final dataset.** All 18 public URLs downloaded and produced report.md/report.json + transcript + 40 keyframes + contact sheet. Transient tool errors occurred during collection and were resolved (documented below). The main limitations are **access limits** (older posts behind login wall, views unavailable), not failed reels.

---

## 1. Transient failures encountered & resolved

| When | Reel | What failed | Error evidence | Resolution |
|---|---|---|---|---|
| First WatchReel run | `DfojQYwxdpJ` | OCR stage failed while downloading RapidOCR model from modelscope.cn | `rapidocr.utils.download_file.DownloadFileException ... SSLError(SSLEOFError ... EOF occurred in violation of protocol)` (Python requests inside watchreel's venv); exit 1 at 439.8 s; report not written | Downloaded the 3 official PP-OCRv5 model files (det / eslav rec / cls) with PowerShell/curl into `~/.cache/watchreel/rapidocr/` and verified SHA-256 against RapidOCR 3.10.1 `default_models.yaml`; re-ran → exit 0 (225.2 s) |
| Parallel batch (2 workers) | `DhAdvzwxxL3` | Speech stage crashed under memory pressure | `MemoryError: bad allocation` in faster-whisper/CTranslate2 `encode`; exit 1 at 145.1 s; 0 frames | Re-ran single-worker (queue uses 1 worker since) — first with `tiny` (exit 0, 106.5 s) but transcript quality poor; deleted and re-ran with `base` (exit 0, 75.3 s). Final dataset uses `base`. |
| Earlier small-model timing | `DhP7zZNRBG_` | Slow run (255.8 s) on CPU with 2 workers nearby; no error | exit 0 | Kept `small` result; it was the only reel besides `Dfoj` with `small` transcript |

No data was invented from failed runs: the failed `DhAdvzwxxL3` 145 s run left only `run.log` (no report/frames) and was fully overwritten by the successful re-run. The first failed `Dfoj` run produced 40 frames + media but no report; the re-run overwrote the output folder.

---

## 2. Access-unavailable content (not failures; NOT bypassed)

| Item | Count | Status | Reason / lawful alternative |
|---|---:|---|---|
| Older @wearing.diaries posts not shown logged-out | **126 own posts** (149 total − 23 own posts visible; the 24th grid item belongs to sister account @lookwell.diaries) | **UNKNOWN / not enumerated** | Instagram login wall; profile grid stops after one "Show more" load (24 items, no further button). No login or cookies used. Lawful alternative: owner logs in themselves and exports URLs, or uses Instagram's official API with an authorized account; not done in Phase 1. |
| Reel post count of the account | unknown | UNKNOWN | Reels tab not separately countable logged-out; 17 visible reel posts collected + 1 older known public URL. |
| View counts, reach, impressions, saves, shares | all 18 reels | UNKNOWN | Not displayed publicly logged-out; yt-dlp returned `view_count: null` for all. Public likes/comments only. |
| Comment list completeness | most comments unseen | PARTIAL | yt-dlp returns only a small top-comment sample (9–12 per reel; 175 sampled across 16 reels out of 8,452 total comments). No comment pagination or commenter identities saved. |
| DM replies, comment→DM delivery, links sent, clicks, sales | all | UNKNOWN | Not publicly observable; no access to creator's account/DMs. |
| Pinned posts | unknown | UNKNOWN | No pin marker/badge visible in logged-out grid DOM. |
| Music/audio attribution | 4 hygiene reels | UNKNOWN | Logged-out reel page text extraction did not capture an audio attribution line for `DhUCCkDhMT7`, `DhRdPAnT896`, `DhMQYbuToBI`, `DhJneY2TFzr`; no audio listening performed. |
| "AI content" label | 5 reels | NOT OBSERVED (absence not confirmed) | Not in logged-out page header extract for `DhSLaBjxbuf` + the 4 hygiene reels; label visibility can depend on viewport/session. |

---

## 3. Excluded but available (not part of reel dataset)

### 6 Carousels visible on @wearing.diaries (not reels; not analysed)
`https://www.instagram.com/wearing.diaries/p/DhNXL82EdwB/` · `.../p/DhH8kp7ESYf/` · `.../p/DhFvEO6EYBq/` · `.../p/Dg9nNDjkfjc/` · `.../p/Dg44LW2k9Cz/` · `.../p/Dg2DEOTkZ9j/`
- Reason: Phase 1 Step 3 is Reel-focused; carousels need slide-level scraping which was out of scope. Captions visible only via grid alt/generic meta; earlier dossier (`course-wearing-diaries/01-channel-data.md`) describes some captions with prices (not re-verified in this Phase 1).

### 1 sister-account reel visible inside @wearing.diaries grid
`https://www.instagram.com/lookwell.diaries/reel/DhFi3uBS3Us/`
- Alt text: "Video by Skincare Tips | LookWell Diaries on December 18, 2026."
- Reason: belongs to @lookwell.diaries, not @wearing.diaries. Kept as evidence that the sister account appears in the grid; excluded from reel inventory/analysis.

---

## 4. Per-reel analysis caveats (all reels succeeded; quality caveats)

| Reel | Caveat |
|---|---|
| `DhILyMnxm7e` | ASR `base` transcript has long garbled stretches (esp. ~5–30 s and mid-reel); one segment flagged suspect; rely on caption, OCR cards, keyframes; credit text `@dressingschool X @itsaaravkhanna` observed in OCR at ~71 s not verified. |
| `DhUCCkDhMT7` | ASR transcript has gibberish from 28.7–44.5 s (never treated as speech facts); use OCR/keyframes for that section. |
| `DhC6yqxBxLo` | Transcript tail after ~46.8 s garbled/empty. |
| `DhSLaBjxbuf` | ASR language tagged `en` though speech is Hinglish; transcript rough; "AI content" label not observed. |
| `DhP7zZNRBG_`, `Dg7P0xqTlDx` | WatchReel detected only 1 cut each; keyframes visibly show outfit changes every ~2 s / per fit — cut-count undercount, recorded in reports. |
| `DfojQYwxdpJ` | Analyzed with `small` ASR; end-screen OCR text (Flipkart links/channel UI) is draft and partially garbled; links not opened. |
| All reels | 40 sampled keyframes (not continuous video); OCR draft; ASR draft; no human audio listening; views unavailable; likes/comments dynamic. |

**Failed downloads among the 18 selected: 0. Blocked/private among the 18 selected: 0.**
