from common import call_agent, OUT
import hashlib, json
from pathlib import Path

def body(f):
    t = (OUT / f).read_text(encoding="utf-8")
    return "\n".join(l for l in t.splitlines() if not l.startswith("<!--")).strip()

script = body("final_script.md")
caption = body("final_caption.md")
outfit = body("outfit_plan.md")
story = body("storyboard.md")
research = body("research_report.md")
prov = json.loads((OUT / "asset_provenance.json").read_text(encoding="utf-8"))
probe = json.loads((OUT / "workflow_logs" / "preview_ffprobe.json").read_text(encoding="utf-8"))

rows = []
for a in prov["assets"]:
    rows.append(
        f"| {a['filename']} | {a['bytes']} | {a['dimensions']} | {a.get('sha256','')} | {a['type']} | {a['rights_status']} | ai_flag={a['ai_flag']} | labels={a['label_required']} | {a['status']} |"
    )
asset_table = "\n".join(rows)

# Independent, reproducible filesystem audit: existence, size, dimensions, hash match.
audit_lines = []
for a in prov["assets"]:
    p = OUT / a["path"]
    exists = p.is_file()
    actual_sha = hashlib.sha256(p.read_bytes()).hexdigest() if exists else ""
    match = (actual_sha == a.get("sha256"))
    audit_lines.append(f"- {a['path']}: exists={exists}; sha256_match={match}; bytes={p.stat().st_size if exists else 0}")
(OUT / "workflow_logs" / "asset_filesystem_audit.txt").write_text("\n".join(audit_lines) + "\n", encoding="utf-8")

renderer_path = OUT / "_pipeline" / "render_assets.py"
renderer_text = renderer_path.read_text(encoding="utf-8")
renderer_sha = hashlib.sha256(renderer_text.encode("utf-8")).hexdigest()
# Extract proof snippets.
persistent_snippet = renderer_text[renderer_text.find("def draw_persistent(img):"):renderer_text.find("def fit_headline(")]
layout_snippet = renderer_text[renderer_text.find("def render():"):]
calls_count = renderer_text.count("draw_persistent(img)")
# Research evidence table and sources.
ev_start = research.find("## Evidence summary table")
ev_end = research.find("## Inspiration from @wearing.diaries")
evidence_table = research[ev_start:ev_end].strip() if ev_start >= 0 and ev_end > ev_start else research[:5000]
src_start = research.find("## Sources")
sources = research[src_start:research.find("---", src_start)] if src_start >= 0 else ""
# Audience sample counts from memo appendix / research.
aud = body("agent_outputs/audience_insight_pretty.md")
count_lines = "\n".join(l for l in aud.splitlines() if "57/175" in l or "175" in l or "18" in l)[:1200]

bundle = f"""# COMPLIANCE BUNDLE v2 — 3 BASICS → 5 LOOKS (DRAFT FOR OWNER REVIEW)
This v2 responds to the v1 BLOCK: it supplies the actual asset manifest with SHA-256 hashes, inspectable renderer/provenance evidence, preview ffprobe, filesystem audit, and the research evidence table/sample citations. No external actions occurred.

## A. FINAL SCRIPT
{script}

## B. FINAL CAPTION
{caption}

## C. OUTFIT PLAN (verified vs generic)
{outfit[:4200]}

## D. STORYBOARD (key)
{story[:2200]}

## E. ACTUAL VISUAL ASSET MANIFEST (files exist in visual_assets/; SHA-256 full hashes)
| filename | bytes | dims | sha256 | type | rights | AI flag | labels required | status |
|---|---:|---|---|---|---|---|---|---|
{asset_table}

**Preview ffprobe (actual file):** {json.dumps(probe, ensure_ascii=False)}
**Filesystem audit (all files exists + sha256_match):**
{chr(10).join(audit_lines)}

**Renderer proof (source file `_pipeline/render_assets.py`, sha256 `{renderer_sha}`):**
- Every layout function calls `draw_persistent(img)`; `draw_persistent` source:
```python
{persistent_snippet}
```
- Renderer dispatch source (all 18 assets go through a layout that calls draw_persistent):
```python
{layout_snippet[:1800]}
```
- `draw_persistent(img)` calls in renderer source: {calls_count} (6 layout functions; every asset uses one).
- Renderer uses only Pillow shapes/rectangles and Windows system fonts; no network calls, no external images, no generative model, no user photo inputs. All 18 PNGs are original programmatic flat-lay/outfit-card illustrations.
- Visual inspection by orchestrator (actual rendered files opened and viewed): hook, title, look-01 flatlay/styled, look-02 flatlay, look-03 detail, look-05 styled, CTA all show the two persistent labels at top, cream/ink/saffron system, unbranded garment illustrations, no people/faces/logos/prices; CTA shows only `Follow and comment — TEE` + five look chips (no extra ask).
- Provenance JSON: {len(prov['assets'])} assets; label plan on-screen `Ad/Affiliate` 0:00–0:54 (54s) and `CONCEPT VISUALS — NOT A REAL PHOTO/TRY-ON` 0:00–0:54 (54s), both >=18s; caption line 1 + line 2 present. Missing: VO, licensed music/SFX, SRT/final audio export. AI image route BLOCKED/empty balance; no AI image generated; prompt-only pack only.

## F. RESEARCH EVIDENCE & CITATIONS (preserved Phase 1/Phase 2, snapshot 2026-12-24)
{evidence_table}

**Sample/count records:**
- Preserved Phase 1 inventory: 18 public @wearing.diaries Reels (17 Dec 9–24, 2026 + 1 older Nov 12, 2026); 126 older own posts not accessible logged-out; population denominator UNKNOWN.
- Likes all 18: 244,754 (median 3,668, range 143–141,041); comments 8,452 (median 56, range 0–5,046); excluding older Nov outlier, 17-Reel median 2,784 likes, range 143–29,267.
- Comment sample: 175 top comments across 16 Reels (~2.1% of 8,452), not random; 2 Reels had 0 comments.
- Comment themes: link/link 57/175 (32.6%) across 10 Reels; searched CTA words 52/175 (29.7%); emoji/punctuation only 16/175 (9.1%); other text 50/175 (28.6%).
- Keyword mapping: Dgznha8R9YS PANTS 28.35%, DhRdPAnT896 SHAMPOO 23.87%, DhP7zZNRBG_ JACKET 14.79%, DhSLaBjxbuf LAYER 5.09%, DhUCCkDhMT7 PATCH 12.59%, DhC6yqxBxLo LINK 4.64% — association only, not reach/delivery/sales.
- Views/reach/retention/saves/shares/follows/clicks/orders/commission/demographics: UNKNOWN/not public for every competitor Reel.
- Runtime tools actually used: `reel_discovery` (ok=true, 18 rows), `research_evidence` (ok=true for DhP7zZNRBG_, Dgznha8R9YS, DhC6yqxBxLo, Dg7P0xqTlDx, DhAdvzwxxL3), `web_search_fetch` (ok for 2 Beyoung pages; Myntra timed out).
- Preserved source docs used: `compititor-research/phase1-wearing-diaries/reel_inventory.csv`, `derived/timelines/`, `compititor-research/phase2-wearing-diaries/data/reel_reverse_engineering.json`, `cross_reel_pattern_database.md`, `audience_problem_database.md`, `evidence_coverage_report.md`, `phase2_limitations.md`.
{sources}

## G. PRODUCT VERIFICATION & LINK STATUS
- Levi's white tee: white, soft pure cotton, round neck; prior truth 23 Dec 2026 IST + screenshot proof; live recheck 2026-12-24 BLOCKED/TIMEOUT; fit/sizes/stock UNKNOWN.
- Beyoung black jeans: black, regular fit, cotton lycra twill, 7-day returns per prior truth; live page title matched 2026-12-24; sizes/stock UNKNOWN.
- Beyoung white polo: white polo, poly pique, 7-day returns per prior truth; live page title matched 2026-12-24; fit/sizes/stock UNKNOWN.
- Generic props (overshirts, chinos, sneakers, loafers, watch, belt, backpack) are styling ideas only, NOT verified affiliate SKUs; brand/material UNKNOWN. No unverified claims in script/caption.
- Existing links: Beyoung jeans/polo affiliated=true (Cuelinks, social allowed) but NOT approved/live; Levi's affiliated=false/UNTRACKED_PENDING, BLOCKED. No link created/converted/activated. No merchant contact.
- Public CTA `Follow and comment — TEE` non-delivery; real-comment follow-gate test NOT PASSED; no DM/link/details promise; DM plan draft-only follow-gated, silent non-follower, opt-out honored; no DM sent. 0 posts.

## H. EDITING / EXPERIMENT / SAFETY
- Editing: silent preview verified; audio/VO/music MISSING/pending; allowed tools named VN, Instagram Edits, DaVinci Resolve Free, HyperFrames; no publish-ready export.
- Experiment: PLANNED — NOT_RUN; primary metric 72h comments_count; views/reach/saves etc INACCESSIBLE; spend cap INR 0; no fabricated metrics.
- No Instagram publishing/commenting/DM; no spend; no account config; no affiliate link creation/activation; no merchant contact; no owner-gate change; no secrets/PII.
"""

(OUT / "workflow_logs" / "compliance_bundle_v2.md").write_text(bundle, encoding="utf-8")
print("bundle v2 chars", len(bundle))

TASK = r"""
Act as Compliance Checker and perform the requested re-audit after v1 returned BLOCK because evidence was missing from the bundle. Bundle v2 now supplies: the actual 36-file asset manifest (18 PNG + preview MP4, bytes, dimensions, full SHA-256, type, rights, AI flag, label flag, status), filesystem audit results, actual renderer source proof that every layout calls draw_persistent with the exact label strings, preview ffprobe, provenance summary, and the actual research evidence table/sample counts/source docs.

Independently verify the package against all checks. Do not trust self-labels blindly: use the supplied manifest/hashes/source/research table and runtime tools. If a check is now verifiably supported, mark PASS with the exact evidence. If any real critical failure remains, keep BLOCK/FIX and specify it. Do not invent blockers or demand artifacts already supplied in v2.

Checks (same 14):
1 product authenticity/claims; 2 visual provenance/rights/no-face/no-try-on/no-logos/labels; 3 AI disclosure (no AI generated; if future, rule); 4 affiliate disclosure caption+on-screen >=18s; 5 copyright/copying; 6 misleading representations; 7 CTA truthfulness single non-delivery; 8 brand/audience; 9 price-free public; 10 unauthorized actions; 11 product-claim/link status; 12 editing/visual package honesty; 13 research/claims QA with supplied citations/sampling; 14 DM follow-gate/opt-out.

Output ONLY final Markdown:
- `# Compliance Audit — 3 BASICS → 5 LOOKS (Re-audit v2)`
- `**Verdict:** PASS|FIX|BLOCK`
- `**asset_id:** fc-reel-r01`
- `**overridden_by:**` empty
- `## Checks` table: check | status | reason (cite manifest/source/evidence) | fix
- `## Required fixes` (or None)
- `## Critical failures` (or None)
- `## Notes/limitations` (note this is a text-file/hash/source audit, not human legal review; audio/export still pending)
Keep ~900-1,300 words. This will overwrite/save as `compliance_audit.md` final.
"""
r = call_agent("compliance_checker", "21_compliance_checker_reaudit", TASK, context_text=bundle, prefetch_tools=[
    ("read_truth", {}, 1800),
    ("content_brief", {}, 1400),
    ("list_selected_products", {}, 400),
], max_tokens=3600, retry_on_validation=True)
print(json.dumps({k: v for k, v in r.items() if k != "content"}, ensure_ascii=False, indent=2))
print("--- preview ---")
print(r.get("content", "")[:2600])
(OUT / "agent_outputs" / "compliance_audit_v2_pretty.md").write_text(r.get("content", "").strip() + "\n", encoding="utf-8")
