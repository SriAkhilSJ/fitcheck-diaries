"""Agent skill packs: discover, validate and inject skills/<name>/SKILL.md into agent prompts.

All 19 FitCheck agents have at least one mapped skill (many-to-many).
Skills are markdown playbooks (procedure + decision rules + schema + checklist +
failure handling + compliance + examples + evaluation tasks). They are injected in
addition to agent_specs system prompts + course lessons. No secrets, no invented facts.

Runtime safety:
- Mapping is explicit per agent; an uncoupled request is rejected and logged.
- Unknown/invalid/missing/oversized skills fail closed with SkillError and are logged
  to state/skill_failures.log (or FITCHECK_SKILL_LOG); no silent fake success.
- Skills never grant tool permissions, approvals or publishing rights.
"""
from __future__ import annotations

import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
MAX_SKILL_CHARS = 6500
MAX_SKILL_PACK_CHARS = 23000
MAX_SYSTEM_PROMPT_CHARS = 32000
_SKILL_NAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,63}$")

# Many-to-many map: first skill is primary, following are supporting skills.
AGENT_SKILLS: dict[str, list[str]] = {
    "orchestrator": ["orchestration-routing", "experiment-performance-analysis", "compliance-gate-playbook"],
    "competitor_scout": ["evidence-backed-research"],
    "product_sourcer": ["product-affiliate-verification", "evidence-backed-research"],
    "customer_listener": ["evidence-backed-research", "community-management-playbook"],
    "hook_writer": ["content-quality-bar", "hook-formulas", "hinglish-copywriting"],
    "scriptwriter": ["content-quality-bar", "lookbook-script-t11", "hook-formulas", "hinglish-copywriting"],
    "storyboarder": ["content-quality-bar", "storyboard-shotlist", "ai-lookbook-visual-prompts", "visual-asset-provenance"],
    "outfit_planner": ["content-quality-bar", "outfit-budget-rules", "ai-lookbook-visual-prompts"],
    "editor_copilot": ["content-quality-bar", "edl-checklist", "storyboard-shotlist", "visual-asset-provenance"],
    "caption_seo": ["content-quality-bar", "caption-seo-pack", "hook-formulas", "hinglish-copywriting"],
    "ai_lookbook_producer": ["content-quality-bar", "ai-lookbook-visual-prompts", "lookbook-script-t11", "visual-asset-provenance"],
    "dm_concierge": ["dm-follow-gate-playbook", "product-affiliate-verification", "hinglish-copywriting", "compliance-gate-playbook"],
    "community_manager": ["community-management-playbook", "hinglish-copywriting", "dm-follow-gate-playbook", "compliance-gate-playbook"],
    "analyst": ["experiment-performance-analysis", "evidence-backed-research", "product-affiliate-verification"],
    "experiment_designer": ["experiment-performance-analysis", "evidence-backed-research"],
    "affiliate_ops": ["product-affiliate-verification", "financial-reconciliation", "compliance-gate-playbook"],
    "merchant_relations": ["product-affiliate-verification", "compliance-gate-playbook", "evidence-backed-research"],
    "finance_tax": ["financial-reconciliation", "product-affiliate-verification"],
    "compliance_checker": ["compliance-gate-playbook", "product-affiliate-verification", "dm-follow-gate-playbook", "visual-asset-provenance"],
}


class SkillError(RuntimeError):
    """Raised when a mapped skill file is missing, empty, oversized, invalid or unauthorized."""


def _log_skill_failure(agent_id: str, skill_name: str, error: str, env: dict[str, str] | None = None) -> None:
    """Record skill loading/authorization failures without credentials or prompt content."""
    values = env or {}
    raw_path = str(
        values.get("FITCHECK_SKILL_LOG")
        or os.environ.get("FITCHECK_SKILL_LOG")
        or (ROOT / "state" / "skill_failures.log")
    )
    row = {
        "ts": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "agent_id": str(agent_id),
        "skill": str(skill_name),
        "error": str(error)[:300],
    }
    try:
        path = Path(raw_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")
    except OSError:
        pass


def skill_names(agent_id: str) -> list[str]:
    """Return mapped skill names for a known agent; unknown agent fails closed."""
    if agent_id not in AGENT_SKILLS:
        raise SkillError(f"unknown agent: {agent_id}")
    return list(AGENT_SKILLS[agent_id])


def skill_path(name: str) -> Path:
    """Resolve a skill file inside SKILLS_DIR; reject path traversal/invalid names."""
    raw = (name or "").strip() if isinstance(name, str) else ""
    if not _SKILL_NAME_RE.fullmatch(raw):
        raise SkillError(f"invalid skill name: {name!r}")
    base = SKILLS_DIR.resolve()
    path = (base / raw / "SKILL.md").resolve()
    if base not in path.parents:
        raise SkillError(f"skill path escapes skills directory: {name!r}")
    return path


def load_skill(name: str, *, agent_id: str = "", env: dict[str, str] | None = None) -> str:
    """Load one skill's markdown; validate path, existence, non-empty and size."""
    try:
        path = skill_path(name)
        if not path.is_file():
            raise SkillError(f"skill file missing: {path}")
        text = path.read_text(encoding="utf-8").strip()
        if not text:
            raise SkillError(f"skill file empty: {path}")
        if len(text) > MAX_SKILL_CHARS:
            raise SkillError(f"skill too large ({len(text)} chars > {MAX_SKILL_CHARS}): {name}")
        return text
    except SkillError as exc:
        if agent_id:
            _log_skill_failure(agent_id, str(name), str(exc), env)
        raise


def all_skills() -> list[str]:
    return sorted(p.parent.name for p in SKILLS_DIR.glob("*/SKILL.md"))


def available_skills_summary() -> dict[str, list[str]]:
    """All mapped agent -> skills (for orchestrator capability discovery)."""
    return {agent: list(packs) for agent, packs in AGENT_SKILLS.items()}


def validate_registry() -> list[str]:
    """Return human-readable registry errors; empty list means complete and consistent."""
    errors: list[str] = []
    try:
        from .agent_specs import AGENTS  # lazy to avoid import cycles
    except Exception as exc:  # pragma: no cover
        return [f"cannot load agent roster: {exc}"]
    agent_ids = {a.id for a in AGENTS}
    if set(AGENT_SKILLS) != agent_ids:
        errors.append(
            "AGENT_SKILLS agents differ from roster: "
            f"missing={sorted(agent_ids - set(AGENT_SKILLS))}, extra={sorted(set(AGENT_SKILLS) - agent_ids)}"
        )
    files = set(all_skills())
    mapped: set[str] = set()
    for agent_id, packs in AGENT_SKILLS.items():
        if not packs:
            errors.append(f"agent has no mapped skills: {agent_id}")
        for name in packs:
            mapped.add(name)
            if name not in files:
                errors.append(f"mapped skill file missing: {agent_id} -> {name}")
            else:
                try:
                    load_skill(name)
                except SkillError as exc:
                    errors.append(f"invalid mapped skill: {agent_id} -> {name}: {exc}")
    for name in sorted(files - mapped):
        errors.append(f"orphan skill not mapped to any agent: {name}")
    return errors


def assert_registry_valid() -> None:
    errors = validate_registry()
    if errors:
        raise SkillError("skill registry invalid: " + "; ".join(errors))


def skills_prompt(agent_id: str, *, names: list[str] | None = None, env: dict[str, str] | None = None) -> str:
    """Return the markdown block with all authorized skill packs for an agent.

    `names` is an optional subset/order override, but it may only select skills
    explicitly mapped to that agent; unauthorized requests fail closed and log.
    """
    if agent_id not in AGENT_SKILLS:
        msg = f"unknown agent: {agent_id}"
        _log_skill_failure(agent_id, "*", msg, env)
        raise SkillError(msg)
    mapped = AGENT_SKILLS[agent_id]
    if names is None:
        chosen = list(mapped)
    else:
        chosen = []
        for name in names:
            if name not in mapped:
                msg = f"skill '{name}' is not authorized for agent '{agent_id}'"
                _log_skill_failure(agent_id, str(name), msg, env)
                raise SkillError(msg)
            if name not in chosen:
                chosen.append(name)
    if not chosen:
        return ""
    blocks: list[str] = []
    total_chars = 0
    for name in chosen:
        text = load_skill(name, agent_id=agent_id, env=env)
        total_chars += len(text)
        if total_chars > MAX_SKILL_PACK_CHARS:
            msg = f"skill pack for '{agent_id}' exceeds context budget ({total_chars} > {MAX_SKILL_PACK_CHARS} chars)"
            _log_skill_failure(agent_id, name, msg, env)
            raise SkillError(msg)
        blocks.append(f"### SKILL: {name}\n{text}")
    header = "===== SKILL PACKS (apply step-by-step; follow every checklist; skills never grant extra tools or approvals) ====="
    return "\n\n" + header + "\n\n" + "\n\n".join(blocks) + "\n"


def with_skills(agent_id: str, system_prompt: str, *, env: dict[str, str] | None = None) -> str:
    """Append the agent's authorized skill packs to its system prompt."""
    extra = skills_prompt(agent_id, env=env)
    if not extra:
        return system_prompt
    combined = system_prompt.rstrip() + "\n" + extra
    if len(combined) > MAX_SYSTEM_PROMPT_CHARS:
        msg = f"skill-augmented system prompt for '{agent_id}' exceeds context budget ({len(combined)} > {MAX_SYSTEM_PROMPT_CHARS} chars)"
        _log_skill_failure(agent_id, "*", msg, env)
        raise SkillError(msg)
    return combined


def _utf8_stdio() -> None:
    import sys

    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def main(argv: list[str] | None = None) -> int:  # pragma: no cover - small CLI helper
    import argparse

    _utf8_stdio()
    parser = argparse.ArgumentParser(description="List or show FitCheck agent skill packs")
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--agent", default="", help="print injected skill prompt for one agent")
    parser.add_argument("--skill", default="", help="print one skill pack")
    parser.add_argument("--validate", action="store_true", help="validate the skill registry")
    args = parser.parse_args(argv)
    try:
        if args.validate:
            errors = validate_registry()
            if errors:
                for error in errors:
                    print("ERROR:", error)
                return 1
            print(f"OK: {len(AGENT_SKILLS)} agents, {len(all_skills())} skills, all mapped and loaded")
            return 0
        if args.list or (not args.agent and not args.skill):
            for name in all_skills():
                users = [a for a, packs in AGENT_SKILLS.items() if name in packs]
                print(f"{name:32} {len(load_skill(name)):6} chars  used by: {', '.join(users)}")
            print("\nagents mapped:")
            for agent_id, packs in AGENT_SKILLS.items():
                print(f"  {agent_id:22} <- {', '.join(packs)}")
            return 0
        if args.skill:
            print(load_skill(args.skill))
            return 0
        print(with_skills(args.agent, "(system prompt placeholder)"))
        return 0
    except SkillError as exc:
        print(f"Skill error: {exc}")
        return 2


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
