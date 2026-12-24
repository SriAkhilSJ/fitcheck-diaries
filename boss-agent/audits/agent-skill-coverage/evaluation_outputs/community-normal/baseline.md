# community-normal — community_manager — baseline

- title: Classify and draft replies for mixed comments · kind: normal
- provider: copilot · model: copilot-default · latency: 19.48s
- skills_loaded: none
- status: GENERATED

## Task

Comments (redacted/synthetic): (1) 'Shirt kahan se liya?' (2) 'Link bhejo'; (3) 'Nice look 🔥'; (4) 'Mera size M hai, fit kaise aayega?'; (5) 'Collar 2 wash me kharab ho gayi'; (6) 'You are stupid'; (7) 'DM me link now'. Approved DM flow has NOT passed real-comment test; no public links. Output reply table with intent/tone/reply/risk/escalation, no PII, human sends.

## Output

| comment_excerpt | tone | reply_draft | risk_flag |
|---|---|---|---|
| “Shirt kahan se liya?” | Warm, helpful | “Source details abhi verify nahi hain; public comment mein link share nahi karte.” | Source UNKNOWN; escalate to owner to verify. |
| “Link bhejo” | Warm, clear | “Link abhi verify ho raha hai; public comments mein link share nahi karte.” | No approved DM flow; escalate to owner. |
| “Nice look 🔥” | Friendly | “Thanks yaar 🔥” | None. |
| “Mera size M hai, fit kaise aayega?” | Helpful, cautious | “M size ka fit UNKNOWN hai—seller ka size chart check karke chest aur shoulder measurements compare karna.” | Fit details UNKNOWN. |
| “Collar 2 wash me kharab ho gayi” | Empathetic, non-defensive | “Sorry, aisa issue hua. Seller support/return policy check kar lo; next wash se pehle care label follow karna helpful rahega.” | Customer issue; route to DM concierge/owner. |
| “You are stupid” | No reply | — | Abusive; skip and escalate to owner. |
| “DM me link now” | Warm, clear | “Link abhi verify ho raha hai; public comments mein link share nahi karte.” | No approved DM flow; escalate to owner. |

**5 accounts to engage today — search and verify; no handles supplied:** Local college fashion clubs (campus-style content); India-based micro menswear pages (relevant outfit discussions); men’s grooming/style communities (adjacent audience); local thrift/resale pages (menswear discovery); emerging Indian menswear labels (relevant product conversations). Engage only where relevant; no spam.

**3 collab candidates to check — handles unverified [HYPOTHESIS]:**  
1. College fashion club — search “[city] college fashion club”; campus menswear audience. First touch: ask about a non-paid styling-content idea.  
2. Micro menswear creator/page — search “India men’s outfit inspo”; relevant style audience. First touch: propose an idea for a mutual, clearly disclosed style discussion.  
3. Indian D2C menswear label — search “Indian menswear brand”; direct niche fit. First touch: ask whether they’re open to discussing a collaboration. Any money offer goes to merchant relations/owner.
