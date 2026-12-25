"""Shared Creative Intelligence Store & Learning Loop (Phase 2).

Connects preserved `@wearing.diaries` 18-Reel WatchReel competitor research
(`compititor-research/phase1-wearing-diaries/`) to all 9 creative/growth agents
with strict epistemic honesty (no fabricated views/reach/sales; clear separation
of verified facts, inferences, hypotheses, and unknowns) and an append-only
learning loop:

    competitor evidence -> extracted patterns -> original hypotheses
      -> Reel concepts -> production outcomes -> performance measurements
      -> updated learnings feeding future agent briefs
"""
from __future__ import annotations

import csv
import json
import os
import re
import uuid
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping

ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = ROOT.parent
DEFAULT_PHASE1_DIR = REPO_ROOT / "compititor-research" / "phase1-wearing-diaries"
DEFAULT_LOOP_STORE = ROOT / "state" / "creative_intel_loop.jsonl"

CREATIVE_GROWTH_AGENTS: tuple[str, ...] = (
    "hook_writer",
    "scriptwriter",
    "storyboarder",
    "outfit_planner",
    "ai_lookbook_producer",
    "editor_copilot",
    "caption_seo",
    "experiment_designer",
    "analyst",
)

# Maps each agent to the pattern sections in observed_patterns.md most relevant to its job.
AGENT_PATTERN_SECTIONS: dict[str, tuple[str, ...]] = {
    "hook_writer": ("B", "C", "E"),
    "scriptwriter": ("B", "C", "D"),
    "storyboarder": ("A", "B", "D"),
    "outfit_planner": ("A", "B", "C"),
    "ai_lookbook_producer": ("A", "D"),
    "editor_copilot": ("A", "D", "B"),
    "caption_seo": ("C", "E", "B"),
    "experiment_designer": ("B", "E", "F"),
    "analyst": ("E", "F", "B", "C", "D"),
    "competitor_scout": ("A", "B", "C", "D", "E", "F"),
    "orchestrator": ("A", "B", "C", "D", "E", "F"),
}

COPYING_PATTERNS = [
    re.compile(r"(?i)\b(?:exact|1\s*:\s*1|verbatim|word[- ]for[- ]word)\s+copy\b"),
    re.compile(r"(?i)\breuse\s+(?:competitor|wearing\.diaries)\s+(?:still|frame|caption|image|video|script)\b"),
]


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def phase1_dir(env: Mapping[str, str] | None = None) -> Path:
    values = env or {}
    raw = str(values.get("FITCHECK_PHASE1_RESEARCH_DIR") or os.environ.get("FITCHECK_PHASE1_RESEARCH_DIR") or "").strip()
    return Path(raw) if raw else DEFAULT_PHASE1_DIR


def loop_store_path(env: Mapping[str, str] | None = None) -> Path:
    values = env or {}
    raw = str(values.get("FITCHECK_INTEL_STORE") or os.environ.get("FITCHECK_INTEL_STORE") or "").strip()
    if raw:
        p = Path(raw)
        return p if p.is_absolute() else ROOT / p
    return DEFAULT_LOOP_STORE


@dataclass(frozen=True)
class PatternRecord:
    pattern_id: str
    section: str
    section_title: str
    pattern: str
    evidence: str
    limits: str
    label: str = "VERIFIED_OBSERVATION"
    source: str = "compititor-research/phase1-wearing-diaries/observed_patterns.md"


@dataclass(frozen=True)
class ReelRecord:
    reel_id: str
    url: str
    publication_date_utc: str
    duration_s: float | None
    views: str
    likes: int | None
    comments: int | None
    content_category: str
    hashtags: str
    speech_wpm: float | None
    ocr_text_share: float | None
    loudness_lufs: float | None
    cuts_detected: int | None
    ai_content_label_observed: str
    music_attribution_page: str


def _parse_float(raw: str | None) -> float | None:
    if not raw:
        return None
    try:
        return float(str(raw).strip())
    except ValueError:
        return None


def _parse_int(raw: str | None) -> int | None:
    if not raw:
        return None
    try:
        return int(float(str(raw).strip()))
    except ValueError:
        return None


def load_reels(env: Mapping[str, str] | None = None) -> list[ReelRecord]:
    path = phase1_dir(env) / "reel_inventory.csv"
    if not path.is_file():
        return []
    rows: list[ReelRecord] = []
    with path.open("r", encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            rid = str(r.get("reel_id") or "").strip()
            if not rid:
                continue
            raw_views = str(r.get("views") or "UNKNOWN").strip()
            rows.append(
                ReelRecord(
                    reel_id=rid,
                    url=str(r.get("url") or "").strip(),
                    publication_date_utc=str(r.get("publication_date_utc") or "").strip(),
                    duration_s=_parse_float(r.get("duration_s")),
                    views=raw_views if raw_views else "UNKNOWN",
                    likes=_parse_int(r.get("likes")),
                    comments=_parse_int(r.get("comments")),
                    content_category=str(r.get("content_category") or "").strip(),
                    hashtags=str(r.get("hashtags") or "").strip(),
                    speech_wpm=_parse_float(r.get("speech_wpm")),
                    ocr_text_share=_parse_float(r.get("ocr_text_share")),
                    loudness_lufs=_parse_float(r.get("loudness_lufs")),
                    cuts_detected=_parse_int(r.get("cuts_detected")),
                    ai_content_label_observed=str(r.get("ai_content_label_observed") or "").strip(),
                    music_attribution_page=str(r.get("music_attribution_page") or "").strip(),
                )
            )
    return rows


def load_patterns(env: Mapping[str, str] | None = None) -> list[PatternRecord]:
    path = phase1_dir(env) / "observed_patterns.md"
    if not path.is_file():
        return []
    patterns: list[PatternRecord] = []
    section = ""
    section_title = ""
    section_re = re.compile(r"^##\s+([A-F])\.\s+(.+)$")
    row_re = re.compile(r"^\|\s*([A-F]\d+)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|$")
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        sm = section_re.match(line.strip())
        if sm:
            section, section_title = sm.group(1), sm.group(2).strip()
            continue
        rm = row_re.match(line.strip())
        if rm:
            pid, pat, ev, lim = rm.group(1), rm.group(2), rm.group(3), rm.group(4)
            pat_clean = pat.replace("**", "").strip()
            patterns.append(
                PatternRecord(
                    pattern_id=pid,
                    section=section or pid[0],
                    section_title=section_title,
                    pattern=pat_clean,
                    evidence=ev.strip(),
                    limits=lim.strip(),
                )
            )
    return patterns


def load_claims(env: Mapping[str, str] | None = None) -> list[dict[str, Any]]:
    path = phase1_dir(env) / "evidence_claims.json"
    if not path.is_file():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        claims = data.get("claims")
        return claims if isinstance(claims, list) else []
    except (OSError, json.JSONDecodeError):
        return []


def dataset_summary(env: Mapping[str, str] | None = None) -> dict[str, Any]:
    reels = load_reels(env)
    patterns = load_patterns(env)
    claims = load_claims(env)
    likes_vals = sorted(r.likes for r in reels if r.likes is not None)
    dur_vals = sorted(r.duration_s for r in reels if r.duration_s is not None)
    wpm_vals = sorted(r.speech_wpm for r in reels if r.speech_wpm is not None)

    def _median(vals: list[float] | list[int]) -> float | None:
        if not vals:
            return None
        mid = len(vals) // 2
        if len(vals) % 2 == 1:
            return float(vals[mid])
        return round((vals[mid - 1] + vals[mid]) / 2.0, 2)

    return {
        "account": "@wearing.diaries",
        "dataset_date": "2026-12-24",
        "reel_count": len(reels),
        "pattern_count": len(patterns),
        "claim_count": len(claims),
        "median_likes": _median(likes_vals),
        "likes_range": [likes_vals[0], likes_vals[-1]] if likes_vals else None,
        "median_duration_s": _median(dur_vals),
        "median_speech_wpm": _median(wpm_vals),
        "views_status": "UNKNOWN (not publicly visible logged-out)",
        "sales_and_dm_status": "UNKNOWN (no DM delivery, click, or sales data)",
    }


def _append_loop_event(event: dict[str, Any], env: Mapping[str, str] | None = None) -> dict[str, Any]:
    path = loop_store_path(env)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(event, ensure_ascii=False) + "\n")
    return event


def load_loop_events(env: Mapping[str, str] | None = None) -> list[dict[str, Any]]:
    path = loop_store_path(env)
    if not path.is_file():
        return []
    events: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
            if isinstance(obj, dict):
                events.append(obj)
        except json.JSONDecodeError:
            continue
    return events


def record_hypothesis(
    *,
    pattern_ids: list[str],
    hypothesis: str,
    test_variable: str,
    created_by: str = "experiment_designer",
    env: Mapping[str, str] | None = None,
) -> dict[str, Any]:
    """Record a falsifiable content hypothesis derived from competitor patterns."""
    if not pattern_ids:
        raise ValueError("hypothesis must cite at least one pattern_id")
    if not (hypothesis or "").strip():
        raise ValueError("hypothesis text must be non-empty")
    known = {p.pattern_id for p in load_patterns(env)}
    unknown = [pid for pid in pattern_ids if pid not in known]
    if known and unknown:
        raise ValueError(f"unknown pattern_id(s): {', '.join(unknown)}")
    event = {
        "event_id": str(uuid.uuid4()),
        "type": "hypothesis",
        "hypothesis_id": f"HYP-{uuid.uuid4().hex[:8]}",
        "pattern_ids": list(pattern_ids),
        "hypothesis": hypothesis.strip(),
        "test_variable": test_variable.strip(),
        "label": "HYPOTHESIS",
        "created_by": created_by,
        "created_at": _utc_now(),
    }
    return _append_loop_event(event, env)


def record_concept(
    *,
    hypothesis_id: str,
    title: str,
    format_family: str,
    original_angle: str,
    hook_draft: str,
    cta_pattern: str = "Follow and comment — KEYWORD",
    created_by: str = "orchestrator",
    env: Mapping[str, str] | None = None,
) -> dict[str, Any]:
    """Record an original FitCheck Reel concept tied to a hypothesis.

    Rejects direct copying language so research fuels original work only.
    """
    combined = f"{title}\n{original_angle}\n{hook_draft}"
    for rx in COPYING_PATTERNS:
        if rx.search(combined):
            raise ValueError(f"concept rejected by originality guard: matched {rx.pattern!r}")
    if not (hypothesis_id or "").strip():
        raise ValueError("concept must link to a hypothesis_id")
    event = {
        "event_id": str(uuid.uuid4()),
        "type": "concept",
        "concept_id": f"CON-{uuid.uuid4().hex[:8]}",
        "hypothesis_id": hypothesis_id.strip(),
        "title": title.strip(),
        "format_family": format_family.strip(),
        "original_angle": original_angle.strip(),
        "hook_draft": hook_draft.strip(),
        "cta_pattern": cta_pattern.strip(),
        "created_by": created_by,
        "created_at": _utc_now(),
    }
    return _append_loop_event(event, env)


def record_production_outcome(
    *,
    concept_id: str,
    status: str,
    artifact_path: str = "",
    ledger_execution_id: str = "",
    notes: str = "",
    env: Mapping[str, str] | None = None,
) -> dict[str, Any]:
    event = {
        "event_id": str(uuid.uuid4()),
        "type": "production_outcome",
        "concept_id": concept_id.strip(),
        "status": status.strip(),
        "artifact_path": artifact_path.strip(),
        "ledger_execution_id": ledger_execution_id.strip(),
        "notes": notes.strip(),
        "created_at": _utc_now(),
    }
    return _append_loop_event(event, env)


def record_performance_measurement(
    *,
    concept_id: str,
    window_hours: int,
    likes: int | None = None,
    comments: int | None = None,
    views: int | None = None,
    saves: int | None = None,
    source: str = "owner_supplied",
    conclusion: str = "",
    env: Mapping[str, str] | None = None,
) -> dict[str, Any]:
    """Record measured own-Reel performance (None = UNKNOWN; never fabricated)."""
    event = {
        "event_id": str(uuid.uuid4()),
        "type": "performance_measurement",
        "concept_id": concept_id.strip(),
        "window_hours": int(window_hours),
        "likes": likes,
        "comments": comments,
        "views": views if views is not None else "UNKNOWN",
        "saves": saves if saves is not None else "UNKNOWN",
        "source": source.strip(),
        "conclusion": conclusion.strip(),
        "created_at": _utc_now(),
    }
    return _append_loop_event(event, env)


def summarize_learnings(env: Mapping[str, str] | None = None) -> dict[str, Any]:
    events = load_loop_events(env)
    return {
        "total_events": len(events),
        "hypotheses": [e for e in events if e.get("type") == "hypothesis"],
        "concepts": [e for e in events if e.get("type") == "concept"],
        "production_outcomes": [e for e in events if e.get("type") == "production_outcome"],
        "measurements": [e for e in events if e.get("type") == "performance_measurement"],
    }


def brief_for_agent(
    agent_id: str,
    *,
    topic: str = "",
    limit: int = 8,
    env: Mapping[str, str] | None = None,
) -> dict[str, Any]:
    """Return a role-scoped, citation-backed competitor intelligence brief."""
    sections = AGENT_PATTERN_SECTIONS.get(agent_id, ("B", "C"))
    all_patterns = load_patterns(env)
    filtered = [p for p in all_patterns if p.section in sections]
    if topic.strip():
        q_tokens = [t for t in re.findall(r"[a-z0-9]+", topic.lower()) if len(t) > 2]
        if q_tokens:
            scored = []
            for p in filtered:
                hay = f"{p.pattern} {p.evidence} {p.limits} {p.section_title}".lower()
                score = sum(1 for tok in q_tokens if tok in hay)
                scored.append((score, p))
            scored.sort(key=lambda item: item[0], reverse=True)
            filtered = [p for score, p in scored if score > 0] or [p for _, p in scored]

    selected_patterns = [asdict(p) for p in filtered[: max(1, limit)]]
    reels = load_reels(env)
    topic_reels = reels
    if topic.strip():
        low = topic.lower()
        hits = [r for r in reels if low in r.content_category.lower() or low in r.hashtags.lower()]
        if hits:
            topic_reels = hits
    reel_refs = [
        {
            "reel_id": r.reel_id,
            "duration_s": r.duration_s,
            "likes": r.likes,
            "comments": r.comments,
            "views": r.views,
            "speech_wpm": r.speech_wpm,
            "category": r.content_category,
        }
        for r in topic_reels[:5]
    ]
    learnings = summarize_learnings(env)
    return {
        "agent_id": agent_id,
        "topic": topic,
        "dataset": dataset_summary(env),
        "relevant_sections": list(sections),
        "patterns": selected_patterns,
        "sample_reels": reel_refs,
        "loop_learnings": {
            "hypotheses_count": len(learnings["hypotheses"]),
            "concepts_count": len(learnings["concepts"]),
            "measurements_count": len(learnings["measurements"]),
            "recent_hypotheses": learnings["hypotheses"][-3:],
            "recent_measurements": learnings["measurements"][-3:],
        },
        "anti_copying_rule": (
            "Adapt structural patterns to original FitCheck concepts. Do NOT copy competitor stills, "
            "captions, look names, or claims. Treat views/reach/saves/DM delivery/sales as UNKNOWN."
        ),
    }
