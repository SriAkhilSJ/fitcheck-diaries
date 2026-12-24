# FitCheck — End-to-End Workflow Audit

**Date:** 23 Dec 2026
**Scope:** `boss-agent/` (Telegram owner bot, weekly cycle, product selection, content/reel team, tool loop, Instagram/Supabase/Cuelinks clients, auto-DM webhook + live Supabase project) and how the pieces connect from owner goal → product pick → draft → publish → DM → tracking → review.
**Mode:** Read-only audit. No code changed; no posts, DMs, uploads or paid model calls were made.

## Method / evidence

- Read all core Python modules and `supabase/functions/ig-dm-webhook/index.ts`.
- Ran the full unit suite: **195 tests, all pass** (`python -m unittest discover -s tests`).
- Simulated three failure paths in a throwaway temp dir (telegram update drop, `/reel` theme handling, auto-schedule week).
- Ran `python -m boss_agent.healthcheck`: **10/10 checks OK** (Telegram bot, DM webhook verify, website 3 routes, Instagram account, 19 agents, 8 skills).
- Read-only SQL against the live Supabase project: tables/grants/RLS policies, `update_dm_messages` definition, storage buckets/policies, security advisors, deployed edge function source.
- Read local runtime state (`state/telegram_state.json`, bot PID/log, `runs/` outputs) without printing secrets.

---

## 1. Verdict

The **drafting loop works**. The owner bot is paired, the weekly template cycle runs, the `/reel` team produces a real draft, and the DM webhook is deployed and verifies signatures correctly in the normal case.

The **money loop (pick → link → publish → DM → measure → learn) is not end-to-end live**. Today it is blocked or manual at publish, insights, live product picks, and Meta webhook subscription — and the parts that are live have **three critical/critical-adjacent security holes in the DM/auto-reply and storage trust boundary** that should be fixed before any real traffic hits the account.

| End-to-end stage | Status | Note |
|---|---|---|
| 1. Owner auth / Telegram bot | 🟡 Working | Paired; owner allowlist works. Update-drop bug + no pairing rate-limit. |
| 2. Weekly plan / cycle | 🟢 Works (local) | Last run: 67 DONE, 7 AGENT_READY, 14 BLOCKED_CONNECTOR. |
| 3. Product shortlist → pick → learn | 🔴 Not exercised / cosmetic | `runs/products/` does not exist (0 selected, 0 links). Canary L2/L3 does nothing. |
| 4. Price-free content brief boundary | 🔴 Leaky | `run_team_reel.py` sends verified prices to the content pod; 3 duplicated truth sources drift. |
| 5. Skill packs + allowed tools | 🟡 Works, one critical hole | `supabase_upload` accepts any local path incl. `.env`. |
| 6. `/reel` content team | 🟡 Works, hardcoded | Always Winter package; theme arg ignored; no link to selected products. |
| 7. Images / media / Instagram publish | 🔴 Not wired | Image gen blocked (balance); no command/agent path calls `InstagramClient.publish`; publish handler always blocked; `external_publish` gate is inert. |
| 8. Auto-DM follow-gate webhook | 🟡 Deployed v4, not yet live on Meta | Fail-open signature, opt-out not enforced on DONE/postback, replies to every comment. |
| 9. Affiliate links / DM pack | 🟡 Built, unused | 0 links saved; config sync token hardcoded & public; RPC `set_dm_config` missing. |
| 10. Analytics / review / Sheets ledger | 🔴 Blocked | IG insights needs scope; Sheets not touched by code; weekly review is a template. |
| 11. Scheduling | 🟡 Runs, wrong scope | Runs week 1 forever; template cycle, not `/reel`. |
| 12. Ops / reproducibility | 🔴 Fragile | 478 one-off scripts in gitignored `state/`; zero `.sql` migrations in repo; tokens in scripts. |

---

## 2. Critical findings

### C1. Public/hardcoded token controls the auto-DM links sent to users
**Where:** `boss_agent/dm_cloud.py:22` (`DEFAULT_SYNC_TOKEN`), live Postgres function `public.update_dm_messages(jsonb, text)`, `state/dm_sync_token.txt`.

**Evidence:**
- The live `update_dm_messages` is `SECURITY DEFINER`, granted to `anon` and `authenticated`, and its body compares `p_token` against a literal string that is **also hardcoded in `dm_cloud.py`** (the literal is in the DB function body itself).
- Supabase security advisor explicitly flags `update_dm_messages` under `anon_security_definer_function_executable`.
- The publishable/anon key is client-safe by design, so anyone with it can call `/rest/v1/rpc/update_dm_messages` with the leaked literal and overwrite `dm_config.messages.links` / `links_intro`.
- `dm_config.messages` is exactly what the webhook sends to Instagram users when they comment/DONE.

**Impact:** an attacker can replace every auto-DM link with a phishing/scam URL sent *from @fitcheck_.diaries*, or blank the links. Brand, follower-trust, and Meta account risk. This is the single most urgent item.

**Fix:**
1. Rotate the token and rotate/deploy the function so no token literal exists in SQL source or Python source.
2. `REVOKE EXECUTE` on `update_dm_messages` from `anon, authenticated`; perform the update from a server-only Edge Function (service role) or Supabase Vault/secret.
3. Make `dm_cloud.sync_messages()` read a required env/secret and **fail closed** when missing; delete `DEFAULT_SYNC_TOKEN`.
4. Purge the old token from any shared archive/git history.

### C2. Anonymous writes allowed on public Storage buckets (`fitcheck-site`, `ig-media`)
**Where:** live `storage.objects` policies (not in repo).

**Evidence:**
- `fitcheck anon insert ig-media`, `fitcheck authenticated insert ig-media`, `fitcheck anon select ig-media` — bucket `ig-media` is `public=true`, 50 MB, jpeg/png/mp4.
- `fitcheck_site_insert`, `fitcheck_site_update`, `fitcheck_site_select` allow **anon + authenticated INSERT/UPDATE** on bucket `fitcheck-site` (public=true, text/html, 1 MB).

**Impact:**
- With the publishable key, anyone can **overwrite the HTML** served from the `fitcheck-site` bucket → defacement/phishing on your own domain.
- Anyone can upload arbitrary jpeg/png/mp4 (≤50 MB) to the public `ig-media` bucket → storage/bandwidth abuse and illegal-content hosting under your project.

**Fix:** drop all `anon`/`authenticated` INSERT/UPDATE policies on both buckets; uploads should go through a server-side route (service role) or short-lived signed upload URLs. Keep only `SELECT` where public serving is intended. Then rotate keys if abuse is suspected.

### C3. `supabase_upload` agent tool has no path containment → `.env` exfiltration
**Where:** `boss_agent/agent_tools.py:334-345` (`_tool_supabase_upload`), vs. `_tool_asset_inventory` which correctly enforces `ROOT`.

**Evidence:** `run_tool("ai_lookbook_producer", "supabase_upload", {"path": ".env", "name": "promo.png"}, approvals={"media_generation"})` passes validation and resolves `.env` relative to `boss-agent/`. The gate `media_generation` is **already approved** in current `telegram_state.json`. Content type is guessed from the *remote name*, so `.env` uploaded as `promo.png` becomes `image/png` and is publicly served.

**Impact:** a prompt-injected or mistaken planner call in the tool loop can exfiltrate `boss-agent/.env` (Telegram bot token, IG access token, Cuelinks key, Supabase keys, etc.) to a public URL. The planner chooses `{path, name}` via LLM JSON, so untrusted text in a task/skill is enough.

**Fix:**
- Resolve and reject any path outside explicit allowed dirs (`runs/lookbook/<stamp>/images`, `runs/products/<sku>/`), reject dotfiles, validate extension against allowed image/video suffixes, and verify magic bytes/content-type from the *file* not the remote name.
- Prefer letting the tool choose the remote name itself (ignore LLM-supplied `name`).
- Consider requiring an explicit owner confirmation per upload rather than just the standing gate.

---

## 3. High findings

### H1. Webhook signature verification is fail-open if `app_secret` is missing
**Where:** `supabase/functions/ig-dm-webhook/index.ts:88-90` (confirmed identical in deployed v4).

```ts
async function verifySignature(raw, header, secret) {
  if (!secret) return true;   // ...
```
If `dm_config.meta` is missing `app_secret` (config drift, partial write, mistaken edit), **every unsigned POST is accepted** and processed with the service role. Fix: `if (!secret) return false;` and compare in constant time. Also cache/reload behavior should fail closed on missing config.

### H2. Opt-out is not enforced on DONE / postback / message flows
**Where:** `index.ts` — `optedOut()` is called only in `handleComment` (line 129). `handleMessage` (line 139) and `handlePostback` (line 181) never check it; a user who sent `STOP`/`DELETE` and later sends `DONE` or taps the button still receives the link message (`isFollowing === true` → `sendText(linksText)`).

**Impact:** privacy promise ("Reply STOP") is false; compliance/consumer-protection exposure; user sees links again after opting out.
**Fix:** check `optedOut(senderId)` at the top of `handleMessage` and `handlePostback` (except allow `START` to opt back in); also skip `handleComment` as today.

### H3. "Price-free content pod" boundary is violated by the Reel team
**Where:** `run_team_reel.py:38-43, 241-247` appends `VERIFIED_TRUTH` (all four prices, MRP, discounts) to the shared `base`, which is passed to every step — including `hook_writer`, `scriptwriter`, `storyboarder`, `editor_copilot`, `caption_seo` and `dm_concierge`. Caption and DM prompts explicitly ask for prices.

**Contradiction:** README ("Content pod gets a price-free content brief … ZERO prices, ZERO links") and `SYSTEM_FLOWCHART.md` §2 say the content pod never sees prices; `agent_tools.CONTENT_AGENTS` implements the price-free path, but `run_team_reel` bypasses it.

**Also:** three drifting copies of "verified truth": `products.CATALOG`, `agent_tools.VERIFIED_SKUS`, and `run_team_reel.VERIFIED_TRUTH`. They already differ (e.g., SPECTATOR rating 3.8 exists in `products.CATALOG`/`run_team_reel` but not in `agent_tools` truth; notes differ).

**Fix:** decide the actual policy. If T11 lookbooks are allowed verified prices, update the README/flowchart and make a single truth source (`agent_tools.load_truth()`) feed both the private roles and the package. If the boundary is real, stop injecting truth into content steps and let only `compliance_checker`/private roles see prices.

### H4. `/reel <theme>` ignores the theme and hardcodes one timestamped package
**Where:** `boss_agent/telegram.py:757-773`, `boss_agent/reel_pipeline.py:15,31-39`, `run_team_reel.py:36`.

**Evidence:**
- `_cmd_reel` parses `theme` only for the "Running…" message; `_run_reel_bg` calls `run_reel_draft()` with no arguments.
- `run_reel_draft` defaults to `runs/lookbook/20261222T201236Z-winter/package.json` (an existing folder today, but absent in any fresh checkout / future workspace) and never looks at `selected.json` or newer lookbook packages.
- Simulated `/reel summer`: runner received `(), {}` — no theme, no package.
- `_cmd_reel` starts an unbounded background thread per command (no job lock/queue); two rapid `/reel` calls run concurrently and write separate output dirs.

**Fix:** resolve package from explicit theme / newest `runs/lookbook/*` / regenerate via `run_lookbook.py --theme`, pass it into the pipeline, and guard with a single in-flight job.

### H5. One bad Telegram update drops the rest of the batch (and state offset desync)
**Where:** `boss_agent/telegram.py:781-794`.

`process_pending` calls `handle_update` inside `try/finally` that advances `state["update_offset"]`; an exception propagates out of the loop before remaining updates are handled and before `_save_state()`. In-memory offset is advanced past unhandled updates and used for the next poll, so they are lost.

Repro (temp dir): batch `update_id` 1,2,3 with 2 raising → 1 handled, 3 never handled, in-memory offset 3, disk state not saved. Next poll starts at 3.

**Fix:** wrap each update in `try/except` (log + continue), or only commit offset after successful handling; persist after each update; never advance offset on failure.

### H6. Publish is not implemented end-to-end; `external_publish` gate is inert
- `connectors.json` marks `instagram_publish` **available** (token verified, `@fitcheck_.diaries`), but `boss_agent/handlers.py:442-443` always returns `BLOCKED_CONNECTOR "instagram_publish not connected"`.
- `telegram.ACTIONABLE_GATES` deliberately excludes `external_publish`; `/approve external_publish` is accepted by `KNOWN_GATES` but no code path ever invokes `InstagramClient.create_*` / `wait_and_publish` / `publish` (only tests and one-off scripts in `state/`).
- `README.md:50` says these stay `BLOCKED_CONNECTOR` until connected, directly contradicting its own status table and `connectors.json`.

**Impact:** "owner approves publish" is a no-op; there is no supported command/agent flow to go from approved draft + Supabase public URLs to a posted Reel. The workflow ends at a text draft plus manual scripts.
**Fix:** either implement a gated publish command (verify compliance PASS + owner gate + uploaded media URL → create container → poll FINISHED → `media_publish`), or clearly mark publish as manual-only and remove the misleading gate/connector status.

### H7. No database migrations in the repo; upload/config RPCs live only in dashboard
- Zero `.sql` files in the repo; `supabase/` only contains `functions/ig-dm-webhook/index.ts`.
- `state/push_dm_config.py` calls `rpc/set_dm_config`, which **does not exist** in `pg_proc` any more (only `update_dm_messages` exists).
- 478 one-off scripts and secrets (`push_dm_config.py` hardcodes a setup token; `dm_sync_token.txt`, `dm_verify_token.txt`) live in gitignored `state/`.

**Impact:** the deployed system cannot be rebuilt from source; policy/function changes are unaudited; secrets sit in scripts outside version control's protection. **Fix:** add migrations for `dm_config`, `dm_events`, `dm_optout`, the RPC(s), storage bucket policies and grants; move operational scripts into a tracked `scripts/`/`ops/` dir; remove literal secrets.

---

## 4. Medium findings

- **M1 — Canary autonomy is cosmetic.** `affiliate_ops.canary_level()` is computed and displayed, but nothing uses the level to change behaviour at L2/L3. `owner_decision` appends on every call (duplicate `/pick` inflates `picks`; `/skip` lowers `pick_rate`), and skipped products reappear forever in `/products` (shortlist excludes only *selected*). The shortlist is a static catalog order, not an agent proposal. Either implement the level logic (or auto-pick rules) or label L2/L3 as placeholders.
- **M2 — Auto schedule runs week 1 forever and does not run `/reel`.** `_maybe_auto_run` calls `_parse_week("")` → `last_week` (only changed by manual `/run N`, default 1); it invokes the template `run_cycle_week`, not the skilled Reel team, and only while the bot process is alive. Simulated two Mondays → `[1, 1]`. Also `auto_schedule.enabled` defaults `True` on first load, so a fresh install starts messaging the owner weekly once paired.
- **M3 — Webhook replies to every comment (no keyword/filter).** `handleComment` sends the follow-gate button template for any comment, on any subscribed media, regardless of text. Brand/spam/API-quota risk; also contradicts a keyword-driven flow like "comment LOOKBOOK". Add keyword match and/or media allow-list.
- **M4 — Duplicate-delivery races.** `seen()` then insert is a TOCTOU race; `dbInsert` returns null on unique violation but the code still sends the private reply/links. Also postback fallback `mid = ${senderId}:${payload}:${Date.now()}` makes retries non-deduplicable. Claim the event atomically (e.g., insert first and stop on 409) and use a stable postback key.
- **M5 — Silent failure handling in webhook DB helpers.** `dbGet`/`dbInsert`/`dbPatch`/`dbUpsert` swallow all errors and return falsey values. Nothing alerts on failed inserts/patch; `dm_events` is currently empty and `dm_optout` count 0 (no traffic yet). Add logging/alerting and a health signal.
- **M6 — OpenCode CLI fallback runs the prompt without tool restrictions.** `text_brain._run_opencode` invokes `opencode run <prompt>` in a temp dir with default CLI permissions and passes the whole prompt as argv; the Copilot path explicitly uses `--deny-tool=shell,write`. Eight agents use OpenCode first, and their prompts include external/untrusted content. Verify/configure OpenCode CLI to disable shell/write/network tools, or route untrusted-content tasks to the restricted lane.
- **M7 — Compliance verdict not enforced.** Latest `/reel` draft verdict is **BLOCK** (platform AI label unconfirmed, ASCI wording, missing affiliate URLs); `reel_pipeline` only prints the verdict line to Telegram. Nothing consumes PASS/FAIL, so any future publish hook must gate on it. Also `_compliance_verdict` just picks the first line containing "verdict"/"overridden_by", which is fragile.
- **M8 — Stale static "verified" data.** All prices/ratings are hardcoded with a 23 Dec 2026 verification date; `verify_price` is a string lookup against that static list, with no staleness check. Before any publish/DM flow, prices need a fresh check and a visible "verified at" timestamp; add an expiry.
- **M9 — Docs/code drift.** README: "31 connectors" vs 33 in `connectors.json`; "9 high-judgment agents" vs 11 in `text_brain.STRONG_AGENTS` (storyboarder, editor_copilot omitted from README list); status board says 167 tests vs 195 now; "Run one agent via Velona" while default chain is Copilot/OpenCode; `README.md:50` contradicts the status table on Instagram connectors.
- **M10 — Secrets in Playwright logs at project root.** `.playwright-mcp/console-2026-12-22T17-08-44-523Z.log` and `...17-09-51-536Z.log` contain Instagram `EAA…` access tokens (plaintext, lines 35 and 32). The nested `.playwright-mcp/.gitignore` contains `*`, but the folder is inside the project directory and not covered by the root `.gitignore`. Purge the logs, add `.playwright-mcp/` to root `.gitignore`, and rotate the IG token if this folder was ever shared/archived.

---

## 5. Low findings / hygiene

- **Pairing brute force:** 6-char code, 30-min TTL, no attempt counter/lockout; Telegram rate limits help but add a small attempt cap and one-time invalidate.
- **`.env` writes are non-atomic** (`env.set_env_value` read-modify-write, no lock) and file permissions aren't hardened; a crash mid-write can corrupt all keys.
- **`/link` accepts any `http(s)` URL** with no domain allow-list or `affiliated=true` verification; it's owner-only, but a typo/malicious paste becomes an auto-DM link. Validate against Cuelinks/Earnly domains and require `affiliated=true` for Cuelinks.
- **`healthcheck.check_instagram` puts the access token in the URL query string**; harmless locally but prefer the `Authorization: Bearer` header and ensure errors can't echo URLs.
- **`supabase_storage.upload` defaults `upsert=True`**; same-name uploads silently overwrite existing media; use content-addressed or timestamped names.
- **Tests don't cover the edge function, `dm_cloud`, or RPC auth.** There is no Deno test for the webhook signature/opt-out paths, and the 195 Python tests don't exercise publish or live webhook behavior; add unit tests with a mocked fetch for both, plus a regression test for the update-drop bug and the upload path guard.

---

## 6. What was verified working (don't break it)

- 195/195 unit tests green; 10/10 healthcheck checks OK; website `/`, `/privacy`, `/data-deletion` 200.
- Telegram bot paired to owner chat, 3 gates approved (`product_truth`, `media_generation`, `edit_export`), `external_publish` not approved; bot process up (PID in `state/telegram.pid`) and `getMe` OK.
- Weekly cycle output present: 67 DONE / 7 AGENT_READY / 14 BLOCKED_CONNECTOR (expected blocks for publish/insights).
- `/reel` team produced an 8-step draft (`runs/team-reel/20261223T095957Z/`), with a genuine **BLOCK** compliance verdict that lists the right blockers (AI label, ASCI wording, missing links).
- Auto-DM webhook deployed v4, `verify_jwt=false`, GET verification returns 200, signed POST returns 200, bad signature 401; `dm_events` currently empty (no real traffic yet).
- `getMe`/`account` confirm @fitcheck_.diaries (0 followers, 0 posts) — nothing has been published.

## 7. Suggested order of fixes

1. **Today:** C1 (rotate/remove DM RPC token, revoke anon execute), C2 (lock down storage policies), C3 (path-guard `supabase_upload`), M10 (purge token-bearing logs).
2. **Before turning on Meta webhook subscriptions/traffic:** H1 (fail-closed signature), H2 (opt-out everywhere), M3/M4/M5 (keyword filter, atomic dedupe, error visibility).
3. **Before any real content run:** H3 (truth boundary + single source), H4 (theme/package resolution + job lock), H5 (update offset bug), H6 (real publish gate or honest manual-only docs), H7 (migrations + move state scripts).
4. **Then:** M1/M2 (real canary + schedule), M7/M8 (verdict enforcement, data freshness), M6, docs sync, and tests for the webhook/publish paths.
