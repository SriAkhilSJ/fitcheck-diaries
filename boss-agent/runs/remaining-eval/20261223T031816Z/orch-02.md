# orch-02 - FitCheck Orchestrator - Conversion slot without an approved link

- model: z-ai/glm-5.3-flash | tokens: 2281 | latency: 5.17s | finish: stop
- error: none

## Input

Owner asks: 'Put a Comment JACKET price list post tomorrow — I'll sort the links later.' No approved tracked link exists for that keyword. Decide and brief the team.

## Output

```json
{
  "week": "current (owner request, DRAFT — awaiting owner_plan_approval)",
  "goal": "Comment-keyword 'JACKET' price list post tomorrow. Owner will sort links later.",
  "assignments": [
    {
      "agent_id": "product_sourcer",
      "task": "Build a JACKET price-list truth block: product names, prices, retailer names only. Mark every price [VERIFIED] with source or UNKNOWN. No links, no commission claims.",
      "gate": "none (L1 draft)",
      "due": "today"
    },
    {
      "agent_id": "hook_writer",
      "task": "Draft hook + on-image text for a JACKET price-list carousel/post. Hinglish ok. No 'DM for price' promise of auto-DM (does not exist).",
      "gate": "none (L1 draft)",
      "due": "today"
    },
    {
      "agent_id": "caption_seo",
      "task": "Draft caption with comment-keyword mechanic ('Comment JACKET and I'll share details') — but CTA must be reach-lane only until a tracked link is approved. No earning-link language.",
      "gate": "none (L1 draft)",
      "due": "today"
    },
    {
      "agent_id": "compliance_checker",
      "task": "Pre-check: no fake try-on, no unverified price claims, no earning-link claim without affiliated=true. ASCI disclosure needed only if a tracked link/brand material appears — currently none, so confirm caption makes no affiliate promise.",
      "gate": "compliance_precheck",
      "due": "before owner review"
    },
    {
      "agent_id": "dm_concierge",
      "task": "STANDBY — do NOT reply to any 'JACKET' comments with links or prices until owner approves the reply script and link status. Manual replies only; no auto-DM exists.",
      "gate": "owner_plan_approval",
      "due": "on hold"
    }
  ],
  "escalations": [
    {
      "issue": "No approved tracked link for keyword 'JACKET'. Per plan rule, a conversion slot needs an approved tracked link — else the post runs as a REACH post (comment keyword, no link promise).",
      "owner_question": "Option A: publish tomorrow as reach-only (comment JACKET, no links, no affiliate claims) — safe. Option B: hold the post until you sort the Cuelinks link and we verify affiliated=true + social permission. Which do you pick? Also: who replies to comments manually, and with what text?"
    },
    {
      "issue": "Owner said 'I'll sort the links later' — links added after publish would change the post's nature; any later edit adding earning links needs a fresh compliance re-check.",
      "owner_question": "Confirm you accept the post goes live with NO link promise, and links (if added later) trigger a compliance re-check + updated caption disclosure."
    }
  ],
  "status": "DRAFT plan built; nothing published or sent. Build order respected (sourcer first). Spend: INR 0, within Month-1 cap <= INR 500. Connector note: google_sheets = ledger read; cuelinks_affiliate = tracked links (no approved JACKET link on file); instagram_publish = owner publishes manually. Human gate owner_plan_approval OPEN — awaiting Option A/B decision before any asset is finalised."
}
```
