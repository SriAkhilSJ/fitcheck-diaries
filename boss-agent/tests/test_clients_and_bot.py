"""Offline tests for the FitCheck clients, Telegram bot and agent org.

Run from the repo root:  python -m unittest discover -s boss-agent/tests -v
No network calls are made here.
"""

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

from boss_agent.agent_specs import AGENTS, HUMAN_REFERENCES, get_agent, human_reference, render_all_markdown  # noqa: E402
from boss_agent.cuelinks import CuelinksClient, CuelinksError  # noqa: E402
from boss_agent.env import get as env_get  # noqa: E402
from boss_agent.env import parse_env_text, set_env_value  # noqa: E402
from boss_agent.telegram import (  # noqa: E402
    KNOWN_GATES,
    TelegramBossBot,
    approval_keyboard,
    render_run_summary,
)
from boss_agent.velona import VelonaClient, VelonaError  # noqa: E402

RESEARCH = ROOT.parent / "compititor-research"


class FakeResponse:
    def __init__(self, payload: dict):
        self._data = json.dumps(payload).encode("utf-8")

    def read(self) -> bytes:
        return self._data

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


class EnvTests(unittest.TestCase):
    def test_parse_env_text_handles_comments_quotes_and_spaces(self) -> None:
        parsed = parse_env_text(
            "# comment\nA=1\nB = two words \nC=\"quoted\"\nD='single'\nexport E=5\nBAD LINE\n"
        )
        self.assertEqual(parsed, {"A": "1", "B": "two words", "C": "quoted", "D": "single", "E": "5"})

    def test_set_env_value_replaces_and_appends(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / ".env"
            p.write_text("# x\nTELEGRAM_OWNER_CHAT_ID=\nOTHER=1\n", encoding="utf-8")
            set_env_value("TELEGRAM_OWNER_CHAT_ID", "12345", p)
            set_env_value("NEW_KEY", "abc", p)
            self.assertEqual(env_get("TELEGRAM_OWNER_CHAT_ID", env_path=p), "12345")
            self.assertEqual(env_get("NEW_KEY", env_path=p), "abc")
            text = p.read_text(encoding="utf-8")
            self.assertEqual(text.count("TELEGRAM_OWNER_CHAT_ID=12345"), 1)
            self.assertIn("OTHER=1", text)


class VelonaClientTests(unittest.TestCase):
    def test_missing_key_raises(self) -> None:
        with self.assertRaises(VelonaError):
            VelonaClient(api_key="", model="z-ai/glm-5.3-flash")
        with self.assertRaises(VelonaError):
            VelonaClient(api_key="key_x", model="")

    def test_chat_payload_and_parsing(self) -> None:
        client = VelonaClient(api_key="key_test", model="z-ai/glm-5.3-flash", base_url="https://velona.in/v1")
        payload = {
            "model": "z-ai/glm-5.3-flash",
            "choices": [{"message": {"role": "assistant", "content": "Hinglish hook here"}, "finish_reason": "stop"}],
            "usage": {"prompt_tokens": 12, "completion_tokens": 8, "total_tokens": 20},
        }
        with mock.patch("boss_agent.velona.urllib.request.urlopen", return_value=FakeResponse(payload)) as urlopen:
            result = client.ask("Write a hook", system="You are a hook writer", max_tokens=333)
        self.assertEqual(result.content, "Hinglish hook here")
        self.assertEqual(result.model, "z-ai/glm-5.3-flash")
        self.assertEqual(result.usage["total_tokens"], 20)
        sent = urlopen.call_args[0][0]
        self.assertEqual(sent.full_url, "https://velona.in/v1/chat/completions")
        self.assertEqual(sent.get_header("Authorization"), "Bearer key_test")
        body = json.loads(sent.data.decode("utf-8"))
        self.assertEqual(body["model"], "z-ai/glm-5.3-flash")
        self.assertEqual(body["max_tokens"], 333)
        self.assertEqual(body["messages"][0]["role"], "system")

    def test_chat_sends_reasoning_effort_default_and_can_disable(self) -> None:
        payload = {"choices": [{"message": {"role": "assistant", "content": "ok"}, "finish_reason": "stop"}], "usage": {"total_tokens": 1}}
        client = VelonaClient(api_key="key_test", model="z-ai/glm-5.3-flash")
        with mock.patch("boss_agent.velona.urllib.request.urlopen", return_value=FakeResponse(payload)) as urlopen:
            client.ask("hi")
        body = json.loads(urlopen.call_args[0][0].data.decode("utf-8"))
        self.assertEqual(body.get("reasoning_effort"), "low")
        client2 = VelonaClient(api_key="key_test", model="z-ai/glm-5.3-flash", reasoning_effort=None)
        with mock.patch("boss_agent.velona.urllib.request.urlopen", return_value=FakeResponse(payload)) as urlopen2:
            client2.ask("hi")
        body2 = json.loads(urlopen2.call_args[0][0].data.decode("utf-8"))
        self.assertNotIn("reasoning_effort", body2)

    def test_list_models_parses_data_ids(self) -> None:
        client = VelonaClient(api_key="key_test", model="z-ai/glm-5.3-flash")
        payload = {"data": [{"id": "z-ai/glm-5.3"}, {"id": "z-ai/glm-5.3-flash"}]}
        with mock.patch("boss_agent.velona.urllib.request.urlopen", return_value=FakeResponse(payload)):
            ids = client.list_models()
        self.assertIn("z-ai/glm-5.3-flash", ids)


class CuelinksClientTests(unittest.TestCase):
    def setUp(self) -> None:
        self.client = CuelinksClient(api_key="test-key")

    def test_missing_key_raises(self) -> None:
        with self.assertRaises(CuelinksError):
            CuelinksClient(api_key="")

    def test_search_filters_social_country_and_name(self) -> None:
        rows = [
            {"id": 1, "name": "Flipkart", "countries": [{"iso": "IN"}], "social_media_publishers_allowed": True, "access_status": "not_applied", "payout_type": "Per Sale(%)", "payout": "6.0", "payout_currency": "INR", "cookie_duration": "30 minutes", "categories": [{"name": "Fashion"}]},
            {"id": 2, "name": "Meesho", "countries": [{"iso": "IN"}], "social_media_publishers_allowed": False, "access_status": "open", "payout_type": "Per Sale(%)", "payout": "1.5", "payout_currency": "INR", "cookie_duration": "30 Days", "categories": []},
            {"id": 3, "name": "Flipkart US", "countries": [{"iso": "US"}], "social_media_publishers_allowed": True, "access_status": "open", "payout_type": "CPC", "payout": "1", "payout_currency": "USD", "cookie_duration": "1 day", "categories": []},
            {"id": 4, "name": "Myntra", "countries": [{"iso": "IN"}], "social_media_publishers_allowed": True, "access_status": "not_applied", "payout_type": "Per Sale(%)", "payout": "7.13", "payout_currency": "INR", "cookie_duration": "1day", "categories": [{"name": "Fashion"}]},
        ]
        with mock.patch.object(self.client, "_request", return_value={"data": rows, "meta": {"total_pages": 1}}):
            flip = self.client.search_campaigns("flip", country="IN", social_only=True)
            all_in = self.client.search_campaigns("", country="IN")
        self.assertEqual([r["name"] for r in flip], ["Flipkart"])
        self.assertEqual(sorted(r["name"] for r in all_in), ["Flipkart", "Meesho", "Myntra"])
        # Meesho is present but social is false - the filter must exclude it for Instagram.
        self.assertNotIn("Meesho", [r["name"] for r in flip])
        self.assertEqual(flip[0]["countries"], ["IN"])

    def test_convert_link_reads_data_object(self) -> None:
        data = {"tracking_url": "https://linksredirect.com/?cid=1", "original_url": "https://www.myntra.com/x", "affiliated": False, "campaign": {"id": 101, "name": "Myntra"}}
        with mock.patch.object(self.client, "_request", return_value={"data": data}) as req:
            out = self.client.convert_link("https://www.myntra.com/x", subid="ig_d01_dm")
        self.assertFalse(out["affiliated"])
        self.assertEqual(out["campaign"]["name"], "Myntra")
        req.assert_called_once_with("POST", "/links/convert", payload={"url": "https://www.myntra.com/x", "shorten": False, "subid": "ig_d01_dm"})

    def test_convert_affiliated_raises_when_not_approved(self) -> None:
        data = {"tracking_url": "https://linksredirect.com/?cid=1", "affiliated": False, "campaign": {"name": "Flipkart"}}
        with mock.patch.object(self.client, "_request", return_value={"data": data}):
            with self.assertRaises(CuelinksError) as ctx:
                self.client.convert_affiliated("https://www.flipkart.com/")
        self.assertIn("NOT affiliated", str(ctx.exception))

    def test_convert_affiliated_returns_when_approved(self) -> None:
        data = {"tracking_url": "https://linksredirect.com/?cid=1", "affiliated": True, "campaign": {"name": "Myntra"}}
        with mock.patch.object(self.client, "_request", return_value={"data": data}):
            out = self.client.convert_affiliated("https://www.myntra.com/x")
        self.assertTrue(out["affiliated"])

    def test_request_access_posts_promotion_details(self) -> None:
        response = {"data": {"id": 9934, "campaign_id": 1, "status": "pending"}}
        with mock.patch.object(self.client, "_request", return_value=response) as req:
            out = self.client.request_access(1, promotion_details="Instagram Reels")
        self.assertEqual(out["status"], "pending")
        req.assert_called_once_with("POST", "/campaigns/1/request_access", payload={"promotion_details": "Instagram Reels"})


class FakeTelegramAPI:
    def __init__(self) -> None:
        self.sent: list[tuple] = []
        self.edits: list[tuple] = []
        self.answered: list[tuple] = []
        self.deleted: list[tuple] = []

    def send_message(self, chat_id, text, reply_markup=None):
        self.sent.append((chat_id, text, reply_markup))
        return {"message_id": len(self.sent)}

    def edit_message_text(self, chat_id, message_id, text, reply_markup=None):
        self.edits.append((chat_id, message_id, text, reply_markup))
        return True

    def delete_message(self, chat_id, message_id):
        self.deleted.append((chat_id, message_id))
        return True

    def answer_callback(self, callback_id, text=""):
        self.answered.append((callback_id, text))
        return True


class TelegramBotTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        tmp = Path(self.tmp.name)
        self.env_path = tmp / ".env"
        self.env_path.write_text("TELEGRAM_BOT_TOKEN=x\nTELEGRAM_OWNER_CHAT_ID=\n", encoding="utf-8")
        self.state_path = tmp / "state.json"
        self.api = FakeTelegramAPI()
        self.run_calls: list[tuple] = []

        def runner(week, approvals, *, research_dir, out_dir):
            self.run_calls.append((week, set(approvals)))
            return {
                "run_dir": str(Path(tmp) / f"week-{week}-run"),
                "week": week,
                "counts": {"DONE": 53, "BLOCKED_APPROVAL": 21, "BLOCKED_CONNECTOR": 14},
                "blocked": [
                    {"step": "d1-truth", "connector": "playwright_browser", "status": "BLOCKED_APPROVAL", "detail": "gate"},
                    {"step": "d1-publish", "connector": "instagram_publish", "status": "BLOCKED_CONNECTOR", "detail": "needs_auth"},
                ],
                "gates": sorted(approvals),
            }

        self.bot = TelegramBossBot(
            self.api, env_path=self.env_path, state_path=self.state_path, runner=runner, clock=lambda: 1_000_000.0
        )

    def _msg(self, chat_id: int, text: str) -> None:
        self.bot.handle_update({"update_id": 1, "message": {"chat": {"id": chat_id}, "text": text}})

    def test_pairing_code_exists_and_strangers_cannot_run(self) -> None:
        code = self.bot.state["pairing_code"]
        self.assertEqual(len(code), 6)
        self._msg(999, "/run")
        self.assertEqual(self.run_calls, [])
        self.assertIn("Pair this chat first", self.api.sent[-1][1])
        self._msg(999, "/pair WRONG")
        self.assertIsNone(self.bot.owner_chat_id)
        self.assertIn("Wrong pairing code", self.api.sent[-1][1])

    def test_pair_binds_owner_and_writes_env(self) -> None:
        code = self.bot.state["pairing_code"]
        self._msg(555, f"/pair {code.lower()}")
        self.assertEqual(self.bot.owner_chat_id, 555)
        self.assertIn("TELEGRAM_OWNER_CHAT_ID=555", self.env_path.read_text(encoding="utf-8"))
        self._msg(555, "/help")
        self.assertIn("/run [week]", self.api.sent[-1][1])
        # A different chat is refused even with the old code gone.
        self._msg(777, "/status")
        self.assertIn("Not authorised", self.api.sent[-1][1])
        self._msg(777, "/pair ANY")
        self.assertEqual(self.bot.owner_chat_id, 555)

    def _pair(self) -> None:
        self._msg(555, f"/pair {self.bot.state['pairing_code']}")

    def test_run_and_approval_callback_reruns_with_gate(self) -> None:
        self._pair()
        self._msg(555, "/run 2")
        self.assertEqual(self.run_calls[-1], (2, set()))
        summary = self.api.sent[-1][1]
        self.assertIn("Week 2 — drafts only", summary)
        self.assertIn("nothing published", summary)
        self.assertIn("Blocked connectors: instagram_publish", summary)
        self.assertIn("Next gate: product_truth", summary)
        keyboard = self.api.sent[-1][2]
        flat = [btn["callback_data"] for row in keyboard["inline_keyboard"] for btn in row]
        self.assertEqual(flat, ["g:approve:product_truth", "g:deny:product_truth"])
        self.assertNotIn("✅", summary)
        old_message_id = self.bot.state["summary_message_id"]

        cb = {
            "id": "cb1",
            "data": "g:approve:product_truth",
            "message": {"chat": {"id": 555}, "message_id": old_message_id, "text": summary},
        }
        self.bot.handle_update({"update_id": 2, "callback_query": cb})
        self.assertIn("product_truth", self.bot.state["approved_gates"])
        self.assertEqual(self.run_calls[-1], (2, {"product_truth"}))
        self.assertEqual(self.api.answered[-1][0], "cb1")
        # old summary (with its buttons) is removed; the new one offers only the next gate
        self.assertIn((555, old_message_id), self.api.deleted)
        new_keyboard = self.api.sent[-1][2]
        new_flat = [btn["callback_data"] for row in new_keyboard["inline_keyboard"] for btn in row]
        self.assertEqual(new_flat, ["g:approve:media_generation", "g:deny:media_generation"])

    def test_manual_approve_and_reject_commands(self) -> None:
        self._pair()
        self._msg(555, "/approve product_truth")
        self.assertIn("product_truth", self.bot.state["approved_gates"])
        self._msg(555, "/reject product_truth")
        self.assertNotIn("product_truth", self.bot.state["approved_gates"])
        self._msg(555, "/approve nonsense")
        self.assertIn("Unknown gate", self.api.sent[-1][1])

    def test_ask_routes_goal_through_orchestrator(self) -> None:
        self._pair()
        with mock.patch.object(self.bot, "_route_goal", return_value="Assign: outfit_planner -> 5 looks") as rg:
            self._msg(555, "/ask plan next week with 2 verified looks")
        self.assertIn("DRAFT", self.api.sent[-1][1])
        self.assertIn("Assign: outfit_planner", self.api.sent[-1][1])
        self.assertIn("plan next week", self.bot.state["last_ask"]["goal"])
        self._msg(777, "/ask hack the plan")
        self.assertIn("Not authorised", self.api.sent[-1][1])

    def test_route_goal_builds_prompt_with_roster(self) -> None:
        fake_client = mock.MagicMock()
        fake_client.chat.return_value = SimpleNamespace(content="PLAN: use outfit_planner + ai_lookbook_producer")
        with mock.patch("boss_agent.text_brain.TextBrain.for_agent", return_value=fake_client):
            plan = self.bot._route_goal("draft week 2")
        self.assertIn("PLAN", plan)
        msgs = fake_client.chat.call_args[0][0]
        self.assertEqual(msgs[0]["role"], "system")
        self.assertIn("Orchestrator", msgs[0]["content"])
        self.assertIn("ai_lookbook_producer", msgs[1]["content"])
        self.assertIn("draft week 2", msgs[1]["content"])

    def test_auto_schedule_runs_once_when_due(self) -> None:
        self._pair()
        import datetime as _dt
        due = _dt.datetime(2026, 12, 21, 2, 5, tzinfo=_dt.timezone.utc).timestamp()  # Monday 07:35 IST
        self.bot.clock = lambda: due
        self.bot.state["auto_schedule"].update({"enabled": True, "weekday": 0, "time": "07:30", "tz_offset_min": 330, "last_run_date": ""})
        self.bot._maybe_auto_run()
        msgs = [m[1] for m in self.api.sent]
        self.assertTrue(any("Scheduled weekly run" in m for m in msgs))
        n = len(self.run_calls)
        self.assertGreaterEqual(n, 1)
        self.assertEqual(self.bot.state["auto_schedule"]["last_run_date"], "2026-12-21")
        self.bot._maybe_auto_run()
        self.assertEqual(len(self.run_calls), n)

    def test_auto_command_toggle_and_status(self) -> None:
        self._pair()
        self._msg(555, "/auto off")
        self.assertFalse(self.bot.state["auto_schedule"]["enabled"])
        self._msg(555, "/auto on")
        self.assertTrue(self.bot.state["auto_schedule"]["enabled"])
        self._msg(555, "/auto set 6 19:45")
        self.assertEqual(self.bot.state["auto_schedule"]["weekday"], 6)
        self.assertEqual(self.bot.state["auto_schedule"]["time"], "19:45")
        self._msg(555, "/auto")
        self.assertIn("Sun at 19:45 IST", self.api.sent[-1][1])

    def test_plan_reads_calendar_for_week(self) -> None:
        self._pair()
        self._msg(555, "/plan 1")
        text = self.api.sent[-1][1]
        self.assertIn("Week 1 plan", text)
        self.assertIn("Day 1", text)
        self.assertIn("Day 7", text)

    def test_approval_keyboard_omits_already_approved(self) -> None:
        kb = approval_keyboard({"product_truth"})
        flat = [btn["callback_data"] for row in kb["inline_keyboard"] for btn in row]
        self.assertNotIn("g:approve:product_truth", flat)
        self.assertIn("g:approve:media_generation", flat)
        self.assertEqual(len(flat), 2)
        # external_publish is offered once the earlier gates are approved (still owner-only)
        kb2 = approval_keyboard({"product_truth", "media_generation", "edit_export"})
        flat2 = [btn["callback_data"] for row in kb2["inline_keyboard"] for btn in row]
        self.assertIn("g:approve:external_publish", flat2)
        self.assertIsNone(approval_keyboard({"product_truth", "media_generation", "edit_export", "external_publish"}))


class AgentOrgTests(unittest.TestCase):
    def test_nineteen_roles_unique(self) -> None:
        self.assertEqual(len(AGENTS), 19)
        ids = [a.id for a in AGENTS]
        self.assertEqual(len(set(ids)), 19)
        self.assertEqual(ids[0], "orchestrator")
        self.assertEqual(get_agent("compliance_checker").name, "Compliance Checker (QA Auditor included)")
        self.assertEqual(get_agent("ai_lookbook_producer").name, "AI Lookbook Producer")

    def test_playbook_refs_exist_in_research(self) -> None:
        available_files = {p.name[:2] for p in RESEARCH.glob("*.md")}
        for spec in AGENTS:
            self.assertTrue(spec.playbooks, spec.id)
            for ref in spec.playbooks:
                self.assertIn(ref, available_files, f"{spec.id} references missing playbook {ref}")

    def test_system_prompt_carries_shared_guardrails(self) -> None:
        for spec in AGENTS:
            prompt = spec.system_prompt()
            self.assertIn("[VERIFIED]", prompt)
            self.assertIn("Never fabricate", prompt)
            self.assertIn("ASCI disclosure", prompt)
            self.assertIn(spec.gate, prompt)
            self.assertGreater(len(prompt), 700)

    def test_generated_docs_exist_and_match_roster(self) -> None:
        docs = sorted((ROOT / "agents").glob("*.md"))
        self.assertEqual(len(docs), 19)
        rendered = render_all_markdown()
        self.assertEqual(set(rendered), {a.id for a in AGENTS})
        self.assertIn("## System prompt", rendered["product_sourcer"])
        self.assertIn("UNKNOWN", rendered["product_sourcer"])

    def test_no_auto_publish_role_language(self) -> None:
        joined = " ".join(a.system_prompt() for a in AGENTS).lower()
        self.assertIn("human publishes", joined)
        self.assertNotIn("publish automatically", joined)

    def test_hire_a_human_references_cover_every_role(self) -> None:
        self.assertEqual(set(HUMAN_REFERENCES), {a.id for a in AGENTS})
        for aid, ref in HUMAN_REFERENCES.items():
            self.assertRegex(str(ref["url"]), r"^https://www\.youtube\.com/watch\?v=[A-Za-z0-9_-]+$", aid)
            self.assertTrue(ref["title"], aid)
            self.assertTrue(ref["covers"] and ref["add"], aid)
            self.assertGreaterEqual(int(ref["match"]), 80, aid)
            self.assertLessEqual(int(ref["match"]), 100, aid)
        # no single tutorial teaches 100% of the full skill (guardrail layer is ours)
        self.assertTrue(all(int(r["match"]) < 100 for r in HUMAN_REFERENCES.values()))
        self.assertGreaterEqual(sum(1 for r in HUMAN_REFERENCES.values() if int(r["match"]) >= 95), 4)
        self.assertEqual(human_reference("hook_writer")["match"], 95)

    def test_retrained_roles_carry_new_rules_and_bad_examples(self) -> None:
        hw = get_agent("hook_writer").system_prompt()
        self.assertIn("Public content is price-free", hw)
        self.assertNotIn("Copy prices exactly", hw)
        self.assertIn("under [amount]", hw)  # rejected price-bait pattern is named in the prompt
        sc = get_agent("scriptwriter").system_prompt()
        self.assertIn("One CTA only", sc)
        self.assertIn("Follow for more", sc)
        cs = get_agent("competitor_scout").system_prompt()
        self.assertIn("count with sample size", cs)
        self.assertIn("Passing example", get_agent("merchant_relations").system_prompt())

    def test_india_domain_rules_are_in_the_prompts(self) -> None:
        self.assertIn("exact live listing", get_agent("product_sourcer").system_prompt())
        self.assertIn("India-relevant styling rules", get_agent("outfit_planner").system_prompt())
        self.assertIn("hostel/flat", get_agent("storyboarder").system_prompt())
        for aid in ("hook_writer", "scriptwriter", "caption_seo"):
            self.assertIn("never call the outfit, viewer or product 'cheap'", get_agent(aid).system_prompt(), aid)
        doc = RESEARCH / "audit" / "hire-a-human-test-india-domain.md"
        self.assertTrue(doc.exists())
        text = doc.read_text(encoding="utf-8")
        for vid in ("wLnfUdhPNYo", "ENF9Bn3RK3g", "uKywetxnpiY", "iGVpGecU7mY", "K5CoVFNvn78", "ArAcYEuBJbU", "b4oL1E56Dik", "X9BwQkAIrtE"):
            self.assertIn(vid, text)

    def test_faceless_channel_rules_are_in_every_prompt(self) -> None:
        for spec in AGENTS:
            prompt = spec.system_prompt()
            self.assertIn("The channel is faceless", prompt, spec.id)
            self.assertIn("Faceless channel: no face, eyes or identity", prompt, spec.id)
            self.assertNotIn("face of the account", prompt, spec.id)
        self.assertIn("flat-lay / hanger / neck-down on-body", get_agent("storyboarder").system_prompt())
        self.assertIn("voiceover/text-on-screen", get_agent("scriptwriter").system_prompt())
        self.assertIn("faceless channel rule", get_agent("compliance_checker").system_prompt())
        self.assertIn("chin-down on-body crop", get_agent("outfit_planner").system_prompt())
        self.assertIn("never add a face reveal", get_agent("editor_copilot").system_prompt())
        self.assertTrue((RESEARCH / "19-faceless-channel-playbook.md").exists())
        for path in sorted((ROOT / "agents").glob("*.md")):
            self.assertIn("Faceless channel", path.read_text(encoding="utf-8"), path.name)

    def test_ai_lookbook_rules_are_in_the_prompts(self) -> None:
        self.assertIn("AI Lookbook mode (format T11)", get_agent("outfit_planner").system_prompt())
        self.assertIn("AI Lookbook hook (format T11)", get_agent("hook_writer").system_prompt())
        self.assertIn("AI Lookbook script (format T11", get_agent("scriptwriter").system_prompt())
        self.assertIn("AI Lookbook storyboard (format T11", get_agent("storyboarder").system_prompt())
        self.assertIn("AI Lookbook edit (format T11)", get_agent("editor_copilot").system_prompt())
        self.assertIn("AI Lookbook caption (format T11)", get_agent("caption_seo").system_prompt())
        self.assertIn("AI lookbook visual presented as a real photo", get_agent("compliance_checker").system_prompt())
        for spec in AGENTS:
            self.assertIn("AI-generated concept visuals of a featureless faceless male model", spec.system_prompt(), spec.id)
        self.assertTrue((RESEARCH / "20-ai-lookbook-format.md").exists())

    def test_course_lessons_are_taught_to_agents(self) -> None:
        from boss_agent.course_lessons import COURSE_LESSONS

        self.assertGreaterEqual(len(COURSE_LESSONS), 12)
        for aid in (
            "ai_lookbook_producer", "outfit_planner", "storyboarder", "editor_copilot", "hook_writer",
            "scriptwriter", "caption_seo", "dm_concierge", "community_manager", "analyst",
            "compliance_checker", "orchestrator",
        ):
            self.assertIn(aid, COURSE_LESSONS)
            self.assertGreaterEqual(len(COURSE_LESSONS[aid]), 2, aid)
            self.assertIn("Course lessons (wearing.diaries Method", get_agent(aid).system_prompt(), aid)
        # key lesson content made it into the prompts
        self.assertIn("10 jackets, 10 mauke", get_agent("hook_writer").system_prompt())
        self.assertIn("Galti no.X", get_agent("storyboarder").system_prompt())
        self.assertIn("auto dm send", get_agent("caption_seo").system_prompt())
        self.assertIn("STYLE-CREAM", get_agent("ai_lookbook_producer").system_prompt())
        # lesson packs exist
        modules = RESEARCH / "course-wearing-diaries" / "modules"
        for n in range(1, 6):
            self.assertTrue(list(modules.glob(f"M{n}-*.md")), f"M{n} missing")
        # cards carry the course section
        cards_with_course = 0
        for path in sorted((ROOT / "agents").glob("*.md")):
            if "## Course lessons (wearing.diaries Method)" in path.read_text(encoding="utf-8"):
                cards_with_course += 1
        self.assertEqual(cards_with_course, len(COURSE_LESSONS))

    def test_role_cards_carry_hire_a_human_section(self) -> None:
        for path in sorted((ROOT / "agents").glob("*.md")):
            text = path.read_text(encoding="utf-8")
            self.assertIn("## Hire-a-Human test", text, path.name)
        audit = RESEARCH / "audit" / "hire-a-human-test.md"
        self.assertTrue(audit.exists())
        audit_text = audit.read_text(encoding="utf-8")
        for a in AGENTS:
            self.assertIn(a.id, audit_text)


if __name__ == "__main__":
    unittest.main()
