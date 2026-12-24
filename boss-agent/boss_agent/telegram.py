"""Telegram owner interface for the FitCheck boss agent (stdlib only).

Design:
* Long polling against the official Bot API (no webhook / public URL needed).
* One-time pairing code printed on startup binds the owner chat when
  TELEGRAM_OWNER_CHAT_ID is empty; the bound chat id is saved to state and .env.
* Every other chat is refused (private bot).
* Owner commands: /plan, /run [week], /approvals, /approve <gate>,
  /reject <gate>, /connectors, /status, /help.
* Run summaries carry inline buttons so the owner can approve/reject gates;
  a gate only changes what the local cycle is allowed to queue next. No agent
  in this daemon ever publishes, sends a DM or spends money.
"""

from __future__ import annotations

import json
import secrets
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable

from .env import ENV_PATH, load_env, set_env_value
from .registry import Registry

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_STATE_PATH = ROOT / "state" / "telegram_state.json"
PAIRING_TTL_S = 30 * 60
KNOWN_GATES = ("product_truth", "media_generation", "edit_export", "external_publish")
ACTIONABLE_GATES = ("product_truth", "media_generation", "edit_export", "external_publish")
CODE_ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
HELP_TEXT = (
    "FitCheck boss commands:\n"
    "/plan [week] — show the week plan\n"
    "/run [week] — draft the week (local only)\n"
    "/approvals — show gates\n"
    "/approve <gate> · /reject <gate>\n"
    "/ask <goal> — Orchestrator routes a goal to specialists\n"
    "/products — Affiliate Ops product shortlist · /pick <id> · /skip <id>\n"
    "/link <id> <url> — save an affiliate link (Earnly/Cuelinks) · /links — saved links\n"
    "/dm_pack — copy-paste DM replies + follow-gate message\n"
    "/autonomy — product-selection canary level + learned preferences\n"
    "/reel — run the content team for a Reel draft (draft only)\n"
    "/publish [dry|status] — publish the approved Reel release (needs /approve external_publish)\n"
    "/health — system health check (live, read-only)\n"
    "/auto [on|off|set <0-6> <HH:MM>|status] — scheduled weekly run (default Mon 07:30 IST)\n"
    "/connectors — connector status\n"
    "/status — latest run + config\n"
    "/help — this list"
)


class TelegramError(RuntimeError):
    pass


class TelegramAPI:
    """Thin wrapper around https://api.telegram.org/bot<token>/<method>."""

    def __init__(self, token: str, *, timeout: int = 35) -> None:
        if not token:
            raise TelegramError("TELEGRAM_BOT_TOKEN is missing in boss-agent/.env")
        self._token = token
        self.timeout = timeout

    def _redact(self, text: str) -> str:
        return text.replace(self._token, "[redacted]") if self._token else text

    def call(self, method: str, params: dict[str, Any] | None = None, *, timeout: int | None = None) -> Any:
        url = f"https://api.telegram.org/bot{self._token}/{method}"
        data = json.dumps(params or {}).encode("utf-8")
        request = urllib.request.Request(
            url,
            data=data,
            headers={"Content-Type": "application/json", "User-Agent": "fitcheck-boss-agent/2.0"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=timeout or self.timeout) as response:
                raw = response.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as exc:
            body = ""
            try:
                body = exc.read().decode("utf-8", errors="replace")
            except Exception:  # noqa: BLE001
                pass
            raise TelegramError(f"Telegram {method} HTTP {exc.code}: {self._redact(body)[:300]}") from exc
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            raise TelegramError(f"Telegram {method} failed: {type(exc).__name__}: {exc}") from exc
        try:
            parsed = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise TelegramError(f"Telegram {method} returned non-JSON") from exc
        if not parsed.get("ok"):
            raise TelegramError(f"Telegram {method} error: {parsed.get('description')}")
        return parsed.get("result")

    def get_me(self) -> dict[str, Any]:
        return self.call("getMe")

    def get_updates(self, offset: int, timeout: int = 25) -> list[dict[str, Any]]:
        return self.call("getUpdates", {"offset": offset, "timeout": timeout, "allowed_updates": ["message", "callback_query"]}, timeout=timeout + 15) or []

    def send_message(self, chat_id: int, text: str, reply_markup: dict[str, Any] | None = None) -> dict[str, Any]:
        params: dict[str, Any] = {"chat_id": chat_id, "text": text[:4000], "disable_web_page_preview": True}
        if reply_markup:
            params["reply_markup"] = reply_markup
        return self.call("sendMessage", params)

    def edit_message_text(self, chat_id: int, message_id: int, text: str, reply_markup: dict[str, Any] | None = None) -> Any:
        params: dict[str, Any] = {"chat_id": chat_id, "message_id": message_id, "text": text[:4000], "disable_web_page_preview": True}
        if reply_markup:
            params["reply_markup"] = reply_markup
        return self.call("editMessageText", params)

    def answer_callback(self, callback_id: str, text: str = "") -> Any:
        return self.call("answerCallbackQuery", {"callback_query_id": callback_id, "text": text[:200]})

    def delete_message(self, chat_id: int, message_id: int) -> Any:
        return self.call("deleteMessage", {"chat_id": chat_id, "message_id": message_id})


def generate_pairing_code() -> str:
    return "".join(secrets.choice(CODE_ALPHABET) for _ in range(6))


def _now() -> float:
    return time.time()


def run_cycle_week(week: int, approvals: set[str], *, research_dir: Path, out_dir: Path) -> dict[str, Any]:
    """Run one local cycle (draft only) and return a JSON-serialisable summary."""
    from collections import Counter

    from .cycle import RunContext, build_week_steps, execute
    from .handlers import HANDLERS

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    run_dir = out_dir / f"week-{week}-{stamp}"
    run_dir.mkdir(parents=True, exist_ok=True)
    ctx = RunContext(
        run_dir=run_dir,
        research_dir=research_dir,
        registry=Registry.load(ROOT / "connectors.json"),
        approvals=set(approvals),
        week=week,
    )
    execute(ctx, build_week_steps(week), HANDLERS)
    counts = dict(Counter(r.status for r in ctx.results))
    blocked = [
        {"step": r.step.id, "connector": r.step.connector, "status": r.status, "detail": r.detail}
        for r in ctx.results
        if r.blocked
    ]
    return {"run_dir": str(run_dir), "week": week, "counts": counts, "blocked": blocked, "gates": sorted(approvals)}


def render_run_summary(result: dict[str, Any]) -> str:
    counts = result.get("counts") or {}
    lines = [
        f"Week {result.get('week')} — drafts only (nothing published)",
        f"Dir: {Path(result.get('run_dir', '')).name}",
        "Status: " + ", ".join(f"{k}={v}" for k, v in sorted(counts.items())),
    ]
    blocked_connector = sorted({b["connector"] for b in result.get("blocked", []) if b["status"] == "BLOCKED_CONNECTOR"})
    connector_gate = {
        "playwright_browser": "product_truth",
        "media_image": "media_generation",
        "hyperframes": "edit_export",
        "instagram_publish": "external_publish",
    }
    blocked_approval = sorted(
        {
            connector_gate.get(b["connector"], b["connector"])
            for b in result.get("blocked", [])
            if b["status"] == "BLOCKED_APPROVAL"
        }
    )
    if blocked_approval:
        lines.append("Pending gates: " + ", ".join(blocked_approval))
    if blocked_connector:
        lines.append("Blocked connectors: " + ", ".join(blocked_connector))
    gates = result.get("gates") or []
    lines.append("Approved: " + (", ".join(gates) if gates else "none"))
    return "\n".join(lines)


def approval_keyboard(approved: set[str]) -> dict[str, Any] | None:
    """One clean row for the next actionable gate (no emoji, no wall of buttons)."""
    for gate in ACTIONABLE_GATES:
        if gate not in approved:
            return {
                "inline_keyboard": [
                    [
                        {"text": f"Approve {gate}", "callback_data": f"g:approve:{gate}"},
                        {"text": "Deny", "callback_data": f"g:deny:{gate}"},
                    ]
                ]
            }
    return None


class TelegramBossBot:
    def __init__(
        self,
        api: TelegramAPI,
        *,
        env_path: Path = ENV_PATH,
        state_path: Path = DEFAULT_STATE_PATH,
        research_dir: Path | None = None,
        out_dir: Path | None = None,
        runner: Callable[..., dict[str, Any]] | None = None,
        reel_runner: Callable[..., str] | None = None,
        clock: Callable[[], float] = _now,
    ) -> None:
        self.api = api
        self.env_path = Path(env_path)
        self.state_path = Path(state_path)
        self.research_dir = Path(research_dir) if research_dir else ROOT.parent / "compititor-research"
        self.out_dir = Path(out_dir) if out_dir else ROOT / "runs"
        self.runner = runner or run_cycle_week
        self.reel_runner = reel_runner
        self.clock = clock
        self.state = self._load_state()
        self._apply_env_owner()

    # ------------------------------------------------------------------ state
    def _load_state(self) -> dict[str, Any]:
        state: dict[str, Any] = {}
        if self.state_path.exists():
            try:
                state = json.loads(self.state_path.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                state = {}
        state.setdefault("owner_chat_id", None)
        state.setdefault("pairing_code", None)
        state.setdefault("pairing_expires", 0)
        state.setdefault("approved_gates", [])
        state.setdefault("rejected_gates", [])
        state.setdefault("update_offset", 0)
        state.setdefault("last_week", 1)
        state.setdefault("last_run", None)
        state.setdefault("summary_chat_id", None)
        state.setdefault("summary_message_id", None)
        state.setdefault("approval_log", [])
        state.setdefault("audit", [])
        state.setdefault("last_ask", None)
        auto = state.setdefault("auto_schedule", {})
        auto.setdefault("enabled", True)
        auto.setdefault("weekday", 0)  # 0 = Monday
        auto.setdefault("time", "07:30")
        auto.setdefault("tz_offset_min", 330)  # IST
        auto.setdefault("last_run_date", "")
        return state

    def _save_state(self) -> None:
        self.state_path.parent.mkdir(parents=True, exist_ok=True)
        self.state_path.write_text(json.dumps(self.state, ensure_ascii=False, indent=2), encoding="utf-8")

    def _apply_env_owner(self) -> None:
        env = load_env(self.env_path, include_process=False)
        env_owner = str(env.get("TELEGRAM_OWNER_CHAT_ID", "")).strip()
        if env_owner.isdigit():
            self.state["owner_chat_id"] = int(env_owner)
        if not self.state.get("owner_chat_id"):
            if not self.state.get("pairing_code") or self.state.get("pairing_expires", 0) <= self.clock():
                self.state["pairing_code"] = generate_pairing_code()
                self.state["pairing_expires"] = self.clock() + PAIRING_TTL_S
                self._save_state()
                print(f"PAIRING CODE: {self.state['pairing_code']} (valid 30 min) — send /pair <code> to the bot in Telegram", flush=True)

    def _audit(self, event: str, **fields: Any) -> None:
        self.state.setdefault("audit", []).append({"ts": int(self.clock()), "event": event, **fields})
        self.state["audit"] = self.state["audit"][-200:]

    @property
    def owner_chat_id(self) -> int | None:
        value = self.state.get("owner_chat_id")
        try:
            return int(value) if value is not None else None
        except (TypeError, ValueError):
            return None

    def is_owner(self, chat_id: int | None) -> bool:
        return chat_id is not None and self.owner_chat_id == int(chat_id)

    # --------------------------------------------------------------- outbound
    def _send(self, chat_id: int, text: str, reply_markup: dict[str, Any] | None = None) -> None:
        self.api.send_message(chat_id, text, reply_markup)

    # ------------------------------------------------------------------ update
    def handle_update(self, update: dict[str, Any]) -> None:
        if "callback_query" in update:
            self._handle_callback(update["callback_query"])
        elif "message" in update:
            self._handle_message(update["message"])

    def _handle_message(self, message: dict[str, Any]) -> None:
        chat = message.get("chat") or {}
        chat_id = chat.get("id")
        text = (message.get("text") or "").strip()
        if chat_id is None or not text:
            return
        if not text.startswith("/"):
            if self.is_owner(chat_id):
                self._send(chat_id, "Use a command — /help for the list.")
            return
        command, _, arg = text.partition(" ")
        command = command.split("@")[0].lower()
        arg = arg.strip()

        if command == "/pair":
            self._cmd_pair(chat_id, arg)
            return
        if command in ("/start", "/help"):
            if self.is_owner(chat_id):
                self._send(chat_id, HELP_TEXT)
            elif self.owner_chat_id is None:
                self._send(chat_id, "This is a private FitCheck bot. Send /pair <code> with the code shown where the bot is running.")
            else:
                self._send(chat_id, "This is a private FitCheck bot.")
            return

        if not self.is_owner(chat_id):
            if self.owner_chat_id is None and command == "/run":
                self._send(chat_id, "Pair this chat first: /pair <code>.")
            else:
                # Do not reveal commands or state to strangers.
                self._audit("unauthorised", chat_id=chat_id, command=command)
                self._send(chat_id, "Not authorised.")
            return

        if command == "/status":
            self._cmd_status(chat_id)
        elif command == "/ask":
            self._cmd_ask(chat_id, arg)
        elif command == "/auto":
            self._cmd_auto(chat_id, arg)
        elif command == "/connectors":
            self._cmd_connectors(chat_id)
        elif command == "/plan":
            self._cmd_plan(chat_id, arg)
        elif command == "/run":
            self._cmd_run(chat_id, arg)
        elif command == "/approve":
            self._cmd_gate(chat_id, arg, True)
        elif command == "/reject":
            self._cmd_gate(chat_id, arg, False)
        elif command == "/approvals":
            self._cmd_approvals(chat_id)
        elif command == "/products":
            self._cmd_products(chat_id, arg)
        elif command == "/pick":
            self._cmd_product_decision(chat_id, arg, "pick")
        elif command == "/skip":
            self._cmd_product_decision(chat_id, arg, "skip")
        elif command == "/autonomy":
            self._cmd_autonomy(chat_id, arg)
        elif command == "/link":
            self._cmd_link(chat_id, arg)
        elif command == "/links":
            self._cmd_links(chat_id)
        elif command == "/dm_pack":
            self._cmd_dm_pack(chat_id)
        elif command == "/reel":
            self._cmd_reel(chat_id, arg)
        elif command == "/publish":
            self._cmd_publish(chat_id, arg)
        elif command == "/health":
            self._cmd_health(chat_id)
        else:
            self._send(chat_id, "Unknown command.\n" + HELP_TEXT)

    # ------------------------------------------------------------------ pairing
    def _cmd_pair(self, chat_id: int, code: str) -> None:
        if self.owner_chat_id is not None:
            if self.owner_chat_id == int(chat_id):
                self._send(chat_id, "This chat is already paired. /help for commands.")
            return
        expected = str(self.state.get("pairing_code") or "")
        if not expected or self.state.get("pairing_expires", 0) <= self.clock():
            self._send(chat_id, "Pairing code expired. Restart the bot to get a new one.")
            return
        if code.strip().upper() != expected.upper():
            self._audit("pair_failed", chat_id=chat_id)
            self._send(chat_id, "Wrong pairing code.")
            return
        self.state["owner_chat_id"] = int(chat_id)
        self.state["pairing_code"] = None
        self.state["pairing_expires"] = 0
        self._audit("paired", chat_id=chat_id)
        self._save_state()
        try:
            set_env_value("TELEGRAM_OWNER_CHAT_ID", str(chat_id), self.env_path)
        except OSError:
            pass
        self._send(chat_id, "Paired. This chat is now the FitCheck owner.\n" + HELP_TEXT)

    # ------------------------------------------------------------------ commands
    def _cmd_status(self, chat_id: int) -> None:
        from .text_brain import parse_providers

        registry = Registry.load(ROOT / "connectors.json")
        env = load_env(self.env_path, include_process=False)
        lines = [
            "FitCheck status",
            "Connectors: " + ", ".join(f"{k}={v}" for k, v in sorted(registry.summary().items())),
            "Text brain: " + (", ".join(parse_providers(env)) or "(none)"),
            "Approved gates: " + (", ".join(self.state["approved_gates"]) or "none"),
        ]
        last = self.state.get("last_run")
        if last:
            lines.append(f"Last run: week {last.get('week')} → {Path(last.get('run_dir', '')).name}")
            lines.append("Status: " + ", ".join(f"{k}={v}" for k, v in sorted((last.get("counts") or {}).items())))
        else:
            lines.append("Last run: none yet — send /run")
        self._send(chat_id, "\n".join(lines))

    def _cmd_connectors(self, chat_id: int) -> None:
        registry = Registry.load(ROOT / "connectors.json")
        lines = [f"Connectors ({len(registry.all())})"]
        for c in registry.all():
            lines.append(f"{c.id}: {c.status} ({c.kind})")
        self._send(chat_id, "\n".join(lines))

    def _cmd_plan(self, chat_id: int, arg: str) -> None:
        from .handlers import _load_calendar

        week = self._parse_week(arg)
        if week is None:
            self._send(chat_id, "Usage: /plan 1-5")
            return
        cal = _load_calendar(self.research_dir / "07-30-day-content-calendar.md")
        lines = [f"Week {week} plan"]
        for day in range((week - 1) * 7 + 1, week * 7 + 1):
            c = cal.get(day)
            if not c:
                lines.append(f"Day {day}: (not in calendar)")
                continue
            lines.append(f"Day {day} · {c['pillar']} · {c['title']}\n   CTA: {c['cta']}")
        lines.append("Reply /run " + str(week) + " to draft all 7 days.")
        self._send(chat_id, "\n".join(lines))

    def _parse_week(self, arg: str) -> int | None:
        if not arg:
            return int(self.state.get("last_week") or 1)
        try:
            week = int(arg.split()[0])
        except (ValueError, IndexError):
            return None
        return week if 1 <= week <= 5 else None

    def _cmd_run(self, chat_id: int, arg: str) -> None:
        week = self._parse_week(arg)
        if week is None:
            self._send(chat_id, "Usage: /run 1-5")
            return
        self._run_and_report(chat_id, week)

    def _run_and_report(self, chat_id: int, week: int) -> dict[str, Any]:
        approved = set(self.state.get("approved_gates") or [])
        result = self.runner(week, approved, research_dir=self.research_dir, out_dir=self.out_dir)
        self.state["last_week"] = week
        self.state["last_run"] = {
            "week": week,
            "run_dir": result.get("run_dir"),
            "counts": result.get("counts"),
            "ts": int(self.clock()),
        }
        # Keep one live run summary per chat: delete the previous summary+buttons first.
        prev_chat = self.state.get("summary_chat_id")
        prev_msg = self.state.get("summary_message_id")
        if prev_chat == chat_id and prev_msg:
            try:
                self.api.delete_message(chat_id, int(prev_msg))
            except TelegramError:
                pass
        self.state["summary_message_id"] = None
        text = render_run_summary(result)
        keyboard = approval_keyboard(approved)
        if keyboard:
            gate = keyboard["inline_keyboard"][0][0]["callback_data"].split(":")[-1]
            text += f"\n\nNext gate: {gate}. Tap Approve, or /approve {gate}."
        sent = self.api.send_message(chat_id, text, keyboard)
        mid = sent.get("message_id") if isinstance(sent, dict) else None
        if mid:
            self.state["summary_chat_id"] = int(chat_id)
            self.state["summary_message_id"] = int(mid)
        self._save_state()
        return result

    def _cmd_gate(self, chat_id: int, gate: str, approve: bool) -> None:
        gate = gate.strip().lower()
        if gate not in KNOWN_GATES:
            self._send(chat_id, f"Unknown gate. Known: {', '.join(KNOWN_GATES)}")
            return
        self._apply_gate(chat_id, gate, approve)
        self._send(chat_id, self._gate_confirmation(gate, approve))

    def _gate_confirmation(self, gate: str, approve: bool) -> str:
        if approve:
            return f"Approved gate: {gate}. Send /run {self.state.get('last_week', 1)} to apply it."
        return f"Denied gate: {gate}. It stays blocked."

    def _apply_gate(self, chat_id: int, gate: str, approve: bool) -> None:
        approved = [g for g in self.state.get("approved_gates", []) if g != gate]
        rejected = [g for g in self.state.get("rejected_gates", []) if g != gate]
        if approve:
            approved.append(gate)
        else:
            rejected.append(gate)
        self.state["approved_gates"] = sorted(set(approved))
        self.state["rejected_gates"] = sorted(set(rejected))
        self.state.setdefault("approval_log", []).append(
            {"ts": int(self.clock()), "gate": gate, "action": "approve" if approve else "deny", "by": int(chat_id)}
        )
        self._save_state()

    def _cmd_approvals(self, chat_id: int) -> None:
        lines = [
            "Approved: " + (", ".join(self.state.get("approved_gates") or []) or "none"),
            "Rejected: " + (", ".join(self.state.get("rejected_gates") or []) or "none"),
        ]
        self._send(chat_id, "\n".join(lines))

    # ------------------------------------------------------------------ callback
    def _handle_callback(self, query: dict[str, Any]) -> None:
        callback_id = query.get("id")
        data = (query.get("data") or "").strip()
        message = query.get("message") or {}
        chat_id = (message.get("chat") or {}).get("id")
        message_id = message.get("message_id")
        if callback_id:
            try:
                self.api.answer_callback(callback_id, "")
            except TelegramError:
                pass
        if chat_id is None or not self.is_owner(chat_id):
            self._audit("unauthorised_callback", chat_id=chat_id)
            return
        parts = data.split(":")
        if len(parts) != 3 or parts[0] != "g" or parts[1] not in ("approve", "deny"):
            return
        gate = parts[2]
        if gate not in KNOWN_GATES:
            return
        approve = parts[1] == "approve"
        self._apply_gate(chat_id, gate, approve)
        if approve:
            # This replaces the previous summary+buttons message with a fresh one.
            self._run_and_report(chat_id, int(self.state.get("last_week") or 1))
        else:
            if message_id:
                try:
                    self.api.edit_message_text(chat_id, message_id, f"Denied: {gate}.")
                except TelegramError:
                    pass
                if self.state.get("summary_message_id") == message_id:
                    self.state["summary_message_id"] = None
                    self._save_state()

    # ------------------------------------------------------------ ask (hero router)
    def _route_goal(self, goal: str) -> str:
        """Call the Orchestrator LLM with the roster, mapped skills and return its assignment plan."""
        from .agent_specs import AGENTS, get_agent
        from .skills import AGENT_SKILLS, SkillError, with_skills
        from .text_brain import TextBrain

        spec = get_agent("orchestrator")
        try:
            system_prompt = with_skills(spec.id, spec.system_prompt())
        except SkillError as exc:
            raise RuntimeError(f"orchestrator skill load failed: {exc}") from exc
        roster = "; ".join(
            f"{a.id} ({a.name}, pod={a.pod}, autonomy={a.autonomy}, gate={a.gate}, skills={','.join(AGENT_SKILLS.get(a.id, []))})"
            for a in AGENTS
        )
        user = (
            f"Owner goal: {goal}\n\nAgent roster with mapped skills: {roster}\n\n"
            "Return the plan per your output schema (JSON or short table): which specialists you assign to what, "
            "the gates needed, and any blockers. Keep it under 12 lines. Draft only - nothing is published or sent."
        )
        brain = TextBrain.for_agent("orchestrator")
        res = brain.chat(
            [{"role": "system", "content": system_prompt}, {"role": "user", "content": user}],
            max_tokens=1600,
            temperature=0.3,
        )
        return (res.content or "").strip()

    def _cmd_ask(self, chat_id: int, arg: str) -> None:
        goal = arg.strip()
        if not goal:
            self._send(chat_id, "Usage: /ask <goal>  e.g. /ask plan week 1 with 2 reels from verified SKUs")
            return
        self._send(chat_id, "Orchestrator is routing the goal to specialists...")
        try:
            plan = self._route_goal(goal)
        except Exception as exc:  # noqa: BLE001
            self._send(chat_id, f"Orchestrator routing failed: {type(exc).__name__}: {str(exc)[:180]}")
            return
        if not plan:
            self._send(chat_id, "Orchestrator returned an empty plan. Try /run for the default weekly draft.")
            return
        self.state["last_ask"] = {"goal": goal[:300], "plan": plan[:1200], "ts": int(self.clock())}
        self.state.setdefault("audit", []).append({"ts": int(self.clock()), "event": "ask", "goal": goal[:120]})
        self._save_state()
        self._send(chat_id, "Orchestrator plan (DRAFT - nothing published):\n" + plan[:3800])

    # ------------------------------------------------------------ auto schedule
    def _auto_config(self) -> dict[str, Any]:
        auto = self.state.setdefault("auto_schedule", {})
        auto.setdefault("enabled", True)
        auto.setdefault("weekday", 0)
        auto.setdefault("time", "07:30")
        auto.setdefault("tz_offset_min", 330)
        auto.setdefault("last_run_date", "")
        return auto

    def _cmd_auto(self, chat_id: int, arg: str) -> None:
        auto = self._auto_config()
        names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        a = arg.strip().lower()
        if a in ("on", "off"):
            auto["enabled"] = a == "on"
            self._save_state()
            self._send(chat_id, "Scheduled weekly run: " + ("ON" if auto["enabled"] else "OFF"))
            return
        if a.startswith("set"):
            parts = a.split()
            try:
                if len(parts) == 3:
                    wd = int(parts[1]); hh_s, sep, mm_s = parts[2].partition(":")
                    if not sep: raise ValueError
                    hh = int(hh_s); mm = int(mm_s or 0)
                    if not (0 <= wd <= 6 and 0 <= hh <= 23 and 0 <= mm <= 59): raise ValueError
                    auto["weekday"] = wd; auto["time"] = f"{hh:02d}:{mm:02d}"
                elif len(parts) == 2:
                    hh_s, sep, mm_s = parts[1].partition(":")
                    if not sep: raise ValueError
                    hh = int(hh_s); mm = int(mm_s or 0)
                    if not (0 <= hh <= 23 and 0 <= mm <= 59): raise ValueError
                    auto["time"] = f"{hh:02d}:{mm:02d}"
                else:
                    raise ValueError
                auto["last_run_date"] = ""
                self._save_state()
                self._send(chat_id, f"Auto schedule set: every {names[int(auto['weekday'])]} at {auto['time']} IST")
            except ValueError:
                self._send(chat_id, "Usage: /auto set <0-6> <HH:MM>  or  /auto set <HH:MM>  (0=Mon)")
            return
        self._send(
            chat_id,
            f"Auto schedule: {'ON' if auto['enabled'] else 'OFF'} - every {names[int(auto['weekday'])]} at {auto['time']} IST"
            f" (offset {int(auto['tz_offset_min'])} min) - last run: {auto['last_run_date'] or 'never'}\n"
            "Commands: /auto on | /auto off | /auto set 0-6 HH:MM | /auto set HH:MM",
        )

    def _maybe_auto_run(self) -> None:
        """Scheduled weekly draft: run once when the scheduled IST day/time has passed."""
        auto = self._auto_config()
        owner = self.owner_chat_id
        if not auto.get("enabled") or owner is None:
            return
        now_utc = datetime.fromtimestamp(self.clock(), tz=timezone.utc)
        now = now_utc + timedelta(minutes=int(auto.get("tz_offset_min", 330)))
        if now.weekday() != int(auto.get("weekday", 0)):
            return
        hh_s, _, mm_s = str(auto.get("time", "07:30")).partition(":")
        try:
            hh, mm = int(hh_s), int(mm_s or 0)
        except ValueError:
            return
        today = now.strftime("%Y-%m-%d")
        if (now.hour, now.minute) < (hh, mm) or auto.get("last_run_date") == today:
            return
        auto["last_run_date"] = today
        self._save_state()
        self._send(owner, "Scheduled weekly run - drafting the week now (nothing published)...")
        try:
            week = self._parse_week("")
            self._run_and_report(owner, week if week is not None else 1)
        except Exception as exc:  # noqa: BLE001
            self._send(owner, f"Scheduled run failed: {type(exc).__name__}: {str(exc)[:180]}")

    # ------------------------------------------- affiliate ops product picking
    def _cmd_products(self, chat_id: int, arg: str) -> None:
        from .affiliate_ops import shortlist_text

        self._send(chat_id, shortlist_text())

    def _cmd_autonomy(self, chat_id: int, arg: str) -> None:
        from .affiliate_ops import autonomy_text

        self._send(chat_id, autonomy_text())

    def _cmd_product_decision(self, chat_id: int, arg: str, decision: str) -> None:
        from .affiliate_ops import AffiliateOpsError, owner_decision

        if not arg.strip():
            self._send(chat_id, f"Usage: /{decision} <product_id> — send /products to see ids")
            return
        try:
            res = owner_decision(arg, decision, by="owner")
        except AffiliateOpsError as exc:
            self._send(chat_id, f"Affiliate Ops: {exc}")
            return
        self.state.setdefault("audit", []).append({"ts": int(self.clock()), "event": f"product_{decision}", "sku": res["sku_id"]})
        self._save_state()
        try:
            from .dm_cloud import sync_messages

            sync_messages()
        except Exception:  # noqa: BLE001
            pass
        self._send(chat_id, res["message"])

    def _cmd_link(self, chat_id: int, arg: str) -> None:
        from .dm_flow import save_link

        parts = arg.split(maxsplit=1)
        if len(parts) < 2:
            self._send(chat_id, "Usage: /link <product_id> <url>   (e.g. /link levis_white_tee https://...)")
            return
        sku_id, url = parts[0].strip(), parts[1].strip()
        try:
            save_link(sku_id, url, source="owner")
        except ValueError as exc:
            self._send(chat_id, f"Link not saved: {exc}")
            return
        synced = False
        try:
            from .dm_cloud import sync_messages

            synced = sync_messages()
        except Exception:  # noqa: BLE001
            synced = False
        self._send(
            chat_id,
            f"🔗 Link saved for {sku_id}.\nUse /dm_pack to see the DM text."
            + (" Cloud auto-DM updated ✅" if synced else " (Cloud sync failed — run python -m boss_agent.dm_cloud)"),
        )

    def _cmd_links(self, chat_id: int) -> None:
        from .dm_flow import load_links, selected_links

        saved = load_links()
        if not saved:
            self._send(chat_id, "No links saved yet. Use /link <product_id> <url> or let Affiliate Ops convert a Cuelinks link.")
            return
        sel = {row["sku_id"] for row in selected_links()}
        lines = ["🔗 Saved links (private — never shown to content agents):"]
        for sid, row in saved.items():
            tag = "selected" if sid in sel else "not selected"
            lines.append(f"• {sid} [{tag}] → {row.get('url')}  ({row.get('source', '')})")
        lines.append("Use /dm_pack for the DM reply text.")
        self._send(chat_id, "\n".join(lines))

    def _cmd_dm_pack(self, chat_id: int) -> None:
        from .dm_flow import dm_pack_text

        self._send(chat_id, dm_pack_text())

    # ------------------------------------------------------- reel draft (team)
    def _cmd_reel(self, chat_id: int, arg: str) -> None:
        theme = arg.strip() or "Winter"
        import threading

        self._send(chat_id, f"🎬 Running the content team for the {theme} lookbook... (~2-4 min; draft only, nothing published)")
        thread = threading.Thread(target=self._run_reel_bg, args=(chat_id,), daemon=True)
        thread.start()

    def _run_reel_bg(self, chat_id: int) -> None:
        try:
            if self.reel_runner is not None:
                summary = self.reel_runner()
            else:
                from .reel_pipeline import run_reel_draft

                summary = run_reel_draft()
        except Exception as exc:  # noqa: BLE001 - report failure back to owner
            summary = f"Reel draft failed: {type(exc).__name__}: {str(exc)[:220]}"
        try:
            self._send(chat_id, summary)
        except Exception:  # noqa: BLE001
            pass

    # ------------------------------------------------------- publish (approved)
    def _cmd_health(self, chat_id: int) -> None:
        try:
            from .healthcheck import run_checks

            results = run_checks()
            lines = [("OK   " if r["ok"] else "FAIL ") + f"{r['name']}: {r['detail']}" for r in results]
            ok = sum(1 for r in results if r["ok"])
            self._send(chat_id, "🩺 Health check\n" + "\n".join(lines) + f"\n\n{ok}/{len(results)} checks OK")
        except Exception as exc:  # noqa: BLE001
            self._send(chat_id, f"Health check failed: {type(exc).__name__}: {str(exc)[:180]}")

    def _cmd_publish(self, chat_id: int, arg: str) -> None:
        from . import publisher

        a = arg.strip().lower()
        if a == "status":
            try:
                from .instagram import InstagramClient

                client = InstagramClient.from_env()
                acc = client.account()
                q = client.publishing_limit()
                total = ((q.get("config") or {}).get("quota_total")) if isinstance(q.get("config"), dict) else "?"
                self._send(
                    chat_id,
                    f"Instagram @{acc.get('username', '?')} · posts={acc.get('media_count', '?')} · "
                    f"quota={q.get('quota_usage', '?')}/{total}",
                )
            except Exception as exc:  # noqa: BLE001
                self._send(chat_id, f"Instagram status failed: {type(exc).__name__}: {str(exc)[:180]}")
            return
        try:
            rel = publisher.load_release()
            if a == "dry":
                res = publisher.publish_release(rel, dry_run=True)
                self._send(
                    chat_id,
                    "Publish dry-run OK\n"
                    f"Video: {Path(res['video_path']).name} ({res['bytes']:,} bytes)\n"
                    f"Caption: {res['caption_chars']} chars\n"
                    f"Preview: {res['caption_preview']}",
                )
                return
        except Exception as exc:  # noqa: BLE001
            self._send(chat_id, f"Publish precheck failed: {type(exc).__name__}: {str(exc)[:240]}")
            return
        if "external_publish" not in set(self.state.get("approved_gates") or []):
            self._send(chat_id, "🔒 Publish blocked: external_publish gate not approved. Send /approve external_publish first.")
            return
        self._send(chat_id, "🚀 Publishing the approved Reel to @fitcheck_.diaries…")
        import threading

        threading.Thread(target=self._run_publish_bg, args=(chat_id, rel), daemon=True).start()

    def _run_publish_bg(self, chat_id: int, rel: dict[str, Any]) -> None:
        try:
            from . import publisher

            res = publisher.publish_release(rel, dry_run=False)
            self.state.setdefault("audit", []).append(
                {"ts": int(self.clock()), "event": "publish_reel", "media_id": res.get("media_id"), "permalink": res.get("permalink")}
            )
            self._save_state()
            self._send(
                chat_id,
                "✅ Reel published!\n"
                f"Media ID: {res.get('media_id')}\n"
                f"{res.get('permalink') or res.get('public_url')}\n"
                f"Caption: {res.get('caption_chars')} chars",
            )
        except Exception as exc:  # noqa: BLE001
            try:
                self._send(chat_id, f"Publish failed: {type(exc).__name__}: {str(exc)[:240]}")
            except Exception:  # noqa: BLE001
                pass

    # ------------------------------------------------------------------ polling
    def process_pending(self, *, timeout: int = 0, limit: int = 100) -> int:
        offset = int(self.state.get("update_offset") or 0)
        updates = self.api.get_updates(offset, timeout)
        handled = 0
        for update in updates:
            update_id = int(update.get("update_id", 0))
            try:
                self.handle_update(update)
            finally:
                self.state["update_offset"] = max(int(self.state.get("update_offset") or 0), update_id + 1)
            handled += 1
        if updates:
            self._save_state()
        return handled

    def run_forever(self, *, poll_timeout: int = 25) -> None:  # pragma: no cover - long-running loop
        me = {}
        try:
            me = self.api.get_me() or {}
        except TelegramError as exc:
            print(f"getMe failed: {exc}", flush=True)
        print(f"Bot online: @{me.get('username', '?')} (id {me.get('id', '?')})", flush=True)
        if self.owner_chat_id is not None:
            print(f"Owner chat: {self.owner_chat_id}", flush=True)
        while True:
            try:
                self._maybe_auto_run()
                self.process_pending(timeout=poll_timeout)
            except KeyboardInterrupt:
                print("Stopping (owner).", flush=True)
                return
            except TelegramError as exc:
                print(f"Telegram error: {exc}", flush=True)
                time.sleep(3)
            except Exception as exc:  # noqa: BLE001 - daemon must survive one bad update
                print(f"Unhandled error: {type(exc).__name__}: {exc}", flush=True)
                time.sleep(2)


def main(argv: list[str] | None = None) -> int:
    import argparse

    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    parser = argparse.ArgumentParser(description="FitCheck Telegram boss bot (long polling)")
    parser.add_argument("--once", action="store_true", help="process pending updates once and exit")
    parser.add_argument("--env", default=str(ENV_PATH))
    parser.add_argument("--state", default=str(DEFAULT_STATE_PATH))
    parser.add_argument("--snippet", action="store_true", help="print the pairing code if one is active and exit")
    args = parser.parse_args(argv)

    env = load_env(args.env)
    bot = TelegramBossBot(TelegramAPI(env.get("TELEGRAM_BOT_TOKEN", "")), env_path=Path(args.env), state_path=Path(args.state))
    if args.snippet:
        return 0
    if args.once:
        count = bot.process_pending(timeout=0)
        print(f"processed {count} update(s)", flush=True)
        return 0
    bot.run_forever()
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
