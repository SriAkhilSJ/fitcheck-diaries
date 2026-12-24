from pathlib import Path
import sys

OUT = Path(__file__).resolve().parents[1]


def body(rel: str) -> str:
    t = (OUT / rel).read_text(encoding="utf-8")
    return "\n".join(l for l in t.splitlines() if not l.startswith("<!--")).strip()


research = body("agent_outputs/02_competitor_scout_research.md")
# Remove model preamble before the report heading.
idx = research.find("# FitCheck Reel Format Evidence Brief")
if idx > 0:
    research = research[idx:]
# Correct the reel-to-keyword mapping in the C03 evidence row.
research = research.replace(
    "Dgznha8R9YS PANTS 28.35%, DhRdPAnT896 SHAMPOO 23.87%, DhP7zZNRBG_ JACKET 14.79%, DhSLaBjxbuf PATCH 12.59%, DhC6yqxBxLo LAYER 5.09%, DhC6yqxBxLo LINK 4.64%",
    "Dgznha8R9YS PANTS 28.35%, DhRdPAnT896 SHAMPOO 23.87%, DhP7zZNRBG_ JACKET 14.79%, DhSLaBjxbuf LAYER 5.09%, DhUCCkDhMT7 PATCH 12.59%, DhC6yqxBxLo LINK 4.64%",
)
# If the agent's phrasing differed slightly, fix the other known variant.
research = research.replace(
    "DhSLaBjxbuf PATCH 12.59%, DhC6yqxBxLo LAYER 5.09%",
    "DhSLaBjxbuf LAYER 5.09%, DhUCCkDhMT7 PATCH 12.59%",
)
# Normalize to the verified exact mapping if still not present.
if "DhUCCkDhMT7 PATCH 12.59%" not in research:
    import re
    research = re.sub(
        r"\| C03 \|[^\n]*",
        "| C03 | Six keyword-CTA Reels occupy the top comment/like ratios: Dgznha8R9YS PANTS 28.35%, DhRdPAnT896 SHAMPOO 23.87%, DhP7zZNRBG_ JACKET 14.79%, DhSLaBjxbuf LAYER 5.09%, DhUCCkDhMT7 PATCH 12.59%, DhC6yqxBxLo LINK 4.64%. | [VERIFIED] | Preserved Phase 1/2 ratio table | 6/18 Reels | 2026-12-24 | Association only. Comments and likes are not reach or sales; topic and absolute counts confound ratios. |",
        research,
    )

audience = body("agent_outputs/audience_insight_pretty.md")
out = research.rstrip() + "\n\n---\n\n## Appendix — Customer Listener audience memo (supporting analysis)\n\n" + audience.strip() + "\n"
(OUT / "research_report.md").write_text(out, encoding="utf-8")
print("wrote research_report.md", len(out), "chars")
