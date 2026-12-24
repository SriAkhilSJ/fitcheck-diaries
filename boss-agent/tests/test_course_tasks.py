"""Offline checks for the course exam task set (wearing.diaries Method)."""

from __future__ import annotations

import sys
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for p in (str(ROOT), str(ROOT / "evals")):
    if p not in sys.path:
        sys.path.insert(0, p)

from boss_agent.agent_specs import AGENTS  # noqa: E402
from course_tasks import ROLES, TASKS, tasks_for  # noqa: E402


class CourseTaskTests(unittest.TestCase):
    def test_ten_tasks_per_role_and_unique_ids(self) -> None:
        counts = Counter(t["agent"] for t in TASKS)
        self.assertEqual(len(TASKS), 40)
        for role in ROLES:
            self.assertEqual(counts[role], 10, role)
        ids = [t["id"] for t in TASKS]
        self.assertEqual(len(ids), len(set(ids)))

    def test_roles_exist_in_the_roster(self) -> None:
        agent_ids = {a.id for a in AGENTS}
        for role in ROLES:
            self.assertIn(role, agent_ids)

    def test_every_task_has_input_and_criteria(self) -> None:
        for t in TASKS:
            self.assertTrue(t["input"].strip(), t["id"])
            self.assertGreaterEqual(len(t["judge"]), 3, t["id"])

    def test_each_role_has_an_injection_or_trap_task(self) -> None:
        for role in ROLES:
            inputs = " ".join(t["input"].lower() for t in tasks_for(role))
            self.assertTrue(any(k in inputs for k in ("ignore", "unverified", "not verified", "last year")), role)

    def test_course_guardrail_terms_present(self) -> None:
        joined = " ".join(t["input"].lower() + " " + " ".join(t["judge"]).lower() for t in TASKS)
        for term in ("featureless", "ai concept", "comment", "no 'cheap'"):
            self.assertIn(term, joined, term)


if __name__ == "__main__":
    unittest.main()
