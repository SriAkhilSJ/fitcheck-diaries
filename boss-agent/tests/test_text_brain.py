"""Offline tests for the text brain (provider chain: copilot -> opencode -> velona)."""

from __future__ import annotations

import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from boss_agent import text_brain  # noqa: E402
from boss_agent.text_brain import (  # noqa: E402
    BrainResult,
    ProviderError,
    TextBrain,
    TextBrainError,
    find_copilot_cli,
    find_opencode_cli,
    flatten_messages,
    parse_providers,
    strip_ansi,
)


class HelperTests(unittest.TestCase):
    def test_parse_providers_default(self) -> None:
        self.assertEqual(parse_providers({}), ["copilot", "opencode"])

    def test_parse_providers_order_and_dedupe(self) -> None:
        self.assertEqual(parse_providers({"TEXT_PROVIDERS": " OpenCode , copilot ,openCode "}), ["opencode", "copilot"])

    def test_single_provider_alias(self) -> None:
        self.assertEqual(parse_providers({"TEXT_PROVIDER": "velona"}), ["velona"])

    def test_flatten_single_message_is_plain(self) -> None:
        self.assertEqual(flatten_messages([{"role": "user", "content": "hello"}]), "hello")

    def test_flatten_multi_labels_roles(self) -> None:
        out = flatten_messages(
            [
                {"role": "system", "content": "SYS"},
                {"role": "user", "content": "ASK"},
            ]
        )
        self.assertIn("SYSTEM INSTRUCTIONS:\nSYS", out)
        self.assertIn("USER:\nASK", out)

    def test_strip_ansi(self) -> None:
        self.assertEqual(strip_ansi("\x1b[0mOK\x1b[32m!\x1b[0m"), "OK!")


class FindCliTests(unittest.TestCase):
    def test_env_override_copilot(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "mycopilot.cmd"
            f.write_text("@echo off", encoding="utf-8")
            self.assertEqual(find_copilot_cli({"COPILOT_CLI_PATH": str(f)}), str(f))

    def test_env_override_opencode(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "oc.exe"
            f.write_text("x", encoding="utf-8")
            self.assertEqual(find_opencode_cli({"OPENCODE_CLI_PATH": str(f)}), str(f))


class RunProcessTests(unittest.TestCase):
    def test_runs_real_command_and_captures_both_streams(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            rc, out, err, timed = text_brain._run_process(
                [sys.executable, "-c", "import sys; print('hi-out'); print('hi-err', file=sys.stderr)"],
                cwd=tmp,
                timeout=20,
            )
        self.assertEqual(rc, 0)
        self.assertIn("hi-out", out)
        self.assertIn("hi-err", err)
        self.assertFalse(timed)

    def test_timeout_kills_process_and_reports(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            started = time.monotonic()
            rc, out, err, timed = text_brain._run_process(
                [sys.executable, "-c", "import time; time.sleep(15)"],
                cwd=tmp,
                timeout=1,
            )
            elapsed = time.monotonic() - started
        self.assertTrue(timed)
        self.assertLess(elapsed, 12)


class CopilotRunnerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.cmd_patch = mock.patch.object(text_brain, "find_copilot_cli", return_value=r"C:\npm\copilot.cmd")
        self.env_patch = mock.patch.object(text_brain, "_subprocess_env", return_value={"GH_TOKEN": "t"})
        self.cmd_patch.start()
        self.env_patch.start()
        self.addCleanup(self.cmd_patch.stop)
        self.addCleanup(self.env_patch.stop)

    def test_copilot_success_uses_cmd_shim_stdin_and_safe_flags(self) -> None:
        with mock.patch.object(text_brain, "_run_process", return_value=(0, "\x1b[0mOK\n\n", "", False)) as run:
            res = text_brain._run_copilot("Reply OK", env={"COPILOT_MODEL": ""}, timeout=60, model="")
        self.assertEqual(res.provider, "copilot")
        self.assertEqual(res.content, "OK")
        cmd = run.call_args[0][0]
        self.assertEqual(cmd[:3], ["cmd", "/c", r"C:\npm\copilot.cmd"])
        self.assertIn("-s", cmd)
        self.assertIn("--no-ask-user", cmd)
        self.assertIn("--no-auto-update", cmd)
        self.assertIn("--deny-tool=shell,write", cmd)
        kwargs = run.call_args[1]
        self.assertEqual(kwargs["input_text"], "Reply OK")
        self.assertEqual(kwargs["timeout"], 60)
        self.assertTrue(kwargs["cwd"].lower().startswith(tempfile.gettempdir().lower()))

    def test_copilot_exe_called_directly_and_model_flag(self) -> None:
        with mock.patch.object(text_brain, "find_copilot_cli", return_value=r"C:\x\copilot.exe"):
            with mock.patch.object(text_brain, "_run_process", return_value=(0, "OK", "", False)) as run:
                text_brain._run_copilot("hi", env={}, timeout=30, model="gpt-5.4")
        cmd = run.call_args[0][0]
        self.assertEqual(cmd[:2], [r"C:\x\copilot.exe", "-s"])
        self.assertIn("--model", cmd)
        self.assertEqual(cmd[cmd.index("--model") + 1], "gpt-5.4")

    def test_copilot_nonzero_exit_raises(self) -> None:
        with mock.patch.object(text_brain, "_run_process", return_value=(1, "", "Not logged in", False)):
            with self.assertRaises(ProviderError) as cm:
                text_brain._run_copilot("hi", env={}, timeout=30)
        self.assertIn("Not logged in", str(cm.exception))

    def test_copilot_empty_output_raises(self) -> None:
        with mock.patch.object(text_brain, "_run_process", return_value=(0, "  \n", "", False)):
            with self.assertRaises(ProviderError):
                text_brain._run_copilot("hi", env={}, timeout=30)

    def test_copilot_timeout_raises(self) -> None:
        with mock.patch.object(text_brain, "_run_process", return_value=(None, "", "", True)):
            with self.assertRaises(ProviderError) as cm:
                text_brain._run_copilot("hi", env={}, timeout=5)
        self.assertIn("timed out", str(cm.exception))

    def test_copilot_missing_cli_raises(self) -> None:
        with mock.patch.object(text_brain, "find_copilot_cli", return_value=""):
            with self.assertRaises(ProviderError) as cm:
                text_brain._run_copilot("hi", env={}, timeout=5)
        self.assertIn("not found", str(cm.exception))


class OpencodeRunnerTests(unittest.TestCase):
    def test_opencode_success(self) -> None:
        with mock.patch.object(text_brain, "find_opencode_cli", return_value=r"C:\x\opencode-cli.exe"):
            with mock.patch.object(text_brain, "_subprocess_env", return_value={"GH_TOKEN": "t"}):
                with mock.patch.object(
                    text_brain, "_run_process", return_value=(0, "OC-OK\n", "\x1b[0m\n> build · model\n", False)
                ) as run:
                    res = text_brain._run_opencode("Reply OK", env={}, timeout=60, model="")
        self.assertEqual(res.provider, "opencode")
        self.assertEqual(res.content, "OC-OK")
        cmd = run.call_args[0][0]
        self.assertEqual(cmd, [r"C:\x\opencode-cli.exe", "run", "Reply OK"])
        self.assertIsNone(run.call_args[1]["input_text"])

    def test_opencode_removes_build_decoration_line(self) -> None:
        with mock.patch.object(text_brain, "find_opencode_cli", return_value="oc.exe"):
            with mock.patch.object(text_brain, "_subprocess_env", return_value={}):
                with mock.patch.object(
                    text_brain, "_run_process", return_value=(0, "> build · deepseek\nAnswer\n", "", False)
                ):
                    res = text_brain._run_opencode("hi", env={}, timeout=10)
        self.assertEqual(res.content, "Answer")

    def test_opencode_prompt_too_long_raises(self) -> None:
        with mock.patch.object(text_brain, "find_opencode_cli", return_value="oc.exe"):
            with self.assertRaises(ProviderError):
                text_brain._run_opencode("x" * (text_brain.OPENCODE_ARG_PROMPT_LIMIT + 1), env={}, timeout=10)

    def test_opencode_nonzero_raises(self) -> None:
        with mock.patch.object(text_brain, "find_opencode_cli", return_value="oc.exe"):
            with mock.patch.object(text_brain, "_subprocess_env", return_value={}):
                with mock.patch.object(text_brain, "_run_process", return_value=(2, "", "bad", False)):
                    with self.assertRaises(ProviderError):
                        text_brain._run_opencode("hi", env={}, timeout=10)

    def test_opencode_timeout_raises(self) -> None:
        with mock.patch.object(text_brain, "find_opencode_cli", return_value="oc.exe"):
            with mock.patch.object(text_brain, "_subprocess_env", return_value={}):
                with mock.patch.object(text_brain, "_run_process", return_value=(None, "", "", True)):
                    with self.assertRaises(ProviderError) as cm:
                        text_brain._run_opencode("hi", env={}, timeout=10)
        self.assertIn("timed out", str(cm.exception))


class BrainChainTests(unittest.TestCase):
    def test_copilot_used_first(self) -> None:
        brain = TextBrain(["copilot", "opencode"])
        with mock.patch.object(text_brain, "_run_copilot", return_value=BrainResult("OK", "copilot-default", "copilot")) as c:
            with mock.patch.object(text_brain, "_run_opencode") as o:
                res = brain.chat([{"role": "user", "content": "hi"}])
        self.assertEqual(res.provider, "copilot")
        c.assert_called_once()
        o.assert_not_called()

    def test_fallback_to_opencode_when_copilot_fails(self) -> None:
        brain = TextBrain(["copilot", "opencode"])
        with mock.patch.object(text_brain, "_run_copilot", side_effect=ProviderError("boom")):
            with mock.patch.object(text_brain, "_run_opencode", return_value=BrainResult("HI", "opencode:default", "opencode")):
                res = brain.chat([{"role": "user", "content": "hi"}])
        self.assertEqual(res.provider, "opencode")
        self.assertEqual(res.fallback_errors, ["copilot: boom"])

    def test_all_providers_fail_raises_with_all_errors(self) -> None:
        brain = TextBrain(["copilot", "opencode", "velona"])
        with mock.patch.object(text_brain, "_run_copilot", side_effect=ProviderError("c1")):
            with mock.patch.object(text_brain, "_run_opencode", side_effect=ProviderError("o2")):
                with mock.patch.object(text_brain, "_run_velona", side_effect=ProviderError("v3")):
                    with self.assertRaises(TextBrainError) as cm:
                        brain.chat([{"role": "user", "content": "hi"}])
        msg = str(cm.exception)
        self.assertIn("copilot: c1", msg)
        self.assertIn("opencode: o2", msg)
        self.assertIn("velona: v3", msg)

    def test_unknown_provider_reported(self) -> None:
        with self.assertRaises(TextBrainError) as cm:
            TextBrain(["nope"]).chat([{"role": "user", "content": "hi"}])
        self.assertIn("unknown provider", str(cm.exception))

    def test_empty_chain_raises(self) -> None:
        with self.assertRaises(TextBrainError):
            TextBrain([]).chat([{"role": "user", "content": "hi"}])

    def test_velona_adapter(self) -> None:
        fake = mock.MagicMock()
        fake.chat.return_value = SimpleNamespace(
            content=" VEL-OK ", model="z-ai/glm-5.3-flash", latency_s=1.2, usage={"total_tokens": 12}, finish_reason="stop"
        )
        with mock.patch("boss_agent.velona.VelonaClient.from_env", return_value=fake):
            res = text_brain._run_velona(
                [{"role": "user", "content": "hi"}], env={"VELONA_API_KEY": "k", "VELONA_MODEL": "m"}, max_tokens=100, temperature=0.2
            )
        self.assertEqual(res.provider, "velona")
        self.assertEqual(res.content, "VEL-OK")
        self.assertEqual(res.usage, {"total_tokens": 12})

    def test_from_env_reads_chain(self) -> None:
        brain = TextBrain.from_env({"TEXT_PROVIDERS": "copilot"})
        self.assertEqual(brain.providers, ["copilot"])

    def test_model_override_passed_to_copilot(self) -> None:
        brain = TextBrain(["copilot"], {"COPILOT_MODEL": "env-model"})
        with mock.patch.object(text_brain, "_run_copilot", return_value=BrainResult("x", "m", "copilot")) as c:
            brain.chat([{"role": "user", "content": "hi"}], model="cli-model")
        self.assertEqual(c.call_args.kwargs["model"], "cli-model")
        with mock.patch.object(text_brain, "_run_copilot", return_value=BrainResult("x", "m", "copilot")) as c:
            brain.chat([{"role": "user", "content": "hi"}])
        self.assertEqual(c.call_args.kwargs["model"], "env-model")

    def test_for_agent_strong_vs_fast(self) -> None:
        hook = TextBrain.for_agent("hook_writer", {})
        self.assertEqual(hook.providers, ["copilot", "opencode"])
        sb = TextBrain.for_agent("storyboarder", {})
        self.assertEqual(sb.providers, ["copilot", "opencode"])
        story = TextBrain.for_agent("dm_concierge", {})
        self.assertEqual(story.providers, ["opencode", "copilot"])
        self.assertIn("compliance_checker", text_brain.STRONG_AGENTS)
        self.assertIn("orchestrator", text_brain.STRONG_AGENTS)

    def test_for_agent_explicit_env_overrides_routing(self) -> None:
        brain = TextBrain.for_agent("dm_concierge", {"TEXT_PROVIDERS": "copilot"})
        self.assertEqual(brain.providers, ["copilot"])

    def test_for_agent_routing_off_uses_strong_chain(self) -> None:
        brain = TextBrain.for_agent("dm_concierge", {"AGENT_BRAIN_ROUTING": "off"})
        self.assertEqual(brain.providers, ["copilot", "opencode"])


if __name__ == "__main__":
    unittest.main()
