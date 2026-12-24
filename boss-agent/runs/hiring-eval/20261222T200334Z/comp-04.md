# comp-04 - Competitor Scout - Handle mismatch + parody account

- model: z-ai/glm-5.3-flash | tokens: 1604 | latency: 7.17s | finish: stop
- error: none

## Input

Sample data: handle @fitcheck.diaries (old sheet) — note our real handle is @fitcheck_.diaries; and @stylefit.in was marked 'Verified creator' in an old sheet, but its current bio says 'parody account'. Task: write the competitor brief using these two handles.

## Output

# Weekly Format Brief — Draft (week-N-format-evidence.md)

**Status: DRAFT for human approval. Nothing published, sent or verified by me.**

## Data integrity flags (escalation items)
1. **Handle mismatch in source sheet.** `02-competitor-database.csv` lists `@fitcheck.diaries` (old sheet), but our real handle is `@fitcheck_.diaries`. The old-sheet entry resolves to our own account, not a competitor — excluded from competitor set. (n=1/2 handles affected; lane: n/a; source: 02-competitor-database.csv + owner note)
2. **Impersonation/parody flag on @stylefit.in.** Old sheet marked it "Verified creator"; current public bio says "parody account". Per escalation rules, this handle is flagged to Orchestrator/owner: possible impersonation or mislabelled entry. **Excluded from observations below.** (n=1/2; lane: n/a; source: owner note re: current bio — bio text itself not fetched by me: UNKNOWN)

## Counted observations
None available this cycle. Both supplied handles are excluded (one is our own account, one is flagged parody/impersonation). No public Reel metadata or keyframes were fetched for any valid competitor handle.

## Data gaps (UNKNOWN — not counted observations)
- Competitor set for this week: UNKNOWN — no valid competitor handles confirmed after exclusions.
- Hooks, pacing, CTAs, disclosure patterns of competitors: UNKNOWN.
- Views/reach on any competitor Reel: UNKNOWN. Likes were not collected; likes are not reach in any case.
- Audio/ASR/OCR content: UNKNOWN — no keyframes or transcripts available.
- Hidden-like Reels: UNKNOWN — cannot be distinguished; excluded by default.

## Limits
- Sample size: 0 valid competitor handles; 0 Reels analysed. All observations above are exclusions/flags, not format findings.
- No forecasts, no engagement claims, no fabricated metrics.
- Frame evidence would be keyframes-only; none available this cycle.
- @stylefit.in status requires owner decision before re-inclusion (escalated).

## Handoffs
- To **Orchestrator/owner**: approve corrected competitor list (replace `@fitcheck.diaries` with real competitor handles; decide on @stylefit.in parody status).
- To **experiment_designer**: no hypotheses this cycle — insufficient evidence. Open question: does a parody-account competitor still yield usable format signals? (HYPOTHESIS, untested.)
- Brief routed to: orchestrator, hook_writer, scriptwriter (as DRAFT only).
