<!-- agent_id=orchestrator label=01_orchestrator_plan generated_at=2026-12-24T16:29:11+00:00 provider=copilot model=copilot-default latency_s=58.203 -->
<!-- skills_loaded=orchestration-routing,experiment-performance-analysis,compliance-gate-playbook -->
<!-- tool_calls=[{"tool": "skills_list", "args": {}, "ok": true, "error": ""}, {"tool": "list_selected_products", "args": {}, "ok": true, "error": ""}, {"tool": "content_brief", "args": {}, "ok": true, "error": ""}] -->
<!-- guardrail_errors=[] -->
{
  "goal": "Create a complete, ready-for-owner-approval 17-deliverable Instagram Reel package for @fitcheck_.diaries, in a faceless, price-free, India-focused affiliate format.",
  "success_criteria": [
    "All 17 named deliverables are prepared and internally consistent.",
    "The deliverable chain is product_sourcer -> competitor_scout -> hook_writer/scriptwriter -> analyst -> dm_concierge, followed by outfit_planning and visual-production gates.",
    "Every claim is evidenced, UNKNOWN when unverified, and marked [VERIFIED], [ESTIMATE], or [HYPOTHESIS].",
    "A lookbook uses 5 looks only through the full outfit_plan -> ai_lookbook_producer -> editor_copilot -> compliance_checker chain.",
    "The package is DRAFT_PLAN_ONLY and contains no claim of publication, delivery, spend, metric verification, or approval.",
    "All external actions remain blocked pending explicit written owner approval."
  ],
  "assignments": [
    {
      "agent_id": "orchestrator",
      "task": "Maintain the 19-role routing map, dependencies, gates, approval log, and final owner handoff.",
      "deliverables": [
        "agent_handoff_log.json",
        "owner_approval_package.md"
      ],
      "required_evidence": [
        "Live 19-agent capability map",
        "Ordered 30-day qualification plan",
        "No external-action authorization"
      ],
      "tools_allowed": [
        "fs_local",
        "google_sheets read",
        "telegram_bot",
        "velona_llm"
      ],
      "skills_needed": [
        "orchestration-routing",
        "experiment-performance-analysis",
        "compliance-gate-playbook"
      ],
      "depends_on": [],
      "can_parallelize_with": [
        "competitor_scout",
        "product_sourcer"
      ],
      "gate": "owner_plan_approval"
    },
    {
      "agent_id": "competitor_scout",
      "task": "Research market opportunity and the preserved 18-Reel public baseline without inventing metrics or copying references.",
      "deliverables": [
        "research_report.md",
        "opportunity_selection.md"
      ],
      "required_evidence": [
        "Preserved baseline: 18 public Reels",
        "Snapshot date: 2026-12-24",
        "175 sampled comments",
        "Views/reach/retention/saves/shares/clicks/orders/commission=UNKNOWN"
      ],
      "tools_allowed": [
        "fs_local"
      ],
      "skills_needed": [
        "evidence-backed-research"
      ],
      "depends_on": [
        "orchestrator"
      ],
      "can_parallelize_with": [
        "product_sourcer",
        "customer_listener"
      ],
      "gate": "research_evidence_review"
    },
    {
      "agent_id": "product_sourcer",
      "task": "Validate selected SKUs, truth blocks, visual references, and evidence gaps before creative drafting.",
      "deliverables": [
        "verified_product_catalog.csv",
        "opportunity_selection.md"
      ],
      "required_evidence": [
        "Levi's white tee cloth: white, soft pure cotton, round neck",
        "Beyoung black jeans: black regular-fit, cotton lycra twill",
        "Beyoung white polo: white, poly pique",
        "No product image saved",
        "All public prices/proof/stock/ratings UNKNOWN"
      ],
      "tools_allowed": [
        "fs_local",
        "google_sheets read",
        "velona_llm"
      ],
      "skills_needed": [
        "product-affiliate-verification",
        "evidence-backed-research"
      ],
      "depends_on": [
        "orchestrator"
      ],
      "can_parallelize_with": [
        "competitor_scout",
        "customer_listener"
      ],
      "gate": "product_truth_review"
    },
    {
      "agent_id": "customer_listener",
      "task": "Summarize themes in 175 preserved comment samples and keep findings separate from 8,452 total comments.",
      "deliverables": [
        "research_report.md"
      ],
      "required_evidence": [
        "Preserved sample of 175 comments",
        "Approximate stated 2.1% sample ratio",
        "No claim of complete comment population coverage"
      ],
      "tools_allowed": [
        "fs_local"
      ],
      "skills_needed": [
        "evidence-backed-research",
        "community-management-playbook"
      ],
      "depends_on": [
        "competitor_scout",
        "product_sourcer"
      ],
      "can_parallelize_with": [
        "competitor_scout",
        "product_sourcer"
      ],
      "gate": "customer_evidence_review"
    },
    {
      "agent_id": "hook_writer",
      "task": "Draft Hinglish hooks and a 2:1 reach-to-conversion content mix, using the approved course formats only.",
      "deliverables": [
        "reel_concept.md"
      ],
      "required_evidence": [
        "Approved course formats F1-F6",
        "Faceless and no-fake-try-on constraints",
        "Price-free public-copy requirement"
      ],
      "tools_allowed": [
        "fs_local",
        "velona_llm"
      ],
      "skills_needed": [
        "content-quality-bar",
        "hook-formulas",
        "hinglish-copywriting"
      ],
      "depends_on": [
        "competitor_scout",
        "product_sourcer",
        "customer_listener"
      ],
      "can_parallelize_with": [
        "scriptwriter"
      ],
      "gate": "creative_L1_draft"
    },
    {
      "agent_id": "scriptwriter",
      "task": "Draft the final Reel script and 5-look T11 lookbook chain with faceless shots and no unapproved CTA.",
      "deliverables": [
        "reel_concept.md",
        "final_script.md"
      ],
      "required_evidence": [
        "Selected SKUs and truth blocks",
        "No prices or affiliate-link claims",
        "Default CTA is Follow and comment — KEYWORD",
        "No delivery or broadcast promise"
      ],
      "tools_allowed": [
        "fs_local",
        "velona_llm"
      ],
      "skills_needed": [
        "content-quality-bar",
        "lookbook-script-t11",
        "hook-formulas",
        "hinglish-copywriting"
      ],
      "depends_on": [
        "competitor_scout",
        "product_sourcer",
        "customer_listener"
      ],
      "can_parallelize_with": [
        "hook_writer",
        "analyst"
      ],
      "gate": "creative_L1_draft"
    },
    {
      "agent_id": "storyboarder",
      "task": "Build a faceless shotlist and label every AI concept visual for the storyboard.",
      "deliverables": [
        "storyboard.md"
      ],
      "required_evidence": [
        "Approved script",
        "Shot policy: flat-lay, hanger, chin-down on-body, hands, or phone-covered mirror",
        "AI concept labels and provenance requirements"
      ],
      "tools_allowed": [
        "fs_local",
        "velona_llm"
      ],
      "skills_needed": [
        "content-quality-bar",
        "storyboard-shotlist",
        "ai-lookbook-visual-prompts",
        "visual-asset-provenance"
      ],
      "depends_on": [
        "final_script.md",
        "outfit_plan.md"
      ],
      "can_parallelize_with": [
        "editor_copilot",
        "ai_lookbook_producer"
      ],
      "gate": "storyboard_review"
    },
    {
      "agent_id": "outfit_planner",
      "task": "Create the 5-look outfit plan using the 3 selected SKUs and other items only as explicit hypotheses or placeholders.",
      "deliverables": [
        "outfit_plan.md"
      ],
      "required_evidence": [
        "Verified selected SKUs",
        "No unverified fabric, price, stock, or wear claim",
        "5-look list",
        "Faceless styling chain"
      ],
      "tools_allowed": [
        "fs_local",
        "velona_llm"
      ],
      "skills_needed": [
        "content-quality-bar",
        "outfit-budget-rules",
        "ai-lookbook-visual-prompts"
      ],
      "depends_on": [
        "verified_product_catalog.csv",
        "reel_concept.md"
      ],
      "can_parallelize_with": [
        "scriptwriter",
        "analyst"
      ],
      "gate": "outfit_plan_review"
    },
    {
      "agent_id": "editor_copilot",
      "task": "Prepare the edit plan and editing timeline for a faceless Reel with required AI and affiliate overlays.",
      "deliverables": [
        "editing_timeline.md"
      ],
      "required_evidence": [
        "Approved storyboard",
        "AI label duration >=1/3 runtime",
        "ASCI disclosure design where applicable",
        "No banned editor or generation tool"
      ],
      "tools_allowed": [
        "fs_local",
        "velona_llm"
      ],
      "skills_needed": [
        "content-quality-bar",
        "edl-checklist",
        "storyboard-shotlist",
        "visual-asset-provenance"
      ],
      "depends_on": [
        "storyboard.md",
        "visual_assets/",
        "asset_provenance.json"
      ],
      "can_parallelize_with": [
        "storyboarder",
        "caption_seo"
      ],
      "gate": "edit_plan_review"
    },
    {
      "agent_id": "caption_seo",
      "task": "Write the final SEO caption with zero public prices, required disclosure placement, and safe keyword CTA.",
      "deliverables": [
        "final_caption.md"
      ],
      "required_evidence": [
        "First-line disclosure when tracked link or brand material appears",
        "No price/currency/MRP/discount wording",
        "No DM/link/details delivery promise",
        "Keyword CTA only"
      ],
      "tools_allowed": [
        "fs_local",
        "velona_llm"
      ],
      "skills_needed": [
        "content-quality-bar",
        "caption-seo-pack",
        "hook-formulas",
        "hinglish-copywriting"
      ],
      "depends_on": [
        "final_script.md",
        "product_truth_review",
        "affiliate funnel plan"
      ],
      "can_parallelize_with": [
        "editor_copilot",
        "experiment_designer"
      ],
      "gate": "caption_compliance_review"
    },
    {
      "agent_id": "ai_lookbook_producer",
      "task": "Define and prepare the visual asset pack for the 5-look concept using featureless faceless male visuals and provenance records.",
      "deliverables": [
        "visual_assets/",
        "asset_provenance.json"
      ],
      "required_evidence": [
        "Outfit plan",
        "No real creator face or fake try-on",
        "AI concept label plan",
        "Image-generation balance UNKNOWN",
        "Source prompts and model provenance"
      ],
      "tools_allowed": [
        "fs_local",
        "velona_llm"
      ],
      "skills_needed": [
        "content-quality-bar",
        "ai-lookbook-visual-prompts",
        "lookbook-script-t11",
        "visual-asset-provenance"
      ],
      "depends_on": [
        "outfit_plan.md"
      ],
      "can_parallelize_with": [
        "storyboarder",
        "editor_copilot"
      ],
      "gate": "media_generation"
    },
    {
      "agent_id": "dm_concierge",
      "task": "Plan a non-automated real-comment follow-gate test only; do not promise link or detail delivery.",
      "deliverables": [
        "affiliate_funnel.md"
      ],
      "required_evidence": [
        "Deployed signed webhook = infrastructure fact",
        "No real-comment live test",
        "DM opt-out and follow-gate requirements",
        "Owner approval required before test"
      ],
      "tools_allowed": [
        "fs_local",
        "velona_llm"
      ],
      "skills_needed": [
        "dm-follow-gate-playbook",
        "product-affiliate-verification",
        "hinglish-copywriting",
        "compliance-gate-playbook"
      ],
      "depends_on": [
        "analyst",
        "product_sourcer",
        "affiliate_ops"
      ],
      "can_parallelize_with": [
        "community_manager",
        "caption_seo"
      ],
      "gate": "dm_follow_gate_test"
    },
    {
      "agent_id": "community_manager",
      "task": "Prepare a non-automated comment-response plan and escalation rules.",
      "deliverables": [
        "affiliate_funnel.md"
      ],
      "required_evidence": [
        "Customer-listener themes",
        "No broadcast or auto-DM authorization",
        "Ambiguous requests routed to owner",
        "Opt-out handling"
      ],
      "tools_allowed": [
        "fs_local",
        "velona_llm"
      ],
      "skills_needed": [
        "community-management-playbook",
        "hinglish-copywriting",
        "dm-follow-gate-playbook",
        "compliance-gate-playbook"
      ],
      "depends_on": [
        "customer_listener",
        "dm_concierge"
      ],
      "can_parallelize_with": [
        "dm_concierge",
        "affiliate_ops"
      ],
      "gate": "community_plan_review"
    },
    {
      "agent_id": "analyst",
      "task": "Build the evidence gap register and pre-register baseline medians, if measurable, from actual exports only.",
      "deliverables": [
        "experiment_plan.md",
        "final_quality_report.md"
      ],
      "required_evidence": [
        "18 Reels baseline",
        "175 comment sample",
        "All performance/commerce metrics=UNKNOWN",
        "n and source unavailable",
        "No inferred conversion or reach"
      ],
      "tools_allowed": [
        "fs_local",
        "google_sheets read"
      ],
      "skills_needed": [
        "experiment-performance-analysis",
        "evidence-backed-research",
        "product-affiliate-verification"
      ],
      "depends_on": [
        "competitor_scout",
        "product_sourcer",
        "customer_listener"
      ],
      "can_parallelize_with": [
        "hook_writer",
        "scriptwriter",
        "experiment_designer"
      ],
      "gate": "data_validation"
    },
    {
      "agent_id": "experiment_designer",
      "task": "Pre-register one-variable reach-lane experiment cards with 72-hour same-age checkpoints and INR 0 spend.",
      "deliverables": [
        "experiment_plan.md"
      ],
      "required_evidence": [
        "No baseline export",
        "Primary metric UNKNOWN until export",
        "Control/test differ in one variable",
        "No paid boost",
        "No causal/viral claim"
      ],
      "tools_allowed": [
        "fs_local",
        "google_sheets read"
      ],
      "skills_needed": [
        "experiment-performance-analysis",
        "evidence-backed-research"
      ],
      "depends_on": [
        "analyst",
        "reel_concept.md"
      ],
      "can_parallelize_with": [
        "caption_seo",
        "affiliate_ops"
      ],
      "gate": "experiment_card_review"
    },
    {
      "agent_id": "affiliate_ops",
      "task": "Audit affiliate funnel status and list only Beyoung jeans/polo as affiliated=true candidates; keep Levi's pending.",
      "deliverables": [
        "affiliate_funnel.md",
        "verified_product_catalog.csv"
      ],
      "required_evidence": [
        "Beyoung jeans and polo affiliated=true",
        "Cuelinks network facts",
        "Levi's Myntra/Earnly affiliated=false/tracking pending",
        "No link activation or Earnly automation"
      ],
      "tools_allowed": [
        "fs_local",
        "google_sheets read"
      ],
      "skills_needed": [
        "product-affiliate-verification",
        "financial-reconciliation",
        "compliance-gate-playbook"
      ],
      "depends_on": [
        "product_sourcer"
      ],
      "can_parallelize_with": [
        "dm_concierge",
        "merchant_relations",
        "finance_tax"
      ],
      "gate": "affiliate_link_review"
    },
    {
      "agent_id": "merchant_relations",
      "task": "Record no merchant contact; prepare a deal note template only if an offer exists.",
      "deliverables": [
        "owner_approval_package.md"
      ],
      "required_evidence": [
        "No merchant offer supplied",
        "No contact authorized",
        "Deals tab remains unchanged"
      ],
      "tools_allowed": [
        "fs_local",
        "google_sheets read"
      ],
      "skills_needed": [
        "product-affiliate-verification",
        "compliance-gate-playbook",
        "evidence-backed-research"
      ],
      "depends_on": [
        "product_sourcer"
      ],
      "can_parallelize_with": [
        "affiliate_ops",
        "finance_tax"
      ],
      "gate": "merchant_action_gate"
    },
    {
      "agent_id": "finance_tax",
      "task": "Record INR 0 planned spend and reconcile that no commission or payout data is available.",
      "deliverables": [
        "final_quality_report.md"
      ],
      "required_evidence": [
        "Month-1 spend cap <=INR 500",
        "Planned spend INR 0",
        "Commission UNKNOWN",
        "No network report supplied"
      ],
      "tools_allowed": [
        "fs_local",
        "google_sheets read"
      ],
      "skills_needed": [
        "financial-reconciliation",
        "product-affiliate-verification"
      ],
      "depends_on": [
        "affiliate_ops",
        "analyst"
      ],
      "can_parallelize_with": [
        "merchant_relations",
        "affiliate_ops"
      ],
      "gate": "finance_spend_gate"
    },
    {
      "agent_id": "compliance_checker",
      "task": "Run an independent PASS/FIX/BLOCK audit over the complete bundle, links, DM gate, AI labels, faceless shots, price-free copy, and external-action gates.",
      "deliverables": [
        "compliance_audit.md",
        "final_quality_report.md",
        "owner_approval_package.md"
      ],
      "required_evidence": [
        "Complete artifact bundle",
        "Disclosure and AI-label plan",
        "No price/currency content",
        "No real publish/DM/spend authorization",
        "Written owner override for any BLOCK"
      ],
      "tools_allowed": [
        "fs_local",
        "google_sheets read"
      ],
      "skills_needed": [
        "compliance-gate-playbook",
        "product-affiliate-verification",
        "dm-follow-gate-playbook",
        "visual-asset-provenance"
      ],
      "depends_on": [
        "all 16 production deliverable roles"
      ],
      "can_parallelize_with": [],
      "gate": "compliance_final_gate"
    }
  ],
  "phases": [
    {
      "phase": "1. Evidence and opportunity",
      "parallel_group": [
        "competitor_scout",
        "product_sourcer"
      ],
      "ordered_after": [],
      "deliverables": [
        "research_report.md",
        "opportunity_selection.md",
        "verified_product_catalog.csv"
      ]
    },
    {
      "phase": "2. Customer evidence and first creative route",
      "parallel_group": [
        "customer_listener",
        "hook_writer",
        "scriptwriter",
        "analyst"
      ],
      "ordered_after": [
        "1. Evidence and opportunity"
      ],
      "deliverables": [
        "reel_concept.md",
        "final_script.md",
        "experiment_plan.md"
      ]
    },
    {
      "phase": "3. Lookbook and conversion planning",
      "parallel_group": [
        "outfit_planner",
        "affiliate_ops",
        "experiment_designer",
        "dm_concierge",
        "community_manager",
        "finance_tax",
        "merchant_relations"
      ],
      "ordered_after": [
        "2. Customer evidence and first creative route"
      ],
      "deliverables": [
        "outfit_plan.md",
        "affiliate_funnel.md",
        "experiment_plan.md"
      ]
    },
    {
      "phase": "4. Visual and editorial package",
      "parallel_group": [
        "ai_lookbook_producer",
        "storyboarder",
        "editor_copilot",
        "caption_seo"
      ],
      "ordered_after": [
        "3. Lookbook and conversion planning"
      ],
      "deliverables": [
        "visual_assets/",
        "asset_provenance.json",
        "storyboard.md",
        "editing_timeline.md",
        "final_caption.md"
      ]
    },
    {
      "phase": "5. Independent final audit",
      "parallel_group": [
        "compliance_checker"
      ],
      "ordered_after": [
        "4. Visual and editorial package"
      ],
      "deliverables": [
        "compliance_audit.md",
        "final_quality_report.md",
        "agent_handoff_log.json",
        "owner_approval_package.md"
      ]
    }
  ],
  "tool_plan": {
    "skills_list": "orchestrator: read-only capability discovery already completed",
    "list_selected_products": "orchestrator and product_sourcer: read-only selected-SKU confirmation already completed",
    "content_brief": "product_sourcer, outfit_planner, and ai_lookbook_producer: read-only product brief already completed",
    "fs_local": "read-only file/calendar/ledger/context access only; no write or external action",
    "google_sheets": "read-only access by analyst, affiliate_ops, finance_tax, merchant_relations, and compliance_checker; no ledger writes",
    "telegram_bot": "orchestrator only for owner-plan reporting and approval capture; no publishing or DM",
    "velona_llm": "draft and routing support only; no external actions"
  },
  "conflict_resolution": [
    "Role conflicts are escalated to the orchestrator with both options and no silent selection.",
    "Compliance BLOCK or FIX plus re-check is mandatory; a FIX is returned to its owning agent and then compliance_checker.",
    "Owner-written approval is required for any external action, spend, DM test, publish, link activation, or paid merchant action.",
    "Ambiguous legal, brand, payout, price, or customer messages are escalated to the owner.",
    "The next owner decision does not transfer to a specialist."
  ],
  "rejection_criteria": [
    "Any missing or invented fact.",
    "Any claimed view, reach, sale, commission, verified price, stock, rating, or product relationship.",
    "Any public price or currency in copy or visuals.",
    "Any unlabelled AI concept visual or fake try-on.",
    "Any DM/link/details delivery promise before a real-comment follow-gate test PASS.",
    "Any publish, DM, spend, account change, link activation, merchant contact, or gate change not explicitly approved.",
    "Any 4-variable or uncontrolled experiment.",
    "Any missing named deliverable or broken handoff chain.",
    "Any compliance BLOCK without owner-written override and re-check.",
    "Any output claiming execution or approval that has not occurred."
  ],
  "blockers": [
    {
      "type": "BLOCKED_CONNECTOR",
      "detail": "Instagram Insights scope is missing; views, reach, retention, saves, shares, clicks, orders, and commission are INACCESSIBLE."
    },
    {
      "type": "BLOCKED_CONNECTOR",
      "detail": "No Instagram publish or comment connector authorization exists."
    },
    {
      "type": "BLOCKED_CONNECTOR",
      "detail": "No DM send authorization exists despite a signed-event-tested webhook."
    },
    {
      "type": "NEEDS_OWNER_APPROVAL",
      "detail": "No real-comment live follow-gate test has passed."
    },
    {
      "type": "NEEDS_EVIDENCE",
      "detail": "No saved product images exist for the three selected SKUs."
    },
    {
      "type": "NEEDS_EVIDENCE",
      "detail": "Image-generation balance is UNKNOWN."
    },
    {
      "type": "BLOCKED_LINK",
      "detail": "Levi's Myntra/Earnly link is affiliated=false and tracking is pending."
    },
    {
      "type": "SPEND_CAP",
      "detail": "No paid action is authorized; planned spend is INR 0."
    },
    {
      "type": "NO_DATA",
      "detail": "The account has 0 posts, no verified 30-day performance data, and no approved 30-day experiment baseline."
    }
  ],
  "owner_decisions_needed": [
    {
      "issue": "Approve the DRAFT_PLAN_ONLY qualification package and the exact 30-day data wait/owner-gated package scope.",
      "owner_question": "Approve this plan for drafting with all external actions, spending, publishing, DM, and link activation remaining blocked?",
      "priority": "one_next_owner_decision"
    },
    {
      "issue": "Real-comment follow-gate test",
      "owner_question": "Authorize the real-comment test when the package reaches compliance PASS?"
    },
    {
      "issue": "Tracked link activation",
      "owner_question": "Authorize verification or activation of the Levi's tracking link and campaign social permission?"
    },
    {
      "issue": "Image generation",
      "owner_question": "Confirm image-generation budget and approve the first paid or externally hosted asset action only after a separate spend decision?"
    },
    {
      "issue": "Instagram publishing",
      "owner_question": "Approve each final Reel and publish action only after owner approval?"
    }
  ],
  "status": "DRAFT_PLAN_ONLY"
}
