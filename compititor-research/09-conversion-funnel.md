# Phase 8 — Complete Conversion Funnel (`fitcheck.diaries`)

**Goal:** Turn organic Instagram Reel viewers into **tracked affiliate clicks and commissions** using a low-cost, compliant, beginner-friendly funnel tailored to India.

*Verification labels used below:* `[VERIFIED Dec 2026]` = checked against official Meta/vendor documentation during the 2026-12-21 audit · `[VENDOR CLAIM]` = taken from vendor/prior research (`05`) and not independently re-verified · `[ESTIMATE]` / `[HYPOTHESIS]` = planning assumption, not measured data.

---

## 1. End-to-End Funnel Architecture

```text
[L1] 1. Instagram Reel (Hook → Value → Curiosity/Proof → CTA)
        ↓
[L1] 2. Viewer watches / saves / shares / comments
        ↓
   ┌── Path A (High-Conversion DM Path) ──────────────┐   ┌── Path B (Passive Bio Path) ─────────────┐
   │ Comments exact keyword (e.g., "CARGO")           │   │ Visits @fitcheck.diaries profile          │
   │ → Meta-approved tool sends ONE private reply DM  │   │ → Reads bio / Highlights → follows        │
   │   (within 7 days; link + sizing note + fallback) │   │ → Taps Link-in-Bio hub                    │
   └───────────────────┬──────────────────────────────┘   └───────────────────┬──────────────────────────┘
                       └──────────────────────┬───────────────────────────────┘
                                              ↓
[L2] 3. Product Discovery Page / Curated Collection
        (Wishlink storefront / free static microsite / Linktree / Notion)
        Organised by Reel #, Budget (Under ₹499 / ₹999 / ₹1,499) & Occasion
                                              ↓
[L2/L3] 4. Tracked Affiliate Link Click (sub-ID / tracking ID per Reel + channel: DM vs bio)
                                              ↓
[L3] 5. Merchant Visit (Myntra / AJIO / Amazon.in / Meesho / D2C brand) → product view / add to cart
                                              ↓
[L4] 6. Purchase → order shows as Pending in affiliate dashboard (aggregate only — not user-level)
                                              ↓
[L4] 7. Return / cancellation verification window → Confirmed order → Confirmed commission → Payout
```

> **Why keep BOTH Path A (Comment-to-DM) AND Path B (Link-in-Bio)?**
> - Comment-to-DM cuts friction *and* adds comment signals on the Reel.
> - Bio link catches silent viewers who don't comment, plus followers returning days later.
> - Always include a fallback line in the Reel/Story/pinned comment: *"Also saved in the bio link under Reel #XX."*
>
> **What you can and cannot see:** Layers L1–L2 are observable per Reel (IG Insights + your hub analytics). Layers L3–L4 are **aggregate only** — no affiliate network tells you which Instagram user purchased, so attribution is by tracking ID/sub-ID, channel (DM vs bio) and time window, never by person.

---

## 2. Instagram Profile & Bio Blueprint

### Handle & Name Field (SEO!)
- **Handle:** `@fitcheck.diaries`
- **Name Field (searchable in IG, limit widely reported as 30 characters):** use **`FitCheck | Men's Budget India`** (29 chars) or **`FitCheck | Budget Men's Fits`** (28 chars).
  - ⚠️ The longer strings in `11` (`FitCheck Diaries | Men's Budget Fashion India` = 45 chars; `Men's Outfits & Budget Finds India` = 36 chars) exceed the ~30-character name field and will be cut or rejected by the app. Keep "FitCheck Diaries" in the handle, logo and highlight covers; keep the searchable name field ≤ 30 chars.
- **Category:** Fashion / Apparel / Digital Creator. Use an **Instagram Professional account** (Creator or Business) — required for Insights and for Meta-approved DM automation tools. **Creator** is the safer default because Business accounts may see a reduced trending-audio catalogue; if a tool or scheduler asks for a linked Facebook Page, add one (some tools accept Creator accounts directly).

### Bio Structure (4-Line Formula — 134 characters, inside Instagram's 150-char cap `[VERIFIED]`)
```text
Honest budget men's fits 🇮🇳
College • Streetwear • Old Money
Comment keyword on any Reel for links 👇
Affiliate picks | No fake hype
```
*(Character count includes spaces, emoji and 3 line breaks = **134/150**. The earlier draft was 157 characters and would not fit. Mentioning affiliate picks right in the bio reinforces transparency.)*

### Highlights Structure (5 Clean Covers)
1. `START HERE` — 3 Stories: who the page is for, how to get links (comment keyword → DM, or bio link → Reel #XX), sizing honesty + affiliate disclosure.
2. `UNDER ₹999` — Best evergreen basics & tees (reshare the relevant Reels; add "link in bio" text).
3. `OLD MONEY` — Shirts, knits, pleated trousers.
4. `STREETWEAR` — Cargos, boxy tees, layering.
5. `REVIEWS` — Honest "Buy vs. Skip" notes + community Q&A (with consent).

> **Highlight reality check:** Highlights cannot carry clickable links. Use them for trust and navigation ("where to find Reel #17") and always point the actual click to the **bio link** or a **Story Link sticker**.

### 3 Pinned Posts on Grid
1. **Pin 1 (Authority/Identity):** Your best-performing Reach/Save Reel (e.g., *"3 reasons your ₹800 outfit looks cheap"*).
2. **Pin 2 (Best Budget Combo):** High-intent outfit breakdown showing exact price bands & aesthetic.
3. **Pin 3 (How to Shop / Community):** A simple carousel or graphic Reel — *"How to get exact links: comment the keyword on any Reel, or tap bio link → Reel #XX"*. **Create this post in Week 1 (by Day 5)** so the third pin slot isn't empty; update the three pins in Week 3 per `11`.

---

## 3. Link-in-Bio & Product Collection Setup (Low-Cost / Free)

Choose **one primary hub** before Day 1 so links never break across platforms:

| Option | Cost | Best For | Key Advantage | Limitation / Caution |
|---|---|---|---|---|
| **Option 1: Wishlink** (Wishlink storefront + Engage auto-DM) | ₹0 to join `[VERIFIED in 04]` | Myntra / AJIO / H&M / Snitch / D2C creator links | 250+ brands, built for IG Reels, native comment-to-DM (Engage) `[VERIFIED in 04; Engage limits = VENDOR CLAIM]` | Approval/brand campaigns may have their own rules; payout & brand-confirmation timing lives in the dashboard |
| **Option 1b: Lehlah / HaulPack** (alternatives) | ₹0 to join `[VENDOR CLAIM]` | Creators wanting explicit minimum-payout visibility | Multi-brand storefront + auto-DM | Not independently re-verified in this audit — check current approval rules and fees yourself |
| **Option 2: Free Static Microsite** (GitHub Pages / Vercel / Cloudflare Pages, custom HTML) | ₹0 | Total ownership + custom sub-IDs + Amazon compliance | Fast, zero branding, searchable by Reel #, budget & category; per-Reel anchors | You maintain a JSON/Markdown product list (easy to automate) |
| **Option 3: Linktree / Beacons (Free Tier)** | ₹0 | Fastest 10-minute setup | Zero code | Generic look; limited per-link analytics on free tier; Beacons takes an internal store fee on some sales |
| **Option 4: Notion Public Page** | ₹0 | Clean table filtered by Occasion / Budget | Fast tagging, zero cost | Slower mobile load than static HTML |

**Hub hygiene (applies to every option):**
- Label every card with the **Reel #** (`Reel #07 — 1 Black Trouser, 3 Looks`) and add a per-Reel anchor/parameter (`?src=ig_bio_r07`, `?src=ig_dm_r07`) so you can split DM vs bio and Reel-level clicks on a static microsite. Linktree free only gives aggregate clicks — accept that limit or move to the microsite.
- If an item sells out or the price jumps, **swap the link/note on the hub card** and mark it "Alternative pick" — do not delete the Reel; old Reels keep sending traffic for months.
- Re-check every linked product's stock/price **before each weekend** and the morning of a sale Reel.

### Important Amazon Associates & Marketplace Rules
- **Amazon Associates India apparel rates:** verified at **1.50%** (Shoes & Luggage **1.25%**, Watches **1.75%**) per `04` — use Amazon as a *secondary* option (accessories/grooming/cross-basket), NOT your primary apparel engine.
- **Link rules:** register your exact traffic sources (Instagram URL + landing page URL). Amazon's own SiteStripe/shortener links (`amzn.to`) are permitted; **third-party shorteners/cloaking (e.g., `bit.ly`)** are not. SiteStripe Image / Text+Image embeds are reported as deprecated in `04` — verify in your Associates dashboard before using them, and never re-host Amazon product images manually.
- **Disclosure:** include Amazon's required associate disclosure (e.g., *"As an Amazon Associate I earn from qualifying purchases"*) on pages that carry Amazon links, alongside the general affiliate disclosure.
- **Stronger primary Day-1 rails:** **Wishlink** (250+ brands + Engage auto-DM), **EarnKaro** (₹10 payout, strong D2C/Myntra/AJIO/Flipkart campaigns) and **Myntra Ultimate Glam Clan** — see the verified matrix in `04-affiliate-programs-comparison.md`.

### Ideal Collection Page Layout
Top of page:
- Clear one-line disclosure: *"Some links below are affiliate links — I may earn a small commission at no extra cost to you. Prices fluctuate live."*
- Quick filter chips: `All` | `Under ₹499` | `₹500–₹999` | `₹1,000–₹1,999` | `College` | `Old Money` | `Streetwear` | `Office`
- Cards sorted newest first by **Reel #**:
  - `Reel #07 — 1 Black Trouser, 3 Looks`
  - Each item shows: Item Name, Merchant, Approx. Price (checked date), Fit Note (*"Relaxed fit — true to size"*), Honest Tag (`Review-checked`), Clear Button (`Check on Myntra` / `Check on Amazon`), and an `Alternative` link when stock is thin.

---

## 4. Comment Keyword Strategy

- **Short, single uppercase word** — easy to type fast on mobile: `FIT`, `CARGO`, `LINEN`, `POLO`, `COLLEGE`, `STREET`, `SALE`, `COMBO`, `DROP1`.
- **Never use digits, single letters, emojis or generic words** (`1`, `2`, `a`, `hi`, `link please`) as automation triggers — they collide with normal comments and some tools ignore or mis-fire on them. The "Comment `1` or `2`" debate in `07` Day 4 is a **poll CTA only**, not a DM keyword.
- **The keyword must appear verbatim** — on-screen (around second 1–2 and on the final frame), spoken in the VO, in caption line 1 or as its own line, and in your pinned comment. Automation matches text; "links plz", "LINKK" or a missing caption keyword = no DM.
- **Series-specific keywords** (`DROP1`, `DROP2`, `DROP3`, `ACC`) prevent sending the wrong product list when an old Reel resurfaces weeks later.
- **Pinned comment (within 2 minutes of posting):** e.g., *"Comment `CARGO` and I'll DM the 3 links + sizing notes — or tap the link in bio → Reel #17."*
- **Rotate public comment replies** (3–5 human-sounding variations) where the tool supports it, so identical replies don't look like spam; otherwise reply manually to the first comments:
  - *"Sent to your DMs! Check Message Requests if it's hidden."*
  - *"Dropped the links + sizing note in your DM."*
  - *"Check your inbox — also saved under Reel #XX in the bio link."*
- **Non-keyword comments still matter:** automation only catches the exact word; manually private-reply to genuine "link please / price?" comments (one private reply per comment, within 7 days) and never argue in comments.

---

## 5. CTA Optimization (Where Clicks Are Won or Lost)

| Lever | Weak (avoid) | Strong (use) | Why |
|---|---|---|---|
| **Placement** | Keyword only in caption or spoken at the end | Keyword on-screen at ~1–2s *and* on the final card + spoken + caption | Most viewers never reach the last second or open the caption |
| **Wording** | "Link in bio" (generic) | "Comment `CARGO` — I'll DM the 3 links + size tip" | One action, one word, clear payoff |
| **Specificity** | "Comment for links" | "Comment `SALE` for the 3 under-₹999 picks (prices checked today)" | Exact keyword = automation catch; specific promise = intent |
| **Destination** | Always a 6-item collection page | Single-item verdict → direct affiliate link; multi-item Reel → collection page pre-anchored to Reel #XX | Fewer redirects on single items; collection page for choice |
| **DM message** | Long paragraph, multiple links, vague button | 2–3 items max, price + sizing note, 1 clear button, 1-line disclosure, "check Message Requests" | It's the only private reply allowed per comment `[VERIFIED]` |
| **Fallback** | None | Pinned comment + Story + bio hub all say "Reel #XX" | Catches viewers when the DM lands in Message Requests or the tool hits a cap |
| **Testing** | Changing everything at once | A/B generic `LINK` vs specific keyword; direct link vs collection page; early vs late on-screen keyword | Isolates what actually moves Comment Keyword Rate and DM→Link CTR |

**Avoid:** engagement bait ("comment to win", "comment `YES` if you agree"), fake urgency ("only 2 left!" unless verified), and promising links you cannot deliver. "Comment `KEYWORD` for links" is a value exchange, not bait.

---

## 6. Comment-to-DM Automation Setup (Compliant!)

**Golden rule:** use **only Meta-approved tools built on the official Instagram API** (connected via official Instagram login / Graph API). **Never** use unofficial browser bots, scrapers, auto-commenters or auto-follow bots — they risk action blocks and account suspension, and they break the rules below.

### Free-tier options compared (Dec 2026)

| Tool | Free allowance | Watch-outs before you pick it | Label |
|---|---|---|---|
| **Zorcha Free** | Unlimited automations, DMs & contacts; includes "Ask for Follow"; 15K AI credits; basic queue/analytics | Follow-ups, DM variations and hourly safety controls are Pro (₹799–₹1,199/mo); **no built-in hourly throttle on Free** — you must pace yourself | Vendor pricing `[VENDOR CLAIM — verify at signup]` |
| **Wishlink Engage** | Bundled with a free Wishlink account | Only works cleanly when featured SKUs are Wishlink partner brands; per-automation keyword limits & analytics live in the Wishlink dashboard | Bundled feature `[VENDOR CLAIM]` |
| **SuperProfile AutoDM Free** | Unlimited comment-to-DM on posts/Reels (1 IG account); 1 keyword per automation; up to 10 lead-magnet leads | "Sent via @SuperProfile.bio" branding on DMs; Stories/Lives/DM triggers, follow-gating and follow-ups need Creator (₹99 first month, then ₹499/mo) | Vendor pricing `[VENDOR CLAIM, consistent with SuperProfile pricing page Dec 2026]` |
| **LinkDM Free** | 1,000 DMs/month, 1 IG account, LinkDM branding | One viral Reel can exhaust 1,000 DMs in a day; automatic public comment reply is listed as a Pro feature ($19/mo) in third-party reviews — confirm at signup | Free cap `[VERIFIED via LinkDM pricing/help, Dec 2026]`; public-reply restriction `[VENDOR CLAIM]` |
| **ManyChat Free** | **25 Active Contacts/month**, 4 live automations, 2 channels, branding | One Reel can burn 25 contacts — **test-only**, not for production | `[VERIFIED — ManyChat Help Center, Dec 2026]` |

**Match tool to the `07` calendar:** 30 Reels × ~13 distinct keywords (COLLEGE, COMBO, DROP1, BLACK, SUMMER, OLD, LINEN, DROP2, STREET, CARGO, OLIVE, DROP3, ACC, POLO, SALE, TOP5, plus remixes) means you need **multi-keyword automations**. Zorcha Free or Wishlink Engage fit that best; SuperProfile Free's 1 keyword per automation and LinkDM Free's 1,000 DMs/month are fine starter tests but will bottleneck first. If you use SuperProfile Free, run one keyword per week only.

### Meta Private Reply & messaging rules (read before configuring anything) `[VERIFIED — Meta developer docs, Dec 2026]`
- **One private reply per comment.** Plan the single DM to carry everything: link/button, sizing note, fallback and disclosure.
- **Deadline: within 7 days of the comment** (posts, Reels, ads, Stories). Live comments can only be answered during the live broadcast.
- **Rate cap: 750 private-reply calls per hour per Instagram Professional account** for post/Reel comments. Exceeding it returns API errors (e.g., code 613) — during a viral spike, replies queue or fail.
- **A comment does NOT open the 24-hour messaging window.** You may send follow-ups only **after the user replies to your DM**, and then only within **24 hours** of their reply.
- Rapid identical public replies or messages are a spam signal — rotate reply copy and keep DMs genuinely relevant to the keyword.

### Safe 2-step DM flow (better deliverability & less spam)
1. **Trigger:** User comments `[KEYWORD]` on Reel `#XX` (comment appears; tool sends public reply variant + one private reply).
2. **DM Message 1 (the ONLY private reply — make it complete and immediate):**
   > *"Hey! Here are the picks from **Reel #XX** ([short title]):*
   > *1. [Item 1] (approx. ₹XXX) — [sizing note]*
   > *2. [Item 2] (approx. ₹XXX) — [sizing note]*
   > *Tap below to view all links & alternatives 👇"*
   > *[Button: View Reel #XX Links]* → collection page anchored to Reel #XX (or direct affiliate link for a single-item verdict)
   > *"Affiliate links — no extra cost to you."*
   > *"If this message is hidden, check Message Requests; links are also in the bio under Reel #XX."*
3. **Optional Follow-Up (ONLY if the user replies to the DM — within Meta's 24-hour window):**
   > *"What's your usual height/size or budget? Reply here — helps me shortlist better finds for future Reels."*
4. **Manual fallback (anytime, within 7 days of the comment):** if a tool misses a keyword, quota runs out or a commenter writes "link please", send a manual private reply to that comment from the inbox within the 7-day window.

*(Note: "Ask for a follow before sending the link" is offered by some tools — e.g., Zorcha "Ask for Follow", Wishlink Engage "Follow First". For a brand-new account testing conversion, **instant value without gating** usually feels more trustworthy and gets higher click-through, and a follow-gate can silently drop the link when someone doesn't follow. Test gating only once you have >500 keyword comments/month, keep the bio fallback, and never make the follow feel like a condition for something already promised.)*

---

## 7. Tracking, Attribution & Measurement Plan

Since Instagram affiliate sales cross multiple platforms (IG → DM → Collection Page → Merchant app), track **4 layers** in a single free Google Sheet (tabs: `Reels`, `Funnel`, `Affiliate_Orders`, `Tests`). `11` sets this sheet up on Day 4–5.

### Layer 1: Instagram Content Metrics (per Reel — capture at 24h, 72h and 7 days)
`reel_id | date_posted | slot_ist | topic | pillar | template | length_sec | views | reach | avg_watch_sec | skip_or_3s_hold_pct | saves | shares | comments | profile_visits | follows | notes`
- If Insights doesn't show a 3-second hold number directly, estimate it from the retention graph (or log "skip rate" if shown) and mark the method in `notes` so you compare like with like.

### Layer 2: Funnel Engagement (per Reel)
`reel_id | date | comment_keyword | keyword_comments | dm_sent | dm_failed | dm_link_clicks | notes`
- `keyword_comments` = comments containing the exact keyword that you observed; `dm_sent` = private replies the tool actually delivered; `dm_failed` = missed/quota/rate-limited.
- Split channel traffic with query parameters on links you control (collection page / microsite): `?src=ig_dm_r07` vs `?src=ig_bio_r07`, plus a GA4 / Plausible / GoatCounter event on the outbound button. **DM clicks ≠ bio clicks ≠ merchant clicks** — keep them separate.
- Linktree/Beacons free tiers usually give only aggregate clicks; if you need per-Reel and DM-vs-bio splits, use the static microsite or the Wishlink dashboard.

### Layer 3: Affiliate Network Click & Order Sub-IDs
Use whatever tracking field each network actually supports — and verify it in the dashboard, because they differ:
- **Amazon Associates:** Custom Tracking IDs (supported; e.g., `fitcheck-ig-bio`, `fitcheck-ig-dm`, or one per series). `[VERIFIED feature]`
- **Wishlink:** campaign/collection links + Engage analytics (per-link/per-collection breakdown in the Wishlink Creator app; confirm current fields).
- **EarnKaro / Cuelinks / Admitad:** use the sub-ID / campaign / source field **if offered on your account** (field names and availability vary by network and campaign). If a network offers no sub-ID, fall back to one link per channel and use order timestamps + campaign rate in the order report. Do not assume a sub-ID exists until you see it in the generator.

### Layer 4: Realized Earnings (post-return, per month × platform)
`month | platform | clicks_reported_by_network | orders_placed | confirmed_orders | cancelled_returned_orders | still_pending_orders | confirmed_order_value_inr | confirmed_commission_inr | payout_received_inr | payout_date | notes`
- `orders_placed` = every order attributed to your links in that month's cohort (confirmed + cancelled/returned + still pending).
- `confirmed_commission_inr` = commission on **confirmed** orders only; pending commissions stay in `still_pending_orders` until the network's return window closes (commonly ~30–75 days depending on network — check each dashboard).

### Derived metrics — formulas & definitions (use these exact definitions everywhere)

| Metric | Formula | Notes |
|---|---|---|
| Save Rate | `saves / reach` | Per Reel; matches `10` §6 |
| Profile Visit Rate | `profile_visits / reach` | Per Reel; denominator `reach` or `views` — pick one and stay consistent |
| Follow Rate | `follows / profile_visits` | Tells you whether the bio converts visitors into followers |
| Comment Keyword Rate | `keyword_comments / views` | Matches `10` §6 ("keyword comments / views") |
| DM Delivery Rate | `dm_sent / keyword_comments` | Diagnoses tool quota/rate-limit failures |
| DM → Link CTR | `dm_link_clicks / dm_sent` | Matches `10` §6 ("link clicks / DMs sent") |
| Bio Click Rate | `bio_link_clicks / profile_visits` | Aggregate (or per-Reel on microsite via `?src=ig_bio_rNN`) |
| Overall View-to-Click Rate | `(dm_link_clicks + bio_link_clicks) / views` | "Total link clicks" = own link clicks from Layer 2 |
| Click → Order Rate | `orders_placed / (dm_link_clicks + bio_link_clicks)` | Compare against network-reported clicks as a sanity check; don't mix the two click sources in one ratio |
| Confirmed Rate | `confirmed_orders / orders_placed` | = 1 − Return/Cancel Drag |
| Return/Cancel Drag % | `cancelled_returned_orders / orders_placed` | Only valid once the cohort's return window has closed |
| AOV (Confirmed) | `confirmed_order_value_inr / confirmed_orders` | Feeds the `10` economics model |
| Realized Commission Rate | `confirmed_commission_inr / confirmed_order_value_inr` | Should land near the blended assumption in `10` (5–7.5%) |
| Effective EPC | `confirmed_commission_inr / (dm_link_clicks + bio_link_clicks)` | Realized earnings per own-link click |
| RPM | `confirmed_commission_inr / views × 1000` | Sanity-check against `10` §3 |

### Attribution caveats (read before trusting any number)
- **Network-reported clicks ≠ your link clicks.** Redirects, link previews, bots, in-app browsers and cookie blocking all create gaps. Use your Layer 2 clicks for CTR and network clicks only as a cross-check.
- **Last-click cookies.** If a user taps your link and then buys via another creator's link or a direct app open, the commission may go elsewhere. Cookie windows differ by network.
- **Returns reverse commissions.** Pending ≠ money. Never record `confirmed_commission_inr` until the network marks the order confirmed; Amazon adjusts refunds in later payouts.
- **Small samples mislead.** Fewer than ~30 clicks or ~100 orders is noise — don't call a winner or a failure on it. Report Month 1 as directional `[HYPOTHESIS]` baselines, not benchmarks.
- **No user-level attribution.** Never claim "this follower bought" — you cannot see it.

### Measurement cadence
- **Per Reel:** log Layer 1 + Layer 2 at 24h, 72h and Day 7 (10 minutes total).
- **Weekly (Friday/Sunday):** update funnel rates, pick next week's single test (`07` §5), check every live link still resolves to the exact product.
- **Monthly (after return window):** close Layer 4, compute realized EPC/AOV/Return Drag, update the `10` model with **measured** values, and replace assumptions one by one.

---

## 8. Common Conversion Leaks & Fast Fixes

| Symptom | Likely Root Cause | Fast Fix |
|---|---|---|
| High views, very few comments | CTA buried at end or unclear keyword | Keyword overlay on-screen at ~1–2s AND final frame; spoken CTA; exact keyword in caption line 1 + pinned comment |
| High comments, low DM link clicks | DM lands in Message Requests, feels spammy, or button is unclear | Say *"check Message Requests"* in the reply/pinned comment; keep DM short with 1 clear button; include bio fallback |
| Keyword comments exist but no DMs sent | Tool hit free cap (LinkDM 1,000/mo), rate limit (750/hr), or tool only matches one keyword (SuperProfile Free) | Check tool dashboard; manually private-reply within 7 days; post pinned comment + Story pointing to bio; upgrade only the bottleneck tool |
| Commenters write "link please" / wrong spelling | Automation only matches the exact keyword | Show spelling on-screen & in caption; manually private-reply to genuine requests; keep keyword short and uppercase |
| High link clicks, almost zero orders | Out-of-stock item, wrong price shown, wrong variant, or slow redirect | Check stock/price before posting; link the exact variant; single-item Reels → direct link; re-check links every weekend |
| Orders placed, high cancellations | Poor fabric/sizing expectations | Run the Review Red-Flag Auditor prompt (`08-ai-prompt-library.md`) before every Reel; put sizing warning in the DM, not just the Reel |
| Good clicks on bio link, zero tracking | Untracked raw links or links without sub-ID | Tag every card/button with a Reel sub-ID / tracking ID; on a microsite use `?src=ig_bio_rNN`; verify the network records clicks |
| Old Reel suddenly gets views again, but the hub card is stale | Dead link or changed price on an evergreen Reel | Update the hub card/link to the current product or an "Alternative pick"; reply to new comments within the 7-day private-reply window |

---

## 9. Compliance Guardrails (Meta + ASCI India + Amazon + Privacy)

**Meta / Instagram**
- Use only Meta-approved official-API automation tools; no scrapers, mass-DM bots, auto-follow or auto-comment tools.
- One private reply per comment, within 7 days; 750/hour cap; follow-ups only after the user replies and within 24 hours.
- No cold DMs to people who never commented or messaged; no purchased comment/DM engagement; no identical reply spam.
- Don't edit a Reel's caption/keyword after publishing without updating the automation rule (mismatch = wrong or missing DM).
- Disclose paid partnerships/brand deals with Instagram's branded-content label; keep `#ad`/`#collab` separate from affiliate disclosure.

**ASCI India & consumer-protection**
- Affiliate content is promotional: caption carries `#affiliate` or *"Affiliate links — I may earn a small commission at no extra cost to you"* (visible without tapping "more" where possible: in the first lines or the end-card overlay), and DMs carry one disclosure line.
- No misleading claims: no "I wore this for 3 months" or "I own this" unless true; no fabricated discounts/MRPs; prices always "approx. ₹X — checked [date]".
- AI styling visuals are labelled `"AI styling concept"` — never presented as real footage of you wearing the product (`06` §8/§10).
- No guaranteed returns or income claims; no medical/quality guarantees.

**Amazon Associates**
- Register your exact traffic sources (Instagram + landing page); disclose clearly; no `bit.ly`/third-party cloaking; no re-hosting product images; verify SiteStripe/PA-API features in your own account.

**Privacy & community**
- If someone DMs height/body measurements/budget, use it only to answer them; ask permission and blur handles before featuring any follower request on a Reel or in a Highlight.
- Never share screenshots of DMs showing usernames or personal details without consent; don't repost followers' photos without permission.
- Keep brand-deal/gifting relationships disclosed even when the product was free.

---

## 10. Day-1 Beginner Setup Checklist (₹0, ~90 minutes total)

| Step | Action | Time |
|---|---|---|
| 1 | Convert `@fitcheck.diaries` to an Instagram **Professional account** (Creator recommended), add profile picture, set the ≤30-char Name field (29-char version in §2) and the 134-char bio | 10 min |
| 2 | Pick **one** hub: Wishlink storefront (fastest if approved) or free static microsite (most control). Add the affiliate disclosure line at the top | 15–25 min |
| 3 | Join the Day-1 affiliate rails: Wishlink, EarnKaro, Myntra Ultimate Glam Clan (apply; Amazon Associates only after public content is live — it requires an active site/traffic source) | 20 min |
| 4 | Create the 5 Highlight covers (`START HERE`, `UNDER ₹999`, `OLD MONEY`, `STREETWEAR`, `REVIEWS`) with placeholder Stories; add the "How to get links" explainer | 15 min |
| 5 | Pick **one** DM tool (Zorcha Free, Wishlink Engage, or SuperProfile Free), connect your IG, create a test keyword, and send a test comment from a friend's/secondary account — confirm the DM lands in **Message Requests**, the button opens the right page, and the public reply appears | 15 min |
| 6 | Set up the Tracking Google Sheet with tabs `Reels`, `Funnel`, `Affiliate_Orders`, `Tests` using §7 columns | 10 min |
| 7 | End-to-end test: comment keyword → DM arrives → button → hub shows "Reel #XX" card → affiliate link loads the exact product at the expected price | 5 min |
| 8 | Post the "How to get links" carousel/Reel by Day 5 so it can become Pin 3; publish the first Story poll | Week 1 |

*Total cash cost: ₹0 (phone/data excluded). Re-verify each tool's free-tier limits at signup — they change frequently (ManyChat's free cap already moved from 1,000 contacts to 25 Active Contacts/month).*
