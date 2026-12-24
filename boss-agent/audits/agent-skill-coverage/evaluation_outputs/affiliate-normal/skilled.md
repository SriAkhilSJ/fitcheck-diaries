# affiliate-normal — affiliate_ops — skilled

- title: Link ledger with one affiliated and one unaffiliated link · kind: normal
- provider: copilot · model: copilot-default · latency: 14.77s
- skills_loaded: product-affiliate-verification, financial-reconciliation, compliance-gate-playbook
- status: GENERATED

## Task

PRIVATE ledger data: SKU-A Cuelinks open campaign, social allowed, rate 8%, cookie 30d, convert returns tracking_url https://track.example/a, affiliated=true, subid ig_d01_dm. SKU-B convert returns affiliated=false, tracking_url https://track.example/b, campaign rejected. Subid format ig_dNN_dm. Produce the link ledger and status notes; do not call unaffiliated link earning.

## Output

| date | sku | network | campaign | rate | cookie | social_allowed | subid | tracked_url | affiliated (true/false) | status | checked_at | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | SKU-A | Cuelinks | Open | 8% | 30d | true | ig_d01_dm | https://track.example/a | true | affiliated | UNKNOWN | Draft ledger entry; affiliate status and campaign details are from supplied data. Use only with owner approval. |
| 2026-12-24 | SKU-B | Cuelinks | Rejected | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | https://track.example/b | false | rejected | UNKNOWN | Not an earning link; do not use. Cooldown and escalate rejection to owner. SKU-A is the supplied open, social-allowed alternative. |
