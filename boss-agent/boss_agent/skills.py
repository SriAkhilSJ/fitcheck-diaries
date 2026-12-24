"""Agent skill packs: load skills/<name>/SKILL.md into an agent's system prompt.

Content pod (Wave 1) skill registry:
  hook_writer, scriptwriter, storyboarder, outfit_planner, editor_copilot,
  caption_seo, ai_lookbook_producer.

Skills are markdown playbooks (procedure + checklists + templates). They are
injected in addition to agent_specs system prompt + course lessons. No secrets,
no invented facts — content skills enforce a price-free content brief; prices
live only in the private truth table used by DM/compliance/finance roles.
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"

AGENT_SKILLS: dict[str, list[str]] = {
    "hook_writer": ["content-quality-bar", "hook-formulas"],
    "scriptwriter": ["content-quality-bar", "lookbook-script-t11", "hook-formulas"],
    "storyboarder": ["content-quality-bar", "storyboard-shotlist", "ai-lookbook-visual-prompts"],
    "outfit_planner": ["content-quality-bar", "outfit-budget-rules", "ai-lookbook-visual-prompts"],
    "editor_copilot": ["content-quality-bar", "edl-checklist", "storyboard-shotlist"],
    "caption_seo": ["content-quality-bar", "caption-seo-pack", "hook-formulas"],
    "ai_lookbook_producer": ["content-quality-bar", "ai-lookbook-visual-prompts", "lookbook-script-t11"],
}


class SkillError(RuntimeError):
    """Raised when a mapped skill file is missing or empty."""


def skill_names(agent_id: str) -> list[str]:
    return list(AGENT_SKILLS.get(agent_id, []))


def skill_path(name: str) -> Path:
    return SKILLS_DIR / name / "SKILL.md"


def load_skill(name: str) -> str:
    path = skill_path(name)
    if not path.is_file():
        raise SkillError(f"skill file missing: {path}")
    text = path.read_text(encoding="utf-8").strip()
    if not text:
        raise SkillError(f"skill file empty: {path}")
    return text


def all_skills() -> list[str]:
    return sorted(p.parent.name for p in SKILLS_DIR.glob("*/SKILL.md"))


def skills_prompt(agent_id: str, *, names: list[str] | None = None) -> str:
    """Return the markdown block with all skill packs for an agent ('' if none)."""
    chosen = names if names is not None else skill_names(agent_id)
    if not chosen:
        return ""
    blocks: list[str] = []
    for name in chosen:
        text = load_skill(name)
        blocks.append(f"### SKILL: {name}\n{text}")
    header = "===== SKILL PACKS (apply step-by-step; follow every checklist) ====="
    return "\n\n" + header + "\n\n" + "\n\n".join(blocks) + "\n"


def with_skills(agent_id: str, system_prompt: str) -> str:
    """Append the agent's skill packs to its system prompt."""
    extra = skills_prompt(agent_id)
    if not extra:
        return system_prompt
    return system_prompt.rstrip() + "\n" + extra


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
    args = parser.parse_args(argv)
    if args.list or (not args.agent and not args.skill):
        for name in all_skills():
            users = [a for a, packs in AGENT_SKILLS.items() if name in packs]
            print(f"{name:28} {len(load_skill(name)):6} chars  used by: {', '.join(users)}")
        print("\nagents mapped:")
        for agent_id, packs in AGENT_SKILLS.items():
            print(f"  {agent_id:22} <- {', '.join(packs)}")
        return 0
    if args.skill:
        print(load_skill(args.skill))
        return 0
    print(with_skills(args.agent, "(system prompt placeholder)"))
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
