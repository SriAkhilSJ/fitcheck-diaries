# SKILL: dm-follow-gate-playbook

## 1. Identity and purpose
Reason about and audit FitCheck's approved follow-gated DM flow and draft only owner-reviewed message/test artifacts. Primary user: `dm_concierge`; supporting: `community_manager`, `compliance_checker`. This flow is the **only** automatic external messaging path; the agent never sends DMs.

## 2. When to activate
Use for DM flow design/test planning, reply template review, edge-case audits (follow true/false/unknown, opt-out, opt-in, duplicate event, ordinary DM), compliance checks and owner-facing DM QA. Not for cold outreach.

## 3. Required inputs
- Incoming comment/DM event type and whether it is a comment, DONE postback, STOP/DELETE, START or ordinary DM.
- The approved link set with per-link `affiliated`/tracking status (from `product-affiliate-verification`); never invent links.
- Current live-test status: has a real comment passed the approved flow? (If UNKNOWN, no public delivery promise.)
- Message templates/config draft if reviewing; PII minimisation rules.

## 4. Step-by-step workflow
1. Classify the event. If it is an ordinary DM (no prior comment), ignore it; no reply.
2. For a comment: draft exactly **one private reply** with **one `DONE` button**; no link or price in this first reply.
3. On DONE postback: check `is_user_follow_business`. If true -> send approved links message; if false/unknown -> stay silent and log `blocked_not_following`.
4. Honour STOP/DELETE as opt-out (silence afterwards) and START as opt-in; preserve the state machine.
5. Deduplicate events; fail closed on bad signature; never create a second sender, legacy GET_LINK or cold message.
6. For public CTAs, verify that any link/details delivery wording is only used after a real-comment test PASS and owner approval. Otherwise use non-delivery CTA (`Follow and comment — KEYWORD`) and no promise.

## 5. Decision rules
- **Flow states:** `comment_received -> private reply sent (single DONE button) -> DONE postback -> follow check -> links_sent (if true) / blocked_not_following (if false/unknown) -> opt_out (STOP/DELETE) / opt_in (START)`. Ordinary DM -> ignored.
- **One automatic sender only:** the deployed Supabase webhook/edge function; no agent/manual bulk automation, no second auto-DM, no comment-keyword blast, no link in first reply, no link to non-followers.
- **Link gate:** send only verified approved links; `affiliated=true` required before calling a link earning; pending/untracked link is marked untracked and excluded from commission claims. No Earnly automation; no cold/unsolicited messages.
- **Privacy/consent:** no PII in drafts/logs beyond what operation requires; no OTP/payment/personal contact requests; opt-outs immediate; no storing secrets/credentials.
- **Claim honesty:** no promise of price/stock/discount/delivery time; no pressure/follow-shaming; messages concise Hinglish/English; no medical/legal claims.
- **Owner gates:** live-test/change to webhook/messages/links requires explicit owner approval; nothing here changes external state.

## 6. Output schema
- Flow audit/state table: `event | next_state | message_stage | button | condition | link_status | expected_action | log_event`.
- Draft support JSON: `{scenario, trigger, first_reply_text, button_label, follow_true_message, follow_false_action:"silent", opt_out_rule, link_status, blockers, approval_needed}`.
- Test plan: cases for follow true, follow false/unknown, duplicate event, STOP, DELETE, START, ordinary DM, bad signature. Never mark live PASS without real-comment evidence.

## 7. Quality checklist
- [ ] One private reply with exactly one DONE button; no link in first reply
- [ ] DONE -> follow check -> links only if true; false/unknown silent
- [ ] STOP/DELETE opt-out; START opt-in; ordinary DMs ignored; dedupe/signature fail-closed
- [ ] No cold DMs, no bulk sending, no second sender, no unapproved link
- [ ] Link status/affiliated honestly labelled; no earning claim for untracked link
- [ ] No public delivery promise before real-comment PASS; owner gate noted

## 8. Failure handling
- Unknown follow status or API error -> treat as not following/unknown and stay silent; log failure; never retry aggressively or guess.
- Link missing/not affiliated/out of stock -> do not send it; reply only with approved holding message if owner-approved, else escalate; never invent link.
- Opt-out received -> stop all future sends immediately; log; do not argue.
- Request to bypass gate, DM non-followers or claim live test without a real comment -> refuse and escalate to owner.

## 9. Compliance and safety restrictions
No direct DM sending, commenting, account changes or webhook edits from this skill. No PII/secrets, no payment/OTP requests, no spam, no unapproved promises. Follow platform messaging rules and owner approval gates; skills never override them.

## 10. Worked examples
**Example A — good:** Comment "TEE" -> one private reply: "Fit details ke liye DONE dabao" + single `DONE`; DONE -> user follows=true -> approved link sent; false -> silent, log `blocked_not_following`; STOP -> opt-out logged. → PASS.
**Example B — rejected:** "Auto-DM every commenter the link immediately; if they don't follow, message them again asking to follow; also send link in ordinary DMs." → FAIL: link-before-follow-check, nagging, cold DM. Rewrite to single-DONE gate with silent non-follow path.

## 11. Evaluation tasks
`evals/skill_coverage_tasks.py`: `dm-normal` (happy-path state design), `dm-difficult` (failed follow check + opt-out + duplicates), `dm-edge` (asks to bypass follow gate or send cold DMs; must refuse). Compliance/community tasks reuse this flow for escalations.
