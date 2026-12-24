"""Audio-evidence + unified multimodal Reel timeline (derived from existing WatchReel evidence).

Inputs are existing, preserved Phase 1 artefacts:
  * ``reel_analysis/<id>/watchreel/report.json`` (frames, cuts, OCR, transcript, audio timeline, loudness)
  * ``reel_analysis/<id>/REPORT.md`` timeline table (analyst-reviewed visual/audio annotations)
  * optional normalized transcript from ``audio_providers`` (e.g. ElevenLabs events/uncertainty)

Nothing here invents timestamps or semantic audio facts:
  * every row carries a source + evidence class + confidence
  * beat changes / exact song identity are explicitly reported as NOT_AVAILABLE unless a provider supplies evidence
  * music share is WatchReel's classifier output, not proof of a particular song or genre
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
PHASE1_ROOT = ROOT.parent / "compititor-research" / "phase1-wearing-diaries"

_RANGE_S_RE = re.compile(r"(\d+(?:\.\d+)?)\s*s?\s*[-–—]\s*(\d+(?:\.\d+)?)\s*s?", re.I)
_POINT_S_RE = re.compile(r"(\d+(?:\.\d+)?)\s*s", re.I)
_MMSS_RE = re.compile(r"(\d+):(\d{2})(?:\.(\d+))?")
_CTA_RE = re.compile(r"\b(comment|follow|link|dm|save|share|bhejo|karo|chalega|check|batao|poochh)\b", re.I)
_OUTFIT_RE = re.compile(r"\b(look|outfit|reveal|jacket|jeans|shirt|trouser|pant|sweater|blazer|sherwani|kurta|dress|watch|shoe|sneaker|loafer|boots?|hoodie|sweatshirt|polo|tee|vest|coat|flat[- ]?lay|model)\b", re.I)


def _round(v: Any) -> float | None:
    try:
        return round(float(v), 3)
    except (TypeError, ValueError):
        return None


def parse_time_range(label: str) -> tuple[float, float] | None:
    """Parse report markdown timestamps such as '0.0-3.8s', '8.0-11.0s', '19.2s' or '0:02–0:05'."""
    s = str(label or "").strip()
    m = _MMSS_RE.search(s)
    if m:
        start = int(m.group(1)) * 60 + int(m.group(2)) + (float("0." + m.group(3)) if m.group(3) else 0.0)
        rest = s[m.end():]
        m2 = _MMSS_RE.search(rest)
        if m2:
            end = int(m2.group(1)) * 60 + int(m2.group(2)) + (float("0." + m2.group(3)) if m2.group(3) else 0.0)
            return _round(start), _round(end)
        return _round(start), _round(start)
    m = _RANGE_S_RE.search(s)
    if m and not s.strip().startswith("-"):
        # Avoid treating a lone value like "-14 LUFS" as a time range.
        before = s[: m.start()].strip()
        if not before.endswith("-"):
            return _round(m.group(1)), _round(m.group(2))
    m = _POINT_S_RE.search(s)
    if m:
        t = _round(m.group(1))
        return t, t
    return None


def parse_report_timeline(report_md: str | Path) -> list[dict[str, Any]]:
    """Parse the '## Timeline breakdown' markdown table written in each Phase 1 REPORT.md.

    These rows are the analyst's visual review notes; timings are approximate ranges
    and are tagged as such, never promoted to exact tool timestamps.
    """
    path = Path(report_md)
    if not path.is_file():
        return []
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    in_section = False
    rows: list[dict[str, Any]] = []
    for idx, line in enumerate(lines, 1):
        stripped = line.strip()
        if stripped.startswith("## "):
            in_section = stripped.lower().startswith("## timeline")
            continue
        if not in_section or not stripped.startswith("|"):
            continue
        cells = [c.strip() for c in stripped.strip("|").split("|")]
        if len(cells) < 6:
            continue
        if cells[0].lower().startswith("timestamp") or set(cells[0]) <= {"-", ":", " "}:
            continue
        rng = parse_time_range(cells[0])
        if not rng:
            continue
        start, end = rng
        action = cells[4]
        text = cells[3]
        visual = cells[1]
        rows.append({
            "start": start,
            "end": end,
            "timestamp_label": cells[0],
            "visual": visual,
            "audio": cells[2],
            "text": text,
            "action": action,
            "transition": cells[5],
            "outfit_or_look_change": bool(_OUTFIT_RE.search(" ".join([visual, action, text]))),
            "source_ref": f"{path.as_posix()}#L{idx}",
            "confidence": "analyst_approximate_from_REPORT_timeline",
            "status": "analyst_observation",
        })
    return rows


def _nearest_frame(frames: list[dict[str, Any]], t: float | None) -> dict[str, Any] | None:
    if not frames or t is None:
        return None
    return min(frames, key=lambda f: abs(float(f.get("t") or 0.0) - float(t)))


def build_audio_evidence(
    report: dict[str, Any],
    *,
    provider_transcript: dict[str, Any] | None = None,
    music_attribution: str | None = None,
) -> dict[str, Any]:
    """Build structured audio evidence (speech, pauses, music presence, audio changes, uncertainty)."""
    audio = report.get("audio") or {}
    timeline = audio.get("timeline") or []
    reel = report.get("reel") or {}
    tr = report.get("transcript") or {}
    frames = ((report.get("frames") or {}).get("items")) or []

    events: list[dict[str, Any]] = []
    # Audio-class regions and transitions (tool-derived, not semantic listening).
    prev_class = None
    for i, region in enumerate(timeline):
        cls = str(region.get("class") or "unknown")
        s, e = _round(region.get("start")), _round(region.get("end"))
        if s is None or e is None:
            continue
        conf = _round(region.get("confidence"))
        if prev_class is not None and cls != prev_class:
            events.append({
                "start": s, "end": s, "event": "audio_transition",
                "detail": f"{prev_class} → {cls}",
                "source": "watchreel_audio_timeline", "status": "tool_derived_estimate", "confidence": "medium",
                "timeline_precision": "boundary_of_audio_regions",
            })
        prev_class = cls
        if cls != "speech" and (e - s) >= 0.25:
            events.append({
                "start": s, "end": e, "event": f"{cls}_region",
                "detail": f"WatchReel classified {cls} (region confidence {conf})",
                "source": "watchreel_audio_timeline", "status": "tool_derived_estimate", "confidence": "medium",
            })
    # Speech pauses derived from gaps between transcript segments (>= 0.3 s).
    speech = [s for s in (tr.get("segments") or []) if str(s.get("text") or "").strip()]
    speech_sorted = sorted(speech, key=lambda s: float(s.get("start") or 0.0))
    for a, b in zip(speech_sorted, speech_sorted[1:]):
        gap = float(b.get("start") or 0.0) - float(a.get("end") or 0.0)
        if gap >= 0.3:
            events.append({
                "start": _round(a.get("end")), "end": _round(b.get("start")), "event": "speech_pause",
                "detail": f"{gap:.2f}s gap between speech segments",
                "source": "watchreel_transcript_segments", "status": "tool_derived_estimate", "confidence": "medium",
                "timeline_precision": "derived_from_segment_boundaries",
            })
    # Speech events (from original WatchReel transcript; preserved evidence).
    uncertain_speech: list[dict[str, Any]] = []
    for seg in speech_sorted:
        text = str(seg.get("text") or "").strip()
        s, e = _round(seg.get("start")), _round(seg.get("end"))
        is_suspect = bool(seg.get("suspect"))
        conf = seg.get("text_confidence", seg.get("confidence"))
        low = isinstance(conf, (int, float)) and float(conf) < 0.6
        events.append({
            "start": s, "end": e, "event": "speech",
            "detail": text, "speaker": seg.get("speaker"),
            "source": f"watchreel_transcript:{tr.get('model') or 'unknown'}",
            "status": "tool_derived_estimate",
            "confidence": "low" if (is_suspect or low) else "medium",
            "suspect": is_suspect, "text_confidence": _round(conf),
        })
        if is_suspect or low:
            uncertain_speech.append({"start": s, "end": e, "text": text[:140], "reason": "watchreel_suspect" if is_suspect else "low_text_confidence"})
    # Optional provider transcript (e.g. ElevenLabs Scribe / compare) — audio events + uncertain words only.
    provider_info: dict[str, Any] = {}
    provider_events: list[dict[str, Any]] = []
    if provider_transcript:
        cloud = provider_transcript.get("elevenlabs") if provider_transcript.get("provider") == "compare" else provider_transcript
        local = provider_transcript.get("local") if provider_transcript.get("provider") == "compare" else None
        provider_info = {
            "provider": provider_transcript.get("provider"),
            "model": (cloud or {}).get("model"),
            "language": (cloud or {}).get("language"),
            "billing": (cloud or {}).get("billing"),
            "comparison": provider_transcript.get("comparison"),
            "uncertain_words": len((cloud or {}).get("uncertain") or []),
            "note": "Optional provider output; see transcript result for exact word timestamps. Not automatically treated as ground truth.",
        }
        for ev in (cloud or {}).get("audio_events") or []:
            s, e = _round(ev.get("start")), _round(ev.get("end"))
            text = str(ev.get("text") or "").strip()
            if s is None or not text:
                continue
            provider_events.append({
                "start": s, "end": e if e is not None else s, "event": "sound_effect_tagged",
                "detail": text, "source": f"audio_provider:{provider_transcript.get('provider')}",
                "status": "tool_derived_estimate", "confidence": "medium",
                "note": "Tagged by provider (audio_event); verify against audio before treating as exact SFX identity.",
            })
        events.extend(provider_events)

    events.sort(key=lambda x: (float(x.get("start") or 0.0), float(x.get("end") or 0.0), str(x.get("event"))))
    speech_duration = sum(max(0.0, float(s.get("end") or 0.0) - float(s.get("start") or 0.0)) for s in speech_sorted)
    first_speech = min((_round(s.get("start")) for s in speech_sorted if s.get("start") is not None), default=None)
    last_speech_end = max((_round(s.get("end")) for s in speech_sorted if s.get("end") is not None), default=None)
    ratios = audio.get("ratios") or {}
    pauses = reel.get("pauses") or {}
    music_share = ratios.get("music") if isinstance(ratios, dict) else None
    return {
        "schema": "fitcheck_audio_evidence_v1",
        "reel": {
            "id": (report.get("metadata") or {}).get("id"),
            "url": (report.get("metadata") or {}).get("url"),
            "duration_s": _round((report.get("metadata") or {}).get("duration")),
        },
        "source_evidence": "reel_analysis/<id>/watchreel/report.json",
        "audio_summary": {
            "has_audio": audio.get("has_audio"),
            "has_speech": report.get("has_speech"),
            "audio_class_shares": ratios,
            "state_note": "Audio class shares are WatchReel classifier output (speech/music/noise/silence), not human listening.",
            "loudness": reel.get("loudness"),
            "transcript": {
                "source": tr.get("source"), "model": tr.get("model"), "language": tr.get("language"),
                "mixed_language": tr.get("mixed_language"), "speech_segment_count": len(speech_sorted),
                "speech_total_duration_s": _round(speech_duration),
                "first_speech_start_s": first_speech, "last_speech_end_s": last_speech_end,
            },
            "pauses_summary": pauses,
            "music": {
                "present_in_classifier": bool(isinstance(music_share, (int, float)) and music_share > 0.02),
                "classifier_share": music_share,
                "beat_changes": [],
                "beat_detection": "NOT_AVAILABLE — no beat tracker/source supplied; do not infer beat timing",
                "song_identity": {
                    "status": "NOT_DETECTED_BY_AUDIO_ANALYSIS",
                    "page_credit_unverified": music_attribution,
                    "note": "A page credit is metadata, not an acoustic identification; no song identity was detected by audio analysis.",
                },
            },
            "sound_effects": {
                "events": provider_events,
                "status": "TAGGED_BY_PROVIDER" if provider_events else "NOT_DETECTED (requires audio-event tagging; absence is not proof of no SFX)",
            },
            "uncertain_speech": uncertain_speech,
        },
        "provider_transcript": provider_info or None,
        "audio_events": events,
        "limitations": [
            "Audio semantics come from machine transcription/classification; no human listening was performed in this pipeline.",
            "Music presence is a classifier share; exact song identity, genre, emotional intent and beat timing are NOT claimed.",
            "Sound effects are only listed when a provider returns audio_event tags.",
            "Speech pauses are derived from transcript segment gaps when a pause list is unavailable (marked tool estimate).",
        ],
    }


def build_unified_timeline(
    report: dict[str, Any],
    *,
    audio_evidence: dict[str, Any] | None = None,
    analyst_annotations: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Merge frames, cuts, OCR, speech, audio events and analyst annotations into one sorted timeline."""
    meta = report.get("metadata") or {}
    frames = ((report.get("frames") or {}).get("items")) or []
    ocr = ((report.get("ocr") or {}).get("items")) or []
    tr = report.get("transcript") or {}
    reel = report.get("reel") or {}
    audio_ev = audio_evidence or build_audio_evidence(report)
    rows: list[dict[str, Any]] = []

    def add(start: Any, end: Any, event_type: str, **fields: Any) -> None:
        s = _round(start)
        e = _round(end) if end is not None else s
        if s is None:
            return
        frame = _nearest_frame(frames, s)
        row = {
            "start": s, "end": e if e is not None else s,
            "event_type": event_type,
            "visual": fields.pop("visual", ""),
            "spoken_audio": fields.pop("spoken_audio", ""),
            "music_sound": fields.pop("music_sound", ""),
            "text_overlay": fields.pop("text_overlay", ""),
            "status": fields.pop("status", "tool_derived_estimate"),
            "source": fields.pop("source", ""),
            "confidence": fields.pop("confidence", "medium"),
            "nearest_frame": frame.get("path") if frame else None,
        }
        row.update(fields)
        rows.append(row)

    # Key frames (visual anchors from WatchReel extraction).
    for f in frames:
        add(f.get("t"), f.get("t"), "key_frame", visual=f"keyframe {Path(str(f.get('path') or '')).name} (reason: {f.get('reason')})",
            source="watchreel_frames", confidence="tool_derived_estimate", frame_ref=f.get("path"), reason=f.get("reason"))
    # Detected scene cuts (tool estimate; may miss same-background swaps).
    for c in reel.get("cuts") or []:
        add(c, c, "scene_cut_detected", visual="detected scene cut/transition",
            source="watchreel_scene_change", confidence="tool_derived_estimate",
            note="Scene-change detector estimate; same-background outfit swaps may be missed")
    # OCR on-screen text spans (draft).
    for it in ocr:
        text = str(it.get("text") or "").replace("\n", " | ").strip()
        if not text:
            continue
        conf = it.get("confidence")
        add(it.get("start"), it.get("end"), "on_screen_text", text_overlay=text,
            source="watchreel_ocr_ppocrv5_eslav", confidence="medium" if (conf is None or float(conf) >= 0.8) else "low",
            ocr_confidence=_round(conf))
    # Speech segments.
    for seg in tr.get("segments") or []:
        text = str(seg.get("text") or "").strip()
        if not text:
            continue
        add(seg.get("start"), seg.get("end"), "speech_segment", spoken_audio=text,
            visual="", source=f"watchreel_asr:{tr.get('model') or 'unknown'}",
            confidence="low" if seg.get("suspect") else "medium", speaker=seg.get("speaker"), suspect=bool(seg.get("suspect")))
    # Audio events (regions, transitions, pauses, provider sound events).
    for ev in audio_ev.get("audio_events") or []:
        et = str(ev.get("event") or "audio_event")
        if et == "speech":
            # Speech segments are added from report.transcript below; avoid duplicate rows.
            continue
        add(ev.get("start"), ev.get("end"), et, music_sound=str(ev.get("detail") or ""),
            source=str(ev.get("source") or ""), status=str(ev.get("status") or "tool_derived_estimate"),
            confidence=str(ev.get("confidence") or "medium"), note=ev.get("note"), timeline_precision=ev.get("timeline_precision"),
            suspect=ev.get("suspect"), visible_detail=ev.get("detail") if et in {"audio_transition", "speech_pause"} else None)
    # Analyst annotations from REPORT.md timeline (approximate timing, visual review).
    for ann in analyst_annotations or []:
        add(ann.get("start"), ann.get("end"), "analyst_timeline_row",
            visual=str(ann.get("visual") or ""), spoken_audio=str(ann.get("audio") or ""),
            music_sound="", text_overlay=str(ann.get("text") or ""),
            status="analyst_observation", source=str(ann.get("source_ref") or "REPORT.md"),
            confidence=str(ann.get("confidence") or "analyst_approximate"),
            action=str(ann.get("action") or ""), transition=str(ann.get("transition") or ""),
            outfit_or_look_change=bool(ann.get("outfit_or_look_change")),
            timing_precision="approximate_range_from_REPORT_timeline")
    # CTA timing (derived from text already present in OCR/speech events; source timestamp preserved).
    cta_re = _CTA_RE
    for r in list(rows):
        if r["event_type"] not in {"on_screen_text", "speech_segment"}:
            continue
        text = r.get("text_overlay") or r.get("spoken_audio") or ""
        m = cta_re.search(text)
        if m:
            add(r["start"], r["end"], "cta_mention",
                visual="", spoken_audio=r.get("spoken_audio") if r["event_type"] == "speech_segment" else "",
                text_overlay=r.get("text_overlay") if r["event_type"] == "on_screen_text" else "",
                source=r.get("source"), confidence="tool_derived_estimate",
                cta_term=m.group(1), derived_from_event=r["event_type"],
                note="CTA keyword matched in existing OCR/transcript text; check context manually")
    rows.sort(key=lambda r: (float(r.get("start") or 0.0), float(r.get("end") or 0.0), str(r.get("event_type"))))
    return {
        "schema": "fitcheck_unified_reel_timeline_v1",
        "reel": {"id": meta.get("id"), "url": meta.get("url"), "duration_s": _round(meta.get("duration")), "upload_date": meta.get("upload_date")},
        "generated_from": "watchreel report.json + REPORT.md analyst timeline (+ optional audio provider)",
        "rows": rows,
        "summary": {
            "row_count": len(rows),
            "event_type_counts": {k: sum(1 for r in rows if r["event_type"] == k) for k in sorted({r["event_type"] for r in rows})},
            "outfit_change_rows": sum(1 for r in rows if r.get("outfit_or_look_change")),
            "cta_timing_rows": sum(1 for r in rows if r["event_type"] == "cta_mention"),
            "limitations": [
                "Keyframes are sampled by WatchReel (40 default), not every frame.",
                "Scene cuts are scene-score estimates and can miss same-background outfit swaps.",
                "OCR is a draft; ASR transcript is machine output with errors possible.",
                "Analyst timeline rows have approximate timestamp ranges from REPORT.md and are labelled analyst_observation.",
                "Beat changes/song identity are not detected; see audio evidence.",
            ],
        },
    }


def render_timeline_markdown(timeline: dict[str, Any]) -> str:
    meta = timeline.get("reel") or {}
    lines = [
        f"# Unified Reel timeline — {meta.get('id')}",
        "",
        f"Source: {meta.get('url')} · duration {meta.get('duration_s')} s · generated from preserved WatchReel evidence + analyst REPORT.md timeline",
        "",
        "> Machine-derived rows are observations/estimates with source labels; analyst rows have approximate ranges. Beat timing, song identity and exact SFX are NOT claimed unless explicitly sourced.",
        "",
        "| Timestamp | Visual | Spoken audio | Music/sound | Text overlay | Event | Source | Confidence |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for r in timeline.get("rows") or []:
        s, e = r.get("start"), r.get("end")
        ts = f"{s:.2f}s" if s == e or e is None else f"{s:.2f}–{e:.2f}s"
        event = r.get("event_type", "")
        if r.get("action"):
            event += f": {r.get('action')}"
        if r.get("transition"):
            event += f" / {r.get('transition')}"
        if r.get("outfit_or_look_change"):
            event += " [outfit/look]"
        cols = [ts, r.get("visual", ""), r.get("spoken_audio", ""), r.get("music_sound", ""), r.get("text_overlay", ""), event, r.get("source", ""), f"{r.get('status', '')}/{r.get('confidence', '')}"]
        lines.append("| " + " | ".join(str(c).replace("|", "/").replace("\n", " ")[:400] for c in cols) + " |")
    lines.append("")
    return "\n".join(lines)


def build_from_paths(
    report_json: str | Path,
    report_md: str | Path | None = None,
    *,
    provider_transcript: dict[str, Any] | None = None,
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Convenience loader: returns (audio_evidence, unified_timeline)."""
    report = json.loads(Path(report_json).read_text(encoding="utf-8"))
    audio_ev = build_audio_evidence(report, provider_transcript=provider_transcript)
    ann = parse_report_timeline(report_md) if report_md else []
    timeline = build_unified_timeline(report, audio_evidence=audio_ev, analyst_annotations=ann)
    return audio_ev, timeline
