from common import call_agent, OUT
import json
from pathlib import Path

links = json.loads(Path(r"C:\Users\Administrator\Downloads\Affiliate-Marketting\boss-agent\runs\products\links.json").read_text(encoding="utf-8"))
affiliate = (OUT / "agent_outputs" / "affiliate_ledger_pretty.md").read_text(encoding="utf-8")
CONTEXT = (
    "EXISTING LINK LEDGER (read-only):\n" + json.dumps(links, ensure_ascii=False, indent=2)
    + "\n\nAFFILIATE OPS NOTE:\n" + affiliate[:3500]
    + "\n\nLIVE TEST STATUS: auto-DM Supabase webhook was deployed and signed synthetic event tested previously; NO real-comment end-to-end test has passed; account has 0 posts. Public CTA is non-delivery `Follow and comment — TEE`. Do not claim automation/live links; do not send any DM. Draft only."
)

TASK = r"""
Act as DM Concierge. Produce the internal DM/follow-gate plan section to be included in `affiliate_funnel.md`. Use the supplied link ledger and affiliate note. Do NOT send anything, do NOT change webhook/config, do NOT promise public delivery.

Required Markdown sections:
1. Current public CTA posture: why public CTA is `Follow and comment — TEE` and non-delivery; real-comment test not passed; no link in public caption/comment.
2. Follow-gate state table: event | next_state | message_stage | button | condition | link_status | expected_action | log_event. Cover: comment "TEE" / any keyword comment -> single private reply with one `DONE` button, no link/price; DONE postback -> follow check `is_user_follow_business`; follow=true -> approved links message; follow=false/unknown -> silent + log blocked_not_following; ordinary DM without prior comment -> ignore; STOP/DELETE -> opt-out silence; START -> opt-in; duplicate event -> dedupe; bad signature -> fail closed.
3. Draft support JSON exactly: `{scenario, trigger, first_reply_text, button_label, follow_true_message, follow_false_action:"silent", opt_out_rule, link_status, blockers, approval_needed}` for this Reel's keyword `TEE`. The first_reply_text must be short Hinglish/English, no link/price, one DONE button. follow_true_message may list only approved link statuses: Beyoung black jeans + white polo existing `affiliated=true`; Levi's white tee link `affiliated=false`/tracking pending and must not be called earning or sent as approved; no full URLs in draft; no earnings claims.
4. Test plan cases for follow true, follow false/unknown, duplicate event, STOP, DELETE, START, ordinary DM, bad signature. Mark live test `NOT_RUN`; no real-comment PASS.
5. Owner gates/blockers: real-comment test before any delivery wording, link-use approval, no new link creation, no automatic sender changes. Plainly state no DM was sent.

Output only complete Markdown (~700-1,000 words). It will be saved as `agent_outputs/dm_plan_pretty.md`.
"""
r = call_agent("dm_concierge", "14_dm_concierge", TASK, context_text=CONTEXT, prefetch_tools=[
    ("read_truth", {}, 1800),
    ("list_selected_products", {}, 400),
], max_tokens=3000)
print(json.dumps({k: v for k, v in r.items() if k != "content"}, ensure_ascii=False, indent=2))
print("--- preview ---")
print(r.get("content", "")[:1500])
(OUT / "agent_outputs" / "dm_plan_pretty.md").write_text(r.get("content", "").strip() + "\n", encoding="utf-8")
