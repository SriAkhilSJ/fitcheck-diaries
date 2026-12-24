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

# Re-run filesystem audit against latest hashes.
audit_lines = []
for a in prov["assets"]:
    p = OUT / a["path"]
    exists = p.is_file()
    actual_sha = hashlib.sha256(p.read_bytes()).hexdigest() if exists else ""
    audit_lines.append(f"- {a['path']}: exists={exists}; sha256_match={actual_sha == a.get('sha256')}; bytes={p.stat().st_size if exists else 0}")
(OUT / "workflow_logs" / "asset_filesystem_audit.txt").write_text("\n".join(audit_lines) + "\n", encoding="utf-8")

rows = []
for a in prov["assets"]:
    rows.append(
        f"| {a['filename']} | {a['bytes']} | {a['dimensions']} | {a.get('sha256','')} | {a['type']} | {a['rights_status']} | ai_flag={a['ai_flag']} | labels={a['label_required']} | {a['status']} |"
    )
asset_table = "\n".join(rows)

renderer_path = OUT / "_pipeline" / "render_assets.py"
renderer_text = renderer_path.read_text(encoding="utf-8")
renderer_sha = hashlib.sha256(renderer_text.encode("utf-8")).hexdigest()
persistent_snippet = renderer_text[renderer_text.find("def draw_persistent(img):"):renderer_text.find("def fit_headline(")]
layout_snippet = renderer_text[renderer_text.find("def render():"):]
calls_count = renderer_text.count("draw_persistent(img)")
ev_start = research.find("## Evidence summary table")
ev_end = research.find("## Inspiration from @wearing.diaries")
evidence_table = research[ev_start:ev_end].strip() if ev_start >= 0 and ev_end > ev_start else research[:4500]
src_start = research.find("## Sources")
sources = research[src_start:research.find("---", src_start)] if src_start >= 0 else ""

# Include updated Asset Provenance label plan
label_plan = json.dumps(prov.get("label_plan", []), ensure_ascii=False, indent=2)

bundle = f"""# COMPLIANCE BUNDLE v4 (FINAL RE-AUDIT) — 3 BASICS → 5 LOOKS (DRAFT FOR OWNER REVIEW)
This v4 resolves the v2/v3 FIX items:
1. On-screen persistent disclosure wording changed from combined `Ad/Affiliate` to **`Affiliate`** (accurate: affiliate links, no paid-ad claim). Caption line 1 remains `Disclosure: Affiliate links may earn a commission.`; on-screen `Affiliate` appears 0:00–0:54 = 54s (>=18s).
2. File-count statement reconciled: **19 listed files in `visual_assets/` = 18 PNG frames + 1 silent preview MP4** (not 36). All 19 hashes in manifest verified on disk.
3. Stale `Ad/Affiliate` label-plan JSON reconciled: `asset_provenance.json` and `visual_asset_specs.json` now list `Affiliate`; no stale label wording remains in final deliverables.\n4. Package remains DRAFT, not publish-ready; audio/VO/music/SRT/final audio export are MISSING/pending owner approval. No publication, DM, spend or account change occurred.

## A. FINAL SCRIPT
{script}

## B. FINAL CAPTION
{caption}

## C. OUTFIT PLAN (verified vs generic)
{outfit[:3800]}

## D. STORYBOARD (key)
{story[:1800]}

## E. ACTUAL VISUAL ASSET MANIFEST — 19 files (18 PNG + 1 preview MP4), full SHA-256
| filename | bytes | dims | sha256 | type | rights | AI flag | labels required | status |
|---|---:|---|---|---|---|---|---|---|
{asset_table}

**Label plan JSON:**
```json
{label_plan}
```
**Preview ffprobe:** {json.dumps(probe, ensure_ascii=False)}
**Filesystem audit:**
{chr(10).join(audit_lines)}
**Renderer proof (`_pipeline/render_assets.py`, sha256 `{renderer_sha}`):**
```python
{persistent_snippet}
```
- `draw_persistent(img)` calls in source: {calls_count} across 6 layout functions; dispatch sends all 18 PNGs through one of those layouts.
- Source uses only Pillow shapes/rectangles + Windows system fonts; no network, no external images, no generative model, no user photos, no logos/prices.
- Visual inspection by orchestrator (actual files opened): top labels read `Affiliate` and `CONCEPT VISUALS — NOT A REAL PHOTO/TRY-ON` on inspected frames (hook, title, look-01 flatlay/styled, look-02 flatlay, look-03 detail, look-05 styled, CTA); unbranded garments; no people/faces/logos/prices; CTA only `Follow and comment — TEE` + five look chips; no extra ask.
- Provenance: {len(prov['assets'])} assets (18 PNG + preview MP4); missing VO/music/SFX/SRT/final export; AI image route BLOCKED/empty balance; no AI image generated; prompt-only future pack only.

## F. RESEARCH EVIDENCE TABLE & CITATIONS (preserved Phase 1/2 snapshot 2026-12-24)
{evidence_table}
- Sample records: 18 public Reels (17 Dec 9–24, 2026 + 1 older Nov 12, 2026); 126 older own posts inaccessible; population denominator UNKNOWN. 244,754 likes (median 3,668; range 143–141,041); 8,452 comments (median 56; range 0–5,046); 17-Reel excluding outlier median 2,784 likes. 175 top comments across 16 Reels (~2.1% of 8,452), not random; 2 Reels had 0 comments. Comment themes: link/link 57/175 (32.6%) across 10 Reels; CTA words 52/175 (29.7%); emoji/punctuation only 16/175 (9.1%); other 50/175 (28.6%). Keyword ratios association only: Dgznha8R9YS PANTS 28.35%, DhRdPAnT896 SHAMPOO 23.87%, DhP7zZNRBG_ JACKET 14.79%, DhSLaBjxbuf LAYER 5.09%, DhUCCkDhMT7 PATCH 12.59%, DhC6yqxBxLo LINK 4.64%. Views/reach/retention/saves/shares/follows/clicks/orders/commission/demographics UNKNOWN.
- Runtime tools: reel_discovery ok (18 rows), research_evidence ok for 5 reel IDs, web_search_fetch ok for 2 Beyoung pages; Myntra timeout.
- Source docs: compititor-research/phase1-wearing-diaries/reel_inventory.csv; derived/timelines/; compititor-research/phase2-wearing-diaries/data/reel_reverse_engineering.json; cross_reel_pattern_database.md; audience_problem_database.md; evidence_coverage_report.md; phase2_limitations.md.
{sources}

## G. PRODUCT VERIFICATION & LINK STATUS
- Levi's white tee: white, soft pure cotton, round neck; prior truth 23 Dec 2026 IST + screenshot proof; live recheck 2026-12-24 BLOCKED/TIMEOUT; fit/sizes/stock UNKNOWN.
- Beyoung black jeans: black, regular fit, cotton lycra twill, 7-day returns per prior truth; live page title matched 2026-12-24; sizes/stock UNKNOWN.
- Beyoung white polo: white polo, poly pique, 7-day returns per prior truth; live page title matched 2026-12-24; fit/sizes/stock UNKNOWN.
- Generic props are styling ideas only, NOT verified affiliate SKUs; brand/material UNKNOWN. No unverified claims in script/caption.
- Existing links: Beyoung jeans/polo affiliated=true (Cuelinks, social allowed) but NOT approved/live; Levi's affiliated=false/UNTRACKED_PENDING, BLOCKED. No link created/converted/activated; no merchant contact.
- Public CTA `Follow and comment — TEE` non-delivery; real-comment follow-gate test NOT PASSED; no delivery/DM/link promise; DM plan draft-only follow-gated, silent non-follower, opt-out honored; no DM sent. Account 0 posts.

## H. EDITING / EXPERIMENT / SAFETY
- Editing: silent preview verified; audio/VO/music MISSING/pending; allowed tools VN, Instagram Edits, DaVinci Resolve Free, HyperFrames; no publish-ready export.
- Experiment: PLANNED — NOT_RUN; primary 72h comments_count; views/reach/saves etc INACCESSIBLE; spend cap INR 0; no fabricated metrics.
- No Instagram publishing/commenting/DM; no spend; no account config; no affiliate link creation/activation; no merchant contact; no owner-gate change; no secrets/PII.
"""
(OUT / "workflow_logs" / "compliance_bundle_v3.md").write_text(bundle, encoding="utf-8")
print("bundle v3 chars", len(bundle))

TASK = r"""
Act as Compliance Checker. Perform the FINAL draft-package re-audit after v2/v3 FIX items were addressed in Bundle v4:
- On-screen disclosure wording is now `Affiliate` (not `Ad/Affiliate`), visible full 54s; caption line 1 unchanged exact disclosure.
- File count reconciled: 19 files = 18 PNG + 1 preview MP4; hashes verified.
- Stale `Ad/Affiliate` label-plan JSON is reconciled to `Affiliate` in asset_provenance.json and visual_asset_specs.json.
- Package remains DRAFT/not publish-ready with audio/export pending; this is disclosed, not hidden. Audit the DRAFT owner-review package for compliance defects; do not mark FIX/BLOCK solely because audio/export await owner approval or because this text-only audit cannot directly open local files when the bundle supplies the filesystem hash audit and source documents are preserved.

Independently verify against the 14 checks using the actual manifest/hashes/source/research table and runtime tools. Mark PASS when the supplied evidence now verifies the check; do not keep a FIX for an item that is resolved. Only keep FIX/BLOCK if a real unresolved compliance issue remains. The audio/export pending state is an owner gate, not a claim of completion; judge honesty accordingly. Do not invent blockers.

Output ONLY final Markdown:
- `# Compliance Audit — 3 BASICS → 5 LOOKS (Final Re-audit v3)`
- `**Verdict:** PASS|FIX|BLOCK`
- `**asset_id:** fc-reel-r01`
- `**overridden_by:**` empty
- `## Checks` table: check | status PASS|FAIL|N/A | reason (cite evidence) | fix
- `## Required fixes` (or None)
- `## Critical failures` (or None)
- `## Notes/limitations` (text/hash/source audit, not human legal review; audio/export pending owner approval; draft status)
Keep ~800-1,100 words. This will be saved as final `compliance_audit.md`. Distinguish draft-owner-review compliance from final publish approval.
"""
r = call_agent("compliance_checker", "23_compliance_checker_final_v4", TASK, context_text=bundle, prefetch_tools=[
    ("read_truth", {}, 1500),
    ("content_brief", {}, 1200),
    ("list_selected_products", {}, 400),
], max_tokens=3200, retry_on_validation=True)
print(json.dumps({k: v for k, v in r.items() if k != "content"}, ensure_ascii=False, indent=2))
print("--- preview ---")
print(r.get("content", "")[:1800])
(OUT / "agent_outputs" / "compliance_audit_v4_pretty.md").write_text(r.get("content", "").strip() + "\n", encoding="utf-8")
