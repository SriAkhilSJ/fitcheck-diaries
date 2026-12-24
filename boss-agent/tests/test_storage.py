"""Offline tests for the Supabase Storage media host client."""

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

from boss_agent.supabase_storage import StorageError, SupabaseStorage  # noqa: E402


class FakeResponse:
    def __init__(self, body: bytes = b"{}"):
        self._body = body

    def read(self) -> bytes:
        return self._body

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


class StorageTests(unittest.TestCase):
    def setUp(self) -> None:
        self.s = SupabaseStorage("https://proj.supabase.co/", "pub_key", "ig-media")
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.jpg = Path(self.tmp.name) / "frame.jpg"
        self.jpg.write_bytes(b"\xff\xd8FAKEJPEG")

    def test_missing_config_raises(self) -> None:
        with self.assertRaises(StorageError):
            SupabaseStorage("", "k")
        with self.assertRaises(StorageError):
            SupabaseStorage("https://x", "")

    def test_upload_posts_to_bucket_with_auth_and_returns_public_url(self) -> None:
        with mock.patch("boss_agent.supabase_storage.urllib.request.urlopen", return_value=FakeResponse()) as uo:
            res = self.s.upload(self.jpg, "fitcheck/frame-1.jpg")
        self.assertEqual(res["public_url"], "https://proj.supabase.co/storage/v1/object/public/ig-media/fitcheck/frame-1.jpg")
        req = uo.call_args[0][0]
        self.assertEqual(req.full_url, "https://proj.supabase.co/storage/v1/object/ig-media/fitcheck/frame-1.jpg")
        self.assertEqual(req.get_method(), "POST")
        self.assertEqual(req.data, b"\xff\xd8FAKEJPEG")
        self.assertEqual(req.get_header("Content-type"), "image/jpeg")
        self.assertEqual(req.get_header("Authorization"), "Bearer pub_key")
        self.assertEqual(req.get_header("Apikey"), "pub_key")

    def test_rejects_disallowed_type(self) -> None:
        bad = Path(self.tmp.name) / "x.exe"
        bad.write_bytes(b"MZ")
        with self.assertRaises(StorageError):
            self.s.upload(bad, "fitcheck/x.exe")

    def test_missing_file_raises(self) -> None:
        with self.assertRaises(StorageError):
            self.s.upload(Path(self.tmp.name) / "nope.jpg", "a.jpg")

    def test_auto_name_and_public_url(self) -> None:
        self.assertIn("/storage/v1/object/public/ig-media/", self.s.public_url("a/b c.jpg"))
        self.assertTrue(self.s.public_url("a/b c.jpg").endswith("a/b%20c.jpg"))


if __name__ == "__main__":
    unittest.main()
