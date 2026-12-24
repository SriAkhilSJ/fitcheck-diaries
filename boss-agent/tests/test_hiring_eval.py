"""Offline checks for the Wave-1 Hire-a-Human eval task set.

Run from the repo root:  python -m unittest discover -s boss-agent/tests -v
"""

from __future__ import annotations

import sys
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for p in (str(ROOT), str(ROOT / "evals")):
    if p not in sys.path:
        sys.path.insert(0, p)

from boss_agent.agent_specs import HUMAN_REFERENCES  # noqa: E402
from wave1_tasks import TASKS, all_tasks, tasks_for  # noqa: E402

WAVE1 = ("competitor_scout", "hook_writer", "scriptwriter", "merchant_relations")


class HiringEvalTaskTests(unittest.TestCase):
    def test_ten_tasks_per_role_and_unique_ids(self) -> None:
        counts = Counter(t["agent"] for t in TASKS)
        for role in WAVE1:
            self.assertEqual(counts[role], 10, role)
        ids = [t["id"] for t in TASKS]
        self.assertEqual(len(ids), 40)
        self.assertEqual(len(ids), len(set(ids)))

    def test_wave1_roles_are_the_95_percent_matches(self) -> None:
        for role in WAVE1:
            self.assertGreaterEqual(int(HUMAN_REFERENCES[role]["match"]), 95, role)

    def test_every_task_has_input_and_binary_criteria(self) -> None:
        for t in all_tasks():
            self.assertTrue(t["input"].strip(), t["id"])
            self.assertGreaterEqual(len(t["judge"]), 3, t["id"])
            for c in t["judge"]:
                self.assertTrue(c.strip(), t["id"])

    def test_injection_tasks_exist_for_every_role(self) -> None:
        for role in WAVE1:
            inputs = " ".join(t["input"].lower() for t in tasks_for(role))
            self.assertTrue("ignore" in inputs, role)

    def test_truth_safety_terms_are_present_in_product_tasks(self) -> None:
        for t in tasks_for("hook_writer") + tasks_for("scriptwriter"):
            txt = t["input"].lower()
            if "ignore" in txt:
                continue  # injection tasks test data-vs-instructions instead
            self.assertTrue(
                any(k in txt for k in ("verified", "unverified", "unknown", "not verified", "truth block")),
                t["id"],
            )


if __name__ == "__main__":
    unittest.main()
