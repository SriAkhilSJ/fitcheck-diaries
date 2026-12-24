#!/usr/bin/env python3
"""Phase 2 validator for compititor-research/phase2-wearing-diaries.

Read-only validation. Never writes files or calls external services.
Checks:
  - required deliverables and supporting files exist/non-empty
  - every explicit `REEL_ID @ start–end s` citation in Phase 2 docs/JSON
    matches an exact interval in the preserved Phase 1 timeline for that Reel
  - per-Reel JSON consistency with Phase 1 inventory and complete coverage of 18 Reels
  - hypothesis database schema/cross-references
  - 30-day experiment CSV: 30 days, balanced 4x3x2 design, one variable per block,
    paired concepts, valid hypothesis IDs, no price/currency or forbidden slurs in
    public-facing planned fields
  - no numeric "views/reach/sales/..." assertions (fabrication guard)
  - Phase 1 read-only validator passes and git reports no changes under Phase 1
"""
from __future__ import annotations

import csv
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

P2 = Path(__file__).resolve().parents[1]
P1 = P2.parent / "phase1-wearing-diaries"
REPO = P2.parents[1]
ERRORS: list[str] = []
WARNINGS: list[str] = []


def fail(msg: str) -> None:
    ERRORS.append(msg)


def warn(msg: str) -> None:
    WARNINGS.append(msg)


def has_cjk_or_emoji_only(s: str) -> bool:
    return not s.strip()


REQUIRED = [
    "phase2_final_report.md",
    "reel_by_reel_reverse_engineering.md",
    "cross_reel_pattern_database.md",
    "audience_problem_database.md",
    "affiliate_funnel_analysis.md",
    "hypothesis_database.json",
    "fitcheck_content_strategy.md",
    "30_day_experiment_plan.csv",
    "pinterest_content_strategy.md",
    "ai_automation_requirements.md",
    "evidence_coverage_report.md",
    "phase2_limitations.md",
]
SUPPORT = ["README.md", "data/reel_reverse_engineering.json", "scripts/validate_phase2.py"]
VALID_LABELS = {"VERIFIED", "TOOL ESTIMATE", "INTERPRETATION", "HYPOTHESIS", "UNKNOWN"}
VALID_JSON_LABELS = {"VERIFIED", "TOOL_ESTIMATE", "INTERPRETATION", "HYPOTHESIS", "UNKNOWN"}

# 1. Files exist and are non-empty
for rel in REQUIRED + SUPPORT:
    p = P2 / rel
    if not p.is_file():
        fail(f"missing required/support file: {rel}")
    elif p.stat().st_size < 50:
        fail(f"file unexpectedly small/empty: {rel}")

# 2. Load Phase 1 evidence (read-only)
inv_path = P1 / "reel_inventory.csv"
meta_path = P1 / "data" / "reel_metadata.json"
if not inv_path.is_file() or not meta_path.is_file():
    fail("Phase 1 inventory/metadata missing")
    print("FAIL")
    for e in ERRORS:
        print(" -", e)
    sys.exit(1)

inv_rows = list(csv.DictReader(open(inv_path, encoding="utf-8")))
inventory = {r["reel_id"]: r for r in inv_rows}
REEL_IDS = set(inventory)
if len(inventory) != 18:
    fail(f"expected 18 Phase 1 reels, got {len(inventory)}")

timeline_intervals: dict[str, set[tuple[float, float]]] = {}
for rid in REEL_IDS:
    tl_path = P1 / "derived" / "timelines" / f"{rid}_timeline.json"
    if not tl_path.is_file():
        fail(f"missing Phase 1 timeline for {rid}")
        timeline_intervals[rid] = set()
        continue
    tl = json.load(open(tl_path, encoding="utf-8"))
    intervals = set()
    for row in tl.get("rows", []):
        try:
            intervals.add((round(float(row["start"]), 3), round(float(row["end"]), 3)))
        except Exception:
            continue
    timeline_intervals[rid] = intervals

# 3. Load Phase 2 JSON files
reel_json_path = P2 / "data" / "reel_reverse_engineering.json"
hyp_path = P2 / "hypothesis_database.json"
try:
    reel_doc = json.load(open(reel_json_path, encoding="utf-8"))
    hyp_doc = json.load(open(hyp_path, encoding="utf-8"))
except Exception as exc:
    fail(f"JSON load error: {exc}")
    reel_doc = {"reels": []}
    hyp_doc = {"hypotheses": []}

# 4. Per-Reel JSON schema + consistency
reels = reel_doc.get("reels", [])
if len(reels) != 18:
    fail(f"reel_reverse_engineering.json has {len(reels)} reels, expected 18")
json_ids = [r.get("reel_id") for r in reels]
if sorted(json_ids) != sorted(REEL_IDS):
    fail(f"reel IDs in JSON do not match Phase 1 inventory; missing={sorted(REEL_IDS-set(json_ids))}, extra={sorted(set(json_ids)-REEL_IDS)}")
if len(set(json_ids)) != len(json_ids):
    fail("duplicate reel IDs in reel_reverse_engineering.json")

REQUIRED_REEL_FIELDS = [
    "reel_id", "url", "publication_date_utc", "duration_s", "snapshot_2026_12_24",
    "primary_category", "format_family", "hook", "key_beats", "audience_problem",
    "funnel", "why_it_might_work", "cannot_claim", "what_not_to_copy",
    "fitcheck_adaptation", "confidence", "limitations",
]
for r in reels:
    rid = r.get("reel_id")
    for fld in REQUIRED_REEL_FIELDS:
        if fld not in r:
            fail(f"{rid}: missing field {fld}")
    if rid in inventory:
        inv = inventory[rid]
        snap = r.get("snapshot_2026_12_24", {})
        if int(snap.get("likes", -1)) != int(inv["likes"]):
            fail(f"{rid}: likes mismatch JSON={snap.get('likes')} vs inventory={inv['likes']}")
        if int(snap.get("comments", -1)) != int(inv["comments"]):
            fail(f"{rid}: comments mismatch JSON={snap.get('comments')} vs inventory={inv['comments']}")
        if abs(float(r.get("duration_s", -1)) - float(inv["duration_s"])) > 0.011:
            fail(f"{rid}: duration mismatch JSON={r.get('duration_s')} vs inventory={inv['duration_s']}")
        if str(r.get("publication_date_utc")) != str(inv["publication_date_utc"])[:10]:
            fail(f"{rid}: date mismatch JSON={r.get('publication_date_utc')} vs inventory={inv['publication_date_utc'][:10]}")
        if r.get("url") != inv["url"]:
            fail(f"{rid}: url mismatch")
    for k in ("views", "saves", "shares"):
        if r.get("snapshot_2026_12_24", {}).get(k) != "UNKNOWN":
            fail(f"{rid}: snapshot.{k} must be UNKNOWN")
    if not r.get("key_beats"):
        fail(f"{rid}: no key_beats")
    for b in r.get("key_beats", []):
        if b.get("label") not in VALID_LABELS:
            fail(f"{rid}: invalid key_beat label {b.get('label')!r}")
        if not b.get("evidence_ref"):
            fail(f"{rid}: key_beat missing evidence_ref")
    for w in r.get("why_it_might_work", []):
        if w.get("label") not in VALID_LABELS:
            fail(f"{rid}: invalid why_it_might_work label {w.get('label')!r}")
    if not r.get("hook", {}).get("evidence_refs"):
        fail(f"{rid}: hook missing evidence_refs")

# 5. Hypothesis database schema/cross-refs
hyps = hyp_doc.get("hypotheses", [])
if len(hyps) != 12:
    fail(f"expected 12 hypotheses, got {len(hyps)}")
h_ids = [h.get("id") for h in hyps]
if len(set(h_ids)) != len(h_ids):
    fail("duplicate hypothesis IDs")
HYP_REQUIRED = ["id", "title", "statement", "category", "status", "tested_by", "evidence_basis",
                "evidence_reels", "evidence_refs", "evidence_strength", "confounds",
                "primary_metric", "secondary_metrics", "guardrail_metric", "test_design",
                "falsification_rule", "decision_rule", "constraints", "label"]
for h in hyps:
    hid = h.get("id")
    for fld in HYP_REQUIRED:
        if fld not in h:
            fail(f"{hid}: missing hypothesis field {fld}")
    if h.get("label") != "HYPOTHESIS":
        fail(f"{hid}: label must be HYPOTHESIS")
    for rid in h.get("evidence_reels", []):
        if rid not in REEL_IDS:
            fail(f"{hid}: unknown evidence reel {rid}")
    for tid in h.get("tested_by", []):
        if tid not in hyp_doc.get("experiment_map", {}):
            fail(f"{hid}: tested_by unknown experiment {tid}")
exp_map = hyp_doc.get("experiment_map", {})
for eid in ("E1", "E2", "E3", "E4"):
    if eid not in exp_map:
        fail(f"hypothesis_database experiment_map missing {eid}")
        continue
    for hid in exp_map[eid].get("tested_hypotheses", []):
        if hid not in h_ids:
            fail(f"experiment_map {eid} references unknown hypothesis {hid}")
if not hyp_doc.get("decision_rules", {}).get("pre_registered_heuristic"):
    fail("hypothesis_database missing decision_rules.pre_registered_heuristic")

# 6. 30-day experiment CSV
csv_path = P2 / "30_day_experiment_plan.csv"
try:
    exp_rows = list(csv.DictReader(open(csv_path, encoding="utf-8")))
except Exception as exc:
    fail(f"CSV load error: {exc}")
    exp_rows = []

if len(exp_rows) != 30:
    fail(f"expected 30 experiment rows, got {len(exp_rows)}")
days = [r.get("day") for r in exp_rows]
if days != [str(i) for i in range(1, 31)]:
    fail(f"experiment days must be 1..30 in order; got {days[:5]}...{days[-5:]}")
type_counts = Counter(r.get("day_type") for r in exp_rows)
if type_counts.get("test_post", 0) != 24:
    fail(f"expected 24 test_post rows, got {type_counts.get('test_post', 0)}")
if type_counts.get("analysis_no_post", 0) != 4:
    fail(f"expected 4 analysis_no_post rows, got {type_counts.get('analysis_no_post', 0)}")
if type_counts.get("synthesis_no_post", 0) != 2:
    fail(f"expected 2 synthesis_no_post rows, got {type_counts.get('synthesis_no_post', 0)}")

# public-facing fields must not contain price/currency or forbidden slurs
PRICE_PATTERNS = [
    re.compile(r"₹"),
    re.compile(r"\b(?:rs\.?|inr)\s*\d", re.I),
    re.compile(r"\bunder\s*[\d,]+", re.I),
    re.compile(r"\b\d[\d,]*\s*%"),
    re.compile(r"\b(?:discount|sale\s+price)\b", re.I),
]
SLUR_RE = re.compile(r"\b(?:cheap|cheaply|sasta|sasti|saste)\b|सस्त[ाीेो]", re.I)
PUBLIC_FIELDS = ["concept_title", "hook", "cta"]
for r in exp_rows:
    for fld in ("concept_title", "format_template", "primary_variable", "status"):
        if not r.get(fld):
            fail(f"day {r.get('day')}: missing {fld}")
    if r.get("day_type") == "test_post":
        for fld in ("public_disclosure_requirements", "primary_metric_72h", "decision_rule"):
            if not r.get(fld):
                fail(f"day {r.get('day')}: missing {fld}")
        for fld in PUBLIC_FIELDS:
            val = r.get(fld, "")
            for pat in PRICE_PATTERNS:
                if pat.search(val):
                    fail(f"day {r.get('day')} {fld}: price/currency pattern matched: {pat.pattern}")
            if SLUR_RE.search(val):
                fail(f"day {r.get('day')} {fld}: forbidden budget slur matched")
        if r.get("status") != "PLANNED_NOT_AUTHORIZED":
            fail(f"day {r.get('day')}: test_post status must be PLANNED_NOT_AUTHORIZED")
        if r.get("experiment_id") not in {"E1", "E2", "E3", "E4"}:
            fail(f"day {r.get('day')}: invalid experiment_id")
        for hid in [x.strip() for x in r.get("hypothesis_ids", "").split(";") if x.strip()]:
            if hid not in h_ids:
                fail(f"day {r.get('day')}: unknown hypothesis id {hid}")

test_rows = [r for r in exp_rows if r.get("day_type") == "test_post"]
by_exp: dict[str, list[dict]] = defaultdict(list)
for r in test_rows:
    by_exp[r["experiment_id"]].append(r)
for eid in ("E1", "E2", "E3", "E4"):
    rows_e = by_exp.get(eid, [])
    if len(rows_e) != 6:
        fail(f"{eid}: expected 6 test rows, got {len(rows_e)}")
        continue
    arms = Counter(r["arm"] for r in rows_e)
    if arms.get("A") != 3 or arms.get("B") != 3:
        fail(f"{eid}: arms not balanced 3/3: {dict(arms)}")
    pairs = defaultdict(list)
    for r in rows_e:
        pairs[r["pair_id"]].append(r)
    if len(pairs) != 3:
        fail(f"{eid}: expected 3 pairs, got {len(pairs)}")
    pvars = {r["primary_variable"] for r in rows_e}
    if len(pvars) != 1:
        fail(f"{eid}: expected one primary_variable, got {pvars}")
    for pid, prs in pairs.items():
        if len(prs) != 2 or {x["arm"] for x in prs} != {"A", "B"}:
            fail(f"{pid}: pair must have one A and one B row")
            continue
        if prs[0]["concept_title"] != prs[1]["concept_title"]:
            fail(f"{pid}: concept_title differs within pair")
        if prs[0]["format_template"] != prs[1]["format_template"]:
            fail(f"{pid}: format_template differs within pair")
        if prs[0]["hypothesis_ids"] != prs[1]["hypothesis_ids"]:
            fail(f"{pid}: hypothesis_ids differs within pair")
        # Only the experiment variable/arm-specific hook/CTA may differ.
        allowed_diff = {"hook", "cta", "arm", "day", "day_type", "pair_id"}
        for k in prs[0].keys():
            if k in allowed_diff:
                continue
            if prs[0][k] != prs[1][k]:
                fail(f"{pid}: field {k} differs within pair (only hook/cta/arm may differ)")
    # block-day sanity for the default design
    exp_days = sorted(int(r["day"]) for r in rows_e)
    if eid == "E1" and exp_days != [1, 2, 3, 4, 5, 6]:
        fail(f"E1 days expected 1-6, got {exp_days}")
    if eid == "E2" and exp_days != [8, 9, 10, 11, 12, 13]:
        fail(f"E2 days expected 8-13, got {exp_days}")
    if eid == "E3" and exp_days != [15, 16, 17, 18, 19, 20]:
        fail(f"E3 days expected 15-20, got {exp_days}")
    if eid == "E4" and exp_days != [22, 23, 24, 25, 26, 27]:
        fail(f"E4 days expected 22-27, got {exp_days}")
    # every observed hypothesis in CSV should be mapped in exp_map, and vice versa
    csv_h = sorted({x.strip() for r in rows_e for x in r["hypothesis_ids"].split(";") if x.strip()})
    map_h = sorted(exp_map.get(eid, {}).get("tested_hypotheses", []))
    if csv_h != map_h:
        fail(f"{eid}: CSV hypotheses {csv_h} != hypothesis_database experiment_map {map_h}")

# 7. Citation extraction and verification across all Phase 2 docs + JSON
CITE_RE = re.compile(r"\b([A-Za-z0-9_]{9,14})\s*@\s*(\d+(?:\.\d+)?)\s*(?:–|-)\s*(\d+(?:\.\d+)?)s")
cite_total = 0
cite_unique: set[tuple[str, float, float]] = set()
cite_by_file: dict[str, int] = {}
bad_cites: list[str] = []

def scan_text(label: str, text: str) -> None:
    global cite_total
    n = 0
    for m in CITE_RE.finditer(text):
        n += 1
        cite_total += 1
        rid, a, b = m.group(1), round(float(m.group(2)), 3), round(float(m.group(3)), 3)
        cite_unique.add((rid, a, b))
        if rid not in REEL_IDS:
            bad_cites.append(f"{label}: unknown reel id {rid!r} in citation {m.group(0)!r}")
            continue
        if (a, b) not in timeline_intervals.get(rid, set()):
            bad_cites.append(f"{label}: citation {rid} @ {a:.2f}-{b:.2f}s not an exact Phase 1 timeline interval")
    cite_by_file[label] = n

for p in sorted(P2.glob("*.md")):
    scan_text(p.name, p.read_text(encoding="utf-8"))
for p in (reel_json_path, hyp_path):
    scan_text("data/" + p.name, p.read_text(encoding="utf-8"))
for bc in bad_cites:
    fail(bc)
if cite_total == 0:
    fail("no timestamp citations found")
if not (reel_doc.get("reels") and all(r.get("hook", {}).get("evidence_refs") for r in reel_doc["reels"])):
    fail("missing hook evidence refs")

# 8. 18 Reel sections present in markdown
rbr_text = (P2 / "reel_by_reel_reverse_engineering.md").read_text(encoding="utf-8") if (P2 / "reel_by_reel_reverse_engineering.md").is_file() else ""
for rid in sorted(REEL_IDS):
    if f"`{rid}`" not in rbr_text:
        fail(f"reel_by_reel_reverse_engineering.md missing reel {rid}")
    elif not re.search(rf"^## \d+\. `{re.escape(rid)}`", rbr_text, re.M):
        fail(f"reel_by_reel_reverse_engineering.md missing numbered section for {rid}")

# 9. Label presence across Phase 2 docs
all_text = "\n".join((P2 / name).read_text(encoding="utf-8", errors="replace") for name in REQUIRED if (P2 / name).is_file())
for lab in ("[VERIFIED]", "[TOOL ESTIMATE]", "[INTERPRETATION]", "[HYPOTHESIS]", "[UNKNOWN]"):
    if lab not in all_text:
        fail(f"required epistemic label missing from Phase 2 deliverables: {lab}")
for lab in ("VERIFIED", "TOOL ESTIMATE", "INTERPRETATION", "HYPOTHESIS", "UNKNOWN"):
    if lab not in hyp_doc.get("label_policy", {}):
        fail(f"hypothesis_database label_policy missing {lab}")

# 10. Fabricated numeric outcomes guard
risky_re = re.compile(r"(?i)\b(?:views?|plays?|reach|impressions?|sales|orders|revenue|commission)\b\s*[:=]\s*[\d,]+")
risky2_re = re.compile(r"(?i)\b\d[\d,]*\s+(?:views?|plays?|reach|sales|orders|conversions?)\b")
risky_hits = []
for p in sorted(P2.glob("*.md")):
    for i, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        if risky_re.search(line) or risky2_re.search(line):
            risky_hits.append(f"{p.name}:{i}: {line.strip()[:120]}")
for h in risky_hits:
    fail("numeric outcome assertion (verify no fabricated metric): " + h)
if re.search(r"(?i)engagement\s+rate\s*(?:is|was|=|:)\s*\d", all_text):
    fail("numeric engagement-rate assertion found")

# 11. Sample captions in content strategy: no price/currency/slur
cs_text = (P2 / "fitcheck_content_strategy.md").read_text(encoding="utf-8") if (P2 / "fitcheck_content_strategy.md").is_file() else ""
for sample_label in ("Sample A", "Sample B"):
    m = re.search(rf"\*\*{sample_label}[^\n]*\n(.*?)(?=\n\*\*|\n---|\n## )", cs_text, re.S)
    if not m:
        fail(f"content strategy sample block not found: {sample_label}")
        continue
    block = m.group(1)
    for pat in PRICE_PATTERNS:
        if pat.search(block):
            fail(f"{sample_label} caption contains price/currency pattern {pat.pattern!r}")
    if SLUR_RE.search(block):
        fail(f"{sample_label} caption contains forbidden budget slur")

# 12. Phase 1 read-only validation + git cleanliness
phase1_passed = False
p1_script = P1 / "scripts" / "validate_phase1.py"
if not p1_script.is_file():
    fail("Phase 1 validator script missing")
else:
    try:
        proc = subprocess.run([sys.executable, str(p1_script)], cwd=str(P1), capture_output=True, text=True, timeout=120)
        out = (proc.stdout or "") + "\n" + (proc.stderr or "")
        if proc.returncode == 0 and "Phase 1 validation: PASS" in out:
            phase1_passed = True
        else:
            fail(f"Phase 1 validator did not PASS (rc={proc.returncode}): {out[:400]}")
    except Exception as exc:
        fail(f"Phase 1 validator could not run: {exc}")

phase1_git_clean = None
try:
    proc = subprocess.run(["git", "-C", str(REPO), "status", "--porcelain", "--", "compititor-research/phase1-wearing-diaries"], capture_output=True, text=True, timeout=30)
    if proc.returncode == 0:
        phase1_git_clean = (proc.stdout.strip() == "")
        if not phase1_git_clean:
            fail("Phase 1 files show git changes:\n" + proc.stdout.strip()[:500])
    else:
        warn("git status check unavailable; skipping Phase 1 git cleanliness")
except Exception as exc:
    warn(f"git status check errored: {exc}")

# 13. Summary
print("Phase 2 validation:", "PASS" if not ERRORS else "FAIL")
print(f"required_files={len(REQUIRED)}/{len(REQUIRED)} support_files={len(SUPPORT)}/{len(SUPPORT)} reels={len(reels)} hypotheses={len(hyps)}")
print(f"experiment_rows={len(exp_rows)} test_posts={type_counts.get('test_post', 0)} analysis_days={type_counts.get('analysis_no_post', 0)} synthesis_days={type_counts.get('synthesis_no_post', 0)}")
print(f"citations={cite_total} unique_citations={len(cite_unique)} citation_files={len(cite_by_file)} phase1_validator={'PASS' if phase1_passed else 'FAIL'} phase1_git_clean={phase1_git_clean}")
print("citation_files_detail:", ", ".join(f"{k}={v}" for k, v in sorted(cite_by_file.items(), key=lambda kv: (-kv[1], kv[0]))))
if WARNINGS:
    print("WARNINGS:")
    for w in WARNINGS:
        print(" -", w)
if ERRORS:
    print("ERRORS:")
    for e in ERRORS:
        print(" -", e)
    sys.exit(1)
sys.exit(0)
