# Stage 2 Edit Timeline / EDL - 1 WHITE TEE. 5 WINTER MOODS. (Iteration 3: bright Gen Z, neck-down faceless)

**Status:** DRAFT FOR OWNER REVIEW — actual rendered `final_reel.mp4` (30.0s, 1080×1920, H.264 + AAC music-only) and `silent_preview.mp4` (30.0s, no audio). Not published; owner audio/publish gates remain.
**Tools:** local Python/Pillow frame renderer + ffmpeg/libx264/AAC; no paid/cloud editor. Allowed editor tools named in script (VN, Instagram Edits, DaVinci Resolve Free, HyperFrames).

## 1. EDL

| Time | V1 visual asset | V2 overlay/text | Audio | Transition | Notes |
|---|---|---|---|---|---|
| 0:00–0:02.8 | `assets/look-05-hero.jpg` | `1 WHITE TEE` / `5 WINTER MOODS` / category subline / small editorial note | Music fade-in 0.7s | Hard first frame; slow push-in 1.00→1.02 | First frame is full outfit, head-to-toe; no black |
| 0:02.8–0:05.2 | `assets/look-01-hero.jpg` | `01 / 05` · `COLLEGE` · pieces | Music | Hard cut | Full look 1 |
| 0:05.2–0:07.0 | `assets/look-01-detail.jpg` | `01 / COLLEGE · DETAIL` · `LAYER + WHITE TEE` · subline | Music | Hard cut | Detail 1 |
| 0:07.0–0:09.4 | `assets/look-02-hero.jpg` | `02 / 05` · `EVENING` · pieces | Music | Hard cut | Full look 2 |
| 0:09.4–0:11.2 | `assets/look-02-detail.jpg` | `02 / EVENING · DETAIL` · `BLACK LAYER + JEANS` · subline | Music | Hard cut | Detail 2 |
| 0:11.2–0:13.6 | `assets/look-03-hero.jpg` | `03 / 05` · `SMART CASUAL` · pieces | Music | Hard cut | Full look 3 |
| 0:13.6–0:15.4 | `assets/look-03-detail.jpg` | `03 / SMART CASUAL · DETAIL` · `OLIVE + CHINO` · subline | Music | Hard cut | Detail 3 |
| 0:15.4–0:17.8 | `assets/look-04-hero.jpg` | `04 / 05` · `COZY` · pieces | Music | Hard cut | Full look 4 |
| 0:17.8–0:19.6 | `assets/look-04-detail.jpg` | `04 / COZY · DETAIL` · `GREY LAYER + COLLAR` · subline | Music | Hard cut | Detail 4 |
| 0:19.6–0:22.0 | `assets/look-05-hero.jpg` | `05 / 05` · `STATEMENT` · pieces | Music | Hard cut | Full look 5 |
| 0:22.0–0:23.8 | `assets/look-05-detail.jpg` | `05 / STATEMENT · DETAIL` · `CAMEL + LONG COAT` · subline | Music | Hard cut | Detail 5 |
| 0:23.8–0:25.0 | `look-01..05-hero.jpg` (5×0.24s) | small `01`–`05` number chip | Music | Hard cuts | Recap flashes |
| 0:25.0–0:30.0 | `assets/flatlay.jpg` + animated 5-look thumbnails | `5 LOOKS · 1 WHITE TEE` · `WHICH ONE IS YOUR VIBE?` · `Follow and comment — TEE` · `FITCHECK DIARIES` | Music fades 28.8–30.0s | Hard cut; hold; no fade-to-black | Single non-delivery CTA; lighter overlay; moving thumbnails |

## 2. Overlay / label timing

- `AI CONCEPT VISUALS — NOT A REAL TRY-ON` (top-left) + `Affiliate` (top-right): **0:00–0:30 = 30.0s** (minimum 1/3 = 10.0s), 28px pills.
- Caption line 1: `Disclosure: Affiliate links may earn a commission.`
- Caption line 2: `AI concept visuals — not a real photo/try-on.`
- Safe zones: labels y≈178–232; lower-third text y≈1186–1400; no critical text in right 110px; bottom 25% (y>1440) left clear.
- Single CTA phrase `Follow and comment — TEE` in CTA card only (`Follow and comment` / `— TEE`); no extra ask.

## 3. Audio

- Licensed music-only bed: “Lofi Chill - Commercial Fashion Vlog” by FASSounds, Pixabay Content License (`audio/AUDIO_LICENSE.txt`); fade in 0.7s / out 1.2s; no TTS (prior owner-rejected TTS not reused). Optional VO script not recorded.
- Final audio measured: mean ≈ −15.5 dB, max ≈ −2.0 dB; AAC ~192–200 kb/s. No clipping.

## 4. Crop / colour / export

- 1080×1920, 9:16, 30fps, H.264 High, yuv420p, CRF 18, +faststart; AAC 192k.
- Warm cream studio, ink/saffron overlays; no colour-distorting filters; hard cuts (no crossfades, no double exposure/ghosted text).
- Cover frame: 1.4s hook frame (camel coat + `1 WHITE TEE / 5 WINTER MOODS`); safe for 4:5 center crop.

## 5. Actual verification

| File | Probe |
|---|---|
| `final_reel.mp4` | 1080×1920, H.264, 30/1 fps, **900 frames**, **30.000s**, AAC audio, ~12.3MB, ~3.3 Mbps |
| `silent_preview.mp4` | 1080×1920, H.264, 30/1 fps, 900 frames, **30.000s**, no audio, ~11.6MB |
| `subtitles.srt` | 13 UTF-8 cues, 00:00:00,000 → 00:00:30,000 |
| blackdetect | no black spans |
| package validation | `creative_pipeline.validate_creative_package` PASS (updated error `[]`) |

## 6. QA checklist

- [x] No black frames; first frame is full outfit.
- [x] 30.0s, 1080×1920, 30fps, H.264; AAC audio in final; silent preview separate.
- [x] 17 shots: 10 look beats + 5 recap flashes + hook + CTA; hard cuts; no text ghosting; bright Gen Z grade; neck-down faceless crops.
- [x] Full-body hero framing head-to-toe; detail crops for texture; no material/brand assertions for generic garments.
- [x] Persistent labels full 30s; disclosures; no price/currency/link/delivery text.
- [x] Single non-delivery CTA; no extra ask.
- [x] SRT valid UTF-8 with real line breaks.
- [x] No face/real-photo/try-on claim; no brand logos; original/owned AI concept visuals + licensed music.
- [ ] Owner approval for audio/export + `external_publish` — PENDING.
