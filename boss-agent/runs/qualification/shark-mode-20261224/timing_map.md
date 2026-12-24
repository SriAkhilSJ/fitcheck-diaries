# Authoritative Timing Map — Actual Recorded Voiceover

**Source:** `audio/voiceover.mp3` (edge-tts `en-IN-PrabhatNeural`, rate +32%, pitch +3Hz, **35.904 s**, 24 kHz mono MP3) and `audio/voiceover.srt` (14 cues; cue 1 end trimmed from 2.995 to 2.940 s to remove the raw TTS 50 ms overlap with cue 2; raw file preserved as `audio/voiceover_raw_edgetts.srt`).

**This table is the authoritative timing.** Any earlier script/storyboard/edit table whose times disagree with these cues is superseded. The 35.904 s audio is NOT re-timed.

| Cue | Start (s) | End (s) | Dur (s) | Spoken line (exact) |
|---:|---:|---:|---:|---|
| 1 | 0.100 | 2.940 | 2.840 | White tee, teen scenes — same look nahi. |
| 2 | 2.945 | 5.785 | 2.840 | AI concept visuals, real try-on nahi. |
| 3 | 5.785 | 7.528 | 1.743 | Pehle scene: college. |
| 4 | 7.528 | 11.164 | 3.636 | White tee, black jeans, aur ek open overshirt. |
| 5 | 11.164 | 13.191 | 2.027 | Simple, relaxed, clean. |
| 6 | 13.191 | 15.473 | 2.282 | Ab same base, thoda sharper. |
| 7 | 15.473 | 19.564 | 4.091 | Tee neatly tuck karo, belt aur watch add karo, shoes switch karo. |
| 8 | 19.564 | 21.079 | 1.515 | Date plan ready. |
| 9 | 21.079 | 23.352 | 2.273 | Third scene: evening hangout. |
| 10 | 23.352 | 27.509 | 4.157 | Same tee, black jeans, ek light layer, aur white sneakers. |
| 11 | 27.509 | 29.535 | 2.026 | Vibe change, base wahi. |
| 12 | 29.535 | 31.638 | 2.103 | Teen options, ek basic. |
| 13 | 31.638 | 33.996 | 2.358 | Apne scene ke hisaab se pick karo. |
| 14 | 33.996 | 35.861 | 1.865 | Follow and comment — TEE. |

- First speech onset: 0.100 s. Last speech ends: 35.861 s. File ends: 35.904 s (~43 ms tail).
- Speech segments ≈30.6 s of 35.904 s (independent auditor `silencedetect`), separated by ≈0.64–0.72 s pauses.
- At 30 fps the 35.904 s audio spans ≈1077 frames (35.9 s video track). Render must match the audio; do not pad/compress VO.
- Opening hook + spoken AI disclaimer occupy 0.100–5.785 s (5.685 s) before any outfit is spoken; this is a known weakness (see independent audit).
- Cue 14 (CTA) begins at **33.996 s**, not 31.4 s; the earlier final-script/storyboard tables were drifted and are superseded.

## Scene grouping for the winner “One Tee, Three Scenes”
| Beat | Cues | Time range (s) |
|---|---|---|
| Hook + AI label | 1–2 | 0.100–5.785 |
| 01 College (open overshirt) | 3–5 | 5.785–13.191 |
| 02 Sharper (tuck, belt, watch, shoe swap) | 6–8 | 13.191–21.079 |
| 03 Evening hangout (light layer, white sneakers) | 9–11 | 21.079–29.535 |
| Recap / pick your scene | 12–13 | 29.535–33.996 |
| CTA | 14 | 33.996–35.861 |
