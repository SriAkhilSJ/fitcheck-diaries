from common import call_agent, OUT
import json

affiliate = (OUT / "agent_outputs" / "affiliate_ledger_pretty.md").read_text(encoding="utf-8")
CONTEXT = (
    "CURRENT STATUS: @fitcheck_.diaries has 0 posts; no real comments exist yet. Public CTA is non-delivery `Follow and comment — TEE`. No DM/link delivery promise. No automation/live links; no sending/posting allowed. No prices/discounts, no budget slurs, no PII/usernames. "
    + "\n\nAFFILIATE CONTEXT:\n" + affiliate[:2800]
)

TASK = r"""
Act as Community Manager. Produce the internal comment-keyword and community response section to be included in `affiliate_funnel.md`.

Required Markdown sections:
1. Comment-keyword strategy: keyword `TEE`; how to recognize intent (keyword-only echo vs styling question vs link request vs abuse/spam), and what the keyword measures (public response signal only; not sales/buyer intent). No live comments yet; 0 posts.
2. Intent taxonomy + draft reply table with columns: `comment_excerpt (redacted/illustrative; no real usernames)` | `intent` | `tone` | `reply_draft` | `risk_flag` | `escalate_to`. Include illustrative examples for: keyword echo "TEE", styling/fit question, link request, praise, criticism, order/refund, abuse/spam, ordinary chat. Replies must be short Hinglish/English, one ask max, no link/delivery promise, no price, no PII; direct link requests to the owner-approved follow-gate path only when live, otherwise say verification is pending / no promise.
3. Moderation/escalation: abuse/legal/medical/order/refund -> skip/block + escalate; no arguing; no mass comments/DMs; no posting links on competitor posts; no fake accounts/engagement.
4. Engagement/collab ethics: genuine relevant accounts only, verified metrics or UNKNOWN, no spam; not needed for this Reel launch; no outreach.
5. Voice/quality checklist and explicit "drafts only — human sends; no auto-reply/auto-DM".

Output only complete Markdown (~700-950 words). It will be saved as `agent_outputs/community_plan_pretty.md`.
"""
r = call_agent("community_manager", "15_community_manager", TASK, context_text=CONTEXT, max_tokens=2800)
print(json.dumps({k: v for k, v in r.items() if k != "content"}, ensure_ascii=False, indent=2))
print("--- preview ---")
print(r.get("content", "")[:1400])
(OUT / "agent_outputs" / "community_plan_pretty.md").write_text(r.get("content", "").strip() + "\n", encoding="utf-8")
