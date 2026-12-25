"""Tests for the agent tool registry (allowlist + gates) and the tool-calling loop."""

from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from boss_agent import agent_tools, products  # noqa: E402
from boss_agent.agent_specs import AGENTS  # noqa: E402
from boss_agent.text_brain import BrainResult  # noqa: E402
from boss_agent.tool_loop import extract_tool_call, run_with_tools  # noqa: E402


class FakeBrain:
    def __init__(self, replies):
        self.replies = list(replies)
        self.calls: list[list[dict]] = []

    def chat(self, messages, **kwargs):
        self.calls.append(messages)
        reply = self.replies.pop(0)
        if isinstance(reply, BrainResult):
            return reply
        return BrainResult(content=reply, model="fake-model", provider="fake", latency_s=0.2)


class RegistryTests(unittest.TestCase):
    def setUp(self) -> None:
        self._orig = products.PRODUCTS_DIR
        self.tmp = tempfile.TemporaryDirectory()
        products.PRODUCTS_DIR = Path(self.tmp.name)
        self.addCleanup(self.tmp.cleanup)
        self.addCleanup(setattr, products, "PRODUCTS_DIR", self._orig)

    def test_every_agent_has_an_allowlist_entry(self) -> None:
        ids = {a.id for a in AGENTS}
        self.assertEqual(ids - set(agent_tools.TOOL_ALLOWLIST), set())

    def test_disallowed_tool_is_refused(self) -> None:
        res = agent_tools.run_tool("hook_writer", "verify_price", {"query": "levis"})
        self.assertFalse(res["ok"])
        self.assertIn("not allowed", res["error"])
        self.assertIn("content_brief", res["allowed"])

    def test_content_agent_can_read_price_free_brief(self) -> None:
        res = agent_tools.run_tool("hook_writer", "content_brief")
        self.assertTrue(res["ok"])
        self.assertIn("SELECTED PRODUCTS", res["result"])
        self.assertNotIn("Rs 421", res["result"])

    def test_private_agent_can_verify_price_but_not_content_only_tool(self) -> None:
        ok = agent_tools.run_tool("product_sourcer", "verify_price", {"query": "levis white tee"})
        self.assertTrue(ok["ok"])
        self.assertTrue(ok["result"]["found"])
        self.assertEqual(ok["result"]["matches"][0]["price"], 421)
        denied = agent_tools.run_tool("product_sourcer", "content_brief")
        self.assertFalse(denied["ok"])

    def test_asset_inventory_rejects_path_outside_project(self) -> None:
        outside = str(ROOT.parent)
        res = agent_tools.run_tool("storyboarder", "asset_inventory", {"package_dir": outside})
        self.assertFalse(res["ok"])
        self.assertIn("inside the boss-agent folder", res["error"])

    def test_asset_inventory_reads_package_images(self) -> None:
        pkg = ROOT / "runs" / "_test_asset_inventory_pkg"
        shutil.rmtree(pkg, ignore_errors=True)
        (pkg / "images").mkdir(parents=True)
        (pkg / "images" / "look-01.png").write_bytes(b"x" * 900)
        self.addCleanup(shutil.rmtree, pkg, True)
        res = agent_tools.run_tool("storyboarder", "asset_inventory", {"package_dir": str(pkg)})
        self.assertTrue(res["ok"])
        self.assertEqual([r["name"] for r in res["result"]["images"]], ["look-01.png"])

    def test_cuelinks_search_tool(self) -> None:
        fake = mock.MagicMock()
        fake.search_campaigns.return_value = [{"id": 1, "name": "Beyoung"}]
        with mock.patch("boss_agent.cuelinks.CuelinksClient.from_env", return_value=fake):
            res = agent_tools.run_tool("affiliate_ops", "cuelinks_search_campaigns", {"query": "beyoung", "limit": 5})
        self.assertTrue(res["ok"])
        self.assertEqual(res["result"]["count"], 1)
        self.assertEqual(fake.search_campaigns.call_args[0][0], "beyoung")
        self.assertTrue(fake.search_campaigns.call_args.kwargs["social_only"])

    def test_cuelinks_convert_tool(self) -> None:
        from boss_agent.action_policy import issue_owner_approval

        fake = mock.MagicMock()
        fake.convert_link.return_value = {
            "tracking_url": "https://cuelinks.example/x",
            "affiliated": True,
            "campaign": {"name": "Beyoung"},
        }
        url = "https://www.beyoung.in/x"
        # Ungated call must be denied
        denied = agent_tools.run_tool("affiliate_ops", "cuelinks_convert_link", {"url": url, "subid": "r01_ig"})
        self.assertFalse(denied["ok"])
        self.assertIn("link_activate", denied["error"])
        env = {"FITCHECK_OWNER_APPROVAL_SECRET": "test-owner-secret"}
        tok = issue_owner_approval("link_activate", url, env=env)
        with mock.patch("boss_agent.cuelinks.CuelinksClient.from_env", return_value=fake):
            res = agent_tools.run_tool("affiliate_ops", "cuelinks_convert_link", {"url": url, "subid": "r01_ig"}, approval_token=tok, env=env)
        self.assertTrue(res["ok"])
        self.assertEqual(res["result"]["tracking_url"], "https://cuelinks.example/x")
        self.assertTrue(res["result"]["affiliated"])
        self.assertEqual(fake.convert_link.call_args.kwargs["subid"], "r01_ig")

    def test_supabase_upload_requires_gate(self) -> None:
        from boss_agent.action_policy import issue_owner_approval

        denied = agent_tools.run_tool("ai_lookbook_producer", "supabase_upload", {"path": "x.jpg"})
        self.assertFalse(denied["ok"])
        self.assertIn("media_generation", denied["error"])
        # Bare string set cannot forge owner approval
        forged = agent_tools.run_tool("ai_lookbook_producer", "supabase_upload", {"path": "x.jpg"}, approvals={"media_generation"})
        self.assertFalse(forged["ok"])
        env = {"FITCHECK_OWNER_APPROVAL_SECRET": "test-owner-secret"}
        tok = issue_owner_approval("media_upload", "x.jpg", env=env)
        fake = mock.MagicMock()
        fake.upload.return_value = {"public_url": "https://cdn/x.jpg", "key": "ig-media/x.jpg"}
        with mock.patch("boss_agent.supabase_storage.SupabaseStorage.from_env", return_value=fake):
            ok = agent_tools.run_tool(
                "ai_lookbook_producer",
                "supabase_upload",
                {"path": "x.jpg"},
                approval_token=tok,
                env=env,
            )
        self.assertTrue(ok["ok"])
        self.assertEqual(ok["result"]["public_url"], "https://cdn/x.jpg")

    def test_instagram_status_tool_read_only(self) -> None:
        fake = mock.MagicMock()
        fake.account.return_value = {"username": "fitcheck_.diaries", "followers_count": 0}
        fake.publishing_limit.return_value = {"quota_usage": 0, "config": {"quota_total": 100}}
        with mock.patch("boss_agent.instagram.InstagramClient.from_env", return_value=fake):
            res = agent_tools.run_tool("analyst", "instagram_status")
        self.assertTrue(res["ok"])
        self.assertEqual(res["result"]["account"]["username"], "fitcheck_.diaries")


class ExtractToolCallTests(unittest.TestCase):
    def test_plain_json(self) -> None:
        call = extract_tool_call('{"tool": "verify_price", "args": {"query": "levis"}}')
        self.assertEqual(call, {"tool": "verify_price", "args": {"query": "levis"}})

    def test_fenced_json(self) -> None:
        call = extract_tool_call('```json\n{"tool": "content_brief"}\n```')
        self.assertEqual(call["tool"], "content_brief")
        self.assertEqual(call["args"], {})

    def test_normal_text_is_not_tool_call(self) -> None:
        self.assertIsNone(extract_tool_call("Here is your hook table..."))
        self.assertIsNone(extract_tool_call('{"looks": [1, 2, 3]}'))
        self.assertIsNone(extract_tool_call(""))


class ToolLoopTests(unittest.TestCase):
    def setUp(self) -> None:
        self._orig = products.PRODUCTS_DIR
        self.tmp = tempfile.TemporaryDirectory()
        products.PRODUCTS_DIR = Path(self.tmp.name)
        self.addCleanup(self.tmp.cleanup)
        self.addCleanup(setattr, products, "PRODUCTS_DIR", self._orig)

    def test_tool_call_then_final_answer(self) -> None:
        brain = FakeBrain(
            [
                '{"tool": "verify_price", "args": {"query": "levis white tee"}}',
                "FINAL VERIFIED ANSWER",
            ]
        )
        result, trace = run_with_tools(
            "product_sourcer",
            [{"role": "system", "content": "SYSTEM"}, {"role": "user", "content": "TASK"}],
            brain=brain,
        )
        self.assertEqual(result.content, "FINAL VERIFIED ANSWER")
        self.assertEqual(len(trace), 1)
        self.assertTrue(trace[0]["ok"])
        self.assertEqual(trace[0]["tool"], "verify_price")
        self.assertEqual(len(brain.calls), 2)
        # call 0 = tool planner (minimal system prompt, allowed tools listed)
        self.assertIn("tool router", brain.calls[0][0]["content"])
        self.assertIn("verify_price", brain.calls[0][0]["content"])
        # call 1 = main agent call with TOOL RESULTS injected into the user task
        self.assertEqual(brain.calls[1][0]["content"], "SYSTEM")
        main_user = brain.calls[1][-1]["content"]
        self.assertIn("TASK", main_user)
        self.assertIn("TOOL RESULTS", main_user)
        self.assertIn("421", main_user)

    def test_planner_null_tool_skips_tool_results(self) -> None:
        brain = FakeBrain(['{"tool": null}', "FINAL"])
        result, trace = run_with_tools(
            "product_sourcer",
            [{"role": "system", "content": "SYSTEM"}, {"role": "user", "content": "TASK"}],
            brain=brain,
        )
        self.assertEqual(result.content, "FINAL")
        self.assertEqual(trace, [])
        self.assertEqual(len(brain.calls), 2)
        self.assertNotIn("TOOL RESULTS", brain.calls[1][-1]["content"])

    def test_disallowed_tool_returns_error_and_model_continues(self) -> None:
        brain = FakeBrain(
            [
                '{"tool": "verify_price", "args": {"query": "levis"}}',
                "FINAL FROM HOOK WRITER",
            ]
        )
        result, trace = run_with_tools(
            "hook_writer",
            [{"role": "system", "content": "SYSTEM"}, {"role": "user", "content": "TASK"}],
            brain=brain,
        )
        self.assertEqual(result.content, "FINAL FROM HOOK WRITER")
        self.assertEqual(len(trace), 1)
        self.assertFalse(trace[0]["ok"])
        self.assertIn("not allowed", trace[0]["error"])
        self.assertIn("not allowed", brain.calls[1][-1]["content"])

    def test_agent_without_tools_calls_brain_once_unchanged(self) -> None:
        brain = FakeBrain(["ANSWER"])
        result, trace = run_with_tools(
            "community_manager",
            [{"role": "system", "content": "SYSTEM"}, {"role": "user", "content": "TASK"}],
            brain=brain,
        )
        self.assertEqual(result.content, "ANSWER")
        self.assertEqual(trace, [])
        self.assertEqual(len(brain.calls), 1)
        self.assertNotIn("TOOL RESULTS", brain.calls[0][-1]["content"])

    def test_gated_tool_via_planner_respects_approvals(self) -> None:
        brain = FakeBrain(
            [
                '{"tool": "supabase_upload", "args": {"path": "x.jpg"}}',
                "FINAL",
            ]
        )
        result, trace = run_with_tools(
            "ai_lookbook_producer",
            [{"role": "system", "content": "SYSTEM"}, {"role": "user", "content": "TASK"}],
            brain=brain,
            approvals=set(),
        )
        self.assertEqual(result.content, "FINAL")
        self.assertEqual(len(trace), 1)
        self.assertFalse(trace[0]["ok"])
        self.assertIn("media_generation", trace[0]["error"])


if __name__ == "__main__":
    unittest.main()
