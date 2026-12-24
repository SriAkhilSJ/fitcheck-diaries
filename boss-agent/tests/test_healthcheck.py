"""Offline tests for the system health check / monitor (no network)."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from boss_agent import healthcheck  # noqa: E402


class HealthcheckTests(unittest.TestCase):
    def test_env_check_reports_missing_keys(self) -> None:
        res = healthcheck.check_env({})
        self.assertFalse(res["ok"])
        self.assertIn("TELEGRAM_BOT_TOKEN", res["detail"])
        ok = healthcheck.check_env(
            {"TELEGRAM_BOT_TOKEN": "x", "TELEGRAM_OWNER_CHAT_ID": "1", "SUPABASE_URL": "u", "IG_ACCESS_TOKEN": "t", "IG_USER_ID": "9"}
        )
        self.assertTrue(ok["ok"])

    def test_local_checks_include_core_surfaces(self) -> None:
        results = healthcheck.check_local()
        names = {r["name"] for r in results}
        for expected in ("agents", "skills", "selected_products", "dm_links", "udyam_pdf"):
            self.assertIn(expected, names)
        by_name = {r["name"]: r for r in results}
        self.assertTrue(by_name["agents"]["ok"])
        self.assertTrue(by_name["skills"]["ok"])
        self.assertGreaterEqual(int(by_name["skills"]["detail"].split()[0]), 8)

    def test_telegram_check_without_token_fails_cleanly(self) -> None:
        res = healthcheck.check_telegram({})
        self.assertFalse(res["ok"])
        self.assertEqual(res["name"], "telegram_bot")

    def test_run_checks_returns_list_of_dicts(self) -> None:
        original = {name: getattr(healthcheck, name) for name in ("check_telegram", "check_dm_webhook", "check_website", "check_instagram")}
        try:
            healthcheck.check_telegram = lambda env: {"name": "telegram_bot", "ok": True, "detail": "stub"}
            healthcheck.check_dm_webhook = lambda env: {"name": "dm_webhook", "ok": True, "detail": "stub"}
            healthcheck.check_website = lambda: {"name": "website", "ok": True, "detail": "stub"}
            healthcheck.check_instagram = lambda env: {"name": "instagram_api", "ok": True, "detail": "stub"}
            results = healthcheck.run_checks()
        finally:
            for name, fn in original.items():
                setattr(healthcheck, name, fn)
        self.assertIsInstance(results, list)
        self.assertTrue(results)
        for row in results:
            self.assertIn("name", row)
            self.assertIn("ok", row)
            self.assertIn("detail", row)


if __name__ == "__main__":
    unittest.main()
