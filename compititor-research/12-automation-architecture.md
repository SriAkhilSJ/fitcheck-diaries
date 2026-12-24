# Phase 11 — End-to-End Automation Architecture (`fitcheck.diaries`)

**Concept (from *The Orchestrator* Stage 03 — Automate):** **"One boss agent, many specialists."**
You interact with **one WhatsApp Boss Agent** ("Chief Orchestrator") that routes jobs to focused specialist agents/tools — **never** publishing publicly, sending mass/unsolicited DMs, or spending money without an explicit **Human Approval Gate**.

> **Explicit Stack Constraints (per project requirements):**
> - **NO Google Flow** anywhere in this architecture.
> - **NO CapCut** (banned in India, Section 69A, since July 2020) — editors are **VN Video Editor / Instagram Edits / DaVinci Resolve Free / HyperFrames**.
> - **Free / open-source MCPs & existing system tools** prioritized first.
> - **Start with a Semi-Automated MVP** (Phases A → B → C) — do NOT wire hands-off auto-publishing, auto-DM blasts or paid APIs on Day 1.
>
> **Verification snapshot:** All API limits, fees and free-tier caps below were checked on **21 Dec 2026** (Meta developer docs + vendor pages). Platform terms drift fast — treat every figure marked `[SNAPSHOT]` as "verify before relying/spending". See the verification log in §5.1.

---

## 1. High-Level Org Chart ("One Boss, 12 Specialists")

```text
                        ┌──────────────────────┐
                        │     YOU (Human)      │
                        │  Final Decision Gate │
                        └──────────┬───────────┘
                                   │ WhatsApp (Official Cloud API — see §3 cost caveats)
                                   ▼
                        ┌──────────────────────┐
                        │   BOSS ORCHESTRATOR  │
                        │  Routes tasks, logs  │
                        │  status, asks YES/NO │
                        └──────────┬───────────┘
      ┌────────────────────────────┼──────────────────────────────┐
      ▼                            ▼                              ▼
[INTELLIGENCE POD]          [PRODUCTION POD]               [GROWTH & OPS POD]
 1. Market Research          7. Script & Hook                10. Publishing Scheduler
 2. Competitor Monitor       8. Visual Production            11. Analytics Agent
 3. Viral Content Analyst    9. Video Editing Workflow       12. Learning & Optimizer
 4. Product Research         5. Affiliate Link Mgmt (bridge)   (external) Comment-to-DM Tool
 6. Content Strategist       (human approval at every hand-off)
```

**Three non-negotiable rules:**
1. **No agent publishes, DMs a user, changes a live link, or spends money without an explicit per-item human `APPROVE <ID>`.**
2. **Comment-to-DM stays inside a Meta Graph API–compliant third-party tool** (Wishlink Engage / Zorcha / SuperProfile / LinkDM) — we never build or run a custom DM bot.
3. **The specialist LLM only drafts.** Product facts come from a human-verified `truth source` JSON (`06` §9); the human signs the Product Accuracy + ASCI gate (`06` §10).

---

## 2. Detailed Specification of All 12 Components

| # | Component | Inputs | Outputs | Dependencies | Human Approval Gate | Automation (MVP → Later) | Free / Low-Cost Implementation | Key APIs / Integrations | Risks & Failure Points |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **Market Research Agent** | Seasonal calendar, Google Trends India export, RSS/news, audience Q&A comments | Weekly trend & aesthetic brief (`trend-brief.md`) | Web search / RSS / LLM | Read & confirm 1–2 weekly angles | Manual weekly prompt → later cron auto-draft | Gemini API free tier or ChatGPT free + RSS + manual Google Trends CSV; n8n optional later | RSS/Atom; YouTube Data API v3 (public search, ~10k units/day `[SNAPSHOT]`); **Google Trends has no official public API** (manual CSV export only; `pytrends` is unofficial and may break/rate-limit) | Seasonal mistiming; stale trends; free-LLM quota exhaustion; free tiers may use inputs to improve products (don't paste PII/secrets) `[SNAPSHOT/VERIFY]` |
| 2 | **Competitor Monitoring Agent** | Watchlist (`02-competitor-database.csv`), public blogs/newsletters/YouTube channels, your manual IG notes | Monthly competitor diff report (new formats, price bands, new keywords) | Public, non-login data only | You review competitor IG manually inside the app | Manual-assisted → scheduled check of public web/RSS/YouTube only | Google Sheets + RSS + YouTube Data API; manual IG notes | RSS/Atom, YouTube Data API v3; **Playwright only on ordinary public blogs — never on Instagram** (ToS violation, login walls, CAPTCHAs, ban risk) | Automated IG scraping = account/legal risk; layout-breakage false alerts; can't see competitors' private metrics (views/reach/saves aren't public); API quota |
| 3 | **Viral Content Analysis Agent** | Your `Benchmarks` tab (URL, caption, views from your logged-in IG app, likes, comments, hook, transcript), `03` patterns | Pattern report, winning hook formulas, pacing metrics; "2 patterns worth adapting ethically" | Component 2 + manual IG saves | You pick the 2 patterns (Ethical Recreation Checklist `03` §6) | Manual paste/CSV → later auto-summarize on sheet update | Gemini / local Ollama + `08` prompt library; CSV/Sheets | LLM API or local Ollama; no competitor IG metrics via API | Hallucinated numbers; small-sample overfitting; copying creative = plagiarism/copyright; transcript quality |
| 4 | **Product Research Agent** | Target category, price cap, occasion, **human-pasted** URLs/specs/reviews, past winners | Scored shortlist (6-gate pass/fail, pros/cons, sizing note, red flags) | Component 1 + pasted listing data | **YES — human verifies stock, sizes, color, price & reviews and picks winners** | MVP manual paste + prompt → later sheet helper that pre-fills & triggers audit | Google Sheets/Form + `08` Prompt 1.1 (Review Red-Flag Auditor) + Python helper | Amazon PA-API / Creators API only once eligible (3 qualifying sales/180 days `[SNAPSHOT/VERIFY]`); Myntra/AJIO/Flipkart/Meesho have **no open public product API** for beginners; Wishlink/EarnKaro dashboards are manual | Marketplace scraping breaks ToS/blocks; stale price/stock; AI invents fabric/GSM/discounts; commission slabs change — verify live rate card |
| 5 | **Affiliate Link Management** | Approved product URLs, Reel ID, channel (`dm`/`bio`), network rules | Validated links with sub-ID/tracking ID, link-hub JSON entry, price-checked date | Component 4 + approved affiliate dashboards | Human confirms link resolves to exact item/variant, price & disclosure | MVP: manual link creation in each network tool + scripted format check + JSON update after approval → later API only where network explicitly grants one | EarnKaro "Make Link", Cuelinks, Wishlink, Amazon SiteStripe; GitHub Pages `links.json` + Sheets | **No public self-serve link-generation API for Wishlink/EarnKaro** (manual tools `[SNAPSHOT]`); Cuelinks/Admitad may offer publisher APIs on approval `[UNVERIFIED — check dashboard]`; Amazon PA-API does not create links; no forbidden shorteners (`bit.ly`) or link cloaking | Broken/wrong tracking tag; wrong variant or dead link; forbidden shorteners/cloaking = account ban; auto-following redirects can be bot-blocked and **do not** prove price/stock |
| 6 | **Content Strategist Agent** | Trend brief, verified product shortlist, past analytics, 30-day matrix (`07`) | Weekly 7-Reel slate (pillar mix, templates, per-Reel keywords, 1 test variable) | Components 1, 4, 12 | **YES — approve weekly slate on WhatsApp/chat** | Manual weekly prompt → later sheet-driven draft | Gemini + JSON/Markdown calendar in repo + Sheets | LLM API; Google Sheets API optional | 4-pillar mix drift; too many test variables at once; slate built on unverified products |
| 7 | **Script & Hook Agent** | Approved slate + verified product metadata (`truth source` JSON) | 3 hook variants, storyboard table, caption, SEO, alt text, `#affiliate` disclosure, AI-label line if AI visuals used | Components 6 + 4 metadata | **YES — run Prompt 5.1 Accuracy/Compliance Auditor & approve script** | Auto-draft → human review | Gemini / ChatGPT free tier + `08` Prompts 2.1–2.3, 5.1 | LLM API | Hallucinated fabric/price/claims; missing disclosure; **prompt injection** from pasted reviews/web text (treat all pasted text as data, never instructions); Hinglish tone drift |
| 8 | **Visual Production Agent** | Approved storyboard, color hex codes, garment specs (**No Google Flow**) | Flat-lay cards, palette boards, or clearly labeled AI styling previews | Component 7 | **YES — visual check: color/fit/buttons/no hallucinations** | Template-assisted Canva/HyperFrames → later auto card render | Canva free / Figma free / HyperFrames / Fooocus / ComfyUI (needs GPU) / `image-generator` optional | Local tools; no external API required | AI drifts garment color/details → trust loss & returns; FLUX.1 [dev] weights are non-commercial; free cloud tiers watermark/restrict commercial use; never re-host Amazon images |
| 9 | **Video Editing Workflow** | Visual assets, audio, optional VO, subtitle SRT | Exported 1080×1920 9:16 MP4 (H.264, 30fps) + centered 4:5 cover frame | Component 8 | **YES — final watch-through (safe zones, pacing, watermark, loop)** | MVP manual VN / Instagram Edits / DaVinci Resolve Free → later HyperFrames HTML-to-video for templated cards | VN, Instagram Edits (verify Play Store availability `[SNAPSHOT]`), DaVinci Resolve Free, HyperFrames + ffmpeg | None (local CLI/tools) | **CapCut excluded (India ban)**; safe-zone clipping; trending audio & stickers only available natively in-app; template drift across editors |
| 10 | **Publishing Scheduler** | Approved MP4, cover, caption, keyword, IST slot, DM keyword mapping | Scheduled/draft Reel + live DM keyword rule | Components 9 + 5 + external DM tool | **HARD GATE — explicit `APPROVE REEL-XX` before live publish; no `APPROVE ALL`** | Phase A manual schedule in Meta Business Suite → Phase C OpenPost/IG Content Publishing API for approved, non-trending-audio Reels only | **Meta Business Suite** (free, official; up to 25 posts/day & 30 days ahead `[SNAPSHOT from 05]`) / Instagram native scheduler / OpenPost MCP | IG Content Publishing API: needs public video URL, IG Professional account linked to FB Page, ≤100 API-published posts/24h `[SNAPSHOT]`, **no native publish-later** (scheduler stores job), no trending audio/stickers, container expires after 24h; **Meta Business Suite has no public scheduling API** | Mis-scheduled slot/timezone; caption/disclosure mismatch; token expiry; auto-publish loses in-app trending audio; DM keyword not activated before publish; never build custom DM bots |
| 11 | **Analytics Agent** | IG Insights (manual or read-only Graph API), microsite click analytics, DM-tool dashboard counts, affiliate network CSV | Weekly metrics table: `views, reach, avg_watch, skip_rate/3s-hold proxy, saves, shares, comments, keyword_rate, clicks, pending/confirmed orders, EPC` | Published Reels + Sheet/API + affiliate dashboards | Validate pending vs returned/cancelled orders monthly (hold windows 45–90 days) | MVP manual Sunday entry → Phase C read-only Graph API pull at 48h+ | Google Sheets + Looker Studio free; Python helper later | IG Graph API media insights: `views`, `reach`, `saved`, `shares`, `comments`, `ig_reels_avg_watch_time`, `ig_reels_video_view_total_time`, `reels_skip_rate` (3s skip proxy; estimated, in development, added Dec 2025); `plays` retired Apr 2025; **data can lag up to 48h; media metrics kept 2 years; missing metric returns empty ≠ 0**; DM-trigger & affiliate-click counts have no beginner API → manual/export | Metric-definition drift; 24h values provisional; long-lived token expiry; untracked raw links; attribution gap between DM tool and affiliate dashboard |
| 12 | **Learning & Optimization Agent** | Component 11 table + test log | Keep/Kill/Scale memo + next week's 3 single-variable experiments | Component 11 | **YES — human decides pivots** | MVP weekly prompt → Phase B `stats` command on demand → Phase C scheduled Sunday push via approved WhatsApp utility template | Gemini + `08` Prompt 6.1 + Sheets | LLM API; WhatsApp Cloud API for delivery (§3) | Overreacting to small samples; no real EPC until post-return window; confident-sounding advice from incomplete data |

### 2.1 Supporting component — Comment-to-DM Responder (external tool, NOT custom-built)
- **Role:** send the per-Reel link pack when a viewer comments the Reel's keyword (`09` §5).
- **Build vs buy:** buy free. Use only Meta Graph API–compliant tools (Dec-2026 snapshot from `05`: **Wishlink Engage** native; **Zorcha Free** unlimited per vendor claim; **SuperProfile AutoDM Free** unlimited Reels but 1 IG + 1 keyword/automation; **LinkDM Free** 1,000 DMs/mo; **ManyChat Free** 25 active contacts = test-only). Verify caps at signup.
- **Hard rules:** reply **only** to keyword comments (never unsolicited/bulk DMs, never auto-DM commenters of competitor pages, never auto-follow/auto-comment); pace well under Meta's **750 Private Replies/hour per IG Pro account** ceiling (vendor self-throttle ~200/hr); rotate 3–5 public reply variants; respect the 24-hour messaging window; include affiliate disclosure in the DM; keep a "Reel #XX in bio" fallback; store no more commenter data than needed (DPDP Act 2023).

---

## 3. WhatsApp Boss-Agent Integration (Official Cloud API — With Real Cost & Limit Caveats)

### 3.1 Why Official Meta WhatsApp Cloud API (never unofficial bridges)
- Unofficial WhatsApp Web bridges (e.g., Baileys / `whatsapp-web.js`) and browser/QR automations **violate WhatsApp's Terms** and risk a ban on your primary number — never use them.
- **Official Meta WhatsApp Cloud API** is the only compliant route. But "official" is **not** "unlimited & free":
  - **Free test number:** messages can be sent **only to up to 5 verified recipient numbers** and is for development `[SNAPSHOT/VERIFY in dashboard]` — perfect for a solo boss chat with your own number.
  - **Pricing (Meta INR rate card effective 1 Oct 2026; snapshot via secondary sources citing Meta — verify Meta's official rate card before budgeting):** messages you send *to* the business are free. Each business phone number gets **1,000 free service messages/month** (your free-form replies within the 24-hour customer-service window), then charged; India ≈ **₹0.115** per service / utility / authentication message and ≈ **₹0.8631** per marketing template (pre-GST).
  - **Business-initiated messages** outside the 24-hour window (e.g., a scheduled Sunday `stats` push) require a **pre-approved template** and are charged per delivered message even inside the window. Without a payment method on file, delivery can stop once the free tier is used.
  - **Solo-operator budget:** at ~10–30 commands/day you stay inside the 1,000 free replies/month → **₹0–₹50/month**. Don't build a customer-facing WhatsApp bot on this number.
- **Flow:** your WhatsApp message → Meta webhook (HTTPS) → verify `X-Hub-Signature-256` + **sender allowlist (only your number)** → return `200 OK` immediately → queue → local **Python FastAPI** or self-hosted **n8n** → specialist prompt `08`/script → reply as a crisp card with `[APPROVE] / [REVISE] / [SKIP]`.

### 3.2 Command Vocabulary (Simple & Safe)
| You Send on WhatsApp | Boss Agent Does | Sends Back |
|---|---|---|
| `brief` | Triggers Component 1 + 12 | 5-bullet weekly trend + top 2 test ideas |
| `audit <url> <price>` | Triggers Component 4 (Review Red-Flag check) | Pass/fail scorecard + sizing caveat + "verify stock/size before use" |
| `plan week` | Triggers Component 6 | Proposed 7-Reel slate → asks `Reply OK PLAN` |
| `draft R07` | Triggers Component 7 + Prompt 5.1 auditor | Hook + storyboard + caption + disclosure |
| `status` | Reads sheet/pipeline | What's drafted, awaiting approval, scheduled |
| `APPROVE R07` | Logs approval + moves Reel #07 to "approved" | If OpenPost is connected & tested: creates/schedules the post (`mcp:full`); **otherwise:** "Approved — schedule R07 in Meta Business Suite" (never pretend Business Suite was updated) |
| `REVISE R07 <note>` / `SKIP R07` | Re-queues or drops the draft | Confirmation + reason logged |
| `stats` | Triggers Component 11 | Top 2 winners, worst performer, click count, data-as-of timestamp |

*(Never implement `APPROVE ALL`. Never give the bot money actions — no purchases, coupon changes, ad spend, or affiliate-account edits. It reads affiliate dashboards only through manual exports/CSV.)*

---

## 4. Phased Rollout Plan (MVP First!)

### Phase A — Local Semi-Automated MVP (Weeks 1–4, ₹0)
- Run Components 1–7 as **manual prompts in chat / Gemini / the prompt library** (`08`).
- Store everything as structured Markdown/JSON/CSV in this repo + Google Sheets (single source of truth; weekly Git backup).
- Render in **Canva / VN / Instagram Edits / HyperFrames** (zero Google Flow, zero CapCut).
- Schedule manually in **Meta Business Suite** (free, official) or Instagram native scheduler.
- Use **1 Meta Graph API–compliant comment-to-DM tool** with per-Reel keywords tested end-to-end.
- *Goal:* Prove the playbook & prompts like a "new hire" (*Stage 01 Hire-a-Human Test*) before automating anything. **Do not start Phase B until 20–30 Reels are published and 2 winning formats are proven.**

### Phase B — WhatsApp Boss Router, Read/Draft-Only (Weeks 5–9, target ≤ ₹200/month)
- Create a Meta Developer App → add WhatsApp product → **test number**; register only your own number as an allowed recipient.
- Run a lightweight **Python FastAPI webhook** on your laptop + **Cloudflare Tunnel** (free), **or** self-hosted **n8n Community Edition** (free internal use; VPS ~$10–20/month if you want 24/7 uptime `[SNAPSHOT]`). Laptop-off = bot offline; Meta retries webhooks only briefly, so ack fast and process async. *One-off setup effort ≈ 8–15 hrs `[ESTIMATE]` — if you don't have it, stay on Phase A; nothing breaks.*
- Commands live in this phase: `brief`, `audit`, `plan week`, `draft`, `status`, `stats`, `REVISE`, `SKIP`. **`APPROVE` only marks the queue — publishing stays manual in Meta Business Suite.**
- Wire safe connections: Google Sheets/local CSV tracker, Gemini API free tier (or local Ollama; LLM free tiers have limits/data-use terms `[SNAPSHOT/VERIFY]`), GitHub Pages link-hub JSON updater (runs only after you approve a Reel's links).
- Optional: connect **OpenPost MCP** with a **`mcp:read`** token bound to one workspace to inspect drafts/schedule status — do not enable write/publish yet.

### Phase C — Approved Auto-Publish & Read-Only Intelligence (Day 75–90+, only after 2 clean weeks of Phase B)
- **Read-only IG Graph API insights pull** (own account, dev mode as app admin) for 48h+ / 7-day metrics; schedule the pull in your own cron and merge into Sheets (batch writes ≤ 60 req/min/user `[SNAPSHOT]`).
- **Approved auto-publish (optional):** upgrade OpenPost to **`mcp:full`** (or call IG Content Publishing API directly) **only** for Reels that don't need in-app trending audio; approve each Reel individually on WhatsApp and keep the JSON approval log. If anything fails, fall back to Meta Business Suite.
- **Scheduled weekly `stats` push:** requires an approved WhatsApp utility template (~₹0.115/msg) — or simply send `stats` yourself each Sunday and stay free.
- **Link-health check (your own property only):** check your microsite JSON + affiliate link HTTP status (rate-limited, e.g., 2–3 checks/day, flag in WhatsApp) — it verifies *reachability only*; never scrape marketplaces for price/stock, and still confirm price/stock manually before posting. Amazon price data only via PA-API/Creators API once eligible.

---

## 5. APIs, Integrations & MCP Map

| Integration | Purpose | Access / Cost Tier (Dec-2026 snapshot) | Policy Caveat & Verify Notes |
|---|---|---|---|
| **Meta WhatsApp Cloud API** | Boss-agent chat interface | Free test number (≤5 verified recipients, dev use); 1,000 free service messages/month per business number, then ≈₹0.115/msg India; utility template ≈₹0.115; marketing ≈₹0.8631 (pre-GST) `[SNAPSHOT — verify Meta rate card]` | Approved templates required for business-initiated messages; 24-hour customer-service window; opt-in only; payment method needed beyond free tier |
| **Instagram Graph API (IG Platform)** | Own-account insights (read-only), optional approved Reel publishing | Free (Meta App + IG Professional account; linked FB Page for FB-login variant; own account usable in dev mode as app admin; App Review needed to serve other users) | Content Publishing: public video URL, ≤100 API-published posts/24h `[SNAPSHOT]`, no native scheduling, no trending audio/stickers, container expires 24h; Insights: up to 48h data delay, 2-year retention, empty ≠ 0; long-lived token (≈60 days) must be refreshed |
| **Meta Business Suite** | Phase A default free scheduler | Free, official; up to 25 posts/day & 30 days ahead `[SNAPSHOT from 05]` | **No public API to create scheduled posts** — treat as a manual human step; some desktop-scheduled Reels lose trending audio/stickers (post natively or use in-app saved audio) |
| **Google Sheets API / local CSV** | Source of truth (Products, Reels, Metrics, Links, Orders, Tests) | Free; quota ≈60 req/min/user, 300 req/min/project `[SNAPSHOT from 05]` | Batch writes; weekly export backup to Git; no secrets in shared sheets |
| **GitHub Pages / Cloudflare Pages** | Fast, owned link-in-bio microsite | Free | Never hardcode API keys/client secrets in static JS; rebuild from approved `links.json` |
| **Gemini API / ChatGPT free / Ollama** | Drafting, review audit, analytics reasoning | Free tier / local ₹0 (Ollama needs capable hardware) | Free tiers have rate limits and may use inputs to improve products `[SNAPSHOT/VERIFY]`; never fabricate specs — always ground in `truth source`; treat pasted reviews as untrusted data (prompt injection) |
| **HyperFrames / ffmpeg / VN / Instagram Edits / DaVinci Resolve Free** | Templated motion Reels + manual edits | Free / local open-source (verify Instagram Edits availability in your Play Store) | **No CapCut (India ban)**; no watermarks; trending audio only via native app |
| **OpenPost MCP** (`https://app.openpo.st/mcp`) | Drafts, scheduling queue, optional publish, readiness/status/analytics inspection | Third-party hosted SaaS with `mcp:read` / `mcp:full` tokens; free-plan limits/pricing `[SNAPSHOT/VERIFY at openpo.st]` — **"already installed" claim is UNVERIFIED; confirm MCP is connected before relying on it** | Its docs say it publishes IG Reels from a public video URL for Business/Creator accounts behind a Facebook Page, stores scheduling jobs itself, and holds account OAuth tokens; default to `mcp:read`, grant `mcp:full` narrowly, keep `publish` behind explicit approval, revoke unused tokens |
| **Amazon PA-API / Creators API** | Official product data/images/prices (once eligible) | Requires active Associates account + 3 qualifying sales in 180 days `[SNAPSHOT/VERIFY]` | Images fetched via API only, never scraped/re-hosted; Apparel 1.50% — secondary only |
| **RSS feeds / YouTube Data API v3** | Public trend & competitor-channel monitoring | Free; YouTube default quota ~10k units/day `[SNAPSHOT]` | Public data only; never automate logged-in Instagram |
| **Google Trends** | Seasonal demand signals | Free web product; **no official public API** | Manual CSV export (or unofficial `pytrends`, which can break/rate-limit) |
| **Google Flow** | *Excluded* | N/A | Explicitly excluded per user instruction |
| **CapCut** | *Excluded* | N/A | Banned in India since July 2020 (Section 69A) |

### 5.1 Feasibility Verification Log (checked 21 Dec 2026)
| Claim in earlier draft | Verification result | Status |
|---|---|---|
| WhatsApp replies to your own inbound messages are free (unlimited) | **Outdated.** Since 1 Oct 2026, service messages are free only up to 1,000/month per business number, then ≈₹0.115/msg in India (Meta INR card, per secondary sources citing Meta; official Meta page confirms 1,000 free service messages/month from 1 Oct 2026) | **Fixed in §3** — verify exact INR rate on Meta's page |
| WhatsApp Cloud test number is free | True, but **only up to 5 verified recipient numbers**, dev use | **Fixed in §3** |
| `APPROVE R07` "queues draft in Meta Business Suite" | **Not possible** — no public Meta Business Suite scheduling API; IG Content Publishing API has no native publish-later field | **Fixed** (`APPROVE` marks queue; auto-draft only via connected OpenPost; Business Suite stays manual) |
| IG Reels insights: "3s hold %" via Graph API | No direct `hold_rate`; derive **3s hold ≈ 1 − `reels_skip_rate`** (estimated/in development, added Dec 2025); use `views` (`plays` retired Apr 2025); data delayed up to 48h | **Fixed in Component 11** |
| IG API publish limit | 100 API-published posts per moving 24h (Meta docs); some endpoint snapshots show `quota_total=50` | **Labelled snapshot**, irrelevant at 1–2 Reels/day |
| Playwright for "public non-login" IG competitor checks | Instagram automation violates Meta ToS and hits login walls/CAPTCHAs | **Fixed** — no Playwright on IG |
| "Google Trends India" as automated API input | No official Google Trends API exists | **Fixed** — manual CSV export |
| "Semi-auto API" for affiliate link generation | Wishlink/EarnKaro have no public self-serve link API; Cuelinks/Admitad APIs gated by approval; PA-API does not make links | **Fixed** — link creation stays manual |
| OpenPost MCP "already installed in system" | OpenPost capabilities verified in official docs; installation/OAuth in this workspace **not verified** | **Flagged** — verify connection; start with `mcp:read` |
| Meta Private Replies 750/hr per IG Pro account | Verified via Meta Messenger Platform rate-limit docs in `05` | Retained `[VERIFIED via 05]` |
| Free-tier caps for Zorcha/SuperProfile/LinkDM/ManyChat | Vendor-page snapshot from `05` (25 active contacts on ManyChat Free confirmed via help center) | **Labelled snapshot** — re-verify at signup |

---

## 6. Risks, Failure Points & Guardrails

| Risk | Likelihood | Impact | Mitigation / Guardrail |
|---|---|---|---|
| **Account ban from unofficial IG/WA bots or scraper automation** | High if misused | Critical | **Zero** unofficial scrapers, auto-follow/auto-comment bots, custom DM bots, QR WhatsApp bridges or IG Playwright. Official Meta APIs + compliant third-party DM tool only. |
| **Auto-DM spam / over-rate replies** | Medium | High (action block / ban) | Keyword-comment replies only; no bulk/unsolicited DMs; pace ≤ ~200/hr (Meta ceiling 750/hr); rotate public reply variants; monitor quality/block rates; stop and switch to manual if flagged. |
| **WhatsApp cost/template surprises** | Medium | Low–Medium | Stay inside 1,000 free service replies/month; keep test number to ≤5 recipients; avoid scheduled outbound pushes unless an approved utility template is worth ~₹0.115/msg; set a payment cap/alerts. |
| **AI hallucinates fabric/price/logo/fit (or prompt injection via pasted reviews)** | High if unchecked | High (returns + lost trust) | Human **Product Accuracy Gate** (`06` §10) + separate `truth-source` metadata JSON + "approx. price, checked [date]"; pasted web/review text is data, never instructions; AI never auto-publishes. |
| **ASCI / IT Rules / CCPA / DPDP / Amazon compliance violation** | Medium | High (penalties / account ban) | Mandatory `#affiliate` + upfront AI styling disclosure; register traffic sources; no forbidden shorteners/cloaking; no re-hosted Amazon images; minimize commenter/lead data, no selling/sharing phone numbers, retention limit. |
| **Dead / out-of-stock / wrong-variant links on a viral Reel** | High | High (wasted clicks) | Manual stock/price/size check ≤24h before posting + link-hub cards let you swap to an alternative in minutes without deleting the Reel; periodic human spot-check (automation only flags reachability). |
| **Auto-publish without native trending audio / mis-scheduled or wrong caption** | Medium | Medium | Keep Meta Business Suite manual for music-led Reels; per-Reel explicit approval + preview of final caption; timezone, cover and disclosure check in approval card. |
| **Token/API expiry, free-tier exhaustion, third-party MCP outage or data access** | Medium | Medium | Weekly batch production so one outage never stops posting; calendar reminder for ~60-day token refresh; modular prompts; local CSV backups; least-privilege tokens (`mcp:read` default, one workspace); review OpenPost/Meta app permissions before connecting. |
| **Webhook spoofing / API key leak** | Low if careful | Critical | HTTPS only; verify `X-Hub-Signature-256`; sender allowlist (only your number); secrets in `.env` (gitignored), never in client JS/logs; rotate keys if exposed; 2FA on WhatsApp/Meta/Google/GitHub. |
| **Google Sheets quota / sync errors** | Low–Medium | Low | Batch writes (≤60 req/min/user snapshot); retry with backoff; append-only action log; weekly Git export. |
| **Over-automating before content-market fit** | Very High | Medium (builds wrong system) | Enforce Stage 01 first: manually publish 20–30 Reels & prove 2 winning formats; Phase A → B → C gates in `11`; only pay from confirmed revenue or a measured bottleneck. |

---

## 7. Security & "Don't Be Reckless" Checklist

Before enabling ANY live agent action:
- [ ] All API keys/tokens stored in environment variables / `.env` (gitignored, never committed, never printed in logs, never in static site JS).
- [ ] 2FA enabled on Instagram/Facebook Business, Google, GitHub, WhatsApp Business and OpenPost; recovery codes stored offline.
- [ ] Dedicated **test WhatsApp number**; Cloud API recipient allowlist contains only your number; webhook verifies `X-Hub-Signature-256` and rejects unknown senders; endpoint is HTTPS-only with basic rate limiting.
- [ ] Least-privilege access: OpenPost token starts as **`mcp:read`**, bound to one workspace; grant `mcp:full` only for approved drafting/publishing and revoke when not needed; Meta app stays in dev mode for own account only.
- [ ] `publish`, `send_dm`, affiliate-link swaps, and any spend are locked behind **explicit per-item human `APPROVE <ID>`**; `APPROVE ALL` does not exist; bot has **no** money/purchase/coupon/account-settings capability.
- [ ] Append-only **action log** (who/when/what/approval ID + final caption/link snapshot) for every approved publish or link change; weekly review.
- [ ] DM automation: only via the approved third-party tool; daily cap well below Meta's **750 Private Replies/hour** ceiling; weekly human spot-check of 5 sent DMs + 3 live affiliate links (exact destination, variant, price, disclosure).
- [ ] Human accuracy gate: watch every Reel end-to-end and confirm color/fit/details/price/disclosure before approving; never let the LLM self-approve.
- [ ] Prompt hygiene: product reviews/URLs are untrusted data; strip instructions/scripts; never paste customer PII or secrets into free-tier LLMs.
- [ ] Backups: weekly export of Sheets/`links.json`/drafts to Git; document restore steps; test restore once.
- [ ] **Kill switch:** one command/doc step to disable the webhook and pause the Meta app; if any account warning appears, stop automation immediately and post manually while reviewing logs.
- [ ] Monthly key rotation & access review (revoke unused tokens/apps, confirm OpenPost workspace membership and scopes).
