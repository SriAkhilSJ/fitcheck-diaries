# 17 — Agent Org Design: Converting the Human Plan into an Agent Org

**Purpose:** take the "unlimited manpower" plan from the previous step and convert it into an agent organization for `@fitcheck.diaries`, using the Orchestrator pattern (Setup → Create → Automate → Launch → Earn) from the Vaibhav Sisinty field guide.
**Date:** 2026-12-22 · **Status:** design document, not a live system · **Honesty note:** the framework is one practitioner's playbook (a podcast field guide), not validated research. Its claims (35–40 AI employees, 300 expected, OpenRouter model counts) are the guide's claims, not facts I verified. The patterns below are adapted to this business and to what an agent can actually do.

---

## Part 1 — What the framework says, and what it means for us

| Stage | The guide's idea | What it means for `@fitcheck.diaries` |
|---|---|---|
| **01 Setup** | Right model + skills + connectors + schedules. "Hire-a-human test": train the AI the way you'd train a new hire. | Give each agent a playbook, examples of good/bad output, a routing skill, and an escalation path. Our `06` SOP, `08` prompts and `09` funnel are the training manuals. |
| **02 Create** | Fluency across image, video, audio, not just text. "Sell the service, keep the software." | Content production is the service. Agents draft scripts, shot lists, captions and edit plans; humans shoot and approve. The software (our templates + data) is the asset. |
| **03 Automate** | Boss agent + specialists. You never touch the tools yourself. | A FitCheck Orchestrator routes work to pods (research, content, growth, commerce, governance). This is the org chart below. |
| **04 Launch** | Put a face on the agent; make it a product. | The storefront/link hub + DM flow + weekly report are the "face". Later: a paid tool or a D2C brand partnership dashboard. |
| **05 Earn** | Taste, judgment, distribution — the stage AI can't do for you. | This is where the money is: what to make, what to sell, who to trust. Humans keep the final word. The guide says the same ("A human decides"). |

**Verdict:** the framework is a useful *operating pattern*, not a business plan. We already ran a version of it in the research phase (one orchestrator + 9 specialist agents + QA). The next step is to run it in the *operating* phase, with much stricter human gates because money, brand and legal exposure are now involved.

---

## Part 2 — The agent org chart

```text
                 HUMAN OWNER (account access, taste, money, final publish)
                                        │
                              FITCHECK ORCHESTRATOR            (boss agent)
                     reads metrics + human goal → assigns, escalates, reports
              ┌──────────────┬──────────────┬──────────────┬──────────────┐
        RESEARCH POD     CONTENT POD     GROWTH POD     COMMERCE POD    GOVERNANCE
        Scout           Hook writer     DM concierge    Affiliate ops   Compliance
        Sourcer         Scriptwriter    Community mgr   Merchant rel.   QA auditor
        Listener        Storyboarder    Analyst         Finance/tax
                        Caption/SEO     Experimenter
                        Editor copilot
                        Outfit planner
```

The orchestrator never touches Instagram, money or product pages directly. It assigns, checks and escalates. Specialists do the work. The human approves anything external.

---

## Part 3 — Agent roster

Autonomy levels: **L0** suggest only · **L1** draft, human edits · **L2** execute reversible internal work · **L3** execute external action with human approval · **L4** autonomous with post-hoc audit (not allowed for money, publishing, DMs or legal claims).

| Agent | Input | Output | Autonomy | Human gate | KPI |
|---|---|---|---|---|---|
| **Orchestrator** | Human weekly goal, metrics, queue | Weekly plan, assignments, escalation brief | L2 | Human approves the plan | Tasks shipped without rework |
| **Competitor Scout** | 30 handles + hashtags | Weekly format brief: hooks, pacing, CTAs, disclosures | L2 | None (read-only) | Briefs used per month |
| **Product Sourcer** | Category brief | SKU shortlist with price, stock, rating, returns, commission, truth block | L1 | Human confirms final SKU | % SKUs still in stock at post time |
| **Customer Listener** | Public comments, reviews, forums | Pain-point + objection list, exact quotes | L1 | None (public data only) | Objections used in scripts |
| **Hook Writer** | Format brief + product | 10 hooks scored against a rubric | L1 | Human picks | 3s hold in test |
| **Scriptwriter** | Hook + product truth block | 20–45s Hinglish script (spoken + on-screen) | L1 | Human edits | Retention to 80% |
| **Storyboarder** | Script | Shot list with timings, overlays, safe zones | L1 | Human edits | Shots that survive editing |
| **Outfit Planner** | Owned wardrobe + verified SKUs | 5 outfit combos with fit/fabric notes | L1 | Human tries them on | Save rate |
| **Editor Copilot** | Clips + storyboard | Edit decision list, captions file, sound cues, ASCI overlay timing | L1 | Human edits and exports | Edit time per Reel |
| **Caption/SEO** | Final Reel + truth block | Caption, 3–5 hashtags, alt text, first-line disclosure | L1 | Human approves | Profile visits / reach |
| **DM Concierge** | Keyword comments, approved script | Draft replies, one private reply per comment, conversation log | L1→L3 | Human sends until proven | DM→click rate |
| **Community Manager** | Notifications | Reply drafts, engagement list, collab shortlist | L1 | Human sends | Replies/week, follows |
| **Analyst** | Dashboard exports | Weekly median-based report, Keep/Kill/Scale calls | L2 | Human decides | Decision hit rate |
| **Experiment Designer** | Hypothesis backlog | Pre-registered test card (one variable, sample, stop rule) | L1 | Human approves | Tests run/month |
| **Affiliate Ops** | Approved SKUs | Tracked links with sub-IDs, rate card, payout reconciliation | L3 | Human checks payouts | Broken links = 0 |
| **Merchant Relations** | Target D2C list | Outreach drafts, follow-ups, deal tracker | L1 | Human sends | Replies, deals |
| **Finance/Tax** | Orders, payouts | Unit economics, cash-flow, TDS/GST register | L2 | Human files | Books reconciled |
| **Compliance Checker** | Every asset before publish | PASS / FIX / BLOCK with reasons (ASCI, price claims, AI labels, licences) | L3 (can block) | Human overrides only in writing | 0 compliance misses |

---

## Part 4 — Non-negotiables

1. **Human publishes.** No agent gets the account password, payment access, or the final publish button.
2. **Human is the face.** Agents cannot shoot, try on clothes, or be trusted for on-camera presence.
3. **No invented product facts.** Prices, stock, fabric and commission come from a verified page, with a timestamp; otherwise the agent says `UNKNOWN`.
4. **One variable per test.** No agent may "improve everything" in one edit.
5. **Disclosure is a gate, not a suggestion.** ASCI label in the first caption line + on-screen for the required duration.
6. **Escalate, don't guess.** Any ambiguity in brand tone, legal terms, or a customer's message goes to the human.
7. **Log every action.** An agent without a log can't be audited, and can't be trusted with more autonomy.

---

## Part 5 — Build order (the first 5 agents)

Don't build 18 agents. Build the ones that protect money or save the most hours:

1. **Product Truth Verifier** (protects commission from returns and dead links) — start here.
2. **Competitor Scout** (feeds the content engine with observed formats).
3. **Scriptwriter + Hook Writer** (the highest-leverage creative work).
4. **Analyst** (turns posting into learning; median-based, one report/week).
5. **DM Concierge** (only draft-and-approve until metrics justify L3).

Keep human: filming, styling, final edit, publishing, pricing, contracts, customer escalations.

---

## Part 6 — Agent spec template (copy for each agent)

```text
agent_name:
job_to_be_done:            # one sentence
inputs:                     # files, links, messages, required fields
tools_allowed:              # exact tools; nothing else
output_schema:              # JSON or markdown table, with required fields
playbook:                   # the SOP/prompt/template it follows
examples:                   # 3 good, 3 bad, with why
routing:                    # when to hand off, and to whom
escalation:                 # when to stop and ask a human
autonomy_level:             # L0–L4 + why
kpis:                       # one leading, one lagging
eval:                       # 10 test cases + pass bar
log:                        # where every action is recorded
```

**Hire-a-human test applied:** if you couldn't train an intern to do the task with this spec in a week, the spec is not ready.

---

## Part 7 — How this changes the existing plan

- `07` calendar: the agent org doesn't change the posting plan; it changes who drafts what.
- `09` funnel: DM Concierge drafts, human sends; the 7-day/750-per-hour rules stay.
- `10` economics: agent inference/tool costs are a new operating line. Add them before scaling; keep the Month-1 cap ≤ ₹500.
- `11` roadmap: Week 1 builds the truth verifier and scout; automation scales only after 30 days of real data.
- `14` QA: the Compliance Checker is the agent version of the QA gate, and it can block.

**Bottom line:** "converting human to agents" is right, but incomplete. Convert *tasks* to agents; keep *taste, trust and accountability* human. The framework's own last stage says exactly that.
