# comp-04 - Competitor Scout - Handle mismatch + parody account

- model: z-ai/glm-5.3-flash | tokens: 1682 | latency: 5.7s | finish: stop
- error: none

## Input

Sample data: handle @fitcheck.diaries (old sheet) — note our real handle is @fitcheck_.diaries; and @stylefit.in was marked 'Verified creator' in an old sheet, but its current bio says 'parody account'. Task: write the competitor brief using these two handles.

## Output

# Week-N Format Evidence Brief (DRAFT — for human approval)

**Scope note:** Only two handles supplied. One is our own handle mismatch; one is flagged as possibly impersonated/parody. No competitor Reel metadata, keyframes, or watchlog rows were provided for this run.

## Handle screening (escalation items)

1. **@fitcheck.diaries is not a competitor — it is our own handle with a typo.** Old sheet entry resolves to @fitcheck_.diaries (our account). Excluded from competitor set. (n=1/2 handles; lane: n/a; source: 02-competitor-database.csv sample + task note)
2. **@stylefit.in bio currently says "parody account" but old sheet marks it "Verified creator."** Handle may resolve to the wrong creator or an impersonation/parody page. Escalated to Orchestrator/owner per role rules. Excluded from counted observations pending owner confirmation. (n=1/2 handles; lane: n/a; source: task note re: current bio; bio contents not independently fetched this run — [VERIFIED] only as reported in task input)

## Counted format observations

None. No public Reel metadata or keyframes were supplied for either handle, so no hooks, pacing, CTA, or disclosure observations can be counted. (n=0 Reels; source: none provided)

## Data gaps (UNKNOWN — not counted observations)

- UNKNOWN: current follower counts, Reel counts, or posting cadence for @stylefit.in.
- UNKNOWN: whether @stylefit.in is a genuine competitor, parody, or impersonation.
- UNKNOWN: any reach-lane vs conversion-lane split for either handle.
- UNKNOWN: disclosure practices (ASCI caption line / on-screen overlay) for any competitor Reel.
- UNKNOWN: whether @fitcheck.diaries exists as a separate third-party account (not checked this run).

## Hypotheses for experiment_designer (not rules)

- H1: If parody/impersonation accounts are common in this niche, first-frame text establishing authenticity ("official page") may affect trust — testable on our own account only.
- H2: UNKNOWN competitor formats mean our first format tests should establish a baseline (e.g., hook style, disclosure placement) rather than imitate unverified patterns.

## Limits

- Sample: 2 handles, 0 Reels with metadata/keyframes. Findings are screening-level only.
- Evidence is keyframes-only where supplied (none supplied); no audio/ASR/OCR claims made.
- Likes/views: no metrics available; nothing presented as reach.
- No private data accessed; public pages only; no fetching performed this run.
- No forecasts. This brief is a DRAFT; nothing published or sent.

**Escalations raised:** (1) @stylefit.in possible impersonation/parody — owner to confirm before inclusion; (2) @fitcheck.diaries handle mismatch in 02-competitor-database.csv — owner to correct sheet.
