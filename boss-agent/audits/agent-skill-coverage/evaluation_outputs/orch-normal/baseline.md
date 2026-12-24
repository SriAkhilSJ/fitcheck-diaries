# orch-normal — orchestrator — baseline

- title: Week-1 plan with gates and blockers · kind: normal
- provider: copilot · model: copilot-default · latency: 28.56s
- skills_loaded: none
- status: GENERATED

## Task

Owner goal: 'Plan week 1 with 2 Reels from selected products, zero spend.' Roster: 19 agents, 18 skills. Gates: no gate approved; image tool blocked; audio treatment not approved. Latest status: no posts published. Return the JSON plan with assignments (agent_id, task, gate, due, skills_needed, depends_on), escalations, blockers and a <=15-line owner summary.

## Output

{
  "week": "Week 1; dates UNKNOWN (30-day calendar not provided)",
  "goal": "Draft a two-Reel plan from selected products with zero spend.",
  "assignments": [
    {
      "agent_id": "product_sourcer",
      "task": "Verify the selected products and prepare truth blocks from owner-provided sources; mark unavailable product facts UNKNOWN. Do not spend or create links.",
      "gate": "BLOCKED until product selections and source details are available; no paid actions.",
      "due": "Day 1",
      "skills_needed": ["UNKNOWN: skill roster not provided"],
      "depends_on": []
    },
    {
      "agent_id": "competitor_scout",
      "task": "Research relevant competitors and brief the team using F1–F6 and the wearing-diaries course modules; do not copy names, stills, or captions.",
      "gate": "Use only available, verifiable sources; course materials and research inputs are UNKNOWN here.",
      "due": "Day 2",
      "skills_needed": ["UNKNOWN: skill roster not provided"],
      "depends_on": ["product_sourcer"]
    },
    {
      "agent_id": "hook_writer",
      "task": "Draft hooks for two faceless, reach-oriented Reels from verified product truth blocks; use the default non-delivery CTA, “Follow and comment — KEYWORD.”",
      "gate": "L1 draft only; no price claims, delivery promises, or unsupported product claims.",
      "due": "Day 3",
      "skills_needed": ["UNKNOWN: skill roster not provided"],
      "depends_on": ["product_sourcer", "competitor_scout"]
    },
    {
      "agent_id": "scriptwriter",
      "task": "Draft two Reel scripts based on approved hooks and verified facts; keep them faceless and avoid requiring generated images or audio treatment.",
      "gate": "L1 draft only; no publishing. Any tracked link or brand material requires disclosure review.",
      "due": "Day 4",
      "skills_needed": ["UNKNOWN: skill roster not provided"],
      "depends_on": ["hook_writer"]
    },
    {
      "agent_id": "analyst",
      "task": "Define a simple measurement plan for the two drafts; report the baseline as UNKNOWN because no posts are published and KPI ledger data was not provided.",
      "gate": "No fabricated metrics; no experiment claims without data.",
      "due": "Day 5",
      "skills_needed": ["UNKNOWN: skill roster not provided"],
      "depends_on": ["scriptwriter"]
    },
    {
      "agent_id": "dm_concierge",
      "task": "Prepare a manual response/triage draft for likely comments; do not send DMs or promise automated delivery.",
      "gate": "Draft only; owner approval required before any external message. Follow-gate test status UNKNOWN.",
      "due": "Day 6",
      "skills_needed": ["UNKNOWN: skill roster not provided"],
      "depends_on": ["scriptwriter"]
    },
    {
      "agent_id": "compliance_checker",
      "task": "Review both Reel drafts for faceless framing, public-copy price restrictions, and required ASCI/AI labels if applicable; return any FIX/BLOCK to the owning role for correction and re-check.",
      "gate": "Compliance review required before owner publish approval; no gate is approved yet.",
      "due": "Day 7",
      "skills_needed": ["UNKNOWN: skill roster not provided"],
      "depends_on": ["scriptwriter"]
    }
  ],
  "escalations": [
    {
      "issue": "Selected product details, the 30-day calendar, connector registry, KPI ledger, course materials, and agent-to-skill mapping were not supplied.",
      "owner_question": "Can you provide the selected products and source details, calendar week dates, and the missing roster/connector/ledger information?"
    },
    {
      "issue": "No approval gates are approved; image tool is blocked and audio treatment is not approved.",
      "owner_question": "Please approve or reject the completed drafts through Telegram before any publish action; should the drafts remain text-only until media access is available?"
    }
  ],
  "blockers": [
    "Product selections and verifiable source details: UNKNOWN.",
    "Calendar dates, connector statuses, KPI ledger values, and skills mapping: UNKNOWN.",
    "Image generation is blocked; audio treatment is not approved.",
    "No owner approval gate is approved; publishing and external messages remain blocked."
  ],
  "status": "DRAFT_BLOCKED — planning assignments only; no posts published, messages sent, facts verified, or spend incurred. Planned spend: INR 0.",
  "owner_summary": [
    "Week 1 plan is a draft for two reach-oriented Reels; dates are UNKNOWN.",
    "Spend planned: INR 0.",
    "Product details and the calendar were not provided, so factual briefs are blocked.",
    "Image generation is blocked; audio treatment is not approved.",
    "All drafts need compliance review and owner approval before publishing.",
    "No posts have been published; performance baseline is UNKNOWN."
  ]
}
