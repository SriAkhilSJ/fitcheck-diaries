<!-- agent=dm_concierge label=D_dm_concierge provider=copilot model=copilot-default skills=dm-follow-gate-playbook,product-affiliate-verification,hinglish-copywriting,compliance-gate-playbook tools=[{"tool": "read_truth", "args": {}, "ok": true, "error": ""}, {"tool": "list_selected_products", "args": {}, "ok": true, "error": ""}] guardrails=[] -->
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
