# FitCheck AI System — How It Works (Flowchart)

_Snapshot: 23 Dec 2026. Draft-only automation; human approves every publish/send/spend. `[VERIFIED]` states are marked; anything blocked is listed in the status board at the bottom._

## 1. Top-level architecture

```
                         ┌──────────────────────────────────────┐
                         │            YOU (Owner / CEO)          │
                         │  Telegram: @fitcheck_diaries_boss_bot │
                         │  goals · approvals · product picks    │
                         └──────────────────┬───────────────────┘
                                            │  commands (text)
                                            ▼
┌───────────────────────────────────────────────────────────────────────────┐
│                    FITCHECK "JERRY" — BOSS AGENT                           │
│  Orchestrator · Telegram bot (PID in state/telegram.pid) · approval gates  │
│  Schedules (/auto) · connector registry · audit log                        │
│                                                                            │
│  BRAIN: TextBrain.for_agent                                                │
│    strong tier  → GitHub Copilot CLI  → fallback OpenCode CLI             │
│    fast tier    → OpenCode CLI        → fallback Copilot CLI              │
│    (legacy Velona only if manually added to the chain)                    │
└───────┬───────────────────────┬───────────────────────┬──────────────────┘
        │                       │                       │
        ▼                       ▼                       ▼
 ┌─────────────┐       ┌────────────────┐      ┌──────────────────────────┐
 │ RESEARCH    │       │ CONTENT POD    │      │ GROWTH / COMMERCE / GOV  │
 │ competitor_ │       │ hook_writer    │      │ dm_concierge             │
 │   scout     │       │ scriptwriter   │      │ community_manager        │
 │ product_    │       │ storyboarder   │      │ analyst                  │
 │   sourcer   │       │ outfit_planner │      │ experiment_designer      │
 │ customer_   │       │ ai_lookbook_   │      │ affiliate_ops            │
 │   listener  │       │   producer     │      │ merchant_relations       │
 │             │       │ editor_copilot │      │ finance_tax              │
 │             │       │ caption_seo    │      │ compliance_checker       │
 └─────────────┘       └────────────────┘      └──────────────────────────┘
```

19 agents total = Orchestrator + 18 specialists. Each has: role prompt + course lessons (17/19) + skill packs (content pod: 8 packs) + live tools.

## 2. Data boundary (who sees what)

```
        PRIVATE LEDGER (never sent to content pod)          CONTENT BRIEF (public-safe)
  ┌──────────────────────────────────────────────┐    ┌─────────────────────────────────┐
  │ price · MRP · discount · rating · stock       │    │ SELECTED PRODUCT IMAGES          │
  │ tracked link · sub-ID · campaign · commission │    │  runs/products/<sku>/<image>     │
  │ product screenshots (runs/truth)              │    │ cloth facts: fabric, cut, colour │
  └───────────────┬──────────────────────────────┘    │ look name, pieces, styling tips  │
                  │                                    │ ZERO prices, ZERO links          │
                  ▼                                    └──────────────┬──────────────────┘
 product_sourcer · affiliate_ops · dm_concierge                        │
 compliance_checker · analyst · finance_tax                            ▼
 merchant_relations · OWNER                                   CONTENT POD (7 agents)
```

Prices are seen by the buyer only on the merchant page after clicking the DM link. Content never quotes a price.

## 3. Operating loops

### A. Product selection & learning (canary release)

```
 /products  →  Affiliate Ops shortlist (owner sees private price + why + cloth + commission)
                     │
                     ▼
             YOU: /pick <id>  or  /skip <id>
                     │
       ┌─────────────┴─────────────┐
       ▼                           ▼
 selected.json               decisions.jsonl → preferences.json
 (what enters content)       (learned: category · merchant · pick-rate)
                                   │
                                   ▼
                     canary autonomy level
                     L1 owner picks every product                     ← now
                     L2 (≥5 picks & pick-rate ≥50%) review/override
                     L3 (≥15 picks & pick-rate ≥70%) agent handles all
```

### B. Current Reel release — `/reel` in Telegram

```
 /reel
   │  bot: rebuilds the current Reel release in background
   ▼
 boss_agent/reel_pipeline.py → tools/build_reel_v02.py
   ├─ assets  runs/lookbook/20261223-v2-formatA/images/ (look-01..05 + flatlay-base)
   ├─ cards   ink/saffron layout · AI pill + AD pill full runtime · look number/title/pieces
   ├─ audio   Hinglish VO (edge-tts hi-IN-MadhurNeural) + Pixabay "Lofi Chill" bed (ducked)
   ├─ render  1080x1920 · 30 fps · h264/aac → runs/preview/fitcheck-v0.2/reel.mp4
   └─ qa      runs/preview/fitcheck-v0.2/{release.json, caption.txt, qa_sheet.png}
           │
           ▼
 Telegram summary: compliance PASS/BLOCK · duration · path. Nothing published.
           │
           ▼
 Publishing (owner-gated): /approve external_publish → /publish
   publisher.py validates release.json → uploads mp4 to Supabase ig-media →
   IG REELS container (is_ai_generated=true) → poll FINISHED → media_publish → permalink
```

### C. Media → Publish → DM → Money

```
 [5 new AI-concept look images + flat-lay]  generated 23 Dec 2026 via ChatGPT PC
        │
        ▼
 runs/preview/fitcheck-v0.2/reel.mp4  (AI label + AD label + ASCI line in caption, zero prices)
        │
        ▼
 /approve external_publish  →  /publish  (owner only; publisher.py: Supabase ig-media → IG container → publish)
        │
        ▼
 Viewer comments "DONE"  →  auto-DM private reply with DONE button  →  DONE / tap DONE
        │                         │
        │                         ├─ following? YES → links message (Cuelinks / merchant pages)
        │                         └─ NO / unknown → silent (blocked_not_following)
        ▼
 Cuelinks / merchant redirect → merchant page (price shown there) → purchase → commission
        │
        ▼
 Analyst (needs instagram_manage_insights scope) → Experiment Designer → learn → next week's plan
```

## 4. Owner commands (Telegram)

| Command | What it does |
|---|---|
| `/products` | Affiliate Ops product shortlist (private price/why/cloth shown to owner) |
| `/pick <id>` · `/skip <id>` | Your decision → selected products + preferences learning |
| `/autonomy` | Canary level (L1→L2→L3) + learned category/merchant preferences |
| `/products`, `/pick`, `/skip`, `/autonomy`, `/link`, `/links`, `/dm_pack`, `/reel`, `/publish`, `/health` | `/publish` — validate + publish the approved Reel release (needs `/approve external_publish`); `/publish dry` / `/publish status`; `/health` live checks |
| `/ask <goal>` | Orchestrator routes a goal to specialists (plan only) |
| `/plan [week]` · `/run [week]` | Weekly plan / deterministic template week draft |
| `/approvals` · `/approve <gate>` · `/reject <gate>` | Gates: product_truth, media_generation, edit_export, external_publish |
| `/connectors` · `/status` | Connector status, text brain, approved gates, last run |
| `/auto on|off|status` · `/auto set <0-6> <HH:MM>` | Weekly scheduled run (default Mon 07:30 IST, template cycle) |

## 5. Skill & learning layer

```
 skills/<name>/SKILL.md  (8 packs) ──► boss_agent/skills.py ──► injected into agent system prompt
 agent_tools.py: price-free content brief · private truth · asset inventory · image-tool status
 evals/run_skills_exam.py: baseline vs skilled (deterministic rubric)
   content pod: baseline 8.5 → skilled 10.0 (after caption spec fix)
 preferences.json / decisions.jsonl: Affiliate Ops learns from owner picks
```

## 6. Status board (honest)

| Piece | Status |
|---|---|
| Copilot CLI brain (Education quota) | ✅ live |
| OpenCode CLI fallback | ✅ live (Go usage near cap — falls back to Copilot automatically) |
| 19 agents + lessons + content skills (8 packs) | ✅ 201 tests pass |
| `/ask`, `/products`, `/pick`, `/skip`, `/autonomy`, `/reel`, `/publish`, `/health` | ✅ in code; bot restart loads the new commands |
| Product selection + preference learning + canary levels | ✅ built (owner picks at L1) |
| Content brief = selected products + cloth facts, zero prices | ✅ built |
| Images | ✅ v0.2: 5 new looks + flat-lay via ChatGPT PC (varied poses); own generator/OpenCode options blocked by provider auth/balance |
| Reel v0.2 (51.4 s, 1080×1920, Hinglish VO + licensed music, zero prices) | ✅ rendered — QA PASS · **parked for owner review (audio rejected), not published** · `runs/preview/fitcheck-v0.2/` |
| Instagram publish | ✅ client + `/publish` wired behind `external_publish` gate; **0 posts published** — gate not approved |
| IG insights scope | ❌ missing (`instagram_manage_insights`) → Analyst has no live metrics |
| Tracked links + DM link pack | ✅ 3 products selected; `links.json` (2 Cuelinks affiliated=true + 1 Myntra direct) synced to `dm_config`; `GET 200 / signed POST` verified |
| Auto-DM follow-gate webhook | ✅ v5 deployed + hardened (fail-closed signature, STOP/DELETE opt-out on comments/messages/postbacks, START, no legacy GET_LINK) — verified with signed test events |
| `/auto` weekly schedule | ⚠️ runs template cycle; skilled `/reel` is on-demand, not yet scheduled |
| Tool loop + connector allowlist (all 19 agents) | ✅ built + live-tested (planner → `skills_list` → final) |
| Wave 2/3 skills (Research, Growth, Commerce, Governance) | 🟡 pending (Product Sourcer / Affiliate Ops tools are wired; skill packs not yet) |
| Memory of best outputs → prompt examples | ❌ pending |

## Phase 1 research tooling (24 Dec 2026 additions)

- **Competitor Scout tools:** `reel_discovery`, `research_evidence`, `video_extract`, `inspect_frames`, `audio_transcribe`, `save_research_report`, `web_search_fetch` — explicit allowlist implemented in `boss_agent/research_tools.py`; failures logged (`state/tool_failures.log`), no fake success.
- **Audio providers:** `local` (default/free) / `elevenlabs` (explicit opt-in + key) / `compare` / `auto` — `boss_agent/audio_providers.py`; default never spends money; no silent paid fallback; quota errors no auto-retry.
- **Derived outputs:** `compititor-research/phase1-wearing-diaries/derived/timelines/` (18 audio evidence + 18 unified timelines JSON + 18 Markdown); validation/repro scripts at `compititor-research/phase1-wearing-diaries/scripts/`.
- **Optional ElevenLabs hosted MCP:** `opencode.elevenlabs.example.json` (OAuth, not enabled by default; probe 401/OAuth metadata verified; live tool list unverified).
