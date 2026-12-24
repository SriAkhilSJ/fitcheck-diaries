# 19 — Faceless Channel Playbook (`@fitcheck_.diaries`)

**Date:** 2026-12-23 · **Decision:** the channel is **faceless** — the creator's face/identity never appears on camera. Every agent prompt and asset must follow this.
**Why it fits us:** our niche buys **price-first outfit content** (₹1,000 outfit, ₹700 tees, ₹699 trousers), not a personality. Faceless shoot formats are faster in a hostel room, need no on-camera confidence, let one person post daily, and keep the focus on the garment + price. It also avoids on-camera image/consent headaches.

---

## 1. Allowed shot types (use at least 2 per Reel)

| Shot | How | Best for |
|---|---|---|
| **Flat-lay** | Garments arranged on a bedsheet/floor/table, phone straight above | Price breakdowns, outfit combos, "3 mistakes" |
| **Hanger shot** | Garment on a hanger against a clean wall, slow pan | Single-piece styling, colour combos |
| **Chin-down on-body** | Phone at chest height on timer/tripod; frame from chin/neck down to shoes | Fit, length, proportion (face out of frame) |
| **Hands-only** | Hands folding fabric, showing collar/button/label, holding garment | Fabric, GSM, collar, print quality, close-ups |
| **Mirror selfie (phone covers face)** | Phone held over face in mirror, full outfit visible | Outfit check ("fit check") |
| **Text / screen card** | Text-on-screen over product page scroll or simple graphic | Deal checks, price comparisons, "how to buy" steps |

**Never:** face, eyes, mouth or identity of the creator; a random person's face; borrowed try-on footage; AI-generated person pretending to be a customer; fake try-on; "my face reveal".

---

## 2. Format → faceless conversion (all 10 calendar formats)

| Format | Faceless version |
|---|---|
| T1 Price vs Look | Flat-lay grid with price tags; total cost typed over the last frame |
| T2 3 Mistakes vs 1 Fix | Wrong flat-lay vs right flat-lay, text labels |
| T3 Comparison | Split-screen flat-lay / hanger (Old Money vs Streetwear) |
| T4 One Piece 3 Ways | Same trouser/shirt on 3 backgrounds (bed, wall, chair), 3 captions |
| T5 Honest Review Check | Hands-only close-ups: collar, fabric stretch, label, button stitching |
| T6 Weekly Finds | Flat-lay with numbered stickers + price + honest con |
| T7 Colour Combo Sheet | Hanger cards side by side with colour names |
| T8 Weather Rescue | Fabric close-up + steam/fan b-roll, captions explain breathability |
| T9 Archetype Upgrade | Two flat-lays side by side: "1st year vs final year" |
| T10 Deal / Steal Alert | Screen-recording of the product page, price circled, "checked [date]" stamp |

**Voice:** owner's own voiceover (Hinglish) or captions + trending music; sound-off must always work (hook text in frame 1).

**Kit:** phone, window light or one room light, clean wall/bedsheet, 2-3 hangers, tripod or book stack. Edit in **VN Video Editor / DaVinci Resolve Free / Instagram Edits / HyperFrames / Kinocut** — CapCut and Google Flow excluded.

---

## 3. Truth + compliance rules that do not change

- Never claim "I wore this / I tested this" unless the product was actually worn/tested (a real chin-down try-on or hands-on check is fine).
- Never state price/MRP/stock/fabric that is not in the Truth tab; exact numbers only.
- ASCI disclosure: first caption line **and** on-screen overlay for ≥ 1/3 runtime whenever a tracked link or brand material appears.
- Label AI b-roll as AI; never use AI for the product hero shot; no fake try-on.
- No "cheap"/"sasta" label → use budget / affordable / under ₹X.
- Human publishes; nothing auto-posts.

---

## 4. What changed in the 18 agents (prompt v3)

| Agent | Faceless change |
|---|---|
| **All 18 (shared guardrails)** | New rule 8: faceless channel — no face/eyes/identity; allowed shots list; no personal try-on claims; no fake try-on. Rule 3 now says "the human publishes and owns the account" (not "face of the account"). |
| **Storyboarder** | Shot types are now `flat-lay / hanger / neck-down on-body / hands-only / mirror / text-screen`; every shot must be faceless; first frame = hook text + garment, not a face; face-reveal bad example added. |
| **Scriptwriter** | Writes for voiceover + text-on-screen; no face-to-camera presenter; no "me wearing this" unless a real try-on exists. |
| **Hook Writer** | Hooks written for voiceover/text over garment shots; no face-reveal hooks; no personal-wear claims unless the brief says so. |
| **Outfit Planner** | Photo idea must be a faceless shot (flat-lay / hanger / chin-down crop). |
| **Editor Copilot** | Crop/cover any frame showing the creator's face; no face reveal clip; story carried by voiceover, captions, hands, garment shots. |
| **Compliance Checker** | New BLOCK conditions: any frame showing the creator's face/identity; any claim of a personal try-on that did not happen. |

Prompt source: `boss-agent/boss_agent/agent_specs.py` → regenerate cards with `python -m boss_agent.agent_specs` (18 files in `boss-agent/agents/`).

---

## 5. Week 1 — faceless shot list (from the 30-day calendar)

| Day | Reel | Faceless shoot |
|---|---|---|
| 1 | 3 reasons your outfit looks cheap (fit, length, colour) | Wrong vs right flat-lay; hands adjusting sleeve/hem; text labels |
| 2 | Complete college outfit under ₹1,499 | Flat-lay of Levi's tee + Beyoung jeans with price stickers; total ₹1,419 card |
| 3 | 3 colour combos for Indian skin tones | 3 hanger pairs on a clean wall; colour names on screen |
| 4 | Old money vs streetwear under ₹2,000 | Split-screen flat-lay; comment 1 or 2 |
| 5 | White tee buying rules (opacity, collar, GSM) | Hands-only: hold tee to window light, pinch collar, show label |
| 6 | Under ₹799 finds #01 | Flat-lay flat grid of 2 verified items + "third item verifying" card (never invent) |
| 7 | 1 black trouser, 3 looks | Same jeans × 3 flat-lays (college/date/office); honest label "regular fit jeans" |

---

## 6. Notes / limits

- No research claim here that faceless Reels outperform face Reels — the blueprint's competitor data did not separate them. This is a **format decision** for speed, consistency and privacy.
- If a brand later requires a face-on-camera deliverable, that is a new decision for the owner; default stays faceless.
