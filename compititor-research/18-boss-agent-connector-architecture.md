# 18 — Boss Agent: Connector Architecture & End-to-End Capability

**Date:** 2026-12-22 · **Built from:** the Orchestrator field guide (Stage 03: "One boss agent takes instructions … hands work to specialists") applied to `@fitcheck.diaries`.
**Code:** `boss-agent/` (Python, standard library only) · **Runbook:** [19-boss-agent-setup-and-runbook.md](19-boss-agent-setup-and-runbook.md)

> **Honest scope:** the boss agent is wired end to end **as far as connectors exist**. Local drafting works today; product verification and media are available through the boss agent's own tools behind approval gates; publishing and metrics are **not connected** until an authenticated Instagram account exists. This file says exactly which is which.

---

## 1. What the field guide asked for vs. what exists here

| Guide (Stage 03 / 04) | Here | Status |
|---|---|---|
| One boss agent on Slack or a phone call | The orchestrator is this chat + `run_boss_agent.py`; Slack/call interface not connected | Partial |
| Hands work to specialists | Task graph: 87 steps/week across 7 day pods + 3 week-level steps | Working |
| Specialists: social, code, computer, content, business | Connectors map to agents: Research, Product Sourcer, Scriptwriter, Caption, DM Concierge, QA, Media, Editor, Analyst | Working / partial |
| "Hire-a-human test": train the AI like a new hire | Each step reads the calendar/SOP and produces a draft artifact with a QA gate; examples and escalation rules live in `06`/`08`/`09` | Working (specs only, not evaluated) |
| A human keeps the last word | Approval gates + human-only publish + `DRAFT` stamps on every card | Enforced |
| Connectors / schedules | `connectors.json` registry + `/schedule`-able CLI; scheduler tool available | Working |

---

## 2. Connector inventory (24 connectors; snapshot 2026-12-22)

Status: **available** = callable now · **needs_auth** = exists but needs the user's account · **missing** = no connector · **excluded** = deliberately not used.

### Available (12)

| Connector | Kind | Runtime | What the boss agent can do | Gate |
|---|---|---|---|---|
| `fs_local` | local | Python | Read calendar/data, write plan, day cards, reports | none |
| `web_search_fetch` | web | agent | Public research, page reads | read |
| `browser_web` | browser | agent | Open merchant/Instagram pages, snapshot, click, screenshot (product truth verification) | `product_truth` |
| `windows_desktop` | desktop | agent | Operate desktop apps if needed | action |
| `scheduler` | scheduler | agent | Schedule recurring review prompts/scripts | action |
| `supabase_db` | database | agent | Store calendar, SKU truth, metrics, DM log (needs a project) | action |
| `media_image` | media | agent | Graphic cards and labelled styling concepts only | `media_generation` |
| `media_video` | media | agent | Short AI video; commercial-safe check first | `media_generation` |
| `video_extract` | video | agent | Transcript + keyframes of competitor Reels and own exports | read |
| `hyperframes` | video | agent | Render captions/motion graphics from HTML | `edit_export` |
| `context7_docs` | docs | agent | Current library/API documentation | read |
| `vibe_check` | review | agent | Sanity-check plans | read |

### Needs auth (4)

| Connector | What it unlocks | How to connect |
|---|---|---|
| `instagram_publish` | Publish/schedule Reels and carousels | Instagram Professional account + Meta Graph API app with `instagram_content_publish` (review required), or an approved third-party scheduler |
| `instagram_insights` | Views, reach, saves, shares, profile visits | Same Graph API app with `instagram_manage_insights` |
| `instagram_dm` | Read/send DMs, private replies | Messenger API for Instagram permissions; practical alternative is a comment-to-DM tool (Wishlink Engage, LinkDM, etc.) |
| `whatsapp_cloud` | Reminders/alerts over WhatsApp | WhatsApp Business Cloud API + approved templates |

### Missing (7)

`affiliate_wishlink`, `affiliate_earnkaro`, `affiliate_cuelinks`, `affiliate_admitad`, `merchant_d2c`, `payments_tax`, `slack_or_call` — dashboards, email, bank/UPI and a chat interface. All are manual/export steps for now.

### Excluded (1)

`deepx_google_flow` — Google Flow is excluded by project policy and never called.

---

## 3. How the cycle works

```text
run_boss_agent.py --week 1 [--approve GATE ...]
        │
        ▼
week_setup ──► week_research ──► week_plan
        │
        ▼  for each of the 7 days
day_brief → truth → hooks → script → caption → dm → qa → media → edit → publish → measure → day_card
        │
        ▼
week_review (weekly_review.md + status.json)
```

Each step is checked against the registry **before** it runs:

| Condition | Result | Meaning |
|---|---|---|
| connector `excluded` | `EXCLUDED` | policy block |
| connector `missing` / `needs_auth` | `BLOCKED_CONNECTOR` | real-world step the agent cannot do yet |
| approval gate not passed | `BLOCKED_APPROVAL` | waiting for the human to say yes |
| connector is agent-runtime and no local handler | `AGENT_READY` | queued for the boss agent's own tools |
| local Python handler | `DONE` | artifact written to the run directory |

**Why no silent fallbacks:** a fake "published" or "verified" line would corrupt the learning loop and the commission math. Blocked is the truthful state.

---

## 4. What one Week-1 run actually produces

Default run (no approvals):

| Status | Count | Examples |
|---|---:|---|
| `DONE` | 53 | 7 day cards with 5 hooks, script skeleton, caption draft, DM draft, QA checklist, edit brief; plan + format evidence + weekly review |
| `BLOCKED_APPROVAL` | 21 | 7 × product truth (`browser_web`), 7 × media (`media_image`), 7 × edit (`hyperframes`) |
| `BLOCKED_CONNECTOR` | 14 | 7 × publish, 7 × measure (`instagram_*` not connected) |

With `--approve product_truth`: the 7 browser steps become `AGENT_READY` (the boss agent can now open the merchant pages to verify each SKU), media/edit still wait on their own gates, publish/measure remain blocked.

**Draft guardrails already enforced in code/tests:**
- DM drafts only for genuine `Comment \`KEYWORD\`` CTAs — debate prompts (`Comment 1 or 2`) and "Comment specs" are explicitly not treated as DM keywords.
- Captions carry a `[DISCLOSURE …]` placeholder; QA says **DRAFT — not passed**.
- No day is published, no metric is invented, no view count is estimated.
- Week-1 calendar proof: 30/30 days parsed; pillar counts 8/8/6/5+3.

---

## 5. Agent → connector map (the "org chart with no salaries")

| Agent | Main connector | Gate | Autonomy |
|---|---|---|---|
| Orchestrator | `fs_local` + this chat | none | L2 |
| Scout | `video_extract`, `web_search_fetch` | read-only | L2 |
| Product Sourcer | `browser_web` | `product_truth` | L1 |
| Hook / Script / Caption / DM | `fs_local` | none (draft only) | L1 |
| Compliance | `fs_local` + rules | can block | L3 (block only) |
| Media | `media_image`, `media_video` | `media_generation` | L1 |
| Editor | `hyperframes` | `edit_export` | L1 |
| Analyst | `instagram_insights` (needs auth) | none | L2 |
| Affiliate Ops | dashboard exports (missing) | none | L1 |

---

## 6. How to close the remaining gaps

1. **Instagram** — convert `@fitcheck.diaries` to a Professional account, create a Meta app, request `instagram_basic`, `instagram_content_publish`, `instagram_manage_insights`; App Review may take days. Until then, publish manually.
2. **Affiliate networks** — sign up (Wishlink, EarnKaro, etc.), export commission reports weekly; the agent can reconcile CSVs when they exist.
3. **WhatsApp / Slack boss** — optional; the chat + weekly report works without them.
4. **Never** share passwords in chat; tokens go in environment variables and are not committed.

**Bottom line:** the boss agent now runs one full weekly cycle end to end in draft form and refuses to pretend beyond its connectors. That is the correct failure mode for a money-making system.
