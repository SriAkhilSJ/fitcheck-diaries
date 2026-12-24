# Instagram Graph API (Unified Login) — connected 2026-12-22

**Outcome:** ✅ @fitcheck_.diaries is connected through Meta's **Instagram API with Unified Login**. Token and app secret are saved in `boss-agent/.env` only (never printed in chat).

## App & IDs
| Item | Value |
|---|---|
| Meta app | `fitcheck` (App type: Business, App mode: Development) |
| App ID | `1483601343265705` |
| Unified Login configuration | `Instagram API (Unified Login)` — config id `1404024471669091`, "Instagram Login Compatible" |
| App's Meta Business Suite account | `Fitcheck` — business id `1210342268122186` |
| Business portfolio used in the OAuth share dialog | `naruto.uzumaki8067` |
| Client business id (from `/me`) | `1909593973014609` |
| Instagram account | @fitcheck_.diaries — IG user id `17841423960060266` |
| Account state at check | followers 0 · follows 0 · media 0 |

## Steps taken (in Brave, remote control)
1. Meta app dashboard → `Instagram → API setup with Unified login` → Redirect URL saved (Login URL check ✓).
2. `2. Generate access tokens → Add account` → role **Instagram Tester** assigned to `fitcheck_.diaries` (App roles → Roles shows: Sri Akhil = Administrator; fitcheck_.diaries = Instagram Tester).
3. Accepted the tester invite inside **@fitcheck_.diaries** on Instagram web: Settings → Website permissions → Apps and websites → Tester Invites → `fitcheck-IG` → **Accept** (Authorized by you on Dec 22, 2026).
4. Reloaded the dashboard → account row appeared → **Generate token** → login popup → *Continue with Instagram* → *Log in as fitcheck_.diaries* → shared business portfolio + Instagram account → **Save**.
5. Token generated (shown once) → copied and saved as `IG_ACCESS_TOKEN` in `boss-agent/.env`.
6. App secret read from App settings → Basic (password re-entry via Brave saved password) → saved as `IG_APP_SECRET`.

## Token verification (live `debug_token` + Graph calls)
| Property | Value |
|---|---|
| is_valid | `true` |
| type | `SYSTEM_USER` (Business Integration System User token) |
| expires_at | `0` → **does not expire** (revocable from the app / Instagram settings) |
| app_id | `1483601343265705` |
| scopes | `instagram_basic`, `instagram_content_publish`, `instagram_manage_comments`, `instagram_manage_messages`, `ads_management`, `ads_read`, `public_profile` |
| `GET /me` | `client_business_id 1909593973014609`, id `122100231339594083` |
| `GET /me/assigned_instagram_accounts` | `[fitcheck_.diaries · 17841423960060266]` |
| `GET /{ig-user-id}` | username `fitcheck_.diaries`, followers 0, media 0 |
| `GET /{ig-user-id}/content_publishing_limit` | quota_usage 0 / quota_total 100 per 24 h |
| `GET /{ig-user-id}/media` | `[]` |

## Code written
- `boss-agent/boss_agent/instagram.py` — stdlib client: `me()`, `assigned_accounts()`, `account()`, `debug_token()`, `publishing_limit()`, `recent_media()`, `create_image_container()`, `create_reel_container()`, `create_carousel_container()` (all with `is_ai_generated=true` option), `container_status()`, `publish()`, `wait_and_publish()`.
  CLI: `python -m boss_agent.instagram --whoami --debug-token --quota --media N`
- `boss-agent/tests/test_instagram.py` — 10 offline tests (total **75 tests pass**)
- `connectors.json`: `instagram_publish` → **available**; `instagram_insights` → needs_auth (needs `instagram_manage_insights` scope added + reconnect); `instagram_dm` → needs_setup (messages scope present, webhooks/review not built; keep manual)
- `tests/test_boss_agent.py`: updated default-run expectations (now 53 DONE · 28 BLOCKED_APPROVAL · 7 BLOCKED_CONNECTOR — all publish steps gated by approval, measure steps blocked on insights)
- `README.md` + this file

## `.env` keys added (no values here)
`IG_ACCESS_TOKEN`, `IG_USER_ID=17841423960060266`, `IG_USERNAME=fitcheck_.diaries`, `IG_APP_ID=1483601343265705`, `IG_APP_SECRET`, `IG_BUSINESS_ID=1210342268122186`, `IG_CLIENT_BUSINESS_ID=1909593973014609`

## Still needed before the first API publish
1. **Public HTTPS media host** — Meta fetches `image_url` / `video_url` itself; we need a public URL for the Reel MP4 / image. Supabase Storage (free) or Cloudinary — set up one bucket + signed/public URLs. (Existing `supabase_db` MCP connector timed out; can also do plain HTTP upload with the Supabase Storage API.)
2. **Owner approval + Compliance PASS** before any `publish()` call (the default weekly run keeps all publish steps `BLOCKED_APPROVAL`; `external_publish` gate stays held).
3. **Insights** — add `instagram_manage_insights` to the Unified Login configuration preview (Edit permissions), then generate a fresh token (`Save` again) so insights scopes are included. Until then metrics stay public likes/comments only.
4. **Media spec reminders:** JPEG for images; Reels container needs `media_type=REELS` + `video_url`; carousel up to 20 children; rate cap 100 API-published posts/24h; set `is_ai_generated=true` for our AI lookbook visuals (we do this by default in the client).

## Honest notes
- The app is in Development mode with Standard Access — enough for our own account (roles/tester on the app). Connecting other businesses would need App Review + Advanced Access (not needed).
- App secret was visible in a screenshot taken during this session; stored only in `.env`. If concerned, App settings → Basic → Reset secret and update `.env`.
- No post has been published; account media_count is 0.
