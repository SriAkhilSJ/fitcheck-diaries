# Agent 05 Audit — Workflows & YouTube Library (`05-workflows-and-youtube-library.md`)

**Audit date:** 2026-12-21 · **Auditor:** Agent 5 (YouTube Workflow Researcher) · **Files edited:** `05-workflows-and-youtube-library.md`, `audit/agent-05-workflows.md` only.

## Verdict
**PASS WITH FIXES APPLIED — link integrity 54/54 valid, 0 dead links.** Two substantive pricing/free-tier claims were outdated and have been corrected (Kling AI free credits; SuperProfile plan structure). Labels, verification-method column, snapshot dating, and the source table were fixed. One cross-file contradiction remains in `06-content-production-sop.md` (owner must fix; not edited here).

## URL Check Summary (live HTTP + YouTube oEmbed, 21 Dec 2026)
| Bucket | Count | Result |
|---|---|---|
| Unique canonical URLs in final file | **54** | 46 original + 8 official vendor URLs added during audit |
| YouTube videos | 30 | **30 OK** — oEmbed HTTP 200; title + creator match the file text for all 30 |
| YouTube channel (`@Wishlink`) | 1 | **OK** — HTTP 200, page title "Wishlink - YouTube" (oEmbed N/A for channels) |
| Docs / repos / pricing pages | 23 | **22 OK** HTTP 200 (1 PDF served as `application/pdf`; Amazon fees URL is 302→canonical target, now listed as canonical) |
| Bot-blocked (retained) | 1 | ManyChat help article returns **HTTP 403** to scripted clients; article live + content confirmed via search index (updated 29 Oct 2026) |
| Dead / wrong URLs | 0 | None |
| Replaced | 1 | Amazon fees: `/help/operating/advertisingfees/` → `https://affiliate-program.amazon.in/help/node/topic/GRXPHT8U84RAYDXZ` (§G + §6) |
| Added (all HTTP 200) | 8 | Buffer pricing, Zorcha India pricing, Fashn.ai pricing, Kling AI membership, Runway pricing, Instagram Edits page, DaVinci Resolve page, Linktree pricing |

Method: Python `urllib` GET with browser UA; YouTube videos via `https://www.youtube.com/oembed?url=...&format=json`; non-YouTube via direct fetch, redirect chain trace, title/PDF-header check; key claim text (Meta 750/hr, SuperProfile, LinkDM, Zorcha, Fashn, Runway) parsed from the live page HTML; ManyChat/Kling figures cross-checked with web search (pages bot-blocked or JS-rendered).

## Findings Table
| ID | Severity | Issue | Fix / Status |
|---|---|---|---|
| F1 | HIGH | **Kling AI "free 66 credits/day" claim outdated.** Vendor/third-party Dec 2026 reporting: free Basic gets no fixed daily allowance; only a variable monthly login credit pack (reports 10–66 credits/month, 31-day validity; watermarked, non-commercial). Paid Standard: 660 credits/mo, $6.99 1st month → ~$8.80/mo (list ~$10). | **Fixed** in §2.7 (step 2, alternatives, limitations), §3 matrix row, §5 row; Kling membership + Runway pricing URLs added. |
| F2 | HIGH | **SuperProfile info outdated.** File said Story/Live triggers locked behind "Creator plan ₹499/mo". Live `superprofile.bio/in/pricing` (21 Dec 2026): Free includes AutoDM on Stories/DMs/Lives, 1 IG acct, 1 keyword/automation, up to 10 form leads, link-in-bio store, branding; paid entry is **Basic ₹499/mo** (₹99 1st month; 500 AI credits, no branding, 3 scheduled posts); Grow ₹1,999/mo. | **Fixed** in §2.12 (free + paid lines) and §3 matrix row; source row #38 updated. |
| F3 | MEDIUM | **Source table verification column inaccurate.** Rows 32–46 all said "Resolved redirect"; rows 37–46 returned direct HTTP 200 (no redirect). | **Fixed** — per-link status + evidence recorded for rows 32–54; header dated "(21 Dec 2026)". |
| F4 | MEDIUM | Amazon fees URL returned a 302 chain via `/welcome/compensation` to a help-topic URL. | **Fixed** — canonical target used in §G and row #33 (with redirect note). |
| F5 | MEDIUM | ManyChat help URL returned HTTP 403 to automated checks (bot protection). | **Retained** — flagged "403 to scripted clients; open in browser", content confirmed via search index; 25 Active Contacts / 4 automations / 2 channels / branding verified. |
| F6 | MEDIUM | §2.8 label claimed DaVinci Resolve was "publicly shown in cited videos", but no Resolve tutorial exists in the library; CapCut listed in the label of an India-safe workflow. | **Fixed** — label now distinguishes VN/HyperFrames (demonstrated in cited videos/repo) from DaVinci Resolve (vendor-documented, official page added); CapCut explicitly excluded from Paths A–C. |
| F7 | MEDIUM | "Teaches" lines could imply videos were watched end-to-end; no timestamps exist in the file (grep for `mm:ss` / "timestamp" confirmed none). | **Fixed** — §1 item 3 + §4 intro now state titles/creators only were verified via oEmbed, "Teaches" lines derive from titles/descriptions, videos not watched end-to-end, no timestamps claimed. |
| F8 | LOW | §2.5 `[DEMONSTRATED]` label over-broad (VRAM tiers, 15–30-image datasets, Indian persona are inference/community guidance). | **Fixed** — label scoped: technique DEMONSTRATED; persona/dataset/VRAM INFERRED. |
| F9 | LOW | §2.7 Hailuo "~$0.08/sec for H3 standard" (unverifiable tier name) and Luma figures unverified. | **Fixed** — typo removed; Hailuo, Luma, and several snapshot rows explicitly marked search-summary snapshot / re-verify. |
| F10 | LOW | "~200 DMs/hour safe vendor pacing" not clearly separated from Meta's published limit. | **Fixed** — tagged `[UNVERIFIED INDUSTRY CONVENTION]`, distinguished from verified Meta 750/hr per IG Professional account (page text confirmed live). |
| F11 | LOW | Methodology counts stale ("30 videos + 1 channel"; no docs breakdown; status date only in header). | **Fixed** — re-verification date added; counts updated to 54 (31 YouTube + 23 docs); §1 items 4–5 added for Google Flow + CapCut exclusions; §3 given explicit "Pricing snapshot: 21 December 2026". |
| F12 | INFO | Google Flow exclusion & CapCut India exclusion. | **PASS** — Flow appears only as explicit exclusion (header note, §1, §2.7); no workflow recommends it. CapCut appears only in ban notices/table and tutorial #28 marked "reference technique only". |
| F13 | INFO | Workflow completeness (source, steps, tools, inputs/outputs, free/paid alternatives, limitations, label). | **PASS** — all 13 workflows (2.1–2.13) contain all seven fields (2.8 has three labelled paths A/B/C under steps); 2.12 uses "Limitations & Meta Rate Limits". |
| F14 | INFO | False private-access claims / invented competitor data. | **PASS** — §1 disclaimer explicitly disclaims private access; no "we accessed competitor backend/analytics" language found. |
| F15 | INFO | Cross-file pricing consistency with `06` and `12` (and `09`). | **Mostly consistent** — 06 and 12 match on VN/Edits/Resolve/HyperFrames, Meta Business Suite, 750/hr, ManyChat 25 Active Contacts, LinkDM 1,000 DMs, Zorcha/SuperProfile free tiers, Runway 125 one-time credits. **Contradiction to fix in 06:** lines 58 and 76 still state "Kling 66 credits/day" free tier and "Kling free = 66 credits/day" (outdated; conflicts with corrected 05). No pricing contradictions found in 12. |
| F16 | INFO | Other vendor checks done during audit. | Zorcha (Free unlimited; Pro ₹1,199 / ₹899 qtr / ₹799 annual; 8% fee only on Zorcha-hosted digital sales), LinkDM (Free 1,000 DMs + story automations; Pro $19, 25k DMs, 3 accts), Fashn.ai ($0.075/credit, $7.50 min, $19/mo app plans, 10 trial credits), Runway (125 one-time non-expiring credits, Standard $15/$12 annual, 625 credits, Gen-4.5 12 credits/s) all confirmed and rows updated. |

## Remaining Limitations
- **Kling membership page is JS-rendered**; exact free-credit allowance is account-dependent and unpublished (10–66/month in independent Nov–Dec 2026 checks). Treat all Kling figures as a dated snapshot.
- **ManyChat help page** blocks scripted clients (HTTP 403); its content was verified via search-indexed article text, not a live browser visit.
- **Videos not watched:** all 30 videos were title/creator-verified via oEmbed only; "Teaches" descriptions are topic summaries, not transcripts or frame audits.
- **Search-summary-only items** (no official URL verified in this audit) are listed at the end of Section 6 and remain snapshot claims: EarnKaro payout/slabs, CapCut ban date detail, Resolve Free technical caps, Buffer/Metricool/Linktree caps, Beacons fee, Hailuo/Luma pricing, Canva/Figma/LLM tiers, n8n license/Sheets cap, Meta Business Suite 25/day & 30-day caps, 5-hashtag cap, ASCI penalty ranges, VTO return-rate stats.
- **HTTP checks reflect this environment on 21 Dec 2026**; geo/anti-bot behavior may differ in other regions or browsers.
- **Out of scope (not edited):** `06-content-production-sop.md` needs the Kling "66 credits/day" lines 58 and 76 corrected by its owner to stay aligned with this file.
