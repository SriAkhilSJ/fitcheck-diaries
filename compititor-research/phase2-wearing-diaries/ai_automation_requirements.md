# AI Automation Requirements — Phase 2 (Design Specification Only)

**For:** FitCheck `@fitcheck_.diaries` "AI employee" system (Telegram boss bot + 19 agents)  
**Date:** 2026-12-24 (UTC) · **Status:** **DESIGN ONLY — no code, configuration, connector, webhook, publishing, DM, spend or account change is made or authorized by this document.**  
**Purpose:** define what the automation must do to turn the Phase 2 evidence, strategy and 30-day experiment plan into safe, auditable work — and what it must refuse to do.

**Labels used:** `[VERIFIED]` checked in the repo/runtime state as of 2026-12-24; `[REQUIREMENT]` mandatory design rule for future implementation; `[HYPOTHESIS]` untested assumption; `[UNKNOWN]` not yet verified live.

---

## 1. Baseline the design must fit (verified repo/runtime state)

| Area | Current state (2026-12-24) | Implication for Phase 2 automation |
|---|---|---|
| Agent system | 19 agents: Orchestrator + 18 specialists; `boss_agent/agent_specs.py`, `TOOL_ALLOWLIST`, `run_tool`, `tool_loop.py` | Any new tool/agent capability must update spec **and** allowlist together; never call an unallowlisted tool. |
| Competitor Scout allowlist | Exact 7 tools: `reel_discovery`, `research_evidence`, `video_extract`, `inspect_frames`, `audio_transcribe`, `save_research_report`, `web_search_fetch`; failed calls logged to `state/tool_failures.log` | Phase 2 analysis must use these research artifacts; no silent tool failure claims. |
| Gates | `product_truth`, `media_generation`, `edit_export`, `external_publish`; owner-only `/approve` / `/reject` in Telegram bot | No agent self-approval; no publish without `external_publish`; current `external_publish` is **not** approved. |
| Publishing | `boss_agent/publisher.py` validates `release.json` (compliance PASS, AI label, zero-price caption, ≤2200 chars); `/publish` requires gate; `/publish dry` only validates | Future automation must keep validation fail-closed and approval invalidation; no auto-posting. |
| Product boundary | Content briefs for the 7 content agents are **price-free and link-free**; private Truth/link data is restricted to product_sourcer, affiliate_ops, dm_concierge, compliance_checker, analyst, finance_tax, merchant_relations | Content agents must never see prices or private links; only price-free briefs enter creative generation. |
| Selected products & links | `levis_white_tee`, `beyoung_black_jeans`, `beyoung_white_polo`; 2 Cuelinks links `affiliated=true`; 1 Myntra merchant page link has Earnly tracking pending | Tracked vs pending links must be separated; no commission attribution for the pending link. |
| Auto-DM backend | Supabase `ig-dm-webhook` deployed; comment → one private reply with single `DONE` → `DONE` postback → `is_user_follow_business` → links only if following, silent otherwise; `STOP`/`DELETE` opt-out, `START` opt-in; ordinary DMs ignored; fail-closed signature; dedupe through `dm_events` | This is the **only** automatic external messaging path. No second auto-DM, keyword-specific blast, cold outreach or manually triggered bulk DMs. |
| DM live verification | Backend verified with signed synthetic events; **no real comment test yet** because there are 0 published Reels | Treat comment→DM as implementation-ready but **not live-proven**; no public link promise until a real comment test passes after owner approval. |
| Instagram state | 0 posts; Reel v0.2 parked because owner rejected its TTS audio; `instagram_manage_insights` not connected; Meta App Review Allowed-usage screencasts pending; `instagram_manage_comments` advanced access still pending/disabled at last check | No Insights metrics; no scraping workaround; no assumption that comment automation/read API is fully available. |
| Text brain | Default `TEXT_PROVIDERS=copilot,opencode` with fallback; per-agent tier routing; no provider guaranteed | Drafts need human gates; LLM outputs cannot be evidence. |
| Image/audio budget | Image generation/tool status has cost dependencies; owner rejected announcer TTS; paid APIs need explicit owner opt-in/key and budget; local/free audio is default; no silent paid fallback | Automation must check `image_tool_status` / provider status and block rather than silently switching to a paid route or plan upgrade. |
| Tests | 248 offline tests pass at Phase 1/priority-fix baseline | Future implementation must add tests for each new requirement and keep offline suite green. |

---

## 2. Requirement modules

### A. Research grounding and evidence automation

| ID | Requirement (`[REQUIREMENT]`) | Acceptance check |
|---|---|---|
| **AR-01** | **Evidence ledger for every research claim.** Every claim must store: claim ID, exact text, label (`VERIFIED`/`TOOL ESTIMATE`/`INTERPRETATION`/`HYPOTHESIS`/`UNKNOWN`), source type, reel ID/URL if applicable, evidence file path, timestamp start/end if applicable, confidence, limitations/notes and date. Reuse/extend `boss_agent/evidence.py` schema; do not store claims without provenance. | Validator rejects a claim missing any required field or carrying an invalid label. |
| **AR-02** | **Timestamp verification.** Every cited Reel timestamp must match an interval present in a preserved evidence source (e.g., Phase 1 timeline JSON row / frame timestamp / transcript segment). No timestamp may be generated from memory or inferred from narrative. | A deliberately wrong interval fails validation; all Phase 2 citations pass `scripts/validate_phase2.py`. |
| **AR-03** | **No fabricated or unsupported metrics.** The system must never output/aggregate views, reach, impressions, retention, saves, shares, clicks, orders, revenue or audience percentages without a connected, dated source. If unavailable, write `UNKNOWN` / `INACCESSIBLE` (not 0, not an estimate). | String/semantic guard test blocks unqualified “reach/views/sales/conversion rate” claims in research drafts; reports point to source or `UNKNOWN`. |
| **AR-04** | **Phase 1 evidence is immutable.** Automation must treat `compititor-research/phase1-wearing-diaries/` as read-only input. Phase 2 outputs are additive under `phase2-wearing-diaries/`. Never overwrite or “correct” source evidence in place. | Attempt to write outside an approved output folder is blocked/flagged; git diff leaves Phase 1 unchanged. |
| **AR-05** | **Public-data access and privacy.** Research tools may use public pages/URLs only; no login bypass, no private-account access, no credential/cookie reuse; strip usernames and PII from deliverables; no raw commenter handles. | Output scanner finds no usernames/PII fields; access logs show no browser login/cookie for research. |
| **AR-06** | **Coverage honesty.** Calculations must use explicit numerators/denominators and show inaccessible gaps (e.g., 24 grid items = 23 own + 1 sister; 149 − 23 = 126 older own posts; views 0/18). Do not call a partial sample complete. | Coverage report arithmetic validates; no “all posts” phrasing without a denominator. |
| **AR-07** | **Tool failure is a first-class result.** Research tool failures/empty results are logged (`state/tool_failures.log`; no secrets/args) and must not be cited as successful evidence. A failed `video_extract` cannot become “no speech”; an unobserved AI label is recorded as not observed/unknown, not false. | Ledger status stays `UNKNOWN`/`failed`; test verifies failure log and no fabricated evidence. |
| **AR-08** | **Hypothesis and experiment registry.** Store hypotheses in a versioned JSON with status, evidence, confounds, primary metric, guardrail, decision rule and linked experiment. Store experiment rows with day, block, pair, arm, single variable, hypothesis IDs, approvals and status. Every content brief must reference one hypothesis/experiment row. | Schema validation; duplicate IDs, orphan references, unbalanced arms or multi-variable blocks fail. |
| **AR-09** | **No causal language from observational data.** Reports and agent outputs must use association/interpretation wording; “caused”, “because of”, “proves”, “viral”, “guaranteed”, “will convert” are blocked unless a pre-registered test supports a narrow directional statement. | Lint/review rule catches forbidden causal/guarantee phrases in generated research and captions. |

### B. Content pipeline and compliance automation

| ID | Requirement (`[REQUIREMENT]`) | Acceptance check |
|---|---|---|
| **AR-10** | **Price-free public content is a hard invariant.** No currency symbol/code, numeric price, “under [amount]” phrasing, discount rate/amount, “sale price” or discount amount in public captions, scripts, storyboards, overlays, alt text, hashtags, voiceover text, thumbnails or public pinned comments. Internally, exact prices may exist only in the restricted Truth layer and must never enter the content-brief payload. | Content validator rejects any price pattern; test confirms content agents receive a brief with no price/link fields. |
| **AR-11** | **Forbidden wording and claims.** Public content must not use “cheap/sasta” or equivalent derogatory budget terms, body shaming, “guaranteed”, “best/#1” (without verifiable basis), income/earnings promises, medical/health claims, fake urgency/scarcity, or unverified fabric/stock/product claims. | Regex + reviewer checklist block; unit tests cover each category. |
| **AR-12** | **Faceless, no fake try-on.** Storyboard/visual prompts must include only allowed faceless shots or AI concept visuals; block any prompt/asset script that requests the creator's face/identity, a random real face, borrowed try-on footage, a fake personal wear test, or an AI image represented as the exact product. | Storyboard/asset validator blocks disallowed shot types and prompt keywords; human review spot-check. |
| **AR-13** | **AI labelling.** Any Reel/Pin/script that uses AI-generated visuals must carry: (a) on-screen “AI concept” label for ≥1/3 runtime (or every frame/card if static), (b) caption “AI concept visuals” disclosure, (c) platform AI-content label when publishing. Missing any → block. | Compliance test on `release.json`, caption and frame/overlay manifest; an unlabeled AI run fails. |
| **AR-14** | **ASCI affiliate disclosure.** If a tracked link or brand material appears, require a clear affiliate disclosure in the **first caption line** and an on-screen disclosure for **≥1/3 runtime**; if only a DM link exists later, still disclose the material connection when the public post promotes it. Do not hide disclosure after “more” or hashtags. | Compliance gate checks first line and overlay schedule; failing draft cannot be published. |
| **AR-15** | **Pre-registered CTA pattern and no premature DM promise.** Each Reel uses its pre-registered CTA: one simple ask on reach Reels, or **`Follow and comment — KEYWORD`** on keyword Reels (two explicit actions: follow + one keyword comment). A link/delivery promise (`link DM mein`, “fit details in DM”) is allowed only if the real-comment auto-DM test status is `PASS` and the segment/link is owner-approved. Otherwise CTA must remain non-delivery (save, comment-your-pick, or `Follow and comment — KEYWORD`) with no delivery implication. | Validator inspects CTA text + DM-test status flag; mismatch or delivery wording without PASS fails. |
| **AR-16** | **Visual asset provenance.** For each asset record: source (owned photo / generated AI / licensed), model/tool used, prompt/version, rights status, AI/non-AI flag, product-truth match (if any), approval gate. No competitor images, logos, audio or captions; no merchant images without permission. | Asset manifest schema check; missing provenance or unresolved rights blocks `media_generation`/`edit_export`. |
| **AR-17** | **Audio governance.** No reuse of the rejected TTS style; no paid TTS/voice-clone/ElevenLabs call without explicit opt-in, configured key and owner approval; no silent provider switch; no auto plan upgrade; default to local/free or owner-recorded/approved audio. Audio provider failures return an explicit error, never a paid fallback. | Provider status test; `ELEVENLABS_STT_ENABLED` off + no key → paid call impossible; quota errors never retried. |
| **AR-18** | **Experiment lock inside the brief.** Each content brief must carry `experiment_id`, `pair_id`, `arm`, `primary_variable`, `held_constant_fields`, `primary_metric`, `guardrail`, `72h_due_at`. Changing any held-constant field or CTA/hook/format outside the arm variable requires a new experiment row and owner re-approval. | Brief generator + validator compare arm spec; deviation flag blocks or requires explicit “deviation log”. |
| **AR-19** | **Caption/SEO rules.** Generate Hinglish/English caption with first-line disclosure (where needed), compact list, one pre-registered CTA pattern (e.g., `Follow and comment — KEYWORD`), 3–5 relevant hashtags, no wall of keywords, no copied text, alt text for static assets. Hashtag count and forbidden patterns validated before gate. | Caption validator tests pass for samples; 6 hashtags or price pattern fails. |

### C. Approval, publishing and human oversight

| ID | Requirement (`[REQUIREMENT]`) | Acceptance check |
|---|---|---|
| **AR-20** | **Owner-only approval with artifact binding.** Gates are approved only through the owner-authenticated Telegram flow; approvals bind to exact artifact hashes (caption, script, storyboard, asset manifest, `release.json`). Any change after approval invalidates it and re-opens review. | Test: approve then edit caption → publish blocked until re-approval. |
| **AR-21** | **No automatic publishing.** No scheduler, agent, retry or “autonomy” level may call publish without `/approve external_publish` and owner `/publish`. Autonomous draft cycles may prepare files only. `/publish dry` is allowed for validation; no background posting. | Code path test: publish without gate fails; scheduler never calls publisher. |
| **AR-22** | **Release validation fails closed.** `publisher.py` must hard-fail if compliance status is not PASS, AI label missing, price found, disclosure missing, media missing/unrenderable, platform quota/invalid token, or caption exceeds platform limit. Do not bypass validation to “keep the calendar on time”. | Inject failed fixture → publish refused with reason; no partial post. |
| **AR-23** | **Creator approval of experiment execution.** Moving from planned to live (especially any future delivery-CTA variant) requires owner approval and explicit check of prerequisites (audio approved, DM live test PASS, tracked link approved; current E2/E3 rows use non-delivery `Follow and comment — KEYWORD` with no delivery promise). A blocked prerequisite stops the block; it does not silently switch arms or remove disclosure. | Experiment-start gate checks status; attempts to start a delivery-CTA variant without PASS flag fail. |

### D. DM, affiliate links and customer safety

| ID | Requirement (`[REQUIREMENT]`) | Acceptance check |
|---|---|---|
| **AR-24** | **Only one automatic external sender.** The hardened Supabase edge function is the sole automated DM path: comment → **one** private reply with **one** `DONE` button; `DONE` postback → `is_user_follow_business`; links only when true; unknown/not-following = silent `blocked_not_following`; ordinary DMs ignored; `STOP`/`DELETE` opt-out; `START` opt-in; invalid signature rejected; duplicate events deduped. No legacy `GET_LINK`, no cold DMs, no bulk sends, no unapproved templates. | Existing signed-event test suite plus live real-comment test after owner-approved post; test every status: follow true, false, unknown, opt-out, opt-in, duplicate, ordinary DM. |
| **AR-25** | **No live link promise before real-comment verification.** Public CTA that implies link delivery must remain disabled until a real comment on an owner-published Reel passes: reply sent → DONE → follow check → link delivered/blocked correctly → `dm_events` clean. Until then only non-delivery CTAs or explicit drafts are allowed. | Experiment status `dm_live_test` must be `PASS`; otherwise CTA validator blocks link implication. |
| **AR-26** | **Link readiness and attribution split.** DM links only from owner-approved, verified set. Maintain `affiliated` flag and tracking status per link. Only `affiliated=true` links can be reported with click/order/commission data. Pending-tracking link must be labelled untracked and excluded from affiliate performance claims. No unapproved link shortening, coupon or brand deal. | `links.json`/DM config sync validation; report separates tracked vs untracked; Cuelinks `affiliated=true` check before earning claim. |
| **AR-27** | **Message privacy and minimisation.** Store only fields needed for operation/audit (platform-scoped IDs, status, timestamps, error codes); do not copy private message text into research deliverables or logs; never print tokens; redact secrets; respect opt-out immediately; no sale/sharing of DM data; no phone/email collection. | Log scan for tokens/PII; opt-out test; data dictionary review. |
| **AR-28** | **No spend or billing changes by agents.** No API plan upgrades, paid model purchases, ad spend, boosted posts or paid tools without explicit owner approval and budget. Default free/local. Keep cost/provider status observable via health checks; treat 401/402/429 as stop conditions, not retry-with-paid-fallback triggers. | Config/payment path absent or gated; test simulates 402/429 and confirms no fallback/retry loop. |

### E. Measurement, analysis and experiment closure

| ID | Requirement (`[REQUIREMENT]`) | Acceptance check |
|---|---|---|
| **AR-29** | **Own-media snapshot collector.** After a Reel is published, record 72h (+/−1h) snapshot of own media `like_count` and `comments_count` from `instagram.py recent_media`-equivalent; store timestamp, post ID, experiment/pair/arm, caption/asset hash. Do not call these views or reach. | Snapshot fixture matches post/arm; missing post flagged, not zero. |
| **AR-30** | **Insights are blocked, not faked.** `instagram_insights` step must return `BLOCKED_CONNECTOR` / `INACCESSIBLE` until `instagram_manage_insights` is granted. Do not synthesize views/reach/saves/shares/hold. When granted, add metrics in a new pre-registered cycle; no back-filling historical values. | Existing `handlers.py` behavior covered by test; report shows `INACCESSIBLE`; no numeric placeholder. |
| **AR-31** | **Honest experiment evaluator.** Compare matched pairs at same age; report raw likes/comments, pair-level differences, median lift, n, guardrail, confounds and missing data. Apply the pre-registered 3-pair rule only; classify as `supported-directional`, `not supported`, or `inconclusive`; never use “significant”, “proven”, “viral” or “winner-takes-all”. | Evaluator on synthetic fixtures returns correct classification including small-n inconclusive case; no significance language. |
| **AR-32** | **Funnel event reporting.** Pull DM stage counts from `dm_events` only after live test; pull Cuelinks metrics only for tracked links and if the report/API is actually available; label every metric with source, date, window, n and missing stages. Never present comment count as link-delivery count. | Report schema requires source/date/n; missing data labelled `UNKNOWN`/`INACCESSIBLE`. |
| **AR-33** | **Audit trail and reproducibility.** Log every research parse, hypothesis change, brief generation, asset generation, gate decision, publish, DM event summary and metric snapshot with timestamp and actor (agent/owner); keep raw Phase 1 evidence linked, no silent overwrites. Reports reproducible from saved artifacts. | Audit log entries exist for each action; rerun produces identical numbers/citations; no orphan artifact. |

---

## 3. Proposed data objects (future implementation; not created now)

| Object | Minimum fields (design) | Owner agent/function |
|---|---|---|
| `Claim` | `claim_id`, `text`, `label`, `source_type`, `reel_id`, `evidence_path`, `start_s`, `end_s`, `confidence`, `limitations`, `created_at` | competitor_scout / analyst; validated centrally |
| `Hypothesis` | fields already in `hypothesis_database.json` | experiment_designer; owner approves changes |
| `ExperimentBlock` | `experiment_id`, `title`, `variable`, `pairs`, `days`, `primary_metric`, `guardrail`, `status`, `approval_id` | experiment_designer / orchestrator |
| `ExperimentPost` | row from `30_day_experiment_plan.csv` + `brief_id`, `asset_hash`, `caption_hash`, `posted_at_utc`, `snapshot_due_at_utc`, `status` | orchestrator / analyst |
| `ContentBrief` | `brief_id`, `experiment_id`, `pair_id`, `arm`, `hook`, `script`, `storyboard`, `format`, `cta`, `disclosures`, `held_constant_fields`, `ai_visual_required`, **no prices/private links** | hook_writer → scriptwriter → storyboarder → outfit_planner / caption_seo / AI lookbook producer |
| `Approval` | `gate`, `artifact_hash`, `approved_by`, `approved_at`, `expires/invalidated_by` | owner via Telegram handler only |
| `AssetManifest` | `asset_id`, `type`, `source`, `rights`, `ai_flag`, `prompt_version`, `model`, `hash`, `truth_ref` if SKU | ai_lookbook_producer / editor_copilot / product_sourcer |
| `MetricSnapshot` | `post_id`, `arm`, `captured_at`, `hours_since_post`, `like_count`, `comments_count`, `source`, `views/reach/saves/shares = INACCESSIBLE` unless insights connected | analyst |
| `DMEventSummary` | `event_type`, `status`, `count`, `window`, `source=dm_events` (aggregated; avoid PII) | analyst / dm_concierge |
| `DecisionLog` | `experiment_id`, `result`, `median_lift`, `n`, `confounds`, `decision`, `owner_approved` | analyst → owner via Telegram |

---

## 4. Agent responsibility matrix (design intent; no allowlist changes now)

| Agent | Phase 2-3 responsibility | Must not / tool boundary |
|---|---|---|
| **Orchestrator** | Route work, enforce gates, assemble weekly status for owner | No publish; no self-approval; no unallowlisted tools |
| **Competitor Scout** | Preserve Phase 1/2 evidence; no new claims beyond public-data tools | Only 7 allowlisted research tools; failures logged; no login bypass |
| **Customer Listener** | Theme summaries from public comments (no usernames) | No PII export; no automated DM scraping; read-only |
| **Product Sourcer** | Verify selected SKUs/prices in Truth layer; produce price-free public brief view | Private Truth only; content agents never receive prices |
| **Affiliate Ops** | Verify links, `affiliated=true`, campaign terms, tracking status | No spend, no unapproved partner outreach, no earnings claims |
| **Hook Writer** | Draft hook arms for assigned experiment/hypothesis | Content-brief inputs only; no price/link; no variable drift |
| **Scriptwriter** | 20–45 s Hinglish VO/caption script, faceless, one pre-registered CTA pattern | No pricing, no unsupported claims, no rejected audio style |
| **Storyboarder** | Allowed faceless shots, frame-1 visual, AI disclosure placement | No face/fake try-on/blank cold open unless explicitly tested |
| **Outfit Planner** | Concepts using selected/generic pieces, no brand-logos on AI, no fake product | Truth/fabric claims only from verified docs |
| **AI Lookbook Producer** | Generate concept images only after `media_generation`; manifest prompts/sources | Check `image_tool_status`; no paid upgrade; label AI |
| **Editor Copilot** | Assemble edit, caption/overlay schedule, disclosure ≥1/3 runtime, captions for sound-off | No publish; media/audio must be owner-approved; no CapCut/Google Flow (excluded) |
| **Caption / SEO** | Caption formula, 3–5 hashtags, alt text, disclosures | No price, no keyword stuffing, no copied competitor text |
| **DM Concierge** | Draft/support DM copy and test scenarios | Cannot send live DMs directly; only approved webhook sends; no new auto-DM path |
| **Compliance Checker** | Blocking preflight on all AR-10–16 rules; evidence of PASS/FAIL | Must not be bypassed by orchestrator; unresolved = fail |
| **Analyst** | 72h snapshots, honest experiment evaluation, missing metrics as `INACCESSIBLE` | No invented views/reach; no causal claims; read/write only approved report files |
| **Experiment Designer** | Pre-register hypotheses/pairs/decision rules, lock held-constant fields | Owner approves experiment start; no changes after seeing data |
| **Community Manager** | Flag themes/questions for owner; prepare reply drafts if asked | No auto-replies on Instagram; Telegram owner interface only |
| **Finance / Tax** | Track costs/revenue only from actual invoices/reports | No forecasts presented as actual; no billing changes |
| **Merchant Relations** | Draft outreach only; owner sends | No auto-outreach, no spend, no rate commitments |

---

## 5. Required tests before any future implementation is considered live

These are acceptance requirements for a later engineering task; **they were not implemented in Phase 2**.

1. **Evidence:** fabricated reel ID, invalid label, missing source and mismatched timestamp each fail validation; valid Phase 2 docs pass.
2. **Price/compliance:** price symbol/amount, forbidden budget slur, missing AI label, missing ASCI disclosure, face/fake-try-on prompt, unverified product claim, health claim and 6 hashtags each make `compliance_status=FAIL`.
3. **Approval binding:** editing caption/asset after gate approval invalidates it; `/publish` without gate fails closed; no scheduler path invokes publish.
4. **Insights:** unavailable insights step returns `BLOCKED_CONNECTOR`; report never emits numeric views/reach/saves placeholder.
5. **DM:** signed legitimate event accepted; bad signature rejected; comment triggers exactly one reply with one `DONE` button; follow true sends links; follow false/unknown stays silent; ordinary DM ignored; STOP/DELETE opts out; START opts in; duplicate event not re-sent.
6. **Links:** unapproved/pending-tracking link cannot be reported as affiliate-click/commission source; `affiliated=true` required before earning claim.
7. **Experiment:** CSV/schema check confirms 30 days, 4 blocks × 3 pairs, balanced arms, one variable per block, valid hypothesis IDs, exactly one primary metric per block.
8. **Secrets/PII:** logs and git diff show no tokens, passwords, phone numbers, usernames or `boss-agent/.env` content; Phase 1 files untouched.
9. **Cost:** disabled/absent key/flag prevents paid audio call; 402/429 returns failure without retry/upgrade; no spend path.

---

## 6. Out of scope for Phase 2 / not authorized

- No modifications to `boss_agent/`, Supabase functions, `.env`, `state/`, `runs/`, or any connector/allowlist/gate.
- No account creation/login, Instagram/Pinterest posting, comment seeding, DM sending or webhook config change.
- No paid image/video/voice API calls, API-key creation, plan upgrade, billing change or advertising.
- No Phase 1 evidence edits; no new external scraping without a future owner-approved research task.
- No claim that Phase 2 automation requirements are implemented — they are a specification for owner review.
