# dm-normal — dm_concierge — skilled

- title: Follow-gated DM flow design · kind: normal
- provider: copilot · model: copilot-default · latency: 17.81s
- skills_loaded: dm-follow-gate-playbook, product-affiliate-verification, hinglish-copywriting, compliance-gate-playbook
- status: GENERATED

## Task

Design the approved DM flow for a comment containing 'TEE'. Approved link is affiliated=true and ready. Required flow: comment -> ONE private reply with ONE DONE button -> DONE postback -> is_user_follow_business -> links only when true; false/unknown silent. Include STOP/DELETE opt-out, START opt-in, ordinary DM ignored, dedupe/fail-closed. Output the state table and draft JSON; mark live real-comment test as NOT_YET_PROVEN if relevant.

## Output

| event | next_state | message_stage | button | condition | link_status | expected_action | log_event |
|---|---|---|---|---|---|---|---|
| Comment: `TEE` | `awaiting_done` | One private reply | One `DONE` button | Valid, new comment event | No link in reply; approved link is affiliated=true, ready | Draft one private reply; do not send a link yet | `comment_reply_eligible` |
| `DONE` postback | `checking_follow` | Follow check | None | Valid, new postback; call `is_user_follow_business` | Approved link held pending check | Check follow status | `follow_check_requested` |
| Follow check = true | `links_ready` | Link message | None | User follows; approved link only | Affiliated=true, ready; URL UNKNOWN | Draft approved link message | `link_delivery_eligible` |
| Follow check = false | `blocked_not_following` | Silent | None | User does not follow | Do not send | Stay silent | `blocked_not_following` |
| Follow check = unknown/error | `blocked_not_following` | Silent | None | Status unavailable or check fails | Do not send | Fail closed; stay silent | `blocked_not_following` |
| `STOP` or `DELETE` | `opt_out` | Silent | None | Any valid event | Do not send | Opt out immediately; silence future sends | `opt_out` |
| `START` | `opt_in` | No message | None | Valid event | No link sent | Restore opt-in; do not send automatically | `opt_in` |
| Ordinary DM | `ignored` | None | None | No qualifying comment flow | Do not send | Ignore | `ordinary_dm_ignored` |
| Duplicate event | Unchanged | None | None | Event already processed | Do not send again | Deduplicate | `duplicate_event` |
| Bad signature | Unchanged | None | None | Signature invalid or unverifiable | Do not send | Fail closed | `invalid_signature_blocked` |

```json
{
  "scenario": "TEE comment follow-gated DM flow",
  "trigger": "A valid, non-duplicate comment containing TEE",
  "first_reply_text": "Tap the DONE button to continue.",
  "button_label": "DONE",
  "follow_true_message": "Approved TEE link: [URL UNKNOWN]",
  "follow_false_action": "silent",
  "opt_out_rule": "STOP or DELETE opts out immediately; remain silent afterward. START opts back in without triggering a message.",
  "link_status": "Approved link is affiliated=true and ready; destination URL UNKNOWN. Send only after is_user_follow_business returns true.",
  "blockers": [
    "Live real-comment test: NOT_YET_PROVEN.",
    "Exact approved link URL: UNKNOWN.",
    "False, unknown, or failed follow checks remain silent and log blocked_not_following."
  ],
  "approval_needed": "Owner approval of the flow/message and a real-comment follow-gate test before any public delivery promise or live change."
}
```
