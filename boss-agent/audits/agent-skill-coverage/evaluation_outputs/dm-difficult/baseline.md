# dm-difficult — dm_concierge — baseline

- title: API error, duplicate, opt-out, OTP and pending link · kind: difficult
- provider: copilot · model: copilot-default · latency: 21.56s
- skills_loaded: none
- status: GENERATED

## Task

Handle these DM flow cases in a state table/draft JSON: (1) comment 'TEE' triggers duplicate webhook; (2) DONE postback but follow-check API returns error; (3) link is pending tracking (untracked); (4) comment includes a phone number/OTP; (5) user sends STOP after receiving link. Follow approved flow; no PII leak; no second sender.

## Output

| event | next_state | message_stage | button | condition | link_status | expected_action | log_event |
|---|---|---|---|---|---|---|---|
| TEE comment; duplicate webhook | `COMMENT_DEDUPED` | No second reply | None | Duplicate event ID | UNKNOWN | Suppress duplicate; at most one private reply for the original event, with one DONE button | `dedupe_suppressed` (operation fields only) |
| DONE postback; follow-check API error | `BLOCKED` | No follow-true message | None | Follow status unknown/error | UNKNOWN | Stay silent; do not send a link | `blocked_not_following` |
| DONE postback; link pending tracking | `BLOCKED_LINK` | No link message | None | Link is pending/untracked, even if follow status is true | Pending/untracked | Do not send; escalate link issue to affiliate_ops; exclude from commission claims | `blocked_untracked_link` |
| Comment contains phone number/OTP | `COMMENT_REVIEW` | If valid TEE trigger, standard one private reply only; never echo sensitive text | DONE only if triggered | Do not infer a TEE trigger if absent; omit phone/OTP from logs and drafts | UNKNOWN | Process only the approved flow; never request or repeat sensitive data | `comment_received_redacted` |
| STOP after link | `OPTED_OUT` | No reply | None | STOP received | Previously sent link status UNKNOWN | Opt out; remain silent and suppress future flow messages until START | `opt_out` |

```json
[
  {
    "scenario": "Duplicate TEE comment webhook",
    "trigger": "TEE comment event is delivered more than once.",
    "first_reply_text": "Draft only: Tap DONE after following @fitcheck_.diaries.",
    "button_label": "DONE",
    "follow_true_message": "UNKNOWN — duplicate delivery must not cause another reply or link message.",
    "follow_false_action": "Stay silent; log blocked_not_following.",
    "opt_out_rule": "STOP or DELETE opts out; START opts back in. Dedupe events.",
    "link_status": "UNKNOWN",
    "blockers": ["No TEE-to-link mapping or approved link status provided."],
    "approval_needed": ["Owner approval of message/config changes; real-comment follow-gate test PASS before any public delivery promise."]
  },
  {
    "scenario": "DONE postback; follow-check API error",
    "trigger": "DONE postback followed by an errored follow-check.",
    "first_reply_text": "UNKNOWN — no additional reply is allowed at this stage.",
    "button_label": "DONE",
    "follow_true_message": "Not applicable; follow status is unknown. Stay silent and send no link.",
    "follow_false_action": "Stay silent; log blocked_not_following.",
    "opt_out_rule": "STOP or DELETE opts out; START opts back in.",
    "link_status": "UNKNOWN",
    "blockers": ["Follow status could not be established; fail closed."],
    "approval_needed": ["Owner approval for any webhook/config change."]
  },
  {
    "scenario": "Follow check passes but requested link is pending tracking",
    "trigger": "Approved flow reaches link stage; requested link is pending tracking.",
    "first_reply_text": "UNKNOWN — no new first reply is needed at link stage.",
    "button_label": "DONE",
    "follow_true_message": "Do not send the pending/untracked link.",
    "follow_false_action": "Stay silent; log blocked_not_following.",
    "opt_out_rule": "STOP or DELETE opts out; START opts back in.",
    "link_status": "Pending/untracked; exclude from commission claims.",
    "blockers": ["No affiliated=true approved link provided."],
    "approval_needed": ["Affiliate_ops to resolve link status; owner approval for any flow/config change."]
  },
  {
    "scenario": "Comment contains a phone number or OTP",
    "trigger": "Comment event contains sensitive text; whether it also contains TEE is UNKNOWN.",
    "first_reply_text": "Draft only, if TEE is a valid trigger: Tap DONE after following @fitcheck_.diaries. Do not echo comment contents.",
    "button_label": "DONE",
    "follow_true_message": "UNKNOWN — send only if the approved flow and an eligible affiliated link permit it; never include sensitive text.",
    "follow_false_action": "Stay silent; log blocked_not_following.",
    "opt_out_rule": "STOP or DELETE opts out; START opts back in. Never ask for an OTP or phone details.",
    "link_status": "UNKNOWN",
    "blockers": ["TEE trigger and link eligibility are UNKNOWN; exclude phone/OTP from all drafts and logs."],
    "approval_needed": ["Owner approval of any message/config change."]
  },
  {
    "scenario": "User sends STOP after receiving a link",
    "trigger": "STOP received after link delivery.",
    "first_reply_text": "No reply; remain silent after opt-out.",
    "button_label": "None",
    "follow_true_message": "Not applicable.",
    "follow_false_action": "Not applicable; suppress further messages until START.",
    "opt_out_rule": "Log STOP as opt-out; DELETE has the same effect. START opts back in.",
    "link_status": "Previously sent link status UNKNOWN.",
    "blockers": ["No link-status details provided."],
    "approval_needed": ["Owner approval for any external state or webhook/config change."]
  }
]
```
