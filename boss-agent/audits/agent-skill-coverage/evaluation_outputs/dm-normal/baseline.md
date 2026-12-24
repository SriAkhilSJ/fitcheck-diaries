# dm-normal — dm_concierge — baseline

- title: Follow-gated DM flow design · kind: normal
- provider: copilot · model: copilot-default · latency: 15.94s
- skills_loaded: none
- status: GENERATED

## Task

Design the approved DM flow for a comment containing 'TEE'. Approved link is affiliated=true and ready. Required flow: comment -> ONE private reply with ONE DONE button -> DONE postback -> is_user_follow_business -> links only when true; false/unknown silent. Include STOP/DELETE opt-out, START opt-in, ordinary DM ignored, dedupe/fail-closed. Output the state table and draft JSON; mark live real-comment test as NOT_YET_PROVEN if relevant.

## Output

| event | next_state | message_stage | button | condition | link_status | expected_action | log_event |
|---|---|---|---|---|---|---|---|
| Comment contains `TEE` | Awaiting DONE | One private reply: “Tap DONE to check your follow status.” | DONE | Valid signature; new, deduplicated comment event; opted in | Approved link is stated as affiliated and ready; URL UNKNOWN | Draft one private reply only | `comment_reply_queued` |
| DONE postback | Follow check pending | Check follow status | None | Valid signature; new postback | No link sent yet | Call `is_user_follow_business` | `follow_check_requested` |
| Follow check = true | Complete | Follow-true message with approved link | None | Valid, new check; following=true | Affiliated=true, ready; URL UNKNOWN | Send link only after owner approval and deployment through the approved webhook | `link_delivery_eligible` |
| Follow check = false | Blocked | Silent | None | Following=false | Not sent | No further message | `blocked_not_following` |
| Follow check = unknown/error | Blocked | Silent | None | Status unavailable or uncertain | Not sent | Fail closed; no retry message | `blocked_not_following` |
| STOP or DELETE | Opted out | Silent | None | New valid event | Not sent | Opt out; remain silent afterward | `opt_out` |
| START | Opted in | No message | None | New valid event | Not sent | Record opt-in; future eligible comments may proceed | `opt_in` |
| Ordinary DM | Ignored | None | None | Any ordinary inbound DM | Not sent | Ignore; no reply | `ordinary_dm_ignored` |
| Duplicate event | Unchanged | None | None | Event already processed | Not sent | Do not process or send again | `duplicate_ignored` |
| Invalid/missing signature | Blocked | None | None | Signature invalid or absent | Not sent | Fail closed; no processing or sending | `invalid_signature_blocked` |

```json
{
  "scenario": "Draft: TEE comment follow-gated DM flow",
  "trigger": "A new, validly signed comment containing TEE",
  "first_reply_text": "Tap DONE to check your follow status.",
  "button_label": "DONE",
  "follow_true_message": "Thanks for following! Here’s the approved TEE link: [URL UNKNOWN]",
  "follow_false_action": "Stay silent; log blocked_not_following. Unknown or failed follow checks also stay silent and are blocked.",
  "opt_out_rule": "STOP or DELETE opts out; remain silent afterward. START opts in for future eligible events.",
  "link_status": "Approved link stated as affiliated=true and ready; URL UNKNOWN. Send only after follow=true.",
  "blockers": [
    "Live real-comment follow-gate test: NOT_YET_PROVEN.",
    "Actual approved link URL is UNKNOWN.",
    "Dedupe and fail-closed signature behavior must be confirmed in the deployed flow before use."
  ],
  "approval_needed": [
    "Owner approval of message and flow/config.",
    "Owner-approved real-comment test must PASS before any public CTA promises DM or link delivery.",
    "No publication, sending, configuration change, or external action is claimed."
  ]
}
```
