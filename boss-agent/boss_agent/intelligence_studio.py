"""Genuine Multi-Agent Reasoning Studio (Phase 2).

Runs distinct specialist agents via `TextBrain.for_agent(agent_id)` with:
  * Each agent's own system prompt + loaded skill packs
  * Live `competitor_intel` brief retrieved via `agent_tools.run_tool()`
  * Actual outputs from upstream agents chained into downstream prompts
  * Explicit provenance per turn: `provider`, `model`, `latency_s`,
    `inputs_from_agents`, `is_live_model`, `status`, `validation_errors`
  * Real self-critique step (`analyst`) reviewing the complete draft package

Honesty guarantee: NEVER fabricates agent participation. If a provider call
fails, that step is recorded as `status="PROVIDER_ERROR"` and the workflow
reports `complete=False` truthfully.
"""
from __future__ import annotations

import json
import time
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Mapping

from . import agent_tools, creative_intel
from .agent_specs import get_agent
from .output_validation import validate_agent_output
from .skills import with_skills
from .text_brain import BrainResult, TextBrain, TextBrainError


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


@dataclass
class AgentTurn:
    agent_id: str
    role: str
    stage: str
    status: str  # "OK" | "OK_WITH_WARNINGS" | "PROVIDER_ERROR"
    is_live_model: bool
    provider: str = ""
    model: str = ""
    latency_s: float = 0.0
    inputs_from_agents: list[str] = field(default_factory=list)
    intel_patterns_retrieved: list[str] = field(default_factory=list)
    output: str = ""
    validation_errors: list[str] = field(default_factory=list)
    error: str = ""
    timestamp: str = ""


# Ordered multi-agent collaboration pipeline:
# (stage_name, agent_id, upstream_agents, task_template)
STUDIO_PIPELINE: tuple[tuple[str, str, tuple[str, ...], str], ...] = (
    (
        "research_synthesis",
        "competitor_scout",
        (),
        (
            "Using the live @wearing.diaries 18-Reel competitor intelligence below, synthesize the top "
            "actionable patterns for an original FitCheck Diaries Reel on topic: '{topic}'. "
            "Clearly label [VERIFIED], [INTERPRETATION], [HYPOTHESIS], and [UNKNOWN]. "
            "Decide which patterns to ADAPT and which to REJECT. Do not invent views or sales."
        ),
    ),
    (
        "hypothesis_and_challenge",
        "experiment_designer",
        ("competitor_scout",),
        (
            "Challenge the Competitor Scout's synthesis below. Identify confounders or weak assumptions, "
            "then propose ONE falsifiable hypothesis (variable, 72h window, INR 0 spend, decision rule) "
            "for an original FitCheck Reel on '{topic}'."
        ),
    ),
    (
        "hooks",
        "hook_writer",
        ("competitor_scout", "experiment_designer"),
        (
            "Using the research and hypothesis below, write 3 original Hinglish hooks (price-free, "
            "no copying @wearing.diaries) for '{topic}', then pick the strongest ONE and briefly explain why."
        ),
    ),
    (
        "outfit_plan",
        "outfit_planner",
        ("competitor_scout", "hook_writer"),
        (
            "Design 5 original, wearable, practical Indian men's outfits/rules for '{topic}' "
            "(strict order: top, bottom, outerwear, shoes; price-free; no 'cheap'/'sasta'). "
            "Explain the color, proportion, and layering logic for everyday college/casual wear."
        ),
    ),
    (
        "script",
        "scriptwriter",
        ("hook_writer", "outfit_plan"),
        (
            "Write ONE tight Hinglish voiceover script (100-130 words, ~40-48s at ~165 WPM) "
            "mirroring the exact number of outfits/rules from outfit_planner (NO count mismatch with the hook). "
            "Tag proposed outfits as [CONCEPT] with availability UNKNOWN — NEVER [VERIFIED]. "
            "Keep visual shot notes aligned with one consistent visual style (faceless AI studio lookbook per OR-008). "
            "End with one non-delivery CTA: 'Follow and comment — LAYER'. Price-free."
        ),
    ),
    (
        "storyboard",
        "storyboarder",
        ("script", "outfit_plan"),
        (
            "Create a complete 6-beat vertical 9:16 storyboard matching EVERY section of the script below "
            "(Hook + all 5 rules/looks + CTA end card — never stop early). "
            "Use the exact same visual style described in the script (faceless AI character per OR-008, "
            "NO baked-in AI text banner per Option B). For each beat give: header_tag (<=4 words), "
            "caption_line (<=10 words), and visual description."
        ),
    ),
    (
        "caption",
        "caption_seo",
        ("script", "outfit_plan"),
        (
            "Write the final price-free Hinglish Instagram caption matching the script and ALL outfits below: "
            "Hook line (matching outfit count), numbered list, keyword block, exactly 5 hashtags, and single CTA "
            "'Follow and comment — LAYER'. Do NOT bake an 'AI concept visuals' banner into the caption "
            "(Owner Decision Option B: platform AI toggle is enabled at publish time via is_ai_generated=true)."
        ),
    ),
    (
        "critique",
        "analyst",
        ("competitor_scout", "experiment_designer", "hook_writer", "outfit_plan", "script", "storyboard", "caption"),
        (
            "Independently critique the full creative package below. Check: "
            "(1) research alignment & [UNKNOWN] honesty, (2) originality (not copying @wearing.diaries), "
            "(3) fashion practicality & script-to-visual alignment, (4) price-free compliance & CTA consistency, "
            "(5) any fabricated claims. Return a clear verdict: PASS or REVISE, followed by specific defect bullets."
        ),
    ),
)


def _run_one_turn(
    *,
    stage: str,
    agent_id: str,
    topic: str,
    upstream_agents: tuple[str, ...],
    task_template: str,
    prior_outputs: Mapping[str, str],
    env: Mapping[str, str],
    brain_factory: Callable[[str, Mapping[str, str]], Any] | None = None,
    max_tokens: int = 1200,
    temperature: float = 0.4,
) -> AgentTurn:
    # 1. Always retrieve live role-scoped competitor_intel via the authoritative tool dispatcher
    intel_res = agent_tools.run_tool(
        agent_id,
        "competitor_intel",
        {"topic": topic, "limit": 6},
        env=dict(env),
        stage_id=stage,
        task_id=agent_id,
    )
    intel_payload = intel_res.get("result") if intel_res.get("ok") else {}
    pattern_ids = [p["pattern_id"] for p in (intel_payload or {}).get("patterns", [])]

    # 2. Build agent's authentic system prompt + skill packs
    spec = get_agent(agent_id)
    try:
        system_prompt = with_skills(agent_id, spec.system_prompt(), env=dict(env))
    except Exception:  # noqa: BLE001
        system_prompt = spec.system_prompt()

    # 3. Assemble task + live research + real upstream agent outputs
    blocks = [task_template.format(topic=topic)]
    if intel_payload:
        compact_patterns = [
            f"- {p['pattern_id']} ({p['label']}): {p['pattern']} — {p['evidence'][:140]}"
            for p in intel_payload.get("patterns", [])[:6]
        ]
        blocks.append(
            "## LIVE COMPETITOR INTELLIGENCE (@wearing.diaries, views=UNKNOWN)\n"
            + "\n".join(compact_patterns)
            + f"\nAnti-copying rule: {intel_payload.get('anti_copying_rule', '')}"
        )
    for up in upstream_agents:
        if up in prior_outputs and prior_outputs[up]:
            blocks.append(f"## UPSTREAM OUTPUT FROM `{up}`\n{prior_outputs[up][:12000]}")

    user_prompt = "\n\n".join(blocks)
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]

    t0 = time.monotonic()
    try:
        brain = (
            brain_factory(agent_id, env)
            if brain_factory is not None
            else TextBrain.for_agent(agent_id, dict(env))
        )
        res: BrainResult = brain.chat(messages, max_tokens=max_tokens, temperature=temperature)
        out = (res.content or "").strip()
        latency = round(time.monotonic() - t0, 2)
    except (TextBrainError, Exception) as exc:  # noqa: BLE001
        return AgentTurn(
            agent_id=agent_id,
            role=spec.name,
            stage=stage,
            status="PROVIDER_ERROR",
            is_live_model=brain_factory is None,
            latency_s=round(time.monotonic() - t0, 2),
            inputs_from_agents=list(upstream_agents),
            intel_patterns_retrieved=pattern_ids,
            error=f"{type(exc).__name__}: {str(exc)[:300]}",
            timestamp=_utc_now(),
        )

    errs = validate_agent_output(agent_id, out)
    return AgentTurn(
        agent_id=agent_id,
        role=spec.name,
        stage=stage,
        status="OK" if not errs else "OK_WITH_WARNINGS",
        is_live_model=brain_factory is None,
        provider=str(res.provider or ""),
        model=str(res.model or ""),
        latency_s=latency,
        inputs_from_agents=list(upstream_agents),
        intel_patterns_retrieved=pattern_ids,
        output=out,
        validation_errors=errs,
        timestamp=_utc_now(),
    )


def run_intelligence_studio(
    *,
    topic: str,
    out_dir: str | Path,
    env: Mapping[str, str] | None = None,
    brain_factory: Callable[[str, Mapping[str, str]], Any] | None = None,
    stages: tuple[tuple[str, str, tuple[str, ...], str], ...] | None = None,
    max_tokens: int = 1200,
    max_revisions: int = 1,
) -> dict[str, Any]:
    """Execute the chained multi-agent reasoning workflow with bounded revision."""
    out_root = Path(out_dir)
    out_root.mkdir(parents=True, exist_ok=True)
    run_env = dict(env or {})
    run_env.setdefault("FITCHECK_RUN_DIR", str(out_root))
    run_env.setdefault("FITCHECK_INTEL_STORE", str(out_root / "creative_intel_loop.jsonl"))

    pipeline = stages or STUDIO_PIPELINE
    turns: list[AgentTurn] = []
    prior_outputs: dict[str, str] = {}
    stage_outputs: dict[str, str] = {}

    for stage_name, agent_id, upstream, template in pipeline:
        mapped_upstream = {
            u: (stage_outputs.get(u) or prior_outputs.get(u) or "")
            for u in upstream
        }
        turn = _run_one_turn(
            stage=stage_name,
            agent_id=agent_id,
            topic=topic,
            upstream_agents=upstream,
            task_template=template,
            prior_outputs=mapped_upstream,
            env=run_env,
            brain_factory=brain_factory,
            max_tokens=max_tokens,
        )
        turns.append(turn)
        if turn.output:
            prior_outputs[agent_id] = turn.output
            stage_outputs[stage_name] = turn.output
            stage_file = out_root / "agent_turns" / f"{stage_name}_{agent_id}.md"
            stage_file.parent.mkdir(parents=True, exist_ok=True)
            stage_file.write_text(
                f"<!-- agent={agent_id} stage={stage_name} provider={turn.provider} model={turn.model} "
                f"live={turn.is_live_model} upstream={','.join(upstream)} patterns={','.join(turn.intel_patterns_retrieved)} -->\n"
                + turn.output + "\n",
                encoding="utf-8",
            )

    def _parse_verdict(text: str) -> str:
        up = (text or "").upper()
        if "REVISE" in up:
            return "REVISE"
        if "PASS" in up:
            return "PASS"
        return "UNKNOWN"

    initial_verdict = _parse_verdict(stage_outputs.get("critique", ""))
    critique_verdict = initial_verdict
    revision_count = 0

    # Bounded revision cycle: at most `max_revisions` (default 1) when analyst returns REVISE
    while (
        critique_verdict == "REVISE"
        and revision_count < max(0, max_revisions)
        and stage_outputs.get("critique")
    ):
        revision_count += 1
        rev_turn = _run_one_turn(
            stage=f"revision_{revision_count}",
            agent_id="scriptwriter",
            topic=topic,
            upstream_agents=("critique", "script", "storyboard", "caption"),
            task_template=(
                "Revise the script, storyboard alignment, and caption notes to resolve EVERY defect "
                "listed in the analyst's REVISE critique below. Tag proposed outfits as [CONCEPT] "
                "(availability UNKNOWN), match hook count to outfit count, complete all 6 beats, and "
                "keep captions free of baked-in AI banners (Option B)."
            ),
            prior_outputs={
                "critique": stage_outputs.get("critique", ""),
                "script": stage_outputs.get("script", ""),
                "storyboard": stage_outputs.get("storyboard", ""),
                "caption": stage_outputs.get("caption", ""),
            },
            env=run_env,
            brain_factory=brain_factory,
            max_tokens=max_tokens,
        )
        turns.append(rev_turn)
        if not rev_turn.output:
            break
        stage_outputs[f"revision_{revision_count}"] = rev_turn.output
        recrit_turn = _run_one_turn(
            stage=f"critique_r{revision_count}",
            agent_id="analyst",
            topic=topic,
            upstream_agents=(f"revision_{revision_count}", "critique"),
            task_template=(
                "Re-evaluate the revised package below against your previous critique defects. "
                "Return PASS only if all defects are genuinely resolved; otherwise return REVISE."
            ),
            prior_outputs={
                f"revision_{revision_count}": rev_turn.output,
                "critique": stage_outputs.get("critique", ""),
            },
            env=run_env,
            brain_factory=brain_factory,
            max_tokens=max_tokens,
        )
        turns.append(recrit_turn)
        if recrit_turn.output:
            stage_outputs["critique"] = recrit_turn.output
            critique_verdict = _parse_verdict(recrit_turn.output)

    failed = [t.stage for t in turns if t.status == "PROVIDER_ERROR"]
    summary = {
        "topic": topic,
        "out_dir": str(out_root),
        "total_stages": len(pipeline),
        "completed_stages": sum(1 for t in turns if t.status != "PROVIDER_ERROR"),
        "failed_stages": failed,
        "live_model_stages": sum(1 for t in turns if t.is_live_model and t.status != "PROVIDER_ERROR"),
        "initial_critique_verdict": initial_verdict,
        "critique_verdict": critique_verdict,
        "revision_count": revision_count,
        "max_revisions": max(0, max_revisions),
        "complete": not failed,
        "turns": [asdict(t) for t in turns],
    }
    (out_root / "studio_run.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return summary
