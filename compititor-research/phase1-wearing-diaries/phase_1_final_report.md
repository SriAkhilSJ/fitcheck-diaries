# Phase 1 — Final Report: Instagram Competitor Intelligence & Content Observation

**Target account:** `@wearing.diaries` (https://www.instagram.com/wearing.diaries/)
**Research completed:** 2026-12-24 (UTC)
**Workspace:** `compititor-research/phase1-wearing-diaries/`
**Access:** public logged-out profile + public reel pages (Playwright, no login/cookies) + public video analysis via WatchReel 0.8.1 (local CPU, yt-dlp download). No private data, no login bypass, no fabricated observations.

---

## 1. Final completion report

| Metric | Result |
|---|---|
| **Account successfully researched** | **YES — within public logged-out scope** (profile, bio, links, 24 visible grid items = 23 own + 1 sister, 18 reels; 126 older own posts inaccessible without login; see coverage) |
| **Total Reels discovered** | **18** (17 reel posts visible in logged-out grid + 1 older publicly accessible reel `DfojQYwxdpJ` from a prior share) |
| **Total Reels collected** | **18 / 18** (metadata via yt-dlp + public video downloaded for analysis; video media deleted after frame extraction; reports/frames/transcripts retained) |
| **Total Reels visually analyzed** | **18 / 18** — WatchReel 0.8.1 extracted **40 keyframes per reel = 720 frames**; OCR on all; analyst reviewed **18 contact sheets** (16 of 40 frames each; 90 keyframes copied to `visual_evidence/key_frames/`). *Sampled frames, not continuous frame-by-frame viewing.* |
| **Total Reels audio analyzed** | **18 / 18** — automated only: WatchReel audio-class timeline (speech/music/noise/silence), loudness (EBU R128), local ASR transcript (`small` on 2 reels, `base` on 16). **No human listening; music tracks not identified by ear.** |
| **Total transcripts created** | **18** — each has `.srt` + `_transcript.md` (timestamped speech + suspect flags + OCR spans) |
| **Total individual Reel reports completed** | **18** — `reel_analysis/<reel_id>/REPORT.md` with identification, hook, timestamped timeline, fashion analysis, structure, caption/CTA, audience evidence, editing/audio measurements, evidence & limitations |
| **Content categories discovered** | **11 primary/overlap categories + 4 additional** — see list below |
| **Observable recurring patterns** | **7 visual/production, 6 format/structure, 5 caption/packaging, 6 audio/editing, 7 funnel/engagement, 6 content-mix patterns** — see `observed_patterns.md` (associations only; no causal claims) |
| **Missing or unavailable data** | Views/reach/saves/shares (not public); 126 older own posts (login wall); pinned posts; full comments (only 175 sampled of 8,452); DM delivery/click/sales/commission; music attribution for 4 reels; AI label not observed on 5 reels; audience demographics; transcript accuracy varies (some reels have garbled stretches) |
| **Research coverage percentage** | **100% of reels visible in logged-out recent window (17/17)** and **100% of 18 discovered reels analysed**; visible own posts 23/149 = **15.4%** of all account posts; 126 older own posts (84.6%) not observable logged-out → **account-total reel coverage is UNKNOWN/not claimed** |
| **Tool failures & limitations** | WatchReel installed & ran on Windows 11 (unsupported officially, worked CPU-only): RapidOCR model download SSL failure fixed by SHA-256-verified manual model fetch; parallel-worker MemoryError on one reel fixed by sequential rerun; `tiny` ASR transcript discarded and replaced with `base`; scene-change cut detector missed outfit swaps on 2 reels; OCR/ASR are drafts; sampled keyframes not continuous; no views data. Full detail in `failed_or_unavailable_reels.md` and `research_coverage_report.md`. |

---

## 2. Account snapshot (observed 2026-12-24)

- **Followers:** 98,801 · **Following:** 0 · **Posts:** 149 (meta) — logged-out grid showed 24 newest items (23 own, 1 from @lookwell.diaries).
- **Display name:** `< ThreadToTrend >` · **Bio:** "A visual archive of modern dressing.👔 • Style • Craft • Detail • Wear, with intention.🕶️✨"
- **Links in bio:** YouTube `@wearing.diaries`, Facebook share link, WhatsApp channel, plus Threads `wearing.diaries`. **No affiliate/storefront link in bio.**
- **Avatar/branding:** gold circular "WEARING DIARIES" badge with hanger + silhouettes.
- **Posting rhythm (visible window Dec 9–24 UTC):** 23 own posts = 17 reels + 6 carousels (~1.4 posts/day; ~1.1 reels/day).
- **Visual identity:** AI-generated blank/featureless-face models and presenter characters; cream/paper/beige studio backgrounds for fashion; bright poster templates for New Year; dark infographic cards for beard guide; pink/pastel medical-style graphics for hygiene reels; recurring red X / green ✓ / circles / "No.X" / pill labels / end-card CTAs and "FOLLOW Wearing Diaries" / "FOLLOW LookWell Diaries".
- **Observed monetization signals:** repeated comment-keyword CTAs (JACKET, LAYER, PANTS, link, PATCH, SHAMPOO) with "link DM mein" claims; Flipkart short links visible in the end-screen recording of `DfojQYwxdpJ`; no bio affiliate link; no paid-partnership labels observed; sister account cross-promotion at the end of 4 hygiene reels. **Delivery mechanics, affiliate programs, commission, sales are UNKNOWN.**

---

## 3. Dataset summary (18 reels)

| Metric | Value |
|---|---|
| Reels | 18 (17 from grid Dec 9–24, 2026 + 1 older `DfojQYwxdpJ` Nov 12, 2026) |
| Durations | 19.9–76.7 s (median 55.0 s, mean 53.5 s) |
| Likes (captured 2026-12-24) | median 3,668; range 143–141,041; total 244,754 |
| Comments (captured 2026-12-24) | median 56; range 0–5,046; total 8,452 |
| Views | **UNKNOWN** for all 18 (not public logged-out) |
| Transcript model | `small` ×2 (`DfojQYwxdpJ`, `DhP7zZNRBG_`); `base` ×16; language mostly `hi` (Hinglish); `DhSLaBjxbuf` tagged `en` |
| Scene cuts detected | 1–39 per reel (mean 19.8; 1 on two same-background swap reels — undercount) |
| Speech pace | 106.1–229.0 WPM (median 177.0) |
| OCR text on keyframes | mean 67% of sampled keyframes (range 10–100%) |
| Loudness | −15.1 to −14.1 LUFS integrated |
| AI content label observed on logged-out reel page | 13 yes / 1 not observed / 4 unknown/not observed |
| Named music credit observed on page | 11 named tracks, 3 "Original audio", 4 unknown |

### Top / bottom (public counts only — not performance proof)
- **Highest likes:** `DfojQYwxdpJ` 141,041 (Nov 12, older outlier) · `DhAdvzwxxL3` 29,267 · `Dgznha8R9YS` 17,802 · `DhKzBhMxjKv` 11,569 · `Dg7P0xqTlDx` 8,822 · `DhILyMnxm7e` 8,428.
- **Highest comments:** `Dgznha8R9YS` 5,046 · `DfojQYwxdpJ` 1,128 · `DhP7zZNRBG_` 1,118 · `DhSLaBjxbuf` 369 · `DhC6yqxBxLo` 211.
- **Lowest likes:** `DhUCCkDhMT7` 143 · `DhMQYbuToBI` 200 · `DhRdPAnT896` 222 · `DhJneY2TFzr` 362 · `Dg36Xx4TAgY` 456 (women's New Year).
- **Highest comment/like ratio (keyword CTA reels):** `Dgznha8R9YS` 28.3% (PANTS) · `DhRdPAnT896` 23.9% (SHAMPOO) · `DhP7zZNRBG_` 14.8% (JACKET) · `DhUCCkDhMT7` 12.6% (PATCH) · `DhSLaBjxbuf` 5.1% (LAYER) · `DhC6yqxBxLo` 4.6% (link).

---

## 4. Content categories discovered

**Requested taxonomy results:**
- Outfit inspiration / lookbook — **5 reels** (`DfojQYwxdpJ`, `DhSLaBjxbuf`, `Dg2JeeORkXk`, `DgxC4Onx5cY`, `Dg36Xx4TAgY`)
- Budget fashion — **0 dedicated reels** in the 18 (no explicit price/₹ in any reel caption; visible carousels not analysed)
- Styling tips / rules — **6 reels** overlapping (`DhAdvzwxxL3`, `DhILyMnxm7e`, `DhKzBhMxjKv`, `Dg7P0xqTlDx`, `Dg9o1BGRqKN`, `DgueIiyzJXj`)
- Fashion mistakes — **2 reels** overlapping (`DhILyMnxm7e` explicit, `DhAdvzwxxL3`)
- Before-and-after transformations — **0 strict** (flat-lay→model reveal exists, not before/after)
- Product showcases / wardrobe guides — **5** (`DhP7zZNRBG_`, `DhKzBhMxjKv`, `Dgznha8R9YS`, `DhC6yqxBxLo`, `DgueIiyzJXj`)
- Seasonal content — **5** (winter ×2, New Year ×3, wedding ×1 overlapping)
- Trend-based content — **1** (`Dg7P0xqTlDx` jeans fits IN/OUT)
- Relatable men's fashion — **4+** framing overlaps (short height, party-what-to-wear, occasion confusion)
- Shopping guides / comment-link keyword funnels — **6** (`DhP7zZNRBG_`, `DhSLaBjxbuf`, `Dgznha8R9YS`, `DhC6yqxBxLo`, `DhRdPAnT896`, `DhUCCkDhMT7`)
- **Other discovered:** Grooming/hygiene cross-promo to @lookwell.diaries (4) · beard-by-face-shape grooming guide (1) · women's New Year experiment (1) · watch accessory guide (1).

**Primary non-overlapping counts (18):** outfit lookbooks 5 · styling rules/mistakes/grooming guide 4 · product/wardrobe matching guides 5 · grooming-hygiene cross-promo 4.

---

## 5. Observable recurring patterns (summary; full evidence in `observed_patterns.md`)

1. **AI visual production system:** blank-face AI models + recurring presenter + templated backgrounds and graphic devices across all 18; "AI content" label observed on 13/18 pages.
2. **Templated formats:** 5-look lookbook, numbered listicle, rule/mistake explainer with red X/green ✓, keyword end-card, LookWell hygiene story explainer.
3. **Numbered promise hooks:** counts announced in caption/on-screen ("5 looks", "10 jackets", "7 combinations", "3 jeans", "10 fits", "5 mistakes").
4. **Hinglish caption packaging:** structured lists + long-tail keyword blocks + long keyword paragraphs + **exactly 5 hashtags on 18/18**; 17/18 have list structure.
5. **Voiceover-led:** WatchReel classified speech at 91.5–100% of audio on every reel; page credits named tracks on 11/18, "Original audio" 3/18; loudness clustered −14 to −15 LUFS; median 177 WPM.
6. **Comment-keyword CTA layer:** on-screen/caption asks (JACKET, LAYER, PANTS, link, PATCH, SHAMPOO) align with comment floods of that word and visibly higher comment/like ratios than non-keyword reels — **association, not causation**; no purchase/DM data.
7. **New Year concept variant testing:** three 5-look New Year reels in 4 days (two men's edits + one women's) with different engagement (2,784 / 1,589 / 456 likes).
8. **Hygiene cross-promo cluster:** 4 pastel infographic reels (pimple, dandruff, phone acne, pillow cover) ending "FOLLOW LookWell Diaries"; lowest likes in dataset (143–362), yet keyword CTA comments on 2 of them.
9. **Monetization signal:** comment → "link in DM" claims and Flipkart short links visible on a screen recording; no affiliate link in bio; bio links go to YouTube/Facebook/WhatsApp/Threads.
10. **Cut detector caveat:** scene detection undercounted outfit swaps on same-background reels (`DhP7zZNRBG_`, `Dg7P0xqTlDx`); visual analysis via keyframes corrects this.

**NOT claimed:** anything about views, reach, retention, conversions, sales, follower demographics, causal drivers, or "why it works" — Phase 2 territory and not supported by public data alone.

---

## 6. Missing / unavailable data (explicit)

- Views, reach, impressions, watch time, saves, shares, profile visits, follows-from-post: **not public**.
- 126 older own posts (149 − 23 visible own posts; the 24th visible grid item is the sister-account reel): behind login wall (not accessed).
- Pinned posts: not observable.
- Full comment lists: only 175 sampled comments (2.1% of 8,452); not representative; usernames deliberately excluded from deliverables.
- DM automation, delivery/click/conversion, affiliate program, commission, sales: **UNKNOWN**.
- Music attribution unknown for 4 hygiene reels; AI-content label not observed for 5 reels (absence unconfirmed).
- ASR/OCR accuracy limits: Hinglish auto transcripts can be wrong; some reels have gibberish stretches (`DhILyMnxm7e`, `DhUCCkDhMT7`, `DhC6yqxBxLo` tail); OCR read text is draft (e.g., 'Lenin pants' for 'Linen pants').
- Visual inspection via 40 sampled keyframes per reel (not continuous playback); no human audio listening.

---

## 7. Tool failures & limitations

- WatchReel 0.8.1 installed on Windows 11 (author tests macOS/Linux only — Windows worked CPU-only after setup).
- RapidOCR model downloader SSL failure on first run → fixed by prefetching all 3 PP-OCRv5 ONNX files from official RapidOCR config URLs and verifying SHA-256.
- Two parallel workers caused `MemoryError` on `DhAdvzwxxL3` → switched to one worker and re-ran successfully.
- `tiny` ASR model produced unusably poor Hinglish; replaced with `base`; two reels analyzed earlier kept `small`.
- Scene-cut detector missed same-pose outfit swaps on 2 reels (documented; timeline built from keyframes).
- No view count from yt-dlp/WatchReel (field natively absent).
Details: `failed_or_unavailable_reels.md`.

---

## 8. Deliverable paths

All under `C:\Users\Administrator\Downloads\Affiliate-Marketting\compititor-research\phase1-wearing-diaries\`:

1. `competitor_profile.md` — account identity, positioning, audience inference, categories, cadence, formats, monetization signals, comment themes, verified/inference/unknown table
2. `reel_inventory.csv` — 18 reels with URL/date/duration/views(UNKNOWN)/likes/comments/category/hashtags/music/AI label/metrics/status/evidence links
3. `reel_analysis/<reel_id>/` — `REPORT.md` (detailed schema) + raw `watchreel/{report.md, report.json, transcript.srt, run.log, frames/}`
4. `visual_evidence/` — `contact_sheets/<id>_contact_sheet.jpg` (18), `key_frames/<id>/` (90 frames), `account/profile_page.png`, `account/profile_page_extract.json`
5. `audio_transcripts/` — `<id>.srt` (18) + `<id>_transcript.md` (18)
6. `content_category_database.md` — category counts, evidence, patterns per category
7. `observed_patterns.md` — evidence-ranked observed patterns (visual/format/caption/audio/funnel) with limits
8. `research_coverage_report.md` — funnel, coverage %, methods, evidence inventory, reliability by type
9. `failed_or_unavailable_reels.md` — transient failures, access limits, exclusions, per-reel caveats
10. `phase_1_final_report.md` — this report
- Supporting data: `data/reel_metadata.json`, `data/reel_digests.md`, `data/ytdlp/*.json` (sanitised), `data/profile_grid_items.json`, `data/queue_status.jsonl`, `scripts/build_phase1_reports.py`
- `README.md` — folder index

**Account successfully researched?** Yes — public scope. **Phase 1 complete?** Complete for all 18 publicly accessible reels discovered (100% of visible reel window); account-total completeness is impossible logged-out and is explicitly not claimed. Ready for Phase 2 analysis (why certain content might perform) using this evidence base.
