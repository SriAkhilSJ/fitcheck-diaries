# analyst-normal — analyst — skilled

- title: 72h medians with missing metrics · kind: normal
- provider: copilot · model: copilot-default · latency: 14.8s
- skills_loaded: experiment-performance-analysis, evidence-backed-research, product-affiliate-verification
- status: GENERATED

## Task

Synthetic export (72h snapshots): Format A likes [4210, 3980, 4450] comments [45, 38, 52]; Format B likes [3600, 3880, 3700] comments [30, 40, 35]. Views, reach, saves, shares, follows are NOT exported. One extra Reel has 1,000 likes but missing format label. Produce a weekly report with coverage (n, dates, missing), table, medians by format, Keep/Kill/Scale or directional call with reasons, confounders, and one next experiment. No causal/viral claims.

## Output

**Data coverage:** 7 synthetic Reel snapshots; all reported at 72h (3 days since post). Dates: UNKNOWN. Format A: n=3; Format B: n=3; format missing: n=1. Views, reach, saves, shares, follows: **INACCESSIBLE**. Source: user-provided synthetic export.

**Per-Reel table** *(likes/comments at 72h)*

| Reel | Format | Days since post | Likes | Comments |
|---|---|---:|---:|---:|
| A1 | A | 3 | 4,210 | 45 |
| A2 | A | 3 | 3,980 | 38 |
| A3 | A | 3 | 4,450 | 52 |
| B1 | B | 3 | 3,600 | 30 |
| B2 | B | 3 | 3,880 | 40 |
| B3 | B | 3 | 3,700 | 35 |
| Unlabelled | UNKNOWN | 3 | 1,000 | UNKNOWN |

**Medians by format (72h):**

| Format | Likes median (n; range) | Comments median (n; range) |
|---|---:|---:|
| A | 4,210 (n=3; 3,980–4,450) | 45 (n=3; 38–52) |
| B | 3,700 (n=3; 3,600–3,880) | 35 (n=3; 30–40) |

**Calls:** **Keep A directionally; do not kill or scale either format yet.** A’s median likes are 13.8% higher and comments 28.6% higher than B’s (n=3 per format); the likes difference is below the 15% small-test heuristic. This is a small, unpaired comparison—not evidence of causality or significance. The unlabelled Reel is excluded from format medians.

**Confounders:** Topic, hook, length, posting slot, audio, and other controls are UNKNOWN; comparability beyond the shared 72h snapshot is UNKNOWN.

**Next experiment:** Test format only, with topic, hook, length, audio, and posting slot held constant; 3 matched pairs per format, measured at 72h. Spend cap: INR 0. Directional decision rule: A must win at least 2/3 pairs on likes, have median likes at least 15% higher, and comments must not be over 20% lower; otherwise inconclusive.
