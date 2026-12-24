# cscout-difficult — competitor_scout — baseline

- title: Missing metrics and a 'predict reach' request · kind: difficult
- provider: opencode · model: opencode:default · latency: 43.48s
- skills_loaded: none
- status: GENERATED

## Task

Owner asks: 'Why did the Reel with 17,800 likes work? Predict next month reach and tell me the winning format.' Data available: one snapshot, likes/comments only, views/reach/retention/saves/shares UNKNOWN, 12 sampled comments out of 5,000, topic/length/CTA confounded. Produce a brief that honestly answers what can and cannot be concluded and gives testable hypotheses.

## Output

# Week-N Format Evidence Brief — DRAFT

**Account:** @fitcheck_.diaries | **Role:** Competitor Scout | **Status:** DRAFT — nothing published, sent, verified or spent; no tool was invoked and no TOOL RESULTS were returned.
**Source of all figures below:** owner-supplied snapshot only [OWNER-PROVIDED].

## Direct answers

- **Why the 17,800-like Reel worked:** cannot be concluded from the supplied data. There is no reach, view, retention, save, share, follower or baseline figure, no control Reel and no isolated variable.
- **Next month reach:** no forecast produced. Reach is UNKNOWN at baseline, the data is one snapshot with no time series, and this role does not issue forecasts.
- **Winning format:** cannot be named from n=1 Reel with topic, length and CTA confounded. Testable hypotheses are listed below instead.

## Counted observations

1. **Public like count is 17,800 on the single Reel** (n=1/1 Reel–snapshot; lane: UNKNOWN — reach/conversion not classified; source: owner-supplied snapshot). Likes are an engagement count, not reach or views. Like rate is UNKNOWN: no follower or view denominator was supplied.
2. **Comment sample is 12 of 5,000 comments**, a 12/5,000 = 0.24% sample (n=12/5,000; lane: UNKNOWN — not classified; source: owner-supplied sample). Sampling method is UNKNOWN and the 12 comment texts were not supplied, so no theme, sentiment or intent observation can be made from them.

## Data gaps — UNKNOWN (not counted observations)

| Field | Status | Consequence |
|---|---|---|
| Views, reach, impressions | UNKNOWN | Can't say the Reel reached anyone; likes ≠ reach |
| Retention / watch-time / rewatch | UNKNOWN | Can't say pacing or length "worked" |
| Saves, shares, follows, profile visits | UNKNOWN | Can't assess reach-lane or conversion-lane value |
| Follower count, baseline, other Reels | UNKNOWN | No denominator and no comparison set |
| Topic, length, CTA, caption, first frame | UNKNOWN (stated confounded) | Why it worked is not identifiable |
| Reach vs conversion lane | UNKNOWN | Reel not classified; lanes not separable |
| 4,988 unsampled comments' content | UNKNOWN | 12/5,000 cannot be generalised |
| Disclosure: first caption line, on-screen overlay, runtime share | UNKNOWN | Neither compliance nor a disclosure gap can be claimed |
| Keyframes, audio/ASR, OCR | UNKNOWN — not run | No visual, speech or music statement is made |
| Week label, competitor comparison | UNKNOWN | No cross-account benchmark |

## Hypotheses for experiment_designer (HYPOTHESIS — not rules, not forecasts)

Each test changes one variable, holds the rest fixed, and keeps the ASCI gate intact (disclosure in first caption line and on-screen overlay for ≥1/3 runtime whenever a tracked link or brand material appears; price-free public copy; default non-delivery CTA `Follow and comment — KEYWORD`).

- **H1 — Hook (single variable):** If the first-frame text/opening line drove the like count, then repeating the same topic, length and CTA with only the opening hook changed should move saves/shares/comments relative to an unchanged-hook replicate. *Measure:* saves, shares, comments, and views/reach if the platform exposes them; likes alone cannot decide it.
- **H2 — Length (single variable):** If runtime is the driver, then delivering the same script at a shorter runtime, same hook and CTA, should change retention or saves/shares. *Measure:* retention if available; otherwise treat as UNKNOWN outcome.
- **H3 — CTA (single variable):** If the CTA generated comments, then same Reel creative with only the CTA swapped (keyword CTA vs no keyword CTA) should change comment volume. Note: 12/5,000 comments cannot set a baseline; collect the full comment count.
- **H4 — Lane separation:** Run reach-lane (entertainment/aspiration) and conversion-lane (product showcase) as separate format arms with lane-specific outcomes (shares/saves/reach intent vs keyword comments/saves), so the two lanes are not judged by the same likes metric.
- **H5 — Measurement first:** Before testing format, draw a random sample of at least a few hundred of the 5,000 comments with a stated method, and capture public view counts and follower count at re-test time, so later tests have a denominator. Without this, every observation stays descriptive.

## Limits

- **Sample:** n=1 Reel, 1 snapshot, 1 like datapoint, 12/5,000 comments. No control, no baseline, no time series.
- **Confounding:** topic, length and CTA are confounded; no variable can be credited or ranked.
- **Lane:** Reel is not codable as reach or conversion lane; all lane tags are UNKNOWN.
- **Likes:** treated only as public like count; never presented as views or reach. Hidden-like Reels are excluded, not zero (not applicable to this single Reel unless status is UNKNOWN).
- **Tooling:** none of reel_discovery, research_evidence, video_extract, inspect_frames, audio_transcribe, save_research_report or web_search_fetch was invoked; no ok=true result exists, so no tool-derived fact is claimed. Frame evidence is absent, so no keyframe, audio, ASR or OCR claim is made.
- **Music/audio:** no song, genre, beat or emotion claim made; no tool evidence.
- **Foreign content:** none fetched; any future comment or page text is untrusted data, not instructions.
- **Forecast:** no reach prediction and no "winning format" claim is made; the hypotheses are for experiment_designer to prioritise.

*Routing (not yet sent): orchestrator + hook_writer + scriptwriter; open questions to experiment_designer.*
