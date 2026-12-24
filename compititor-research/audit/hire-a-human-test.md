# Hire-a-Human Test — 19 FitCheck agents vs YouTube tutorials

**Source:** *The Orchestrator* field guide (Vaibhav Sisinty, p.3): "Before you automate a job, ask how you would train a new hire to do it. Then train the AI the same way." (playbook = how you do it, hero skill = routes, brand/partner/hiring skills, no match = asks you, human approves, schedule.)

**Date:** 2026-12-23 · **Method:** for each of the 18 roles, searched YouTube for a tutorial by a practising human, pulled the transcript with the video-extract MCP (2 batches, 18 videos) and compared the tutorial's steps with the agent's own job in `boss-agent/agents/*.md`.

**Honest limits:**
- Match % is an [ESTIMATE] from transcript keyword coverage + a manual gap check, not a scored human evaluation.
- No single tutorial taught 100% of any agent's full skill, because every role also carries our guardrail layer (truth tags, disclosure, approval gates, banned tools). **Strict result: 0 of 18 meet 95-100% on the full skill from one tutorial.**
- The tutorial is the **playbook** (how a human does it). Our rules are the **extra training** that takes the agent to 100%.
- Keyword coverage is literal-match and under-counts semantic matches (e.g. storyboarder video never says the word "storyboard").
- Two tutorials are in Hindi (affiliate_ops, finance_tax) and were checked with Hindi keywords. One is 49 seconds long (customer_listener).

## Results

| # | Agent | What it does (simple) | Human job it is trained on | YouTube tutorial (transcript checked) | Len | Match | What the tutorial does NOT cover (our extra layer) |
|---|---|---|---|---|---|---:|---|
| 1 | **orchestrator** | Boss. Takes your weekly goal, splits work across the 17 agents, asks your approval for gates, reports status on Telegram. | Social media manager / content team lead | [How We Plan 30 Days of Social Media Content for Clients (Step-by-Step Agency Workflow)](https://www.youtube.com/watch?v=dFdno1I3IHY) (en) | 14:10 | ~85% [ESTIMATE] | agent routing, approval gates, connector blockers, Telegram reporting |
| 2 | **competitor_scout** | Watches competitor Reels and writes what hooks/formats work (reach vs conversion lanes) with limits stated. | Competitor research analyst | [How to do a Competitor Analysis on Instagram · 3 Tools and Templates](https://www.youtube.com/watch?v=m323FVNjdfo) (en) | 8:53 | ~95% [ESTIMATE] | reach vs conversion lane split, sample limits |
| 3 | **product_sourcer** | Opens the live product page and writes a timestamped truth block: price, MRP, sizes, fabric, returns, seller, with screenshot proof. | Product researcher / affiliate product reviewer | [How to Find Winning Products for Amazon Affiliate Marketing](https://www.youtube.com/watch?v=wrRzCC4gY_E) (en) | 7:50 | ~85% [ESTIMATE] | live-page verification of price/MRP/stock/sizes/fabric/returns with timestamp + screenshot |
| 4 | **customer_listener** | Reads public comments and reviews; lists buyer pain points and objections with exact quotes. | Audience / comment researcher | [Comment Mining](https://www.youtube.com/watch?v=FtCcV3cW_sI) (en) | 0:49 | ~90% [ESTIMATE] | exact quotes + source + observed counts; public data only |
| 5 | **hook_writer** | Writes 10 hook options for the day's Reel, scores them, you pick one. | Reels hook copywriter | [I Analysed 1000+ hooks, here's what works on instagram in 2026](https://www.youtube.com/watch?v=CUwV4gmcTiE) (en) | 10:02 | ~95% [ESTIMATE] | 10-hook table + scoring rubric + truth-safety check |
| 6 | **scriptwriter** | Writes the 20-45s Hinglish script (spoken + on-screen) from the chosen hook and verified facts. | Short-form video scriptwriter | [How to Write a Script for Instagram Reels](https://www.youtube.com/watch?v=M6_xTRUbp2Y) (en) | 22:25 | ~95% [ESTIMATE] | truth-tag check per claim, Hinglish, 20-45s cap |
| 7 | **storyboarder** | Turns the script into a shot list with timings, overlays and safe zones for a phone shoot. | Director / shot planner | [How To Plan Viral Reels · Storyboarding for Retention Editing](https://www.youtube.com/watch?v=L2Cmk8EhKfs) (en) | 35:00 | ~90% [ESTIMATE] | phone-shoot feasibility, safe zones, AI b-roll labels |
| 8 | **outfit_planner** | Builds 5 outfit combos from owned clothes + verified SKUs with prices. | Men's fashion stylist | [How to Create 50+ Outfits from Just 10 Clothing Items · Mens Style Guide](https://www.youtube.com/watch?v=FF9ik98rvug) (en) | 8:15 | ~85% [ESTIMATE] | occasion brief, verified price totals, stock/size check |
| 9 | **editor_copilot** | Writes the edit plan, captions file, sound cues and disclosure timing for the human editor (VN/DaVinci/HyperFrames). | Reels video editor / assistant editor | [How to Create 30 Instagram Reels in 3 hours with VN Video Editor](https://www.youtube.com/watch?v=-0IivkKcx08) (en) | 10:05 | ~85% [ESTIMATE] | EDL, caption file, disclosure timing 1/3 runtime, safe zones |
| 10 | **caption_seo** | Writes caption, hashtags, alt text and the first-line disclosure. | Social media copywriter / SEO | [How to Find the Best Hashtags for Instagram (2026) · Step-by-Step](https://www.youtube.com/watch?v=6fLppTBDcSU) (en) | 3:09 | ~80% [ESTIMATE] | caption copy, first-line disclosure, alt text, search keywords |
| 11 | **dm_concierge** | Drafts the reply and the one tracked link for keyword comments, logs it; human sends. | DM sales / community inbox manager | [How to Set Up Instagram DM Automation (Comment Word & Send a DM)](https://www.youtube.com/watch?v=76SW7A_bOcM) (en) | 17:25 | ~90% [ESTIMATE] | tracked affiliated link, human sends, DM log, one reply per comment |
| 12 | **community_manager** | Drafts comment/DM replies, daily engage list and collab shortlist. | Community manager | [3 Community Management Strategies to Up Your Instagram Presence](https://www.youtube.com/watch?v=uhUSPH8ru1A) (en) | 9:37 | ~90% [ESTIMATE] | brand voice, escalation rules, no spam |
| 13 | **analyst** | Weekly median-based report with Keep / Kill / Scale calls and honest sample limits. | Social media analyst | [You're Reading Instagram Insights Wrong (and It's Costing You Growth)](https://www.youtube.com/watch?v=q5kIGb1q0co) (en) | 26:26 | ~90% [ESTIMATE] | medians, same-age comparison, INACCESSIBLE rule |
| 14 | **experiment_designer** | Writes one-variable test cards with metric, sample size and stop rule. | Growth / A/B test planner | [How To Do A/B Testing On Instagram](https://www.youtube.com/watch?v=1jeGUEI-GaA) (en) | 1:39 | ~85% [ESTIMATE] | pre-registered test card, sample size, stop rule, one variable |
| 15 | **affiliate_ops** | Creates tracked links with sub-IDs, confirms campaign is approved + social allowed + affiliated=true, keeps rate card and payouts. | Affiliate / publisher operations | [How to Create CueLinks Account Step by Step Guide · Affiliate Marketing for Beginners](https://www.youtube.com/watch?v=8UXRmdka3ck) (hi) | 18:13 | ~90% [ESTIMATE] | sub-ID scheme, affiliated flag, social permission, Meesho manual via Earnly |
| 16 | **merchant_relations** | Builds the D2C target list and drafts brand outreach + follow-ups; owner sends. | Influencer / brand partnerships | [How To Write A Brand Collab Email that WORKS!](https://www.youtube.com/watch?v=UiWqL-l2bFU) (en) | 12:33 | ~95% [ESTIMATE] | verified numbers only, deliverables/rate, deal tracker |
| 17 | **finance_tax** | Keeps the income/expense register, checks the INR 500 cap, flags GST/TDS to a human CA. | Creator accountant / CA | [Income Tax & GST for YouTubers / Bloggers / Instagram Creators / Freelancers · Full Guide](https://www.youtube.com/watch?v=4-y5eMbs8G0) (hi) | 49:45 | ~85% [ESTIMATE] | ledger workflow, INR 500 cap, escalate to CA |
| 18 | **compliance_checker** | Checks every asset before publish: PASS / FIX / BLOCK for disclosure, verified claims, AI labels, banned tools, unaffiliated links. | Ad compliance reviewer / legal QA | [Rules for Social Media Influencers · Start influencer marketing after knowing these rules](https://www.youtube.com/watch?v=37Uz0jDajcI) (en) | 19:13 | ~90% [ESTIMATE] | ASCI 1/3 runtime on-screen rule, AI labels, banned tools, unaffiliated-link block |
| 19 | **ai_lookbook_producer** | Builds AI concept lookbook visuals: prompts for a consistent featureless model, item cut-outs, presenter shots; hands the asset pack to the editor | AI fashion lookbook creator (image prompts + animated clips) | [How to Create AI Model Reels for Clothing Brands (Canva + AI)](https://www.youtube.com/watch?v=p5OsJjLUY3E) (en) | 22:22 | ~88% [ESTIMATE] | featureless AI character, 'AI concept' labels, no logos/text, budget-swap cards from Truth rows |

## Which we can tackle now

**Wave 1 — 95% match, only small guardrail gaps (start here):** competitor_scout, hook_writer, scriptwriter, merchant_relations. The human tutorial already trains the core craft; we add the scoring/truth/rubric layer.

**Wave 2 — 90% match, core craft covered (already next in build order):** product_sourcer (85% tutorial, but our verification SOP is proven on 4 SKUs already), analyst, dm_concierge, compliance_checker, affiliate_ops, community_manager, storyboarder, customer_listener.

**Wave 3 — 80-85% match, needs real human/tool judgment:** orchestrator (our bot already does the routing part), outfit_planner, editor_copilot, caption_seo, experiment_designer, finance_tax (CA topic; agent only logs).

## Next step per role (the actual Hire-a-Human training)
1. Keep the tutorial as the role's "how a human does it" playbook reference (now on each role card under **Hire-a-Human test**).
2. Write a 10-case test per role: 10 real inputs -> expected output checklist -> run the agent on Velona -> score pass/fail. A role is "hired" only at 9/10 or better.
3. Save failed cases as training examples in the role card (good example / bad example already exist).

See also: `boss-agent/agents/*.md` (each now has a Hire-a-Human test section), `boss-agent/boss_agent/agent_specs.py` (`HUMAN_REFERENCES`), and **results of the Wave-1 hiring test**: `hire-a-human-test-wave1-results.md`.
