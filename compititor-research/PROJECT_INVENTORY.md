# PROJECT INVENTORY — Men's Fashion Instagram Affiliate Business (`@fitcheck.diaries`)

**Inventory date:** 2026-12-21 (updated after specialist audits and QA)  
**Project root:** `C:\Users\Administrator\Downloads\Affiliate-Marketting\compititor-research\`  
**Research mode:** Hybrid — public web research, official documentation, YouTube oEmbed checks, anonymous public Instagram reads via Playwright (no login), plus independent sub-agent audit and correction loop.

---

## 1. Actual Project Scope (from existing instructions + Master Orchestrator prompt)

Execution-ready, evidence-labelled blueprint for launching an Indian men's clothing Instagram affiliate business (`@fitcheck.diaries`) on a minimal budget using Instagram Reels, comment-to-DM funnels, and curated affiliate link hubs.

**Constraints carried through all files:**
- Niche: men's clothing/fashion, India, budget-conscious college students and young professionals.
- Channel: Instagram Reels + profile funnel + link-in-bio; minimal spend (≤ ₹500 Month 1; free/open-source tools).
- **Google Flow excluded** from all active workflows and recommendations.
- **CapCut excluded for India** (banned under Section 69A IT Act) — India-safe editors only (VN Video Editor, Instagram Edits, DaVinci Resolve Free, HyperFrames).
- No fabricated metrics, follower/view counts, commissions, timestamps, or affiliate relationships; labels `[VERIFIED]` / `[ESTIMATE]` / `[HYPOTHESIS]` / `[UNKNOWN / NOT DISCLOSED]`; unavailable IG views marked `NOT PUBLIC`.

---

## 2. Final Deliverables (14) — Markdown / CSV

| File | Final Deliverable | Size (bytes) | Status |
|---|---|---:|---|
| `00-executive-summary-and-index.md` | Master index + top findings | 12,800 | Updated post-audit (links to all 14 + audit/planning files) |
| `01-market-intelligence.md` | 1. Market Research Report | 43,000 | Audited — 2 Critical + 11 Major + 6 Minor fixed; §12 Assumptions & Unknowns added; source register updated |
| `02-competitor-database.md` | 2. Competitor Intelligence Database (readable) | 97,000 | Audited — MD matches CSV cell-for-cell; 19 Verified / 6 Probable / 5 Unknown; 10 empty CTAs filled; 5 labels corrected; watchlist & citations fixed |
| `02-competitor-database.csv` | 2. Competitor Intelligence Database (data) | 82,000 | 30 rows × 37 cols (16 required + source/confidence + 16 live-data cols); live-verified 2026-12-21 |
| `03-viral-reels-reverse-engineering.md` | 3. Viral Reel Analysis (report) | 87,300 | Audited — three evidence tiers; hypothesis labels; 11-row like-discrepancy & 24 hidden-like notes; watch-log template |
| `03-live-ig-reels-verified.csv` | 3a. Live IG reel sample (100 real Reels) | 75,000 | 100 rows × 19 cols; 76 visible-like + 24 hidden-like flagged; views blank/NOT PUBLIC; 11 og-vs-payload rows flagged |
| `03-viral-reels-database.csv` | 3b. 100-entry reverse-engineering blueprint | 130,000 | 100 rows × 23 cols; inferred observation columns renamed `_hypothesis`; 40/20/40 evidence types |
| `04-affiliate-programs-comparison.md` | 4. Affiliate Program Comparison | 68,800 | Audited — official Dec 2026 rates verified; Flipkart attribution/payout, LehLah ToS, Wishlink terms, HaulPack/Admitad fixes; source table rebuilt |
| `05-workflows-and-youtube-library.md` | 5. YouTube Workflow Research Library | 78,000 | Audited — 54/54 links valid (30 oEmbed YouTube + 23 docs/pricing/repos + 1 channel); tool caps corrected; IDM-VTON/FLUX dev licence warnings added |
| `06-content-production-sop.md` | 6. AI Content Production SOP + 7. Reusable Templates | 42,700 | Audited — 14 steps, 10 templates, 50 ideas, 20 hooks, 10 CTAs; IDM-VTON blocked for monetized use; disclosure & licence gates; Kling/SuperProfile aligned |
| `07-30-day-content-calendar.md` | 8. 30-Day Instagram Content Calendar | 17,300 | Audited — 8/8/6/5 + Community/Authority 3 = 30 days; testing calendar; season swap; keyword contradictions fixed |
| `08-ai-prompt-library.md` | 7b. Reusable AI Prompt Library | 33,200 | Audited — 21 prompts; compliance/guardrails; disclosure-first caption prompt; visual vs listing gate |
| `09-conversion-funnel.md` | 9. Affiliate Conversion Funnel | 30,500 | Audited — bio 134 chars, name 29 chars, Meta private-reply rules corrected, tool table, tracking 13 metrics, compliance & Day-1 checklist |
| `10-business-economics-model.md` | 10. Business Economics Model | 17,400 | Audited — cost totals corrected; derivation ledger; break-even; assumptions; pre-TDS labels; math verified |
| `11-90-day-execution-roadmap.md` | 11. 90-Day Execution Roadmap | 15,400 | Audited — calendar math (23 live Reels Day 30), time budget 7.5–9 hr/wk, dependency gates, name field synced |
| `12-automation-architecture.md` | 12. AI Automation Architecture | 31,900 | Audited — 12-component matrix with inputs/outputs/APIs/risks; WhatsApp cost snapshot; unsafe scraping/automation removed; MVP first |
| `13-master-integrated-business-blueprint.md` | 13. Master Integrated Business Blueprint | 23,200 | Created from audited deliverables; updated with audit corrections |
| `14-final-independent-qa-report.md` | 14. Final Independent QA Report | to fill | Auditor findings + correction log + acceptance gate |

**Note:** No `.xlsx`/`.ods` workbooks or spreadsheet formulas exist; structured data is RFC-4180 CSV and tracking/economics formulas are documented as text/schema in `09` and `10`.

---

## 3. Orchestrator & Audit Documentation

| File | Purpose |
|---|---|
| `PROJECT_INVENTORY.md` | This inventory |
| `RESEARCH_STATUS.md` | Deliverable-by-deliverable status, evidence maturity, orchestration phase status |
| `RESEARCH_GAPS.md` | Known limitations, hard platform limits, audit-discovered issues & resolutions |
| `EXECUTION_PLAN.md` | Agent assignments, file ownership, QA and correction plan, tracking log |
| `audit/agent-01-market.md` … `audit/agent-09-automation.md` | Specialist agent audit reports (findings, fixes, limitations) |
| `audit/qa-independent-audit.md` | Independent QA auditor report (read-only findings + gate) |

---

## 4. Raw Evidence & Reproducibility

**`data/`:** `ig-live-profiles.json` (30 original attempts incl. failures), `ig-live-profiles-fix.json` (9 corrected/candidate handles), `ig-live-profiles-fix2.json` (8 replacement candidates), `ig-live-profiles-final30.json` (final 30), `ig-live-reels.json` (100 raw reel reads), `live-reels-summary.json`, `live-reels-md-section.md`, `phase2-live-summary.json`.

**`scripts/`:** `ig_live.py`, `ig_reels.py`, `merge_profiles.py`, `update_phase2.py`, `update_phase2_md.py`, `build_live_reels.py`, `update_phase3.py`, `update_index.py`, `validate_deliverables.py`. Validation command: `python compititor-research/scripts/validate_deliverables.py` → expected `VALIDATION: OK`.

---

## 5. Preservation & Change Log

- Existing research was preserved and improved in place; no deliverable was discarded.
- Phase 3 now holds **two evidence sets** side by side (live 100-reel metadata sample + 100-entry format blueprint); they are not conflated.
- Every specialist edit is documented in its `audit/agent-XX-*.md` report; cross-file fixes and QA findings are logged in `14-final-independent-qa-report.md`.
- Research date stamp remains **2026-12-21**; live Instagram reel timestamps are recorded as raw `fetched_at_utc` 2026-12-22T03:07–03:12Z (the 2026-12-21 local pass).
