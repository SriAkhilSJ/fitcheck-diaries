"""Offline tests for the owner-gated Reel publisher and Telegram /publish command."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from boss_agent import publisher  # noqa: E402
from boss_agent.telegram import TelegramBossBot  # noqa: E402


GOOD_CAPTION = (
    "Ek white tee, 5 winter looks. AI concept visuals. "
    "Affiliate links may earn a commission. #ad"
)


class PublisherValidationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "reel.mp4").write_bytes(b"\x00" * 20_000)

    def _load(self, **overrides):
        data = {
            "video": "reel.mp4",
            "caption": GOOD_CAPTION,
            "compliance": "PASS",
            "ai_generated": True,
        }
        data.update(overrides)
        manifest = self.root / "release.json"
        manifest.write_text(json.dumps(data), encoding="utf-8")
        return publisher.load_release(manifest, root=self.root)

    def test_valid_release_passes(self) -> None:
        rel = self._load()
        self.assertEqual(publisher.validate_release(rel, root=self.root), [])

    def test_compliance_must_be_pass(self) -> None:
        rel = self._load(compliance="BLOCK")
        errors = publisher.validate_release(rel, root=self.root)
        self.assertTrue(any("compliance" in e for e in errors))

    def test_price_in_caption_blocks(self) -> None:
        rel = self._load(caption=GOOD_CAPTION + " Only Rs 499 today")
        errors = publisher.validate_release(rel, root=self.root)
        self.assertTrue(any("price" in e for e in errors))

    def test_ai_label_required(self) -> None:
        rel = self._load(caption="Ek white tee, 5 looks. Affiliate links may earn a commission. #ad")
        errors = publisher.validate_release(rel, root=self.root)
        self.assertTrue(any("AI concept" in e for e in errors))

    def test_link_in_caption_blocked(self) -> None:
        rel = self._load(caption=GOOD_CAPTION + " https://example.com")
        errors = publisher.validate_release(rel, root=self.root)
        self.assertTrue(any("links" in e for e in errors))

    def test_path_escape_blocked(self) -> None:
        with self.assertRaises(publisher.PublishError):
            self._load(video="../outside.mp4")

    def test_dry_run_touches_no_network(self) -> None:
        rel = self._load()
        with mock.patch.object(publisher.SupabaseStorage, "from_env", side_effect=AssertionError("network called")):
            res = publisher.publish_release(rel, dry_run=True, root=self.root)
        self.assertTrue(res["dry_run"])
        self.assertEqual(res["caption_chars"], len(GOOD_CAPTION))

    def test_publish_calls_upload_container_and_publish(self) -> None:
        import hashlib
        from boss_agent.action_policy import issue_owner_approval

        rel = self._load()
        env = {"FITCHECK_OWNER_APPROVAL_SECRET": "test-owner-secret"}
        video_path = Path(rel["video_path"])
        target = f"{video_path.name}:{hashlib.sha256(video_path.read_bytes()).hexdigest()}"
        tok = issue_owner_approval("publish", target, env=env)
        fake_storage = mock.Mock()
        fake_storage.upload.return_value = {"public_url": "https://cdn.example/reel.mp4"}
        fake_client = mock.Mock()
        fake_client.create_reel_container.return_value = "cid1"
        fake_client.wait_and_publish.return_value = "mid1"
        fake_client.media_info.return_value = {"permalink": "https://www.instagram.com/reel/abc/"}
        with mock.patch.object(publisher.SupabaseStorage, "from_env", return_value=fake_storage), mock.patch.object(
            publisher.InstagramClient, "from_env", return_value=fake_client
        ):
            res = publisher.publish_release(rel, root=self.root, env=env, approval_token=tok)
        self.assertEqual(res["media_id"], "mid1")
        self.assertEqual(res["permalink"], "https://www.instagram.com/reel/abc/")
        fake_storage.upload.assert_called_once()
        args, kwargs = fake_client.create_reel_container.call_args
        self.assertEqual(args[0], "https://cdn.example/reel.mp4")
        self.assertTrue(kwargs["is_ai_generated"])
        fake_client.wait_and_publish.assert_called_once()


class _Api:
    def __init__(self) -> None:
        self.sent: list[tuple[int, str]] = []

    def send_message(self, chat_id: int, text: str, reply_markup=None):  # noqa: ANN001
        self.sent.append((chat_id, text))
        return {"message_id": len(self.sent)}


class PublishCommandTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        tmp = Path(self.tmp.name)
        self.env_path = tmp / ".env"
        self.env_path.write_text("TELEGRAM_BOT_TOKEN=x\nTELEGRAM_OWNER_CHAT_ID=555\n", encoding="utf-8")
        self.api = _Api()
        self.bot = TelegramBossBot(
            self.api,
            env_path=self.env_path,
            state_path=tmp / "state.json",
            runner=lambda *a, **k: {},
            clock=lambda: 1_000_000.0,
        )

    def test_publish_blocked_without_external_publish_gate(self) -> None:
        fake_rel = {"video_path": "x.mp4", "caption": GOOD_CAPTION, "compliance": "PASS"}
        with mock.patch.object(publisher, "load_release", return_value=fake_rel), mock.patch.object(
            publisher, "publish_release", side_effect=AssertionError("must not publish")
        ):
            self.bot._cmd_publish(555, "")
        self.assertIn("external_publish gate not approved", self.api.sent[-1][1])

    def test_dry_run_works_and_does_not_publish(self) -> None:
        fake_rel = {"video_path": "x.mp4", "caption": GOOD_CAPTION, "compliance": "PASS"}
        with mock.patch.object(publisher, "load_release", return_value=fake_rel), mock.patch.object(
            publisher,
            "publish_release",
            return_value={"dry_run": True, "video_path": "x.mp4", "bytes": 20000, "caption_chars": len(GOOD_CAPTION), "caption_preview": GOOD_CAPTION[:160]},
        ) as dry:
            self.bot._cmd_publish(555, "dry")
        self.assertTrue(dry.call_args.kwargs["dry_run"])
        self.assertIn("Publish dry-run OK", self.api.sent[-1][1])


if __name__ == "__main__":
    unittest.main()
