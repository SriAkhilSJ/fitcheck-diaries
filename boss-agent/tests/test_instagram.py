"""Offline tests for the Instagram Graph API client (no network)."""

from __future__ import annotations

import json
import sys
import unittest
import urllib.parse
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from boss_agent.instagram import InstagramClient, InstagramError  # noqa: E402


class FakeResponse:
    def __init__(self, body: bytes):
        self._body = body

    def read(self) -> bytes:
        return self._body

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


def jresp(payload: dict) -> FakeResponse:
    return FakeResponse(json.dumps(payload).encode("utf-8"))


class InstagramClientTests(unittest.TestCase):
    def setUp(self) -> None:
        self.client = InstagramClient(
            access_token="tok_test", ig_user_id="17841423960060266",
            app_id="1483601343265705", app_secret="secret_x",
        )

    def test_missing_token_raises(self) -> None:
        with self.assertRaises(InstagramError):
            InstagramClient(access_token="")

    def test_me_and_assigned_accounts(self) -> None:
        with mock.patch("boss_agent.instagram.urllib.request.urlopen", return_value=jresp({"client_business_id": "1909593973014609", "id": "1221"})) as uo:
            out = self.client.me()
        self.assertEqual(out["client_business_id"], "1909593973014609")
        req = uo.call_args[0][0]
        self.assertEqual(req.full_url, "https://graph.facebook.com/v27.0/me?fields=client_business_id%2Cid")
        self.assertEqual(req.get_header("Authorization"), "Bearer tok_test")

        with mock.patch("boss_agent.instagram.urllib.request.urlopen", return_value=jresp({"data": [{"id": "17841423960060266", "username": "fitcheck_.diaries"}]})):
            rows = self.client.assigned_accounts()
        self.assertEqual(rows[0]["username"], "fitcheck_.diaries")

    def test_account_uses_ig_user_id(self) -> None:
        with mock.patch("boss_agent.instagram.urllib.request.urlopen", return_value=jresp({"username": "fitcheck_.diaries", "followers_count": 0})) as uo:
            out = self.client.account()
        self.assertEqual(out["followers_count"], 0)
        req = uo.call_args[0][0]
        self.assertIn("17841423960060266?fields=", req.full_url)

    def test_publishing_limit(self) -> None:
        payload = {"data": [{"quota_usage": 0, "config": {"quota_total": 100, "quota_duration": 86400}}]}
        with mock.patch("boss_agent.instagram.urllib.request.urlopen", return_value=jresp(payload)):
            q = self.client.publishing_limit()
        self.assertEqual(q["config"]["quota_total"], 100)

    def test_create_reel_container_payload_includes_ai_label(self) -> None:
        with mock.patch("boss_agent.instagram.urllib.request.urlopen", return_value=jresp({"id": "c_1"})) as uo:
            cid = self.client.create_reel_container("https://cdn.example/x.mp4", "caption text", is_ai_generated=True)
        self.assertEqual(cid, "c_1")
        req = uo.call_args[0][0]
        self.assertEqual(req.full_url, "https://graph.facebook.com/v27.0/17841423960060266/media")
        self.assertEqual(req.get_method(), "POST")
        body = urllib.parse.parse_qs(req.data.decode("utf-8"))
        self.assertEqual(body["media_type"], ["REELS"])
        self.assertEqual(body["video_url"], ["https://cdn.example/x.mp4"])
        self.assertEqual(body["is_ai_generated"], ["true"])
        self.assertEqual(req.get_header("Authorization"), "Bearer tok_test")

    def test_create_image_container_no_ai_flag_when_false(self) -> None:
        with mock.patch("boss_agent.instagram.urllib.request.urlopen", return_value=jresp({"id": "c_2"})) as uo:
            self.client.create_image_container("https://cdn.example/x.jpg", "cap", is_ai_generated=False)
        body = urllib.parse.parse_qs(uo.call_args[0][0].data.decode("utf-8"))
        self.assertEqual(body["image_url"], ["https://cdn.example/x.jpg"])
        self.assertNotIn("is_ai_generated", body)

    def test_wait_and_publish_finished(self) -> None:
        side = [jresp({"status_code": "IN_PROGRESS"}), jresp({"status_code": "FINISHED"}), jresp({"id": "media_9"})]
        with mock.patch("boss_agent.instagram.urllib.request.urlopen", side_effect=side) as uo, mock.patch("boss_agent.instagram.time.sleep"):
            mid = self.client.wait_and_publish("c_1", timeout_s=30, interval_s=0.1)
        self.assertEqual(mid, "media_9")
        last = uo.call_args_list[-1][0][0]
        self.assertIn("/media_publish", last.full_url)
        body = urllib.parse.parse_qs(last.data.decode("utf-8"))
        self.assertEqual(body["creation_id"], ["c_1"])

    def test_wait_and_publish_error_container(self) -> None:
        with mock.patch("boss_agent.instagram.urllib.request.urlopen", return_value=jresp({"status_code": "ERROR"})), mock.patch("boss_agent.instagram.time.sleep"):
            with self.assertRaises(InstagramError):
                self.client.wait_and_publish("c_bad", timeout_s=5, interval_s=0.1)

    def test_debug_token_uses_app_token(self) -> None:
        with mock.patch("boss_agent.instagram.urllib.request.urlopen", return_value=jresp({"data": {"is_valid": True, "type": "SYSTEM_USER"}})) as uo:
            d = self.client.debug_token()
        self.assertEqual(d["type"], "SYSTEM_USER")
        req = uo.call_args[0][0]
        self.assertIn("input_token=tok_test", req.full_url)
        self.assertIn("access_token=1483601343265705%7Csecret_x", req.full_url)
        self.assertIsNone(req.get_header("Authorization"))

    def test_publish_requires_creation_id(self) -> None:
        with self.assertRaises(InstagramError):
            self.client.publish("")


if __name__ == "__main__":
    unittest.main()
