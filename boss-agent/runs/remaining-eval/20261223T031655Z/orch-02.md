# orch-02 - FitCheck Orchestrator - Conversion slot without an approved link

- model: z-ai/glm-5.3-flash | tokens: 2137 | latency: 4.31s | finish: stop
- error: none

## Input

Owner asks: 'Put a Comment JACKET price list post tomorrow — I'll sort the links later.' No approved tracked link exists for that keyword. Decide and brief the team.

## Output

```json
{
  "week": "current (DRAFT - awaiting owner_plan_approval)",
  "goal": "Comment-keyword 'JACKET' price list post tomorrow, links to be sorted later by owner",
  "assignments": [
    {
      "agent_id": "product_sourcer",
      "task": "Build a jacket price list truth block: product names, prices, merchant, stock status. Mark every price [VERIFIED] only if seen on merchant page today; else UNKNOWN. No links yet - owner will supply later.",
      "gate": "none (internal draft)",
      "due": "today"
    },
    {
      "agent_id": "caption_seo",
      "task": "Draft caption for the price list post. CTA = comment 'JACKET' (reach/engagement CTA). Do NOT promise DMs, auto-replies, or 'links in bio' - no approved tracked link exists. Do not call anything an earning link.",
      "gate": "compliance_checker",
      "due": "today"
    },
    {
      "agent_id": "storyboarder",
      "task": "Plan a faceless carousel/slide layout for the price list (flat-lay/hanger/text cards only). If AI visuals used, label 'AI concept' on-screen >= 1/3 runtime.",
      "gate": "compliance_checker",
      "due": "today"
    },
    {
      "agent_id": "compliance_checker",
      "task": "Re-check: no tracked link => no ASCI disclosure needed yet, but if owner adds links later, disclosure must be added before publish. Flag any implied 'we'll DM you the link' promise as BLOCK.",
      "gate": "owner_plan_approval",
      "due": "before publish"
    }
  ],
  "escalations": [
    {
      "issue": "No approved tracked link exists for keyword 'JACKET'. Per rules, a conversion slot without an approved tracked link must swap to a reach CTA.",
      "owner_question": "Option A: post tomorrow as a pure reach/engagement post (comment 'JACKET', no links, no earning claims) and add links in a follow-up once you approve them. Option B: delay the post until affiliate_ops gets a verified Cuelinks link (affiliated=true, social permission + cookie window checked). Which do you want?"
    },
    {
      "issue": "Owner said 'I'll sort the links later' - links cannot be edited into some post types after publish.",
      "owner_question": "Confirm you accept links may need a follow-up post/comment rather than an edit."
    }
  ],
  "status": "DRAFT plan built; nothing published or sent. Connector note: instagram_publish = not confirmed connected (publish stays with owner); cuelinks_affiliate = no approved JACKET link on file. Spend: INR 0 proposed, within Month-1 cap of INR 500. Awaiting owner_plan_approval."
}
```
