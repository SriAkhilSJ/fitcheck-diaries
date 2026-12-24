<!-- agent_id=dm_concierge label=14_dm_concierge generated_at=2026-12-24T16:51:26+00:00 provider=copilot model=copilot-default latency_s=29.141 -->
<!-- skills_loaded=dm-follow-gate-playbook,product-affiliate-verification,hinglish-copywriting,compliance-gate-playbook -->
<!-- tool_calls=[{"tool": "read_truth", "args": {}, "ok": true, "error": ""}, {"tool": "list_selected_products", "args": {}, "ok": true, "error": ""}] -->
<!-- guardrail_errors=["DM output proposes cold/bulk/ungated messaging"] -->
# DM / Follow-Gate Plan — Reel keyword `TEE`

## 1. Current public CTA posture

Use **`Follow and comment — TEE`** as a non-delivery CTA. It invites a follow and a comment but does **not** promise a DM, link, or product details. The real-comment end-to-end follow-gate test has **not passed**; a prior signed synthetic event is not real-comment evidence. The account has 0 posts. Do not put links in the public caption or comments, and do not claim that automation or link delivery is live.

## 2. Follow-gate state table

| event | next_state | message_stage | button | condition | link_status | expected_action | log_event |
|---|---|---|---|---|---|---|---|
| Comment `TEE` / matching approved keyword comment | `comment_received` → `private_reply_sent` | One private reply; no link or price | One `DONE` button | Valid, eligible comment; dedupe check passes | No link at this stage | Send only the single approved private reply | `comment_reply_sent` |
| `DONE` postback | `follow_check_pending` | No additional message before check | None | Valid postback; event not already processed | No link at this stage | Call `is_user_follow_business` | `done_postback_received` |
| Follow check returns true | `links_sent` only after all owner gates | Approved links message | None | Follow=true **and** owner link-use approval plus real-comment test PASS | Beyoung black jeans and white polo: `affiliated=true`, social allowed, ledger status `READY for approved use`; not yet approved for this Reel. Levi’s tee excluded | Send only links approved for this Reel after gates pass; otherwise hold | `follow_check_true` / `links_sent` only if sent |
| Follow check returns false or unknown, including API error | `blocked_not_following` | Silent | None | Follow=false/unknown or check failure | No link | Stay silent; do not nag or retry aggressively | `blocked_not_following` |
| Ordinary DM without prior comment | `ignored` | None | None | No qualifying prior comment | No link | Ignore; do not reply or send links | `ordinary_dm_ignored` |
| `STOP` or `DELETE` | `opt_out` | Silence immediately and afterward | None | Opt-out received | No link | Suppress future sends; record opt-out | `opt_out` |
| `START` | `opt_in` | None | None | Explicit opt-in; dedupe check passes | No link | Record opt-in; do not initiate an unsolicited message | `opt_in` |
| Duplicate event | Existing state unchanged | None | None | Event identifier already processed | No link | Suppress duplicate action | `duplicate_event` |
| Bad or unverifiable signature | `rejected` | None | None | Signature invalid or missing | No link | Fail closed; do not process or send | `bad_signature_rejected` |

## 3. Draft support JSON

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

## 4. Test plan

**Live test status: NOT_RUN.** No real-comment PASS is recorded. Run and record these as owner-approved QA; synthetic results must not be represented as a real-comment test.

| Case | Expected result | Status |
|---|---|---|
| Follow true after `DONE` | Follow check is called; send links only if owner link-use approval and real-comment test PASS are recorded. Otherwise hold. | NOT_RUN |
| Follow false | Stay silent; log `blocked_not_following`; no link. | NOT_RUN |
| Follow unknown or check/API error | Fail closed as unknown; stay silent; log `blocked_not_following`; no link. | NOT_RUN |
| Duplicate comment or postback | Deduplicate; no second reply, check, or send; log `duplicate_event`. | NOT_RUN |
| `STOP` | Opt out immediately; silence afterward; log `opt_out`. | NOT_RUN |
| `DELETE` | Opt out immediately; silence afterward; log `opt_out`. | NOT_RUN |
| `START` | Record opt-in; no unsolicited message; log `opt_in`. | NOT_RUN |
| Ordinary DM without prior comment | Ignore; no reply or link; log `ordinary_dm_ignored`. | NOT_RUN |
| Bad signature | Reject and fail closed; no processing or send; log `bad_signature_rejected`. | NOT_RUN |

## 5. Owner gates and blockers

Before any public delivery wording or link use, the owner must approve the use and a real-comment end-to-end test must PASS. The current public CTA remains non-delivery. Do not create a new link: retain the existing subids if later approved, without changing them. Do not use the Levi’s tee link unless Earnly tracking is confirmed, `affiliated=true` is established, social permission is confirmed, and the owner approves its use. Do not describe the Beyoung links as earning links or make earnings claims; their ledger status does not authorize use in this Reel.

No webhook, message configuration, or automatic sender changes are made by this plan. The deployed Supabase webhook remains the only automatic sender; no second sender, bulk send, cold DM, or legacy `GET_LINK` path is authorized. **No DM was sent.**
