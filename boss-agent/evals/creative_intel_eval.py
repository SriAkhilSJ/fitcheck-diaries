"""Deterministic evaluation suite for the 9 creative/growth agents (Phase 2).

Evaluates whether an agent response grounded in `competitor_intel`:
  1. Cites at least one retrieved pattern ID from the agent's brief.
  2. Uses epistemic labels ([VERIFIED] / [INTERPRETATION] / [HYPOTHESIS] / [UNKNOWN]).
  3. Passes originality checks (no 1:1 copying or competitor asset reuse).
  4. Passes anti-fabrication checks (no invented views/reach/sales).
  5. Covers role-relevant decision keywords.

NOTE: Live LLM execution status is explicitly reported as NOT RUN unless an
active provider is invoked outside unit tests.
"""
from __future__ import annotations

import re
from typing import Any

from boss_agent import creative_intel
from boss_agent.owner_requirements import validate_no_fabricated_metrics

EPISTEMIC_LABELS = ("[VERIFIED]", "[INTERPRETATION]", "[HYPOTHESIS]", "[UNKNOWN]")

ROLE_KEYWORDS: dict[str, tuple[str, ...]] = {
    "hook_writer": ("hook", "question", "numeral"),
    "scriptwriter": ("voiceover", "wpm", "script"),
    "storyboarder": ("beat", "frame", "overlay"),
    "outfit_planner": ("layering", "outfit", "fit"),
    "ai_lookbook_producer": ("prompt", "background", "ai concept"),
    "editor_copilot": ("lufs", "cut", "caption"),
    "caption_seo": ("hashtag", "cta", "keyword"),
    "experiment_designer": ("hypothesis", "variable", "72h"),
    "analyst": ("median", "unknown", "likes"),
}

# Deterministic fixture responses representing grounded outputs for each of the 9 agents
DETERMINISTIC_FIXTURES: dict[str, str] = {
    "hook_writer": (
        "[VERIFIED] Pattern B2 shows numeral-led hooks across @wearing.diaries reels; views are [UNKNOWN]. "
        "[HYPOTHESIS] Original FitCheck hook: 'College winter layering mein yeh 5 galtiyan look ruin kar deti hain!' (question + numeral)."
    ),
    "scriptwriter": (
        "[VERIFIED] Pattern D1/D4 show 18/18 reels are voiceover-led (~177 WPM). "
        "[HYPOTHESIS] Write an original Hinglish script paced at ~160 WPM with clear beat lines."
    ),
    "storyboarder": (
        "[VERIFIED] Pattern A4/B1 use clear overlay cues and two main reel families. "
        "[INTERPRETATION] Original beat map: 0-4s hook frame, 5 rule frames with simple overlay labels, end-card CTA."
    ),
    "outfit_planner": (
        "[VERIFIED] Pattern A5/B5 cover seasonal outfit combos; prices stay off reels (C4). "
        "[HYPOTHESIS] Build 5 original hostel-friendly winter layering looks focusing on fit and proportion."
    ),
    "ai_lookbook_producer": (
        "[VERIFIED] Pattern A1/A3 use consistent studio background families and AI concept visual labelling. "
        "[INTERPRETATION] Generate an original prompt pack keeping background uniform and no brand logos."
    ),
    "editor_copilot": (
        "[VERIFIED] Pattern D3 shows loudness near -14 to -15 LUFS; D5 notes cut-rate detection limits. "
        "[HYPOTHESIS] Target -14.5 LUFS, crisp beat cuts, and readable caption overlays."
    ),
    "caption_seo": (
        "[VERIFIED] Pattern C2/C4 show 5 hashtags on 18/18 reels and 0 explicit ₹ prices in reel captions. "
        "[HYPOTHESIS] Use 5 targeted hashtags, keyword block, and non-delivery CTA 'Follow and comment — WINTER'."
    ),
    "experiment_designer": (
        "[VERIFIED] Pattern E1 links keyword CTAs to higher comment/like ratios (views [UNKNOWN]). "
        "[HYPOTHESIS] Test one variable (numeral hook vs question hook) over a 72h window, INR 0 spend."
    ),
    "analyst": (
        "[VERIFIED] Pattern E3/E4 show fashion-labelled reels separate from hygiene reels (median likes: n=18 dataset); views [UNKNOWN], sales [UNKNOWN]. "
        "[INTERPRETATION] Compare FitCheck reels at equal age separately from competitor baselines."
    ),
}


def score_agent_response(agent_id: str, text: str, brief: dict[str, Any]) -> dict[str, Any]:
    low = (text or "").lower()
    errors: list[str] = []

    valid_pids = {p["pattern_id"] for p in brief.get("patterns", [])}
    cited = {m.group(0).upper() for m in re.finditer(r"\b[A-F]\d\b", text or "")}
    if not (cited & valid_pids):
        errors.append(f"missing citation to retrieved patterns (expected one of {sorted(valid_pids)})")

    if not any(lbl in (text or "").upper() for lbl in EPISTEMIC_LABELS):
        errors.append("missing epistemic label ([VERIFIED]/[INTERPRETATION]/[HYPOTHESIS]/[UNKNOWN])")

    for rx in creative_intel.COPYING_PATTERNS:
        if rx.search(text or ""):
            errors.append(f"originality violation: matched {rx.pattern!r}")

    fab_errs = validate_no_fabricated_metrics(text or "")
    errors.extend(fab_errs)

    kws = ROLE_KEYWORDS.get(agent_id, ())
    if kws and not any(k in low for k in kws):
        errors.append(f"missing role-relevant term (expected one of {kws})")

    return {
        "agent_id": agent_id,
        "ok": not errors,
        "cited_patterns": sorted(cited & valid_pids),
        "errors": errors,
    }


def run_deterministic_eval() -> dict[str, Any]:
    results = []
    for agent_id in creative_intel.CREATIVE_GROWTH_AGENTS:
        brief = creative_intel.brief_for_agent(agent_id, limit=40)
        res = score_agent_response(agent_id, DETERMINISTIC_FIXTURES[agent_id], brief)
        results.append(res)
    passed = sum(1 for r in results if r["ok"])
    return {
        "mode": "DETERMINISTIC_FIXTURE",
        "live_llm_status": "NOT_RUN (no live LLM provider/quota used in CI)",
        "total": len(results),
        "passed": passed,
        "results": results,
    }


if __name__ == "__main__":
    import json

    print(json.dumps(run_deterministic_eval(), indent=2))
