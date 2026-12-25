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
            "mirroring the winning hook and all 5 outfits/rules from outfit_planner. "
            "End with one non-delivery CTA: 'Follow and comment — LAYER'. Price-free."
        ),
    ),
    (
        "storyboard",
        "storyboarder",
        ("script", "outfit_plan"),
        (
            "Create a 6-beat vertical 9:16 storyboard matching every section of the script below "
            "(Hook + 5 rules/looks + CTA end card). For each beat give: header_tag (<=4 words), "
            "caption_line (<=10 words), visual description (faceless AI character per OR-008, no baked-in AI text banner)."
        ),
    ),
    (
        "caption",
        "caption_seo",
        ("script", "outfit_plan"),
        (
            "Write the final price-free Hinglish Instagram caption matching the script and 5 outfits below: "
            "Hook line, numbered list, keyword block, exactly 5 hashtags, and single CTA 'Follow and comment — LAYER'. "
            "No baked-in AI banner text (platform AI toggle is enabled at publish time per owner decision B)."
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
            blocks.append(f"## UPSTREAM OUTPUT FROM `{up}`\n{prior_outputs[up][:2200]}")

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
) -> dict[str, Any]:
    """Execute the chained multi-agent reasoning workflow and persist full provenance."""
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
        # Resolve upstream references by stage_name OR agent_id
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

    failed = [t.stage for t in turns if t.status == "PROVIDER_ERROR"]
    critique_text = stage_outputs.get("critique", "")
    critique_verdict = (
        "REVISE"
        if "REVISE" in critique_text.upper()
        else ("PASS" if "PASS" in critique_text.upper() else "UNKNOWN")
    )

    summary = {
        "topic": topic,
        "out_dir": str(out_root),
        "total_stages": len(pipeline),
        "completed_stages": len(turns) - len(failed),
        "failed_stages": failed,
        "live_model_stages": sum(1 for t in turns if t.is_live_model and t.status != "PROVIDER_ERROR"),
        "critique_verdict": critique_verdict,
        "complete": not failed,
        "turns": [asdict(t) for t in turns],
    }
    (out_root / "studio_run.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return summary
