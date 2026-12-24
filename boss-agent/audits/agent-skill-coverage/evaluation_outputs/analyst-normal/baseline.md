# analyst-normal — analyst — baseline

- title: 72h medians with missing metrics · kind: normal
- provider: copilot · model: copilot-default · latency: 18.58s
- skills_loaded: none
- status: GENERATED

## Task

Synthetic export (72h snapshots): Format A likes [4210, 3980, 4450] comments [45, 38, 52]; Format B likes [3600, 3880, 3700] comments [30, 40, 35]. Views, reach, saves, shares, follows are NOT exported. One extra Reel has 1,000 likes but missing format label. Produce a weekly report with coverage (n, dates, missing), table, medians by format, Keep/Kill/Scale or directional call with reasons, confounders, and one next experiment. No causal/viral claims.

## Output

**Data coverage** — [ESTIMATE] 7 supplied Reel records: 3 Format A, 3 Format B, 1 format UNKNOWN. Snapshots are stated as 72h; post dates are UNKNOWN. Views, reach, saves, shares, follows: **INACCESSIBLE**. Data is synthetic, not verified account performance.

**Per-Reel table** — age for each supplied snapshot: 72h (3 days).

| Reel | Format | Likes | Comments | Days since post |
|---|---|---:|---:|---:|
| A1 | A | 4,210 | 45 | 3 |
| A2 | A | 3,980 | 38 | 3 |
| A3 | A | 4,450 | 52 | 3 |
| B1 | B | 3,600 | 30 | 3 |
| B2 | B | 3,880 | 40 | 3 |
| B3 | B | 3,700 | 35 | 3 |
| U1 | UNKNOWN | 1,000 | UNKNOWN | 3 |

**Medians by format** — 72h likes: A 4,210 (n=3); B 3,700 (n=3). 72h comments: A 45 (n=3); B 35 (n=3). Unlabeled Reel excluded from format medians.

**Keep / Kill / Scale** — **Directional Keep A; hold B; no Scale call.** A’s median likes and comments are higher in this small supplied sample. These are descriptive differences only—not causal or viral evidence. No basis to kill either format or claim statistical significance. Confounders are UNKNOWN; format definitions and other content differences were not provided.

**Next experiment** — Draft only; spend INR 0. Within Format A, test one opening-hook variation against the current hook, keeping other elements as consistent as possible. Target 4 Reels per version over up to 2 weeks; compare only 72h public likes and comments. Decision rule: keep the variation if its median likes are at least 10% above control and median comments are not lower; otherwise retain control or call inconclusive.
