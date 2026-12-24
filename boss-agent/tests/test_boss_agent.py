"""Offline tests for the FitCheck boss agent.

Run from the repo root:  python -m unittest discover -s boss-agent/tests -v
"""

from __future__ import annotations

import csv
import json
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from boss_agent.cycle import (  # noqa: E402
    AGENT_READY,
    BLOCKED_APPROVAL,
    BLOCKED_CONNECTOR,
    DONE,
    EXCLUDED,
    RunContext,
    build_week_steps,
    execute,
)
from boss_agent.handlers import HANDLERS, _keyword, _load_calendar  # noqa: E402
from boss_agent.registry import Registry  # noqa: E402

RESEARCH = ROOT.parent / "compititor-research"


def run_week(week: int, approvals: set[str] | None = None) -> tuple[RunContext, tempfile.TemporaryDirectory]:
    tmp = tempfile.TemporaryDirectory()
    ctx = RunContext(
        run_dir=Path(tmp.name),
        research_dir=RESEARCH,
        registry=Registry.load(ROOT / "connectors.json"),
        approvals=approvals or set(),
        week=week,
    )
    execute(ctx, build_week_steps(week), HANDLERS)
    return ctx, tmp


class RegistryTests(unittest.TestCase):
    def test_google_flow_is_excluded(self) -> None:
        reg = Registry.load(ROOT / "connectors.json")
        self.assertEqual(reg.get("deepx_google_flow").status, "excluded")
        self.assertTrue(reg.get("deepx_google_flow").excluded)

    def test_instagram_publish_connected_but_insights_dm_not(self) -> None:
        reg = Registry.load(ROOT / "connectors.json")
        # Unified Login token verified live 2026-12-22 -> publishing connected (still gated by approval + public media URL)
        self.assertEqual(reg.get("instagram_publish").status, "available")
        self.assertEqual(reg.get("instagram_insights").status, "needs_auth")
        self.assertEqual(reg.get("instagram_dm").status, "needs_setup")

    def test_connector_file_matches_registry(self) -> None:
        data = json.loads((ROOT / "connectors.json").read_text(encoding="utf-8"))
        reg = Registry.load(ROOT / "connectors.json")
        ids = [c["id"] for c in data["connectors"]]
        self.assertEqual(ids, [c.id for c in reg.all()])
        self.assertEqual(len(ids), len(set(ids)))  # no duplicate ids
        for required in (
            "telegram_bot",
            "velona_llm",
            "cuelinks_affiliate",
            "earnly_manual",
            "google_sheets",
            "playwright_browser",
            "fast3_video",
            "instagram_publish",
            "deepx_google_flow",
        ):
            self.assertIn(required, ids)

    def test_whatsapp_and_capcut_are_excluded(self) -> None:
        reg = Registry.load(ROOT / "connectors.json")
        for cid in ("whatsapp_cloud", "capcut_editor", "earnkaro_unofficial_api"):
            self.assertTrue(reg.get(cid).excluded, cid)


class CalendarTests(unittest.TestCase):
    def setUp(self) -> None:
        self.cal = _load_calendar(RESEARCH / "07-30-day-content-calendar.md")

    def test_all_30_days_parse(self) -> None:
        self.assertEqual(sorted(self.cal), list(range(1, 31)))

    def test_pillar_mix(self) -> None:
        counts = Counter(d["pillar"] for d in self.cal.values())
        self.assertEqual(counts["Reach"], 8)
        self.assertEqual(counts["Trust"], 8)
        self.assertEqual(counts["Discovery"], 6)
        self.assertEqual(counts["Conversion"], 5)
        self.assertEqual(counts["Community"], 3)

    def test_keyword_rule(self) -> None:
        self.assertEqual(_keyword("Comment `COLLEGE`"), "COLLEGE")
        self.assertIsNone(_keyword("Comment `1` or `2` (debate only — **not** a DM keyword)"))
        self.assertIsNone(_keyword("Save this guide"))


class CycleTests(unittest.TestCase):
    def test_default_run_never_does_external_actions(self) -> None:
        ctx, tmp = run_week(1)
        self.addCleanup(tmp.cleanup)
        statuses = Counter(r.status for r in ctx.results)
        self.assertEqual(statuses[EXCLUDED], 0)
        self.assertEqual(statuses[AGENT_READY], 0)
        self.assertEqual(statuses[BLOCKED_APPROVAL], 28)
        self.assertEqual(statuses[BLOCKED_CONNECTOR], 7)
        publishes = [r for r in ctx.results if r.step.id.endswith("-publish")]
        measures = [r for r in ctx.results if r.step.id.endswith("-measure")]
        self.assertTrue(publishes and all(r.status == BLOCKED_APPROVAL for r in publishes))
        self.assertTrue(measures and all(r.status == BLOCKED_CONNECTOR for r in measures))
        self.assertTrue((Path(tmp.name) / "weekly_review.md").exists())
        for day in range(1, 8):
            card = (Path(tmp.name) / "days" / f"day-{day:02d}.md").read_text(encoding="utf-8")
            self.assertIn(f"# Day {day}", card)
            self.assertIn("## Hook drafts", card)
            self.assertIn("## Compliance QA", card)
            self.assertIn("DRAFT", card)

    def test_truth_approval_moves_browser_steps_to_agent_ready(self) -> None:
        ctx, tmp = run_week(1, {"product_truth"})
        self.addCleanup(tmp.cleanup)
        ready = [r for r in ctx.results if r.status == AGENT_READY]
        self.assertEqual(len(ready), 7)
        self.assertTrue(all(r.step.connector == "playwright_browser" for r in ready))
        # media + edit still wait on their own gates
        blocked = Counter(r.step.connector for r in ctx.results if r.status == BLOCKED_APPROVAL)
        self.assertEqual(blocked["media_image"], 7)
        self.assertEqual(blocked["hyperframes"], 7)

    def test_week_review_counts_match_ledger(self) -> None:
        ctx, tmp = run_week(1, {"product_truth"})
        self.addCleanup(tmp.cleanup)
        status = json.loads((Path(tmp.name) / "status.json").read_text(encoding="utf-8"))
        reported = Counter(r.status for r in ctx.results)
        self.assertEqual(status["counts"], dict(reported))  # week_review already counts itself

    def test_dm_only_for_keyword_days(self) -> None:
        ctx, tmp = run_week(1)
        self.addCleanup(tmp.cleanup)
        card1 = (Path(tmp.name) / "days" / "day-01.md").read_text(encoding="utf-8")
        card2 = (Path(tmp.name) / "days" / "day-02.md").read_text(encoding="utf-8")
        card4 = (Path(tmp.name) / "days" / "day-04.md").read_text(encoding="utf-8")
        self.assertIn("No comment-to-DM keyword", card1)
        self.assertIn("Keyword: **COLLEGE**", card2)
        self.assertIn("No comment-to-DM keyword", card4)  # debate CTA is not a DM keyword

    def test_caption_drafts_carry_disclosure_placeholder(self) -> None:
        ctx, tmp = run_week(1)
        self.addCleanup(tmp.cleanup)
        card = (Path(tmp.name) / "days" / "day-02.md").read_text(encoding="utf-8")
        self.assertIn("[DISCLOSURE", card)

    def test_evidence_file_has_no_fabricated_views(self) -> None:
        ctx, tmp = run_week(1)
        self.addCleanup(tmp.cleanup)
        ev = (Path(tmp.name) / "plan" / "week-1-format-evidence.md").read_text(encoding="utf-8")
        self.assertIn("visible likes: **76**", ev)
        self.assertIn("hidden likes: **24**", ev)
        self.assertIn("frame-watched: **10**", ev)


if __name__ == "__main__":
    unittest.main()
