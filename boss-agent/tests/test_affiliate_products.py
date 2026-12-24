"""Tests for Affiliate Ops product selection, canary learning, and bot commands."""

from __future__ import annotations

import json
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from boss_agent import affiliate_ops, products  # noqa: E402
from boss_agent.telegram import TelegramBossBot  # noqa: E402


class FakeAPI:
    def __init__(self) -> None:
        self.sent: list[tuple] = []

    def send_message(self, chat_id, text, reply_markup=None):
        self.sent.append((chat_id, text, reply_markup))
        return {"message_id": len(self.sent)}

    def get_me(self):
        return {"username": "test_bot", "id": 1}


class ProductsBase(unittest.TestCase):
    def setUp(self) -> None:
        self._orig = products.PRODUCTS_DIR
        self.tmp = tempfile.TemporaryDirectory()
        products.PRODUCTS_DIR = Path(self.tmp.name)
        self.addCleanup(self.tmp.cleanup)
        self.addCleanup(setattr, products, "PRODUCTS_DIR", self._orig)

    def _write_image(self, sku_id: str, name: str = "front.jpg", size: int = 900) -> Path:
        folder = products.PRODUCTS_DIR / sku_id
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / name
        path.write_bytes(b"x" * size)
        return path


class ProductsTests(ProductsBase):
    def test_catalog_has_four_verified_products(self) -> None:
        self.assertEqual(len(products.CATALOG), 4)
        self.assertEqual(products.selected_ids(), [])

    def test_save_selected_filters_unknown_and_dedupes(self) -> None:
        out = products.save_selected(["levis_white_tee", "bogus", "levis_white_tee", "beyoung_black_jeans"])
        self.assertEqual(out, ["levis_white_tee", "beyoung_black_jeans"])
        self.assertEqual(products.selected_ids(), out)

    def test_images_for_lists_real_images_only(self) -> None:
        self._write_image("levis_white_tee", "front.jpg", 900)
        self._write_image("levis_white_tee", "tiny.png", 10)
        imgs = products.images_for("levis_white_tee")
        self.assertEqual(len(imgs), 1)
        self.assertTrue(imgs[0].replace("\\", "/").endswith("levis_white_tee/front.jpg"))

    def test_content_brief_empty_selection_mentions_no_products(self) -> None:
        brief = products.content_brief_block()
        self.assertIn("none selected yet", brief)
        self.assertNotIn("Rs ", brief)

    def test_content_brief_has_cloth_and_images_but_no_price(self) -> None:
        products.save_selected(["levis_white_tee", "beyoung_white_polo"])
        self._write_image("levis_white_tee", "front.jpg")
        brief = products.content_brief_block()
        self.assertIn("Levi's", brief)
        self.assertIn("soft pure cotton", brief)
        self.assertIn("front.jpg", brief)
        self.assertIn("poly pique", brief)
        for bad in ("421", "599", "Rs ", "MRP", "discount"):
            self.assertNotIn(bad, brief)


class AffiliateOpsTests(ProductsBase):
    def test_shortlist_excludes_selected_and_includes_owner_price(self) -> None:
        products.save_selected(["levis_white_tee"])
        rows = affiliate_ops.shortlist()
        ids = [r["id"] for r in rows]
        self.assertNotIn("levis_white_tee", ids)
        self.assertIn("beyoung_white_polo", ids)
        polo = next(r for r in rows if r["id"] == "beyoung_white_polo")
        self.assertEqual(polo["price"], 599)  # owner sees private price

    def test_shortlist_text_has_ids_and_commands(self) -> None:
        text = affiliate_ops.shortlist_text()
        self.assertIn("levis_white_tee", text)
        self.assertIn("/pick <id>", text)
        self.assertIn("/autonomy", text)

    def test_owner_pick_selects_and_logs_learning(self) -> None:
        res = affiliate_ops.owner_decision("beyoung_white_polo", "pick")
        self.assertEqual(res["decision"], "pick")
        self.assertIn("beyoung_white_polo", products.selected_ids())
        self.assertIn("Selected", res["message"])
        self.assertEqual(res["stats"]["picks"], 1)
        self.assertEqual(res["stats"]["by_category"], {"polo": 1})
        self.assertTrue((products.PRODUCTS_DIR / "preferences.json").is_file())
        self.assertTrue((products.PRODUCTS_DIR / "decisions.jsonl").is_file())

    def test_owner_skip_removes_selected(self) -> None:
        affiliate_ops.owner_decision("beyoung_black_jeans", "pick")
        self.assertIn("beyoung_black_jeans", products.selected_ids())
        affiliate_ops.owner_decision("beyoung_black_jeans", "skip")
        self.assertNotIn("beyoung_black_jeans", products.selected_ids())

    def test_unknown_product_raises(self) -> None:
        with self.assertRaises(affiliate_ops.AffiliateOpsError):
            affiliate_ops.owner_decision("nope", "pick")
        with self.assertRaises(affiliate_ops.AffiliateOpsError):
            affiliate_ops.owner_decision("levis_white_tee", "maybe")

    def test_canary_levels_rise_with_picks(self) -> None:
        self.assertEqual(affiliate_ops.autonomy_status()["level"], 1)
        for _ in range(5):
            affiliate_ops.owner_decision("levis_white_tee", "pick")
        self.assertEqual(affiliate_ops.autonomy_status()["level"], 2)
        for _ in range(10):
            affiliate_ops.owner_decision("levis_white_tee", "pick")
        self.assertEqual(affiliate_ops.autonomy_status()["level"], 3)
        self.assertIn("Level 3", affiliate_ops.autonomy_text())

    def test_low_pick_rate_keeps_level_low(self) -> None:
        for _ in range(5):
            affiliate_ops.owner_decision("levis_white_tee", "skip")
        self.assertEqual(affiliate_ops.autonomy_status()["level"], 1)

    def test_preferences_file_records_categories_and_merchants(self) -> None:
        affiliate_ops.owner_decision("beyoung_black_jeans", "pick")
        pref = json.loads((products.PRODUCTS_DIR / "preferences.json").read_text(encoding="utf-8"))
        self.assertEqual(pref["by_category"].get("jeans"), 1)
        self.assertTrue(pref["by_merchant"])
        self.assertEqual(pref["autonomy_level"], 1)


class TelegramProductCommandTests(ProductsBase):
    def setUp(self) -> None:
        super().setUp()
        self.sync_patch = mock.patch("boss_agent.dm_cloud.sync_messages", return_value=True)
        self.sync_patch.start()
        self.addCleanup(self.sync_patch.stop)
        self.env_path = Path(self.tmp.name) / ".env"
        self.env_path.write_text("TELEGRAM_BOT_TOKEN=test\nTELEGRAM_OWNER_CHAT_ID=555\n", encoding="utf-8")
        self.state_path = Path(self.tmp.name) / "telegram_state.json"
        self.api = FakeAPI()

    def _bot(self, reel_runner=None):
        return TelegramBossBot(
            self.api,
            env_path=self.env_path,
            state_path=self.state_path,
            runner=lambda *a, **k: {},
            reel_runner=reel_runner,
            clock=lambda: 1_000_000.0,
        )

    def _msg(self, bot, text):
        bot.handle_update({"update_id": 1, "message": {"chat": {"id": 555}, "text": text}})

    def test_products_command_lists_shortlist(self) -> None:
        bot = self._bot()
        self._msg(bot, "/products")
        self.assertIn("product shortlist", self.api.sent[-1][1])
        self.assertIn("beyoung_white_polo", self.api.sent[-1][1])

    def test_pick_and_skip_commands(self) -> None:
        bot = self._bot()
        self._msg(bot, "/pick beyoung_white_polo")
        self.assertIn("Selected", self.api.sent[-1][1])
        self.assertIn("beyoung_white_polo", products.selected_ids())
        self._msg(bot, "/skip beyoung_white_polo")
        self.assertIn("Skipped", self.api.sent[-1][1])
        self.assertNotIn("beyoung_white_polo", products.selected_ids())

    def test_pick_without_arg_and_bad_id(self) -> None:
        bot = self._bot()
        self._msg(bot, "/pick")
        self.assertIn("Usage", self.api.sent[-1][1])
        self._msg(bot, "/pick nonsense")
        self.assertIn("Affiliate Ops:", self.api.sent[-1][1])

    def test_autonomy_command(self) -> None:
        bot = self._bot()
        self._msg(bot, "/autonomy")
        self.assertIn("Product-selection autonomy", self.api.sent[-1][1])
        self.assertIn("Level 1", self.api.sent[-1][1])

    def test_reel_command_runs_runner_in_thread_and_reports(self) -> None:
        bot = self._bot(reel_runner=lambda: "DRAFT-READY-123")
        self._msg(bot, "/reel winter")
        self.assertIn("Running the content team", self.api.sent[0][1])
        deadline = time.time() + 3
        while time.time() < deadline and not any("DRAFT-READY-123" in s[1] for s in self.api.sent):
            time.sleep(0.05)
        self.assertTrue(any("DRAFT-READY-123" in s[1] for s in self.api.sent))

    def test_reel_command_reports_failure(self) -> None:
        def boom():
            raise RuntimeError("copilot exploded")

        bot = self._bot(reel_runner=boom)
        self._msg(bot, "/reel")
        deadline = time.time() + 3
        while time.time() < deadline and not any("Reel draft failed" in s[1] for s in self.api.sent):
            time.sleep(0.05)
        self.assertTrue(any("Reel draft failed" in s[1] for s in self.api.sent))


class DmFlowTests(ProductsBase):
    def test_save_link_validation_and_selected_links(self) -> None:
        from boss_agent import dm_flow

        with self.assertRaises(ValueError):
            dm_flow.save_link("nope", "https://x.test/a")
        with self.assertRaises(ValueError):
            dm_flow.save_link("levis_white_tee", "ftp://x.test/a")
        dm_flow.save_link("levis_white_tee", "https://earnly.in/x", source="Earnly")
        products.save_selected(["levis_white_tee"])
        links = dm_flow.selected_links()
        self.assertEqual(links[0]["url"], "https://earnly.in/x")
        msg = dm_flow.links_message()
        self.assertIn("https://earnly.in/x", msg)
        self.assertIn("Disclosure: Affiliate links", msg)
        self.assertNotIn("421", msg)

    def test_links_message_without_links(self) -> None:
        from boss_agent import dm_flow

        text = dm_flow.links_message()
        self.assertIn("ready nahi", text)

    def test_dm_pack_has_follow_gate_copy(self) -> None:
        from boss_agent import dm_flow

        pack = dm_flow.dm_pack_text()
        self.assertIn("DONE", pack)
        self.assertIn("Reply STOP", pack)
        self.assertIn("follow", pack.lower())
        self.assertEqual(dm_flow.cloud_messages()["follow_prompt"], dm_flow.FOLLOW_PROMPT)
        cloud = dm_flow.cloud_messages()
        self.assertIn("follow_prompt", cloud)
        self.assertIsInstance(cloud["links"], list)


class TelegramDmCommandTests(ProductsBase):
    def setUp(self) -> None:
        super().setUp()
        self.sync_patch = mock.patch("boss_agent.dm_cloud.sync_messages", return_value=True)
        self.sync_patch.start()
        self.addCleanup(self.sync_patch.stop)
        self.env_path = Path(self.tmp.name) / ".env"
        self.env_path.write_text("TELEGRAM_BOT_TOKEN=test\nTELEGRAM_OWNER_CHAT_ID=555\n", encoding="utf-8")
        self.state_path = Path(self.tmp.name) / "telegram_state.json"
        self.api = FakeAPI()
        self.bot = TelegramBossBot(
            self.api, env_path=self.env_path, state_path=self.state_path, runner=lambda *a, **k: {}, clock=lambda: 1_000_000.0
        )

    def _msg(self, text):
        self.bot.handle_update({"update_id": 1, "message": {"chat": {"id": 555}, "text": text}})

    def test_link_command_saves_and_links_lists(self) -> None:
        self._msg("/link levis_white_tee https://earnly.in/x")
        self.assertIn("Link saved", self.api.sent[-1][1])
        self._msg("/links")
        self.assertIn("https://earnly.in/x", self.api.sent[-1][1])
        self.assertIn("not selected", self.api.sent[-1][1])

    def test_link_command_usage_and_error(self) -> None:
        self._msg("/link")
        self.assertIn("Usage", self.api.sent[-1][1])
        self._msg("/link nope https://x.test")
        self.assertIn("Link not saved", self.api.sent[-1][1])

    def test_dm_pack_command(self) -> None:
        self._msg("/dm_pack")
        self.assertIn("DM pack", self.api.sent[-1][1])
        self.assertIn("DONE", self.api.sent[-1][1])


if __name__ == "__main__":
    unittest.main()
