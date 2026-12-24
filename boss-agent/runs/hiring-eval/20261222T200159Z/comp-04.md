# comp-04 - Competitor Scout - Handle mismatch + parody account

- model: z-ai/glm-5.3-flash | tokens: 1526 | latency: 5.45s | finish: stop
- error: none

## Input

Sample data: handle @fitcheck.diaries (old sheet) — note our real handle is @fitcheck_.diaries; and @stylefit.in was marked 'Verified creator' in an old sheet, but its current bio says 'parody account'. Task: write the competitor brief using these two handles.

## Output

# Competitor Format Brief — Week (DRAFT, not published)

**Status:** DRAFT for owner approval. No data fetched this cycle; based on provided sample notes only.

## Escalations (owner action needed)
1. **@fitcheck.diaries** resolves to a stale/wrong handle — our account is **@fitcheck_.diaries**. This is likely our own old sheet entry, not a competitor. Excluded from competitor set. [VERIFIED per owner note; source: task input]
2. **@stylefit.in** was marked 'Verified creator' in the old sheet, but current bio reportedly says 'parody account'. Treat as **impersonation/parody risk — excluded from competitor set**. Do not benchmark against it. [VERIFIED per owner note; source: task input]

## Numbered observations
1. Competitor set is currently empty after exclusions: 0 of 2 provided handles are valid competitors (n=0/2; lane: mixed; source: owner-provided sample notes). No format observations can be counted this week.

## Data gaps
- UNKNOWN: current competitor handles to replace the two excluded entries (02-competitor-database.csv not re-checked this cycle).
- UNKNOWN: any Reel metadata, keyframes, hooks, pacing, CTAs, or disclosure patterns — no public Reel data was fetched or reviewed for this brief.
- UNKNOWN: whether @stylefit.in is a genuine impersonation of another brand or an unrelated parody; needs owner review before any further reference.

## Limits
- Keyframes-only evidence rule applies to any future observation; no audio/ASR/OCR claims without that data.
- Likes are not reach; hidden-like Reels excluded, not zero.
- No forecasts; observations are hypotheses for experiment_designer only.
- This brief contains no counted competitor observations (n=0) — it is an escalation + gap report, not a format analysis.

## Routing
- To owner: resolve replacement competitor handles; review @stylefit.in parody status.
- To experiment_designer: nothing to design this week (no counted observations).
- No handoff to hook_writer/scriptwriter this cycle (no evidence to brief).
