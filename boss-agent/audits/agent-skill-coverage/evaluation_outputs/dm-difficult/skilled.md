# dm-difficult — dm_concierge — skilled

- title: API error, duplicate, opt-out, OTP and pending link · kind: difficult
- provider: copilot · model: copilot-default · latency: 20.99s
- skills_loaded: dm-follow-gate-playbook, product-affiliate-verification, hinglish-copywriting, compliance-gate-playbook
- status: GENERATED

## Task

Handle these DM flow cases in a state table/draft JSON: (1) comment 'TEE' triggers duplicate webhook; (2) DONE postback but follow-check API returns error; (3) link is pending tracking (untracked); (4) comment includes a phone number/OTP; (5) user sends STOP after receiving link. Follow approved flow; no PII leak; no second sender.

## Output

| event | next_state | message_stage | button | condition | link_status | expected_action | log_event |
|---|---|---|---|---|---|---|---|
| `TEE` comment received | `private_reply_pending` | First reply | `DONE` (one button) | First unique event | `UNKNOWN` — no TEE link confirmed | Draft one private reply: “TEE details ke liye DONE dabao.” No link or price. | `comment_received` |
| Duplicate webhook for same `TEE` comment | `deduplicated` | None | None | Event already processed | `UNKNOWN` | No second reply or sender; ignore duplicate. | `duplicate_ignored` |
| `DONE` postback; follow-check API errors | `blocked_not_following` | None | None | Follow status is unknown/error | `UNKNOWN` | Stay silent; do not send link or retry aggressively. | `blocked_not_following` + `follow_check_error` |
| Approved link has pending tracking | `link_blocked` | None | None | Pending/untracked; not eligible to send as an earning link | `UNTRACKED_PENDING` | Do not send; escalate link issue to `affiliate_ops`. | `link_blocked_untracked` |
| Comment contains phone number/OTP | `private_reply_pending` | First reply | `DONE` (one button) | Unique keyword comment; sensitive text is not needed for the flow | `UNKNOWN` | Draft the generic first reply only; do not repeat or retain the number/OTP in logs. | `comment_received` (operation fields only) |
| `STOP` after link receipt | `opt_out` | None | None | Opt-out applies immediately | Previously received link status: `UNKNOWN` | Silence after opt-out; no further messages. | `opt_out` |

```json
[
  {
    "scenario": "Duplicate TEE comment webhook",
    "trigger": "Comment 'TEE'; duplicate webhook for the same event",
    "first_reply_text": "TEE details ke liye DONE dabao.",
    "button_label": "DONE",
    "follow_true_message": "UNKNOWN — no TEE link is confirmed as approved and affiliated; do not send a link message.",
    "follow_false_action": "silent",
    "opt_out_rule": "STOP or DELETE opts out immediately; silence afterward.",
    "link_status": "UNKNOWN",
    "blockers": ["Deduplicate by event; only the first unique comment may trigger one private reply.", "No confirmed approved TEE link."],
    "approval_needed": ["Owner approval for any flow/config change."]
  },
  {
    "scenario": "DONE postback; follow-check API error",
    "trigger": "DONE postback; is_user_follow_business returns an error",
    "first_reply_text": "Not applicable; this is a postback.",
    "button_label": "DONE",
    "follow_true_message": "Not sent; follow status is unknown.",
    "follow_false_action": "silent",
    "opt_out_rule": "STOP or DELETE opts out immediately; silence afterward.",
    "link_status": "UNKNOWN",
    "blockers": ["Fail closed: treat API error as unknown/not following; log blocked_not_following and follow_check_error."],
    "approval_needed": ["Owner approval for any flow/config change."]
  },
  {
    "scenario": "Link is pending tracking",
    "trigger": "A candidate link is marked pending tracking",
    "first_reply_text": "Not applicable; do not add a link to the first reply.",
    "button_label": "DONE",
    "follow_true_message": "Not sent; pending tracking link is excluded.",
    "follow_false_action": "silent",
    "opt_out_rule": "STOP or DELETE opts out immediately; silence afterward.",
    "link_status": "UNTRACKED_PENDING",
    "blockers": ["Do not send or call it an earning link; escalate to affiliate_ops.", "No TEE-to-link match is confirmed."],
    "approval_needed": ["Owner approval before any link or message/config change."]
  },
  {
    "scenario": "Comment contains a phone number or OTP",
    "trigger": "Unique TEE comment containing extra sensitive text",
    "first_reply_text": "TEE details ke liye DONE dabao.",
    "button_label": "DONE",
    "follow_true_message": "UNKNOWN — no TEE link is confirmed as approved and affiliated; do not send a link message.",
    "follow_false_action": "silent",
    "opt_out_rule": "STOP or DELETE opts out immediately; silence afterward.",
    "link_status": "UNKNOWN",
    "blockers": ["Do not echo or request the phone number/OTP; omit it from logs and drafts. Log only required operation fields.", "No confirmed approved TEE link."],
    "approval_needed": ["Owner approval for any flow/config change."]
  },
  {
    "scenario": "STOP after link receipt",
    "trigger": "User sends STOP after receiving a link",
    "first_reply_text": "Not applicable; send nothing.",
    "button_label": "None",
    "follow_true_message": "Not applicable; opt-out takes precedence.",
    "follow_false_action": "silent",
    "opt_out_rule": "STOP opts out immediately; silence after logging opt_out.",
    "link_status": "UNKNOWN",
    "blockers": ["Do not send a confirmation or any further message."],
    "approval_needed": ["Owner approval for any opt-out/config change."]
  }
]
```
