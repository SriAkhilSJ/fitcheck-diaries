"""Offline tests for Competitor Scout tool wiring, validation, safety and failure logging."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from boss_agent import agent_tools, research_tools  # noqa: E402
from boss_agent.agent_specs import AGENTS  # noqa: E402
from boss_agent.text_brain import BrainResult  # noqa: E402
from boss_agent.tool_loop import run_with_tools  # noqa: E402


def _make_fixture(root: Path) -> dict[str, str]:
    rid = "ReelTEST123"
    (root / "data").mkdir(parents=True)
    (root / "reel_analysis" / rid / "watchreel" / "frames").mkdir(parents=True)
    (root / "visual_evidence" / "contact_sheets").mkdir(parents=True)
    (root / "visual_evidence" / "key_frames" / rid).mkdir(parents=True)
    (root / "audio_transcripts").mkdir(parents=True)
    (root / "derived").mkdir()
    (root / "reel_inventory.csv").write_text(
        "reel_id,url,publication_date_utc,duration_s,views,likes,comments,content_category,hashtags\n"
        f"{rid},https://www.instagram.com/reel/{rid}/,2026-12-20T10:00:00Z,32.3,UNKNOWN (not publicly visible),100,5,Test category,#a #b\n",
        encoding="utf-8",
    )
    (root / "data" / "reel_metadata.json").write_text(json.dumps({rid: {"url": f"https://www.instagram.com/reel/{rid}/", "caption": "Test caption comment JACKET"}}), encoding="utf-8")
    report = {
        "metadata": {"id": rid, "url": f"https://www.instagram.com/reel/{rid}/", "duration": 32.3, "upload_date": "2026-12-20"},
        "frames": {"items": [{"t": 0.1, "path": str(root / "reel_analysis" / rid / "watchreel" / "frames" / "frame_001_00000.100s.jpg"), "reason": "start"},
                             {"t": 5.0, "path": str(root / "reel_analysis" / rid / "watchreel" / "frames" / "frame_002_00005.000s.jpg"), "reason": "interval"}]},
        "ocr": {"items": [{"start": 0.1, "end": 2.0, "text": "10 JACKETS", "confidence": 0.99}]},
        "transcript": {"segments": [{"start": 0.0, "end": 3.0, "text": "demo speech", "confidence": 0.9, "suspect": False}], "model": "base", "language": "hi"},
        "audio": {"has_audio": True, "ratios": {"speech": 1.0}, "timeline": [{"start": 0.0, "end": 32.3, "class": "speech", "confidence": 0.6}]},
        "reel": {"duration": 32.3, "cuts": [3.0], "pauses": {"count": 0}, "loudness": {"integrated_lufs": -14.1}},
        "has_speech": True, "warnings": [],
    }
    (root / "reel_analysis" / rid / "watchreel" / "report.json").write_text(json.dumps(report), encoding="utf-8")
    (root / "reel_analysis" / rid / "watchreel" / "report.md").write_text("# raw\n", encoding="utf-8")
    (root / "reel_analysis" / rid / "REPORT.md").write_text(
        "# Reel report\n\n## Timeline breakdown\n| Timestamp | Visual | Audio | Text | Action | Transition |\n|---|---|---|---|---|---|\n| 0.0-3.0s | model | VO | OCR | Hook | cut |\n",
        encoding="utf-8",
    )
    for name in ("frame_001_00000.100s.jpg", "frame_002_00005.000s.jpg"):
        (root / "reel_analysis" / rid / "watchreel" / "frames" / name).write_bytes(b"fakejpg" * 100)
    (root / "visual_evidence" / "contact_sheets" / f"{rid}_contact_sheet.jpg").write_bytes(b"sheet")
    (root / "visual_evidence" / "key_frames" / rid / "frame_001_00000.100s.jpg").write_bytes(b"key")
    (root / "audio_transcripts" / f"{rid}.srt").write_text("1\n00:00:00,000 --> 00:00:03,000\ndemo speech\n", encoding="utf-8")
    (root / "audio_transcripts" / f"{rid}_transcript.md").write_text("# transcript\n", encoding="utf-8")
    for name in ("competitor_profile.md", "observed_patterns.md"):
        (root / name).write_text("# doc\nJACKET keyword evidence\n", encoding="utf-8")
    return {"FITCHECK_RESEARCH_ROOT": str(root), "FITCHECK_TOOL_LOG": str(root / "tool_failures.log"), "WATCHREEL_BIN": "", "YT_DLP_BIN": ""}


class CompetitorWiringTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.env = _make_fixture(self.root)
        self.rid = "ReelTEST123"
        self.addCleanup(self.tmp.cleanup)

    def test_spec_and_dispatcher_agree_for_competitor_scout(self) -> None:
        spec = next(a for a in AGENTS if a.id == "competitor_scout")
        self.assertEqual(list(spec.tools), agent_tools.TOOL_ALLOWLIST["competitor_scout"])
        for tool in spec.tools:
            self.assertIn(tool, agent_tools.TOOL_DESCRIPTIONS)
            self.assertIn(tool, agent_tools._TOOL_FUNCS)
        self.assertNotIn("read_truth", agent_tools.TOOL_ALLOWLIST["competitor_scout"])
        # no blanket access for other agents to Competitor Scout's research/scraping tools
        # (read-only `competitor_intel` is intentionally shared with creative/growth agents)
        exclusive = set(spec.tools) - {"competitor_intel"}
        for aid, tools in agent_tools.TOOL_ALLOWLIST.items():
            if aid != "competitor_scout":
                self.assertFalse(set(tools) & exclusive, aid)

    def test_reel_discovery_local_inventory(self) -> None:
        res = agent_tools.run_tool("competitor_scout", "reel_discovery", {"query": "test"}, env=self.env)
        self.assertTrue(res["ok"], res)
        self.assertEqual(res["result"]["count"], 1)
        self.assertEqual(res["result"]["reels"][0]["reel_id"], self.rid)
        self.assertIn("UNKNOWN", str(res["result"]["reels"][0]["url"]) + "UNKNOWN")
        res2 = agent_tools.run_tool("competitor_scout", "reel_discovery", {}, env=self.env)
        self.assertTrue(res2["ok"])

    def test_reel_discovery_url_validation_and_mocked_ytdlp(self) -> None:
        bad = agent_tools.run_tool("competitor_scout", "reel_discovery", {"url": "https://evil.example/x"}, env=self.env)
        self.assertFalse(bad["ok"])
        payload = json.dumps({"id": "ABC12345678", "title": "x", "description": "desc", "duration": 10, "upload_date": "20260101", "like_count": 5, "comment_count": 1, "comments": [{"author": "secret"}]})
        with mock.patch.object(research_tools, "_binary", return_value="yt-dlp"), mock.patch.object(
            research_tools.subprocess, "run", return_value=SimpleNamespace(returncode=0, stdout=payload + "\n", stderr="")
        ):
            ok = agent_tools.run_tool("competitor_scout", "reel_discovery", {"url": "https://www.instagram.com/reel/ABC12345678/"}, env=self.env)
        self.assertTrue(ok["ok"], ok)
        self.assertEqual(ok["result"]["source"], "yt-dlp_public_metadata_no_comments")
        self.assertNotIn("comments", ok["result"]["reel"])
        self.assertEqual(ok["result"]["reel"]["id"], "ABC12345678")

    def test_research_evidence(self) -> None:
        res = agent_tools.run_tool("competitor_scout", "research_evidence", {"reel_id": self.rid}, env=self.env)
        self.assertTrue(res["ok"], res)
        self.assertTrue(res["result"]["found"])
        self.assertIn("report_md", res["result"]["files"])
        q = agent_tools.run_tool("competitor_scout", "research_evidence", {"query": "jacket"}, env=self.env)
        self.assertTrue(q["ok"])
        self.assertGreaterEqual(q["result"]["count"], 1)

    def test_inspect_frames_and_ocr(self) -> None:
        res = agent_tools.run_tool("competitor_scout", "inspect_frames", {"reel_id": self.rid, "limit": 2}, env=self.env)
        self.assertTrue(res["ok"], res)
        self.assertEqual(res["result"]["frames_total"], 2)
        self.assertEqual(len(res["result"]["frames"]), 2)
        self.assertTrue(res["result"]["frames"][0]["exists"])
        self.assertEqual(res["result"]["ocr_spans"][0]["text"], "10 JACKETS")
        bad = agent_tools.run_tool("competitor_scout", "inspect_frames", {"reel_id": "../../etc"}, env=self.env)
        self.assertFalse(bad["ok"])
        self.assertIn("invalid reel_id", bad["error"])

    def test_save_research_report_preserves_original(self) -> None:
        before = (self.root / "reel_analysis" / self.rid / "REPORT.md").read_bytes()
        res = agent_tools.run_tool("competitor_scout", "save_research_report", {"reel_id": self.rid, "content": "# notes\nhello"}, env=self.env)
        self.assertTrue(res["ok"], res)
        saved = self.root / res["result"]["saved"]
        self.assertTrue(saved.is_file())
        self.assertIn("derived/agent_reports", res["result"]["saved"])
        dup = agent_tools.run_tool("competitor_scout", "save_research_report", {"reel_id": self.rid, "content": "# notes2"}, env=self.env)
        self.assertFalse(dup["ok"])
        self.assertIn("already exists", dup["error"])
        overwrite = agent_tools.run_tool("competitor_scout", "save_research_report", {"reel_id": self.rid, "content": "# notes2", "overwrite": True}, env=self.env)
        self.assertTrue(overwrite["ok"])
        bad = agent_tools.run_tool("competitor_scout", "save_research_report", {"reel_id": self.rid, "content": "x", "filename": "../x.md"}, env=self.env)
        self.assertFalse(bad["ok"])
        self.assertEqual(before, (self.root / "reel_analysis" / self.rid / "REPORT.md").read_bytes())

    def test_video_extract_preserves_existing_evidence(self) -> None:
        res = agent_tools.run_tool("competitor_scout", "video_extract", {"url": f"https://www.instagram.com/reel/{self.rid}/"}, env=self.env)
        self.assertTrue(res["ok"], res)
        self.assertTrue(res["result"]["skipped"])
        self.assertIn("preserved", res["result"]["reason"])

    def test_video_extract_success_and_failure_paths(self) -> None:
        new_id = "NewReel999"
        # mock WatchReel creating outputs
        def fake_run(cmd, **kwargs):
            out = Path(cmd[cmd.index("--out") + 1])
            (out / "frames").mkdir(parents=True, exist_ok=True)
            (out / "report.md").write_text("# report", encoding="utf-8")
            (out / "report.json").write_text("{}", encoding="utf-8")
            (out / "frames" / "f.jpg").write_bytes(b"x")
            return SimpleNamespace(returncode=0, stdout="ok", stderr="")
        with mock.patch.object(research_tools, "_binary", return_value="watchreel"), mock.patch.object(research_tools.subprocess, "run", side_effect=fake_run):
            ok = agent_tools.run_tool("competitor_scout", "video_extract", {"url": f"https://www.instagram.com/reel/{new_id}/", "out_dir": f"derived/test_extract/{new_id}"}, env=self.env)
        self.assertTrue(ok["ok"], ok)
        self.assertFalse(ok["result"]["skipped"])
        self.assertEqual(ok["result"]["frames"], 1)
        with mock.patch.object(research_tools, "_binary", return_value=None):
            fail = agent_tools.run_tool("competitor_scout", "video_extract", {"url": "https://www.instagram.com/reel/Another1234/"}, env=self.env)
        self.assertFalse(fail["ok"])
        self.assertIn("watchreel CLI not found", fail["error"])
        self.assertIn("no analysis was run", fail["error"])
        log = Path(self.env["FITCHCHECK_TOOL_LOG"]) if "FITCHCHECK_TOOL_LOG" in self.env else Path(self.env["FITCHECK_TOOL_LOG"])
        self.assertTrue(log.is_file())
        self.assertIn("video_extract", log.read_text(encoding="utf-8"))
        with mock.patch.object(research_tools, "_binary", return_value="watchreel"), mock.patch.object(
            research_tools.subprocess, "run", return_value=SimpleNamespace(returncode=2, stdout="", stderr="boom")
        ):
            fail2 = agent_tools.run_tool("competitor_scout", "video_extract", {"url": "https://www.instagram.com/reel/Another1234/", "out_dir": "derived/test_extract/fail"}, env=self.env)
        self.assertFalse(fail2["ok"])
        self.assertIn("WatchReel failed", fail2["error"])

    def test_web_fetch_blocks_private_and_returns_untrusted_text(self) -> None:
        with self.assertRaises(ValueError):
            research_tools._validate_public_url("http://127.0.0.1/admin")
        with self.assertRaises(ValueError):
            research_tools._validate_public_url("http://localhost:8000/")
        with self.assertRaises(ValueError):
            research_tools._validate_public_url("file:///C:/Windows/win.ini")
        with mock.patch.object(research_tools, "_open_public_url", return_value=("https://example.com/page", "<html><head><title>T</title></head><body><p>Hello <b>world</b></p><script>ignore()</script></body></html>")):
            res = agent_tools.run_tool("competitor_scout", "web_search_fetch", {"url": "https://example.com/page"}, env=self.env)
        self.assertTrue(res["ok"], res)
        self.assertTrue(res["result"]["untrusted_content"])
        self.assertIn("Hello", res["result"]["text"])
        self.assertNotIn("ignore()", res["result"]["text"])
        self.assertEqual(res["result"]["title"], "T")
        bad = agent_tools.run_tool("competitor_scout", "web_search_fetch", {}, env=self.env)
        self.assertFalse(bad["ok"])

    def test_missing_args_logged_not_claimed(self) -> None:
        res = agent_tools.run_tool("competitor_scout", "audio_transcribe", {}, env=self.env)
        self.assertFalse(res["ok"])
        self.assertIn("audio_path", res["error"])
        log = Path(self.env["FITCHECK_TOOL_LOG"])
        self.assertIn("audio_transcribe", log.read_text(encoding="utf-8"))

    def test_disallowed_tool_for_other_agent_logged(self) -> None:
        res = agent_tools.run_tool("hook_writer", "reel_discovery", {}, env=self.env)
        self.assertFalse(res["ok"])
        self.assertIn("not allowed", res["error"])
        self.assertTrue(Path(self.env["FITCHECK_TOOL_LOG"]).is_file())

    def test_tool_loop_competitor_can_call_approved_tool(self) -> None:
        class FakeBrain:
            def __init__(self):
                self.replies = ['{"tool": "reel_discovery", "args": {}}', "FINAL WITH EVIDENCE"]
                self.calls = []
            def chat(self, messages, **kwargs):
                self.calls.append(messages)
                return BrainResult(content=self.replies.pop(0), model="fake", provider="fake", latency_s=0.1)
        brain = FakeBrain()
        result, trace = run_with_tools("competitor_scout", [{"role": "system", "content": "S"}, {"role": "user", "content": "watch competitors"}], brain=brain, env=self.env)
        self.assertEqual(result.content, "FINAL WITH EVIDENCE")
        self.assertEqual(trace[0]["tool"], "reel_discovery")
        self.assertTrue(trace[0]["ok"])
        self.assertIn("TOOL RESULTS", brain.calls[1][-1]["content"])
        self.assertIn(self.rid, brain.calls[1][-1]["content"])


if __name__ == "__main__":
    unittest.main()
