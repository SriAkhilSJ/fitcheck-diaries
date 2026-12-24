"""Offline tests for the FastH3 video client (no network)."""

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

from boss_agent.fasth3 import FastH3Client, FastH3Error  # noqa: E402


class FakeResponse:
    def __init__(self, body: bytes):
        self._body = body

    def read(self) -> bytes:
        return self._body

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


def json_resp(payload: dict) -> FakeResponse:
    return FakeResponse(json.dumps(payload).encode("utf-8"))


class FastH3Tests(unittest.TestCase):
    def setUp(self) -> None:
        self.client = FastH3Client(api_key="test-key", base_url="https://tunnel.example/v1", model="fasth3-trim")

    def test_missing_key_or_base_raises(self) -> None:
        with self.assertRaises(FastH3Error):
            FastH3Client(api_key="", base_url="https://x/v1")
        with self.assertRaises(FastH3Error):
            FastH3Client(api_key="k", base_url="")

    def test_root_strips_v1(self) -> None:
        self.assertEqual(self.client.root, "https://tunnel.example")
        self.assertEqual(FastH3Client(api_key="k", base_url="http://127.0.0.1:8000").root, "http://127.0.0.1:8000")

    def test_health_is_unauthenticated_on_root(self) -> None:
        with mock.patch("boss_agent.fasth3.urllib.request.urlopen", return_value=json_resp({"status": "ok", "comfyui_connected": True})) as uo:
            out = self.client.health()
        self.assertEqual(out["status"], "ok")
        req = uo.call_args[0][0]
        self.assertEqual(req.full_url, "https://tunnel.example/health")
        self.assertIsNone(req.get_header("Authorization"))

    def test_list_models(self) -> None:
        payload = {"object": "list", "data": [{"id": "fasth3-trim", "object": "model"}]}
        with mock.patch("boss_agent.fasth3.urllib.request.urlopen", return_value=json_resp(payload)) as uo:
            ids = self.client.list_models()
        self.assertEqual(ids, ["fasth3-trim"])
        req = uo.call_args[0][0]
        self.assertEqual(req.full_url, "https://tunnel.example/v1/models")
        self.assertEqual(req.get_header("Authorization"), "Bearer test-key")

    def test_create_video_payload_and_headers(self) -> None:
        with mock.patch("boss_agent.fasth3.urllib.request.urlopen", return_value=json_resp({"id": "vid_1", "status": "queued"})) as uo:
            job = self.client.create_video("a faceless model", seconds=2, steps=8, size="832x480", seed=7)
        self.assertEqual(job["id"], "vid_1")
        req = uo.call_args[0][0]
        self.assertEqual(req.full_url, "https://tunnel.example/v1/videos")
        self.assertEqual(req.get_method(), "POST")
        body = json.loads(req.data.decode("utf-8"))
        self.assertEqual(body, {"model": "fasth3-trim", "prompt": "a faceless model", "size": "832x480", "seconds": 2, "steps": 8, "seed": 7})
        self.assertEqual(req.get_header("Authorization"), "Bearer test-key")

    def test_generate_polls_then_downloads(self) -> None:
        responses = [
            json_resp({"id": "vid_1", "status": "queued"}),
            json_resp({"id": "vid_1", "status": "running"}),
            json_resp({"id": "vid_1", "status": "succeeded"}),
            FakeResponse(b"FAKEMP4"),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "sub" / "out.mp4"
            with mock.patch("boss_agent.fasth3.urllib.request.urlopen", side_effect=responses), mock.patch("boss_agent.fasth3.time.sleep") as sleeper:
                res = self.client.generate("prompt", out, seconds=2, timeout_s=60)
            self.assertEqual(res["status"], "succeeded")
            self.assertEqual(out.read_bytes(), b"FAKEMP4")
            self.assertGreaterEqual(sleeper.call_count, 1)

    def test_wait_raises_on_failed(self) -> None:
        with mock.patch("boss_agent.fasth3.urllib.request.urlopen", return_value=json_resp({"id": "vid_2", "status": "failed", "error": "boom"})):
            with self.assertRaises(FastH3Error) as ctx:
                self.client.wait("vid_2", timeout_s=5, interval_s=0.1)
        self.assertIn("failed", str(ctx.exception).lower())

    def test_http_error_never_leaks_key(self) -> None:
        import urllib.error

        def raise_err(*_a, **_k):
            raise urllib.error.HTTPError("https://tunnel.example/v1/videos", 500, "boom", {}, None)

        with mock.patch("boss_agent.fasth3.urllib.request.urlopen", side_effect=raise_err):
            with self.assertRaises(FastH3Error) as ctx:
                self.client.create_video("p")
        self.assertNotIn("test-key", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
