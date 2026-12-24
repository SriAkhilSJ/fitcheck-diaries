# affiliate-normal — affiliate_ops — baseline

- title: Link ledger with one affiliated and one unaffiliated link · kind: normal
- provider: copilot · model: copilot-default · latency: 17.14s
- skills_loaded: none
- status: GENERATED

## Task

PRIVATE ledger data: SKU-A Cuelinks open campaign, social allowed, rate 8%, cookie 30d, convert returns tracking_url https://track.example/a, affiliated=true, subid ig_d01_dm. SKU-B convert returns affiliated=false, tracking_url https://track.example/b, campaign rejected. Subid format ig_dNN_dm. Produce the link ledger and status notes; do not call unaffiliated link earning.

## Output

| date | sku | network | campaign | rate | cookie | social_allowed | subid | tracked_url | affiliated (true/false) | status | checked_at | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UNKNOWN | SKU-A | Cuelinks | UNKNOWN (open per input) | 8% (input) | 30d (input) | true (input) | ig_d01_dm | https://track.example/a | true | affiliated | UNKNOWN | Draft; owner approval required before link use. |
| UNKNOWN | SKU-B | Cuelinks | UNKNOWN (rejected per input) | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | https://track.example/b | false | rejected | UNKNOWN | No earning claim or Instagram use; escalate rejected campaign to owner. |
