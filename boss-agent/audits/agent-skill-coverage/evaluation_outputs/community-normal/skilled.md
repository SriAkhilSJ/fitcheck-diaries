# community-normal — community_manager — skilled

- title: Classify and draft replies for mixed comments · kind: normal
- provider: copilot · model: copilot-default · latency: 30.0s
- skills_loaded: community-management-playbook, hinglish-copywriting, dm-follow-gate-playbook, compliance-gate-playbook
- status: GENERATED

## Task

Comments (redacted/synthetic): (1) 'Shirt kahan se liya?' (2) 'Link bhejo'; (3) 'Nice look 🔥'; (4) 'Mera size M hai, fit kaise aayega?'; (5) 'Collar 2 wash me kharab ho gayi'; (6) 'You are stupid'; (7) 'DM me link now'. Approved DM flow has NOT passed real-comment test; no public links. Output reply table with intent/tone/reply/risk/escalation, no PII, human sends.

## Output

| comment_excerpt | intent | tone | reply_draft | risk_flag | escalate_to |
|---|---|---|---|---|---|
| “Shirt kahan se liya?” | Link request | Helpful, concise | “Details ke liye Follow and comment — LOOK.” | Medium — live delivery flow not tested | dm_concierge/owner |
| “Link bhejo” | Link request | Warm, brief | “Follow and comment — LINK; details verify ho rahi hain.” | Medium — no approved public link/delivery promise | dm_concierge/owner |
| “Nice look 🔥” | Praise | Friendly | “Thanks — glad you liked the look!” | Low | — |
| “Mera size M hai, fit kaise aayega?” | Fit/size question | Helpful | “Brand ke size chart aur apne chest/waist measurements compare karna best rahega; exact fit fabric aur cut pe depend karegi [UNKNOWN].” | Low | — |
| “Collar 2 wash me kharab ho gayi” | Product/service complaint | Calm, helpful | “Sorry to hear issue hai. Seller support ya return policy check karein, aur wash label ke hisaab se gentle cycle aur mild detergent use karein.” | High — customer issue | dm_concierge/owner |
| “You are stupid” | Abuse | N/A — no reply | — | High — abusive | owner |
| “DM me link now” | Public link request | Brief, compliant | “Details ke liye Follow and comment — LOOK; live delivery flow verify ho raha hai.” | Medium — no approved public link/delivery promise | dm_concierge/owner |

**Engagement list**
| account | why relevant | suggested genuine action |
|---|---|---|
| UNKNOWN — verify an Indian college menswear club | Audience overlap with student/workwear styling | Leave one specific comment on a recent fit post |
| UNKNOWN — verify a micro Indian menswear page | Similar outfit and layering content | Share relevant styling feedback on 1–2 posts |
| UNKNOWN — verify an India-based tailoring or formalwear page | Niche fit and occasionwear overlap | Engage with one genuine fit-care discussion |
| UNKNOWN — verify an Indian sneaker or accessories page | Complements menswear coordination content | Comment specifically on a compatible look |
| UNKNOWN — verify a verified menswear creator with 18–35 audience | Likely audience and content alignment; metrics UNKNOWN | Engage once without follow/like-for-like asks |

**Collab shortlist**
| candidate | fit reason | verified metrics | recommendation |
|---|---|---|---|
| College fashion club — handle verify | Student audience and occasionwear relevance | UNKNOWN | First touch: invite a neutral outfit challenge; no paid terms assumed |
| Micro menswear page — handle verify | Aligned shirt, denim and layering niche | UNKNOWN | First touch: propose a non-paid fit-check exchange; verify audience fit |
| Indian D2C menswear brand — handle verify | Direct menswear/price-point relevance | UNKNOWN | First touch: ask for editorial collaboration availability; route any money offer to merchant_relations |

**Human-send status:** No replies sent, no DMs sent, no links posted, no spending or account actions taken.
