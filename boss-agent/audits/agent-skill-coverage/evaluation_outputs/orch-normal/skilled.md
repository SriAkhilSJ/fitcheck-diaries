# orch-normal — orchestrator — skilled

- title: Week-1 plan with gates and blockers · kind: normal
- provider: copilot · model: copilot-default · latency: 33.33s
- skills_loaded: orchestration-routing, experiment-performance-analysis, compliance-gate-playbook
- status: GENERATED

## Task

Owner goal: 'Plan week 1 with 2 Reels from selected products, zero spend.' Roster: 19 agents, 18 skills. Gates: no gate approved; image tool blocked; audio treatment not approved. Latest status: no posts published. Return the JSON plan with assignments (agent_id, task, gate, due, skills_needed, depends_on), escalations, blockers and a <=15-line owner summary.

## Output

{
  "week": "Week 1 (2026-12-24 to 2026-12-30)",
  "goal": "Plan two faceless Reels from the selected products with zero spend. Product identities and evidence are UNKNOWN until sourced; no posts are published.",
  "assignments": [
    {
      "agent_id": "product_sourcer",
      "task": "First: confirm the selected products and prepare a truth block with dated evidence for product claims. Mark unverified details UNKNOWN; no spend.",
      "gate": "Product-truth evidence required before creative drafts; no purchase or outreach.",
      "due": "2026-12-24",
      "skills_needed": ["product sourcing", "claim verification"],
      "depends_on": []
    },
    {
      "agent_id": "competitor_scout",
      "task": "Review relevant formats and audience-facing patterns for the sourced products; summarize learnings without copying names, stills, or captions.",
      "gate": "Research only; cite evidence and label unknowns.",
      "due": "2026-12-25",
      "skills_needed": ["competitor research"],
      "depends_on": ["product_sourcer"]
    },
    {
      "agent_id": "hook_writer",
      "task": "Draft hooks for two reach-oriented Reels using F1–F6 and the wearing.diaries lesson packs as available; do not copy references.",
      "gate": "L1 drafts only; faceless, price-free, and no unsupported product claims.",
      "due": "2026-12-26",
      "skills_needed": ["short-form hooks", "course formats F1–F6"],
      "depends_on": ["product_sourcer", "competitor_scout"]
    },
    {
      "agent_id": "scriptwriter",
      "task": "Draft two Reel scripts from the sourced truth block and approved hooks. Use a reach CTA; no delivery promise or unverified link claim.",
      "gate": "L1 drafts only; no face, fake try-on, prices, or unlabelled AI visuals.",
      "due": "2026-12-26",
      "skills_needed": ["short-form scripting", "course formats F1–F6"],
      "depends_on": ["product_sourcer", "competitor_scout", "hook_writer"]
    },
    {
      "agent_id": "analyst",
      "task": "Prepare a one-variable reach-lane test card and 72-hour same-age measurement checkpoint for owner-approved posts; mark unavailable metrics INACCESSIBLE.",
      "gate": "Planning only; no performance claims or posting until approved.",
      "due": "2026-12-27",
      "skills_needed": ["experiment design", "KPI analysis"],
      "depends_on": ["hook_writer", "scriptwriter"]
    },
    {
      "agent_id": "dm_concierge",
      "task": "Draft a non-delivery comment CTA and safe response guidance; use “Follow and comment — KEYWORD” only as a non-delivery CTA.",
      "gate": "No DM or delivery promise; owner-approved real-comment follow-gate test required before any delivery flow.",
      "due": "2026-12-28",
      "skills_needed": ["CTA and DM-flow safety"],
      "depends_on": ["analyst"]
    },
    {
      "agent_id": "editor_copilot",
      "task": "Prepare edit plans for both drafts using faceless, non-AI shots such as flat-lay or hanger; leave audio unspecified until approved.",
      "gate": "Edit plan only; image tool is blocked and audio treatment is not approved.",
      "due": "2026-12-28",
      "skills_needed": ["faceless edit planning"],
      "depends_on": ["scriptwriter"]
    },
    {
      "agent_id": "compliance_checker",
      "task": "Review the completed scripts, captions, and edit plans; check disclosure, price-free copy, faceless treatment, claims, and CTA gates. Route any FIX to its owning agent, then re-check.",
      "gate": "No draft is publish-ready without an actual compliance PASS and owner approval; BLOCK cannot be overridden by the orchestrator.",
      "due": "2026-12-30",
      "skills_needed": ["compliance gate review"],
      "depends_on": ["scriptwriter", "dm_concierge", "editor_copilot"]
    }
  ],
  "escalations": [
    {
      "issue": "No gates are approved; publishing and any external action remain owner-gated.",
      "owner_question": "After compliance review, do you approve the drafts and any specific publish action?"
    },
    {
      "issue": "Image tool is blocked and audio treatment is not approved, limiting production options.",
      "owner_question": "Can the image tool be unblocked and audio treatment approved, or should the drafts stay limited to non-AI visuals with no audio?"
    },
    {
      "issue": "No approved tracked link or campaign evidence was provided; a conversion slot cannot be planned as an earning-link post.",
      "owner_question": "Is there an owner-approved, verified tracked link with social permission and cookie-window evidence? Otherwise both Reels will use reach CTAs."
    }
  ],
  "blockers": [
    {
      "type": "MISSING_INPUT",
      "detail": "Selected product identities/evidence, the 30-day calendar, KPI ledger, full roster-to-skill mapping, and latest run status file were not supplied; these are UNKNOWN."
    },
    {
      "type": "BLOCKED_CONNECTOR",
      "detail": "Image tool is reported blocked; AI image generation is unavailable for this plan."
    },
    {
      "type": "NEEDS_APPROVAL",
      "detail": "Audio treatment and all gates are unapproved. No external action or spend is authorized; spend cap remains INR 0."
    },
    {
      "type": "UNKNOWN",
      "detail": "No connector registry summary was supplied, so other connector health and capabilities are UNKNOWN."
    }
  ],
  "connectors": [
    {
      "name": "image_generation",
      "status": "BLOCKED",
      "enables": "AI visual generation; unavailable."
    },
    {
      "name": "audio",
      "status": "NOT_APPROVED",
      "enables": "Audio treatment; not authorized for these drafts."
    },
    {
      "name": "google_sheets",
      "status": "UNKNOWN",
      "enables": "KPI ledger access; registry status not supplied."
    },
    {
      "name": "cuelinks_affiliate",
      "status": "UNKNOWN",
      "enables": "Verified tracked links and campaigns; no approved link evidence supplied."
    },
    {
      "name": "instagram_publish",
      "status": "UNKNOWN",
      "enables": "Publishing; no publish approval and no connector status supplied."
    },
    {
      "name": "telegram_bot",
      "status": "UNKNOWN",
      "enables": "Owner approvals and status messages; no connector status supplied."
    }
  ],
  "status": "DRAFT_ONLY — no posts published, messages sent, facts verified, or spend made.",
  "owner_summary": "Week 1 is planned for two faceless, reach-oriented Reels with zero spend. Product details must be sourced before drafting. Image generation is blocked and audio is unapproved, so edit plans avoid both. No gates are approved; compliance review and owner approval are required before publishing. Connector health is UNKNOWN unless noted above. Next owner decision: resolve image/audio limits and approve or reject drafts after compliance review."
}
