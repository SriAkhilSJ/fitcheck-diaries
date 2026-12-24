# Affiliate Funnel — 3 BASICS → 5 LOOKS

**Date:** 2026-12-24 (UTC)
**Status:** DRAFT / planning only — no publish, comment, DM, link creation/activation, merchant contact, account change or spend. Public CTA is non-delivery.
**Inputs:** existing `runs/products/links.json` ledger; `verified_product_catalog.csv`; Affiliate Ops, DM Concierge, Community Manager and Merchant Relations agent outputs.

---

## 1. Public funnel decision (today)

- **Public CTA:** `Follow and comment — TEE` — one ask, non-delivery.
- **No public link** in caption, bio, comment, title card, overlay or visual.
- **No delivery promise** (“link in DM”, “link sent”, “details in DM”) because the real-comment follow-gate test has **not passed**. The deployed Supabase webhook and signed synthetic test are not real-comment evidence.
- **Disclosure:** caption line 1 `Disclosure: Affiliate links may earn a commission.`; on-screen `Affiliate` 0:00–0:54; VO first 10s states the affiliate disclosure. Price-free public copy.
- **Concept visuals:** public caption says `Concept visuals — not a real photo/try-on.`; on-screen label runs 0:00–0:54. Visuals are programmatic illustrations, not AI-generated.
- **Account status:** @fitcheck_.diaries has 0 posts; no live comments exist yet.

---

## 2. Link ledger (read-only; no link created, changed or activated)

| sku_id | network / campaign | social-media permission (as verified) | existing tracked URL present? | subid | affiliated | status | blocker |
|---|---|---|---|---|---|---|---|
| `levis_white_tee` | Earnly / Myntra — Levi's white tee | UNKNOWN; owner/network confirmation pending | yes, tracking pending | `fc_reel_v02_tee` | **false** | **BLOCKED / UNTRACKED_PENDING** | Pending Earnly tracking; no `affiliated=true`; owner link-use approval required |
| `beyoung_black_jeans` | Cuelinks / Beyoung | true — social allowed | yes | `fc_reel_v02_jeans` | **true** | READY for approved use only (not live) | Owner link-use approval + passed real-comment follow-gate test required |
| `beyoung_white_polo` | Cuelinks / Beyoung | true — social allowed | yes | `fc_reel_v02_polo` | **true** | READY for approved use only (not live) | Owner link-use approval + passed real-comment follow-gate test required |

**What can/cannot be claimed:** only Beyoung jeans and polo have `affiliated=true` in the existing ledger with social permission recorded. Neither is approved or live for this Reel. The Levi's link must not be called earning or tracked. Commission rates, cookie windows, payout timing, clicks, orders and earnings are UNKNOWN; no earnings forecast is made. No URL shorteners/cloaking/paid ads on Earnly links. No link was created or converted in this run (`cuelinks_convert_link` was not called).

**Placement plan if owner later approves:** preserve existing subids (`fc_reel_v02_jeans`, `fc_reel_v02_polo`, `fc_reel_v02_tee` only after Levi's tracking is fixed). Any future subid migration must follow the policy convention; no new subid is created now. Link surfaces stay inactive until owner approval and a passed real-comment follow-gate test.

---

## 3. DM follow-gate plan (draft only; no DM sent)

### 3.1 Current posture

The public CTA is non-delivery. The real-comment end-to-end follow-gate test has **not passed**; the account has 0 posts. Do not put links in public captions/comments and do not claim automation or link delivery is live. No webhook, message config or automatic-sender change is made by this plan. The deployed Supabase webhook remains the only automatic sender; no second sender, bulk send or legacy `GET_LINK` path is authorized.

### 3.2 State table

| event | next_state | message_stage | button | condition | link_status | expected_action | log_event |
|---|---|---|---|---|---|---|---|
| Comment `TEE` / matching approved keyword comment | `comment_received` → `private_reply_sent` | One private reply; no link or price | One `DONE` button | Valid, eligible comment; dedupe passes | No link at this stage | Send only the single approved private reply | `comment_reply_sent` |
| `DONE` postback | `follow_check_pending` | No extra message before check | None | Valid postback; not already processed | No link at this stage | Call `is_user_follow_business` | `done_postback_received` |
| Follow check returns true | `links_sent` only after all owner gates | Approved links message | None | Follow=true **and** owner link-use approval plus real-comment test PASS | Beyoung jeans/polo: `affiliated=true`, social allowed, `READY for approved use`, **not yet approved for this Reel**; Levi's excluded (`affiliated=false`) | Send only links approved for this Reel after gates pass; otherwise hold | `follow_check_true` / `links_sent` only if sent |
| Follow check false or unknown (including API error) | `blocked_not_following` | Silent | None | Follow=false/unknown or check failure | No link | Stay silent; do not nag or retry aggressively | `blocked_not_following` |
| Ordinary DM without prior comment | `ignored` | None | None | No qualifying prior comment | No link | Ignore; no reply or links | `ordinary_dm_ignored` |
| `STOP` or `DELETE` | `opt_out` | Silence immediately and afterward | None | Opt-out received | No link | Suppress future sends; record opt-out | `opt_out` |
| `START` | `opt_in` | None | None | Explicit opt-in; dedupe passes | No link | Record opt-in; do not initiate an unsolicited message | `opt_in` |
| Duplicate event | Existing state unchanged | None | None | Event ID already processed | No link | Suppress duplicate action | `duplicate_event` |
| Bad/unverifiable signature | `rejected` | None | None | Signature invalid or missing | No link | Fail closed; no processing/send | `bad_signature_rejected` |

### 3.3 Draft support JSON (owner review; not send-ready)

```json
{
  "scenario": "Owner-review draft for the Reel keyword TEE; no message is authorized for sending.",
  "trigger": "A valid, deduplicated comment matching the approved TEE keyword.",
  "first_reply_text": "Aage badhne ke liye DONE dabao.",
  "button_label": "DONE",
  "follow_true_message": "Draft only; do not send until owner link-use approval and a real-comment follow-gate test PASS. Beyoung black jeans: affiliated=true, social allowed, ledger status READY for approved use. Beyoung white polo: affiliated=true, social allowed, ledger status READY for approved use. Neither is yet approved for this Reel. Levi's white tee is excluded: affiliated=false, tracking pending, BLOCKED; do not call it earning or send it as approved.",
  "follow_false_action": "silent",
  "opt_out_rule": "STOP or DELETE opts out immediately; remain silent afterward. START records opt-in but does not trigger an unsolicited message.",
  "link_status": "No link is send-authorized for this Reel. Beyoung black jeans and white polo are affiliated=true with social permission and ledger status READY for approved use, but still require owner approval and a passed real-comment test. Levi's white tee is affiliated=false, tracking pending, BLOCKED, and excluded.",
  "blockers": [
    "No real-comment end-to-end follow-gate test has passed.",
    "Owner approval for use of any link in this Reel is pending.",
    "Levi's white tee has pending Earnly tracking, affiliated=false, and UNKNOWN social permission."
  ],
  "approval_needed": "Owner approval of the link-use scope and any message/config change; real-comment follow-gate test PASS before any delivery wording or link use."
}
```

### 3.4 Test plan — live status: **NOT_RUN**

| Case | Expected result | Status |
|---|---|---|
| Follow true after `DONE` | Follow check called; send links only if owner link-use approval and real-comment test PASS recorded; otherwise hold | NOT_RUN |
| Follow false | Stay silent; log `blocked_not_following`; no link | NOT_RUN |
| Follow unknown / API error | Fail closed as unknown; silent; log `blocked_not_following`; no link | NOT_RUN |
| Duplicate comment/postback | Deduplicate; no second reply/check/send | NOT_RUN |
| `STOP` / `DELETE` | Opt out immediately; silence afterward; log `opt_out` | NOT_RUN |
| `START` | Record opt-in; no unsolicited message | NOT_RUN |
| Ordinary DM without prior comment | Ignore; no reply/link | NOT_RUN |
| Bad signature | Reject and fail closed | NOT_RUN |

**No DM was sent.** No real-comment PASS is claimed.

---

## 4. Comment-keyword and community response (drafts only; human sends)

### 4.1 Keyword strategy

Current account has 0 posts and no real comments; all examples below are illustrative. Treat `TEE` as a case-insensitive keyword echo (ignore surrounding punctuation), not a request for a link. If a comment also asks about an outfit, classify the actual styling/fit question; if it asks where to buy, classify it as a link request. The keyword measures a **public response signal only** — not sales intent, follow status, link click, conversion or product demand. No performance counts exist to report.

This CTA is non-delivery. There is no active link or approved live DM flow for this Reel. Until owner approval and a real-comment follow-gate test are complete, never promise a DM, link, product details or delivery. If the flow later becomes live, use only its owner-approved follow-gate path; never post a link publicly.

### 4.2 Intent taxonomy and reply drafts (illustrative, redacted, no real usernames)

| comment_excerpt | intent | tone | reply_draft | risk_flag | escalate_to |
|---|---|---|---|---|---|
| “TEE” | Keyword echo; response signal only | Warm, brief | “Thanks for commenting TEE! Appreciate the style interest.” | Low; not buyer intent | None |
| “Tee ko jeans ke saath kaise style karun?” | Styling question | Helpful, casual | “Clean look ke liye tee ko regular-fit jeans ke saath pair karo; shoulder seam apne shoulder edge par check karna.” | Low; general styling tip | None |
| “Is tee ka link?” | Link request | Neutral, transparent | “Link abhi verify ho raha hai; abhi link ya details bhejne ka promise nahi. Flow live hua toh sirf owner-approved path use hoga.” | Medium; no live link/flow | Owner |
| “Nice fit idea!” | Praise | Appreciative | “Thanks! Glad the fit idea worked for you.” | Low | None |
| “Quality bekaar hai, jaldi tear hogi.” | Product criticism / quality concern | Calm, non-defensive | “Sorry agar quality issue hua. Seller support/return policy check karein; care ke liye garment label follow karein.” | Medium; don’t argue or confirm an unverified defect | dm_concierge / owner |
| “Order nahi aaya; refund chahiye.” | Order / refund issue | Empathetic, discreet | “Sorry you’re dealing with this. Order help ke liye seller/platform support use karein; hum ise dm_concierge/owner ko escalate karenge.” | High; don’t request order details publicly or promise an outcome | dm_concierge / owner |
| “Threatening, communal, sexual, or abusive text” | Abuse / threat / harmful content | No engagement | “No reply.” | High; skip/block/report and escalate | Owner |
| “Aaj ka din kaisa gaya?” | Ordinary chat | Friendly, relevant | “Thanks for asking! Yahan outfit ideas par kaam chal raha hai — hope aapka din achha gaya.” | Low | None |

### 4.3 Moderation, escalation and ethics

Skip abusive, threatening, communal, sexual, legal-risk, medical, order and refund comments rather than arguing. Block/report abuse where appropriate; escalate legal/medical to owner; route order/refund to dm_concierge/owner. Do not ask for or repeat phone numbers, order IDs, addresses, payment details, screenshots or other PII publicly. Do not promise a refund, delivery, resolution or response time.

No mass commenting/DMs, no unsolicited outreach, no repeated “DM for link” comments, no links on competitor posts, no fake accounts, no coordinated artificial engagement, no arguing with critics. Engagement/collab shortlists are not needed for this Reel launch; no accounts selected and no outreach planned. Any paid collaboration offer escalates to owner/merchant_relations before action. All replies are drafts; **human sends; no auto-reply/auto-DM**.

---

## 5. Partner readiness (no merchant contact)

| Partner | Products in this Reel | Current program/tracking status | Social-media permission (as verified) | Readiness for owner review | Blockers/owner decision |
|---|---|---|---|---|---|
| Beyoung | Black regular-fit jeans; classic white polo | Cuelinks open campaign. Existing ledger entries `affiliated=true`; marked “READY for approved use,” not live for this Reel | **Verified in supplied ledger:** allowed for both entries | **Ready for review only**; neither link approved/active | Owner link-use approval; real-comment follow-gate test before any link/delivery flow; review campaign terms |
| Levi's / Myntra | White tee | Earnly manual tracking pending; existing link `affiliated=false`, marked BLOCKED; must not be called earning/tracked | **UNKNOWN**; owner/network confirmation pending | **Not ready for link use**; owner may review manual-tracking option | Confirm Earnly tracking/affiliation, verify social permission, record owner link-use approval; Earnly manual only; no automation/paid ads |

**Verified vs UNKNOWN:** selected products/ledger statuses above are facts from the supplied ledger; commission rates, cookie windows, payout timing, commercial terms and any clicks/orders/commissions are UNKNOWN. **No merchant/partner was contacted; no outreach sent; no affiliate link created or activated; no spend.**

---

## 6. Tracking and measurement plan

- **Immediate (public, available):** count keyword comments for `TEE` manually (after publication only); count comments and likes at 72h ±1h. Keyword echo is a response signal, not buyer intent or conversion.
- **DM states:** only if a live, owner-approved flow exists; log state transitions (`opt_in`, `follow_check_true`, `blocked_not_following`, `links_sent`, `opt_out`) without PII; a DM event is not a click or sale.
- **Attribution:** clicks/orders/commission only from actual network reports; UNKNOWN until then. No screenshots/estimates/previous-batch figures used to fill missing fields.
- **Unavailable until access granted:** views, reach, retention, saves, shares, follows-from-post, profile visits, link clicks, order data and commission reports (`INACCESSIBLE`/`UNKNOWN` under current access). No fabricated metrics.
- **Experiment link:** see `experiment_plan.md` (PLANNED — NOT_RUN; primary metric 72h `comments_count`; spend cap INR 0).

---

## 7. Owner decisions and blockers

1. Complete and record a **real-comment end-to-end follow-gate test PASS** before any delivery wording or DM link use.
2. Approve whether this Reel may use the existing Beyoung links (both `affiliated=true` in ledger, social allowed) and any DM path; no links are approved now.
3. Resolve Levi's/Earnly tracking pending status (`affiliated=false`; social permission UNKNOWN) before any Levi's link use.
4. Confirm no URL shorteners, cloaking or paid ads (especially Earnly organic-only).
5. Approve Reel audio/VO/music and `external_publish` gate; no publishing or scheduling authorized by this package.
6. No new link creation/conversion/subid, merchant contact, DM sending, comment posting, account change or spend is authorized.

**Bottom line:** the package has an honest, non-delivery public CTA and a gated DM/link plan, but the affiliate conversion path is **not live**: no real-comment test, no approved link use, one link untracked, and no performance/commission evidence. This is a funnel plan, not a working affiliate pipeline.
