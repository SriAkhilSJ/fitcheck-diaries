# Agent 6 Audit — AI Content Production Engineer

**Scope owned:** `06-content-production-sop.md`, `08-ai-prompt-library.md`  
**Report date:** 2026-12-21  
**Verdict:** **PASS AFTER FIXES — READY WITH DOCUMENTED LIMITATIONS** (all in-scope gaps fixed; remaining items are cross-file or external volatility)

---

## 1. Counts Verified Programmatically (Python regex, post-edit)

| Item | Required | Actual | Status |
|---|---|---|---|
| End-to-end pipeline steps (Discovery → Analytics) | Full chain | 14 steps (AI Image step 7, AI Video step 8, Editing 9, Caption/CTA 11, Affiliate Link 12, Publishing 13, Analytics 14) | PASS |
| Reusable Reel templates (`### Template N:`) | 10 | 10 (1–10) | PASS |
| Content ideas (numbered list, §5) | 50 | 50 (1–50, unique) | PASS |
| Hooks (numbered list, §6) | 20 | 20 (1–20, unique) | PASS |
| CTA variations (table rows, §7) | 10 | 10 | PASS |
| Prompt library (was 14) | Usable, with gates | 21 prompts (added 1.3, 2.4, 3.2A, 3.2B, 3.4, 4.3, 5.2) | PASS |
| Prompt IDs referenced in 06 exist in 08 | — | 3.2A, 3.2B, 3.4, 5.1, 6.1 | PASS |
| Google Flow | Excluded | Only exclusion notes; zero recommendations in 06/08 | PASS |
| CapCut | Excluded (India ban) | Only ban/exclusion notes; VN / Instagram Edits / DaVinci Resolve Free / HyperFrames used | PASS |

---

## 2. Findings & Disposition

| ID | Severity | Issue | Fix / Status |
|---|---|---|---|
| F-01 | **Critical** | 06 §2 recommended **IDM-VTON (Hugging Face Spaces)** as a free VTO option for a monetized affiliate account. Official repo/model card: code + checkpoints are **CC BY-NC-SA 4.0 (non-commercial)** — verified by web check on 21 Dec 2026. Outputs cannot be used in monetized Reels. | **FIXED (06, 08):** marked non-commercial / not for monetized content in 06 §2, §2.1, §8.3 and 08 header/§0/§3; commercial-safe path = flat-lay (default), FLUX.1 [schnell] (Apache 2.0), Wan 2.2 (Apache 2.0), or paid commercial APIs. **Cross-file OPEN (05):** 05 §2.6 (lines 153–162) and §3 (line 337) still present IDM-VTON as a free/$0 workflow option without an adjacent NC warning; owner Agent 5 / orchestrator. |
| F-02 | **Major** | 06 §2 listed Kling / Hailuo / Runway / Luma free credits as AI-video options without the watermark/non-commercial restriction, contradicting 05 §2.7 & §5 (Kling free = non-commercial/watermarked). | **FIXED:** 06 §2, §2.1 and 08 §0/§4 now state free cloud video tiers are watermarked and/or non-commercial → use ₹0 pan/zoom motion or local Wan 2.2 / paid commercial tier only. |
| F-03 | **Major** | ASCI disclosure gap: 06 §10/§12 and 08 Prompt 2.3 only required caption disclosure. Missing: label in **first 2 lines before "… more"**; on-screen overlay **≥ 3s for Reels ≤ 15s, ≥ 1/3 runtime for > 15s (< 2 min)**; verbal disclosure in first 10s when VO used; virtual/AI persona must disclose it is not a real person. Verified against ASCI Influencer Guidelines (PDF + disclosure tool page, fetched 21 Dec 2026). | **FIXED:** 06 §1 note, §10.2, §11 storyboard, §12 checklist; 08 §0, Prompt 2.2, 2.3, 5.1. |
| F-04 | **Major** | AI model consistency workflow was thin (single prompt; no persona lock, reference set, seed control, or consistency QA) and 08 had no product-accurate/truth-source visual prompt. | **FIXED:** 06 §8 rebuilt (8.1 red lines, 8.2 persona → 4–6 ref set → per-Reel lock → QA, 8.3 tool/licence table); 08 adds Prompt 3.2A (persona identity block), 3.2B (reference set), 3.4 (truth-source-only garment preview), 3.6 expanded negative block. |
| F-05 | **Major** | Product accuracy gate lacked detailed AI feature-lock checks (collar, buttons, pockets, print, sleeve, hem), anatomy checks, variant/stock check, and any sign-off record; no visual-vs-listing QA prompt. | **FIXED:** 06 §10 split into 10.1 product/visual accuracy, 10.2 disclosure, 10.3 `qa-log.csv` sign-off; 08 Prompt 5.1 rewritten and Prompt 5.2 (visual vs listing gate) added. "AI clothing must not falsely imply actual features/fit" encoded as red lines in 06 §1/§8.1/§10 and 08 §0/3.3/5.1. |
| F-06 | **Major** | No real tool comparison or free-tier limitation table (only a single stack table). | **FIXED:** 06 §2.1 added — comparison across editors, AI image/VTO/video, LLM, design, scheduling, comment-to-DM with free-tier caps and verdicts, labelled snapshot; 06 §2 rows corrected (licence gate, audio/TTS terms, CapCut VPN warning). |
| F-07 | **Minor** | CTA keyword conventions conflicted with 07/09: `DROP04` vs `DROP1..` in 07/09; numeric `999` vs 09's "single uppercase word" rule; hard-coded `Reel #12`. | **FIXED (06 §7):** `DROP4`, `BUNDLE`, `Reel #XX` + keyword convention note (on-screen at ~10s, spoken, caption, no leading zeros). 07/09 untouched. |
| F-08 | **Minor** | 08 Prompt 2.3 placed disclosure after the CTA line, did not require first-2-lines placement, omitted overlay text/timing and verbal line. | **FIXED:** rewritten so Line 1 = disclosure label + keyword hook, Line 2 = plain-language commission note; outputs overlay text + timing, AI label, verbal line, self-check. |
| F-09 | **Minor** | 08 Prompt 5.1 had numbering mixed with instructions and missed video overlay, AI misrepresentation, tool/rights and stock checks. | **FIXED:** 10 numbered audit rules, verdict + violations table + corrected caption + disclosure pack + truth-source diff. |
| F-10 | **Minor** | 08 Prompt 6.1 metric columns did not match `09` Layer 1–2 schema (missing Reach, Profile Visits, Follows, DM Link Clicks, Bio Link Clicks). | **FIXED:** aligned to 09 §6 layers; added derived-rate formulas and < 500 views warning. |
| F-11 | **Minor** | Storyboard template (§11) and editing checklist (§12) lacked visual type, truth-source lock, disclosure timing, audio rights, approx.-price overlay and keyword-match checks. | **FIXED:** 06 §11/§12 updated. |
| F-12 | **Minor** | Pipeline did not explicitly separate optional AI Image / AI Video from real-footage/default path, and had no publishing→analytics handoff detail. | **FIXED:** 06 §1 steps 7–8 relabelled + AI usage rule; 06 §13 added (24h/72h/7d capture, sub-ID, Prompt 6.1 loop). |
| F-13 | **Minor** | Product reference workflow had no machine-readable template or rules for which images may legally be used in Reels/AI tools. | **FIXED:** 06 §9 adds `product-meta.json` template, Garment Truth Block, Tier 1–3 "Never" sourcing ladder. |
| F-14 | **Minor** | 08 lacked onboarding (placeholder legend, truth-source/anti-hallucination rule, compliance block, guardrails) and batch-planning/₹0 motion prompts. | **FIXED:** 08 §0 added; Prompts 1.3, 2.4, 4.3 added. |
| F-15 | **Minor (cross-file, not edited)** | 07 uses "Community" (Days 14, 22) and "Authority" (Day 30) pillar labels outside the 4-pillar taxonomy in 06/07 §1; 06 Template 9 CTA `UPGRADE` vs 07 Day 11 "Follow + Share" (variant, not a contradiction). | **OPEN** for orchestrator / Agent 7. |
| F-16 | **Minor** | 06 §2 listed unverified `gemini-api-cli`. | **FIXED:** replaced with Gemini free web / Google AI Studio free tier / local Ollama + data-training caution. |
| F-17 | **Info** | `openpost` scheduling mention left as-is (unverified free-tier terms; Meta Business Suite remains primary). | **DOCUMENTED LIMITATION** — verify before relying on it. |

---

## 3. Edits Made

**`06-content-production-sop.md`** (325 → 449 lines)
- §1: relabelled AI Image / AI Video as optional; added AI Usage Rule and ASCI disclosure gate box.
- §2: corrected AI image, AI video and voiceover rows (licence/watermark/commercial gates); added §2.1 Tool Comparison & Free-Tier Limitations (snapshot).
- §7: normalized CTA keywords (`DROP4`, `BUNDLE`, `Reel #XX`) + keyword conventions.
- §8: rebuilt as Red Lines / consistency loop / licence-gated tool table.
- §9: rebuilt with `product-meta.json`, Garment Truth Block, image sourcing ladder, copyright note retained.
- §10: rebuilt as mandatory accuracy + ASCI/platform disclosure + sign-off workflow.
- §11–§12: storyboard and editing checklist expanded; new §13 Publishing → Analytics handoff.

**`08-ai-prompt-library.md`** (210 → 392 lines, 14 → 21 prompts)
- New §0 (how-to, placeholder legend, anti-hallucination rule, compliance block, India-safe guardrails).
- New: 1.3 Truth-Source Card extractor; 2.4 Weekly 7-Reel Slate Planner; 3.2A Persona Identity Lock; 3.2B Reference Set generator; 3.4 Truth-source-only AI garment preview; 4.3 ₹0 still-to-motion edit recipe (VN/Edits/Resolve/HyperFrames); 5.2 Visual product-accuracy gate.
- Rewritten/tightened: 1.1, 1.2, 2.1, 2.2, 2.3, 3.1, 3.3, 3.5, 3.6, 4.1, 4.2 (licence gate box), 5.1, 6.1, 6.2 (Meta 24h window, no gating, no forbidden shorteners).

**No other files edited.**

---

## 4. Verification Performed
- Programmatic counts & cross-reference check after edits (Python): all counts/IDs pass (Section 1).
- Web spot-checks (21 Dec 2026): IDM-VTON licence = CC BY-NC-SA 4.0 (GitHub `yisol/IDM-VTON` + Hugging Face model card); ASCI Influencer Guidelines disclosure placement, overlay duration (≥3s for ≤15s; ≥1/3 for >15s–<2min) and virtual-influencer disclosure (ASCI PDF + disclosure tool page).
- 05 claims for VN/Instagram Edits/DaVinci/HyperFrames, manychat/LinkDM/SuperProfile/Zorcha caps, Kling/Runway/Hailuo/Luma free tiers, FLUX.1 schnell/dev, Wan 2.2 and Canva/Figma/Meta limits were carried over from `05` §3 snapshot and cross-checked for internal consistency, not individually re-verified live.

---

## 5. Remaining Limitations
1. **Free-tier volatility:** credits, quotas (Kling 66/day, Runway 125 one-time, Canva ~20 AI uses, Buffer/Metricool caps, Meta Business Suite 25/day, ManyChat 25 contacts, LinkDM 1,000 DMs) and licence terms change frequently; §2.1 is a labelled snapshot, not a guarantee.
2. **Cross-file (Agent 5 / orchestrator):** `05` §2.6/§3 still list IDM-VTON (and `FLUX.1 [dev]` in §2.5) as free workflow options without an adjacent non-commercial warning; 05 §5's disclosure phrasing ("overlay ≥1/3 runtime + verbal in first 10s") is a conservative superset of ASCI but omits the explicit ≥3s rule for Reels ≤15s.
3. **Kolors VTO / web image generators:** not individually licence-verified; 06/08 require per-model-card verification before commercial use.
4. **AI disclosure mechanics:** Instagram's AI-info label availability and India's IT Rules (SGI) labelling practice evolve; legal review recommended before scaling AI-persona content.
5. **Prompt quality:** all 21 prompts were reviewed for completeness/consistency and truth-source guardrails, but not executed end-to-end against a real listing during this audit; usability is desk-verified only.
