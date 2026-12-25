"""Offline tests for AI lookbook image generation via the OpenCode CLI tool."""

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

from boss_agent import image_gen  # noqa: E402
from boss_agent.image_gen import (  # noqa: E402
    ImageGenError,
    build_opencode_prompt,
    find_existing_image,
    generate_from_package,
    generate_one,
)


class ImageGenHelperTests(unittest.TestCase):
    def test_prompt_contains_exact_tool_options(self) -> None:
        text = build_opencode_prompt("a faceless model", filename="look-01.png", model="m-1", aspect="9:16")
        self.assertIn("generate_image", text)
        self.assertIn("'m-1'", text)
        self.assertIn("'a faceless model'", text)
        self.assertIn("'9:16'", text)
        self.assertIn("'look-01.png'", text)
        self.assertIn("RESULT_OK", text)

    def test_find_existing_image_ignores_tiny_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "look-01.png").write_bytes(b"x")
            self.assertIsNone(find_existing_image(d, "look-01"))
            (d / "look-01.jpg").write_bytes(b"x" * 1000)
            self.assertEqual(find_existing_image(d, "look-01"), d / "look-01.jpg")


class GenerateOneTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.out = Path(self.tmp.name)
        self.patch_cli = mock.patch.object(image_gen, "find_opencode_cli", return_value=r"C:\x\opencode-cli.exe")
        self.patch_cli.start()
        self.addCleanup(self.patch_cli.stop)

    def test_success_runs_opencode_cli_and_returns_written_file(self) -> None:
        def fake_run(cmd, *, cwd, timeout, env=None, input_text=None):
            self.assertEqual(cmd[:2], [r"C:\x\opencode-cli.exe", "run"])
            self.assertIn("--auto", cmd)
            self.assertIn("look-01.png", cmd[-1])
            self.assertEqual(cwd, str(self.out))
            (Path(cwd) / "look-01.png").write_bytes(b"\x89PNG" + b"0" * 800)
            return (0, "RESULT_OK", "", False)

        with mock.patch.object(image_gen, "_run_process", side_effect=fake_run) as run:
            path = generate_one("a prompt", self.out, index=1, env={})
        self.assertEqual(path, self.out / "look-01.png")
        self.assertEqual(run.call_count, 1)

    def test_existing_file_is_reused_without_calling_cli(self) -> None:
        (self.out / "look-02.jpg").write_bytes(b"img" * 500)
        with mock.patch.object(image_gen, "_run_process") as run:
            path = generate_one("p", self.out, index=2, env={})
        self.assertEqual(path, self.out / "look-02.jpg")
        run.assert_not_called()

    def test_force_regenerates_even_if_file_exists(self) -> None:
        (self.out / "look-01.png").write_bytes(b"img" * 500)

        def fake_run(cmd, *, cwd, timeout, env=None, input_text=None):
            (Path(cwd) / "look-01.png").write_bytes(b"newimg" * 500)
            return (0, "RESULT_OK", "", False)

        with mock.patch.object(image_gen, "_run_process", side_effect=fake_run):
            path = generate_one("p", self.out, index=1, force=True, env={})
        self.assertEqual(path.read_bytes()[:6], b"newimg")

    def test_balance_empty_gives_helpful_error_with_url(self) -> None:
        msg = (
            "Image request failed: This model is from OpenCode API, which is billed from your balance, "
            "not your Go subscription. Your balance is empty. Switch to an OpenCode Go model, or add balance: "
            "https://opencode.ai/console/org_01TESTORG"
        )
        with mock.patch.object(image_gen, "_run_process", return_value=(0, msg, "", False)):
            with self.assertRaises(ImageGenError) as cm:
                generate_one("p", self.out, index=1, env={})
        text = str(cm.exception)
        self.assertIn("balance is empty", text)
        self.assertIn("https://opencode.ai/console/org_01TESTORG", text)

    def test_generic_failure_raises_with_tail(self) -> None:
        with mock.patch.object(image_gen, "_run_process", return_value=(1, "\x1b[31msomething broke\x1b[0m", "", False)):
            with self.assertRaises(ImageGenError) as cm:
                generate_one("p", self.out, index=1, env={})
        self.assertIn("something broke", str(cm.exception))

    def test_timeout_raises(self) -> None:
        with mock.patch.object(image_gen, "_run_process", return_value=(None, "", "", True)):
            with self.assertRaises(ImageGenError) as cm:
                generate_one("p", self.out, index=1, timeout=5, env={})
        self.assertIn("timed out", str(cm.exception))

    def test_missing_cli_raises(self) -> None:
        with mock.patch.object(image_gen, "find_opencode_cli", return_value=""):
            with self.assertRaises(ImageGenError):
                generate_one("p", self.out, index=1, env={})


class PackageTests(unittest.TestCase):
    def _pkg(self, tmp: str) -> Path:
        pkg = {
            "looks": [
                {"name": "Look One", "ai_image_prompt": "prompt one"},
                {"name": "Look Two", "ai_image_prompt": "prompt two"},
            ]
        }
        path = Path(tmp) / "package.json"
        path.write_text(json.dumps(pkg), encoding="utf-8")
        return path

    def test_parse_indices(self) -> None:
        self.assertEqual(image_gen._parse_indices("", 5), [1, 2, 3, 4, 5])
        self.assertEqual(image_gen._parse_indices("3,1,3", 5), [3, 1])
        with self.assertRaises(ImageGenError):
            image_gen._parse_indices("9", 5)
        with self.assertRaises(ImageGenError):
            image_gen._parse_indices("abc", 5)

    def test_generate_from_package_only_and_filenames(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            pkg = self._pkg(tmp)
            seen: list[tuple[int, str]] = []

            def fake_gen(prompt, out_dir, **kwargs):
                seen.append((kwargs["index"], prompt))
                path = Path(out_dir) / f"look-{kwargs['index']:02d}.png"
                path.write_bytes(b"img" * 400)
                return path

            results = generate_from_package(pkg, only="2", env={}, generator=fake_gen)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["index"], 2)
        self.assertEqual(results[0]["name"], "Look Two")
        self.assertTrue(results[0]["path"].endswith("look-02.png"))
        self.assertEqual(seen, [(2, "prompt two")])

    def test_generate_from_package_upload(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            pkg = self._pkg(tmp)
            fake_storage = mock.MagicMock()
            fake_storage.upload.return_value = {"public_url": "https://cdn.example.com/x/look-01.png"}

            def fake_gen(prompt, out_dir, **kwargs):
                path = Path(out_dir) / f"look-{kwargs['index']:02d}.png"
                path.write_bytes(b"img" * 400)
                return path

            import hashlib
            from boss_agent.action_policy import issue_owner_approval

            env = {"FITCHECK_OWNER_APPROVAL_SECRET": "test-owner-secret"}
            pkg_hash = hashlib.sha256(pkg.read_bytes()).hexdigest()
            tok = issue_owner_approval("media_upload", f"{pkg.name}:{pkg_hash}", env=env)
            with mock.patch("boss_agent.supabase_storage.SupabaseStorage.from_env", return_value=fake_storage):
                results = generate_from_package(
                    pkg, only="1", env=env, generator=fake_gen, upload=True, approval_token=tok
                )
        self.assertEqual(results[0]["public_url"], "https://cdn.example.com/x/look-01.png")
        fake_storage.upload.assert_called_once()
        self.assertTrue(str(fake_storage.upload.call_args[0][1]).endswith("-look-01.png"))

    def test_missing_package_raises(self) -> None:
        with self.assertRaises(ImageGenError):
            generate_from_package(Path(tempfile.gettempdir()) / "nope-package.json", env={})


if __name__ == "__main__":
    unittest.main()
