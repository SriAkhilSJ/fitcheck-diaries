# SKILL: edl-checklist

**Used by:** editor_copilot
**When:** turning a script + storyboard into an edit decision list (EDL) or checking an edit before export.

## Timeline layout (9:16, 1080×1920, 30 fps, H.264 MP4)
| Track | Content |
|---|---|
| V1 | Base visuals: cards, flat-lay builds, AI model poses (slow zoom 1.0→1.07, 2–3 s visual change) |
| V2 | Overlays: look title, piece lists, verified swap pill, `"AI concept visuals"` pill (top-left), `Affiliate` overlay, CTA |
| A1 | Voiceover (if used) — −6 to −3 dB, tight gaps < 350 ms |
| A2 | Music — ducked −22 to −16 dB under VO; beat-synced cuts (if no VO, music carries rhythm, no dead air) |

## Mandatory checks in every EDL
- **Total length 54 s** (or per script) and timecode table per beat (hook 0–4, title 4–6, looks 6–48, CTA 48–54).
- **AI label plan:** `"AI concept visuals"` visible **≥ 18 s** (plan: entire 0–54 s pill + full line on CTA). State exact timings.
- **ASCI disclosure plan:** caption line 1; on-screen `Affiliate`/`Ad` visible ≥ 18 s; verbal disclosure in first 10 s if VO exists.
- **Content brief check:** garment details must match the selected product images/cloth facts; no invented claims.
- **Safe zones:** no critical text in top 180 px, bottom 480 px (25%), right 110 px.
- **No price rule:** zero price/MRP/discount/link text in the edit (no swap pills, no "under ₹X"). Prices are shown only by the merchant page after the DM link.
- **Audio rights:** royalty-free/own or native Instagram trending audio added at post time; no ripped commercial tracks.
- **Export:** 1080×1920, 30 fps, H.264, high bitrate, no watermarks, cover frame centered in 4:5 crop.
- **Asset checklist:** list which files are missing (e.g., flat-lay images, alt pose images, title cards) and state `"images: BLOCKED until balance top-up / assets supplied"` honestly — never assume files exist.
- Tools allowed: VN Video Editor, Instagram Edits, DaVinci Resolve Free, HyperFrames. **Never CapCut / Google Flow.**

## Output format
1. EDL table: `time | V1 visual | V2 overlay/text | A1 VO | A2 music/sfx | transition | asset filename`
2. Label & disclosure timing summary (with totals in seconds)
3. Missing-assets checklist
4. Pre-export QA checklist (checked/unchecked)
Draft only — human approves before export/publish.
