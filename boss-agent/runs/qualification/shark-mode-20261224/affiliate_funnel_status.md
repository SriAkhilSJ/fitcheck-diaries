# Affiliate Funnel Status — Shark Mode

**Status:** NOT OPERATIONAL. No publish, no link activation, no DM, no merchant contact. 0 posts; real-comment follow-gate test NOT_RUN; Insights missing; spend INR 0.

## Affiliate Ops
## Affiliate operations audit — “One Tee, Three Scenes” (draft only)

| date | sku | network | campaign | rate | cookie | social_allowed | subid | tracked_url | affiliated (true/false) | status | checked_at | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UNKNOWN | Beyoung black jeans | Cuelinks | Beyoung | UNKNOWN | UNKNOWN | true [VERIFIED in supplied truth] | UNKNOWN | UNKNOWN | true [ledger] | needs_approval | UNKNOWN | Existing ledger says affiliated, but link is not approved/live. No link creation or activation requested or performed. |
| UNKNOWN | Beyoung white polo | Cuelinks | Beyoung | UNKNOWN | UNKNOWN | true [VERIFIED in supplied truth] | UNKNOWN | UNKNOWN | true [ledger] | needs_approval | UNKNOWN | Existing ledger says affiliated, but link is not approved/live. No link creation or activation requested or performed. |
| UNKNOWN | Levi’s white tee | Myntra via Earnly | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | false [pending] | unaffiliated | UNKNOWN | Live Myntra recheck timed out; Earnly links are owner-created manually. Do not automate or use as an earning link. |

**What can be claimed:** The Beyoung ledger entries are marked affiliated=true, and supplied truth identifies the Cuelinks Beyoung campaign as social-allowed. That does **not** establish a ready-to-use link: approval/live status, tracked URLs, sub-IDs, rate, cookie window, and checked-at time are missing or unverified. Levi’s is pending/false; do not call it affiliated or earning. The creative winner is an internal judgment, not a performance result. No link, click, order, revenue, or audience-performance result is evidenced.

**What cannot be claimed:** No product is approved for link use or live promotion. Do not claim Levi’s affiliate readiness, commissions, conversions, or that any link is earning. Do not publish prices or unverified product details. The selected products’ prior truth does not resolve current availability or a live product-to-visual match. The white tee’s affiliate status remains pending; Beyoung items are not approved/live. Generic styling props and AI concept visuals must not be presented as exact product matches, a real try-on, or personal use.

**Blockers:** Owner approval for link use is outstanding. Beyoung tracked URLs, valid `ig_dNN_<bio|dm|comment>` sub-IDs, rate/cookie freshness, and link-level live verification are absent. Levi’s verification is blocked by the timed-out recheck and its pending/false status. No account posts or Insights are available; clicks, orders, and revenue are unobserved. The comment follow-gate test is NOT_RUN, so keep the CTA non-delivery: **“Follow and comment — TEE.”** The final Reel is not approved for publication; the requested face-visible lead conflicts with the faceless-channel rule, and no compliant character asset exists.

**Owner decisions to operationalize the funnel:** Decide whether to approve the Beyoung links for use after their exact tracked URLs, attribution sub-IDs, current rate/cookie, and live status are verified; decide whether Levi’s should remain paused or be reconsidered after a successful recheck. Resolve the character direction within the faceless rule, then approve the actual script, visual match/AI labels, caption disclosure, and edit. Separately authorize the real-comment follow-gate test before any delivery promise. Establish Insights and link/order tracking before evaluating performance. No external action or activation has occurred.

## DM Concierge

### Public posture

**Draft only; no post or DM has been sent.** Use the non-delivery CTA exactly: **“Follow and comment — TEE.”** Do not promise a DM, link, product details, or delivery timing. The real-comment follow-gate test is **NOT_RUN**; there are 0 posts, and no link is approved/live. Levi’s is affiliated=false/pending. Beyoung’s ledger status is affiliated=true, but it is not approved for use. Neither is currently sendable as a TEE link.

### Follow-gate state table

| event | next_state | message_stage | button | condition | link_status | expected_action | log_event |
|---|---|---|---|---|---|---|---|
| TEE comment | awaiting_done | One private reply | One `DONE` | Valid, unique comment; not opted out | No link | Draft one reply only; do not include a link | comment_received; reply_attempt/result |
| DONE postback | follow_check | None | None | Valid, unique postback; prior eligible comment | Not checked yet | Check `is_user_follow_business` | done_received; follow_check |
| Follow=true | eligible_but_held | Post-follow message only after approvals | None | Follow confirmed **and** owner-approved flow/link; link must be affiliated=true | Current TEE links not approved/live | Hold; send only after all gates pass | follow_true; link_held or links_sent |
| Follow=false | blocked_not_following | None | None | Follow confirmed false | Not applicable | Silent; do not prompt again | blocked_not_following |
| Follow=unknown/error | blocked_not_following | None | None | Status unavailable or error | Not applicable | Fail closed; silent, no aggressive retry | blocked_not_following; follow_check_failed |
| STOP or DELETE | opt_out | None | None | Valid opt-out event | Not applicable | Silence after opt-out; suppress future sends | opt_out |
| START | opted_in | None | None | Valid opt-in; does not bypass other gates | Not applicable | Restore eligible state; normal gates still apply | opt_in |
| Ordinary DM | ignored | None | None | No eligible comment/postback flow | Not applicable | Ignore; no reply | ordinary_dm_ignored |
| Duplicate event | unchanged | None | None | Event ID already processed | Not applicable | No second reply or action | duplicate_suppressed |
| Bad signature | rejected | None | None | Signature invalid/missing | Not applicable | Reject; no processing or send | signature_rejected |

### Draft support JSON

```json
{
  "scenario": "TEE keyword comment; follow-gated flow, draft only",
  "trigger": "A valid, unique comment containing TEE",
  "first_reply_text": "Thanks! Tap DONE to continue.",
  "button_label": "DONE",
  "follow_true_message": "HOLD — populate only with an owner-approved message and affiliated=true, owner-approved link. Do not send while approval/link gates are unmet.",
  "follow_false_action": "silent",
  "opt_out_rule": "STOP or DELETE opts out immediately; remain silent afterward. START opts in but does not bypass dedupe, follow, link, or approval gates.",
  "link_status": "No approved/live TEE link. Levi's affiliated=false/pending; Beyoung affiliated=true in ledger but not approved.",
  "blockers": [
    "Real-comment follow-gate test NOT_RUN",
    "No owner-approved/live link",
    "Levi's is not affiliated; Beyoung is not approved for use",
    "No post/publication approval"
  ],
  "approval_needed": "Owner approval of flow/message and eligible link before any delivery; real-comment test must pass before public delivery wording."
}
```

### Required tests before delivery wording

Run a real comment through the **deployed Supabase webhook as the only automatic sender**, after owner approval of the test configuration. Verify exactly one private reply with exactly one DONE button and no link; DONE invokes the follow check; a true result sends nothing unless an approved affiliated=true link and message are available. Confirm false and unknown/error stay silent and log `blocked_not_following`. Test duplicate comment/postback suppression, STOP and DELETE suppression, START without gate bypass, ordinary DM ignored, and bad-signature rejection. Preserve evidence of outcomes without unnecessary PII or secrets. Do not claim PASS until the real-comment test actually passes and its evidence is reviewed. Public delivery wording additionally requires owner approval; until then, keep the CTA non-delivery.

## Merchant Relations

## Internal partner readiness note

**Decision: no partner is ready to feature as an approved earning-link partner.** “One Tee, Three Scenes” is an internal creative winner, not a measured audience result. Its core product is a white tee; Beyoung’s black jeans can support the outfit as a styling item, but its white polo is not the same garment and would change the concept. Levi’s white tee is the closest product match, but its Earnly status is pending/`affiliated=false`, social permission is unknown, and the supplied Myntra recheck timed out. Do not call it an earning link or use it as one.

**Beyoung — conditional fit.** The supplied ledger says the Cuelinks campaign is open, social allowed, and `affiliated=true`; these facts do not mean the link is approved or live. Rates and cookie window are `UNKNOWN`. Black jeans fit the described look, but product availability and other current details need rechecking before any product-specific claim. The white polo’s prior truth is poly pique with 7-day returns; treat that as stale unless reverified. Business case is plausible only if the owner wants a relevant styling partner and confirms the terms; there is no supplied audience-performance evidence to support a reach or sales pitch.

**Levi’s/Myntra — hold.** Better match to the white-tee premise, weaker operational readiness: no verified earning link, no social permission, and no current page recheck. Recheck the product and obtain explicit network/link status and program terms before outreach that implies tracking or partnership.

**Close before production or commitment:** recheck live product facts and availability; confirm campaign social permission, commission rate, cookie window, and approved tracking/link status in writing; define and approve scope and rate. The account has 0 posts and Insights are missing in the supplied context, so offer no audience metrics or performance guarantees. Separately, final production remains blocked: the requested face-visible character conflicts with the faceless-channel rule, and no compliant character asset exists. Any tracked link or brand material requires ASCI disclosure in caption line one and on-screen for at least one-third of runtime. Human approval is required before any outreach; no contact or send is authorized here.

## Optional owner-approval-only outreach draft — Beyoung

**Brand:** Beyoung  
**Contact:** UNKNOWN  
**Channel:** UNKNOWN  
**Subject:** Styling partnership enquiry — black jeans  
**Body:** Hi Beyoung team, we’re exploring a faceless Indian menswear styling concept built around one tee styled across three scenes. Beyoung black jeans could be a supporting styling piece, subject to current product verification and campaign approval. Could you confirm the current Cuelinks commission rate, cookie window, Instagram social-publishing permission, and any creative or link requirements? We would share the proposed scope for approval before anything is produced or published.  
**Offer:** Affiliate commission only, subject to confirmed program terms [owner to confirm]  
**Deliverables:** 1 Reel + 1 Story [owner to confirm; scope and faceless execution subject to approval]  
**Rate:** Affiliate commission only; rate UNKNOWN pending written confirmation [owner to confirm]  
**Follow-up dates:** Day 3; Day 7 after owner-approved send

## Deal tracker row

| Brand | Product | Readiness | Contact/channel | Proposed offer / deliverables / rate | Follow-up |
|---|---|---|---|---|---|
| Beyoung | Black jeans; white polo not selected | Conditional; campaign/link approval, rate, cookie, and fresh product checks needed | UNKNOWN / UNKNOWN | Affiliate commission only; 1 Reel + 1 Story; terms and scope [owner to confirm] | Day 3, Day 7 after owner-approved send |
| Levi’s / Myntra | White tee | Hold; `affiliated=false`, social permission UNKNOWN, recheck timed out | UNKNOWN / UNKNOWN | No send-ready offer; proposed affiliate-only discussion, scope and rate [owner to confirm] | Not scheduled |

## Community Manager

### TEE reply drafts

| comment_excerpt | tone | reply_draft | risk_flag |
|---|---|---|---|
| “TEE” | Warm | “TEE noted—thanks for joining the fit check!” | Low; no delivery promise |
| “College ke liye kaunsa scene?” | Helpful | “College scene mein open overshirt ek easy layer hai; apne comfort ke hisaab se style karo.” | Low; styling suggestion, not product claim |
| “Size/fit kaisa hai?” | Honest | “Yeh AI concept hai, real try-on nahi—fit confirm karne ke liye seller ki size chart check karo.” | Low; no personal-use claim |
| “Link?” | Neutral | “Link details abhi verify nahi hain; comment mein link share nahi karenge.” | Escalate to owner; no DM/link promise |
| “Nice looks!” | Appreciative | “Thank you! Teen scenes mein tumhara favourite kaunsa hai?” | Low |
| “Quality kharab hogi / tear ho jayegi” | Calm | “Agar product mein issue aaye, seller support aur return policy check karo. Care tip: wash label follow karke wash karo.” | Don’t argue; route specific complaint to dm_concierge/owner |
| “Order nahi aaya / refund?” | Empathetic | “Sorry, yeh frustrating hai. Order help ke liye seller support se contact karo; hum yahan order status confirm nahi kar sakte.” | Escalate to dm_concierge/owner; promise no outcome |
| Abusive, communal, sexual, threat, or trolling comment | No reply | **No draft; skip and flag for owner review.** | Escalate abuse/threat/legal or PR risk to owner; don’t engage |
| Spam, follow-for-follow, unrelated promo | No reply | **No draft; ignore.** | Spam; no escalation unless threatening |
| Ordinary chat: “Aaj kaunsa scene?” | Friendly | “Aaj ka mood kya hai—college, date, ya evening hangout?” | Low |

**Trust and launch approach:** Account status in the brief: 0 posts; real-comment follow-gate test NOT_RUN. Start by publishing only after the actual Reel, caption, labels, and disclosures pass review. The concept uses AI visuals, so label them clearly as “AI concept” on-screen for at least one-third of runtime and disclose AI use in the caption; don’t imply a real try-on. Use the non-delivery CTA **“Follow and comment — TEE.”** Human reviews and sends every reply. Keep a simple internal log of comment category, draft, escalation, and human action—no usernames or unnecessary personal data. Reply consistently and helpfully; don’t claim the keyword triggers a DM or delivery. If people ask for a link, say it’s being verified and escalate; current link/flow approval is UNKNOWN.

**Do not:** mass-comment, use fake accounts or planted praise, buy engagement, use engagement bait, spam competitor posts, post public links, or promise DMs, prices, stock, or product details. Don’t argue with criticism or reply to abuse.

**Engage today—targets, not verified handles:** [HYPOTHESIS] Find five public accounts with genuine niche fit; verify handles and recent activity before any interaction. 1) College fashion club: respond to a relevant styling discussion. 2) Men’s outfit-inspiration page: leave one specific, non-promotional observation. 3) Local campus creator: engage with a relevant outfit post. 4) Men’s grooming/style educator: add a useful, on-topic comment. 5) Small menswear community page: join a relevant conversation. No copy-paste comments or follow-for-follow.

**Collab shortlist—verify handles; no metrics supplied:** 1) College fashion club — campus styling relevance; first touch: ask about a voluntary styling-content idea, no deliverables promised. 2) Micro menswear page — audience/niche fit to verify; first touch: propose exploring a fit-check collaboration. 3) D2C menswear brand — category relevance; first touch: ask about its creator-collab process. Treat all as prospects, not existing relationships. Any paid offer routes to merchant_relations/owner before response or commitment.
