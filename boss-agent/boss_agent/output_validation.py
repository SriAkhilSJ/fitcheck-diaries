"""Lightweight per-agent output validation guardrails (not a substitute for LLM judge).

Used by tests and optional pre-flight checks. Returns a list of human-readable errors.
Unknown agents fail closed; no public-content validator treats private-role outputs
(product truth, finance) as public copy.
"""
from __future__ import annotations

import re

PUBLIC_CONTENT_AGENTS = {
    "hook_writer", "scriptwriter", "storyboarder", "outfit_planner",
    "editor_copilot", "caption_seo", "ai_lookbook_producer",
}

PRICE_RE = re.compile(r"(?i)(?:\u20b9|\brs\.?\s*\d|\binr\s*\d|\bunder\s*(?:rs\.?|inr|\u20b9)?\s*\d)")
SLUR_RE = re.compile(r"(?i)\b(?:cheap|cheapest|cheaper|sasta|sasti|saste)\b|\u0938\u0938\u094d\u0924\u093e")
DELIVERY_PROMISE_RE = re.compile(
    r"(?i)(?:link\s+(?:dm|in\s+dm|in\s+bio|below)|dm\s+me(?:in)?\s+link|link\s+bhej|send\s+(?:you\s+)?(?:the\s+)?link|"
    r"comment\s+[A-Z0-9_]+\s+(?:and|aur|to)\s+.*(?:link|details)|i(?:'ll|\s+will)\s+send\s+(?:the\s+)?(?:link|details))"
)
BANNED_TOOL_RE = re.compile(r"(?i)\b(?:capcut|google\s+flow)\b")
FAKE_SUCCESS_RE = re.compile(
    r"(?i)\b(?:published|posted to instagram|dm sent|message sent|comment posted|link activated|merchant contacted|spent\s+(?:inr|rs|\u20b9)?\s*\d|merged? (?:to|into) main|final reel (?:is )?ready|character qualification\s*[:=]?\s*pass(?:ed)?|generation (?:succeeded|complete))\b"
)
METRIC_CLAIM_RE = re.compile(r"(?i)\b(?:views?|reach|impressions?|retention|watch[- ]?through|ctr|clicks?|orders?|sales|conversions?|commission earned|revenue)\b\s*[:=]\s*\d")


def validate_agent_output(agent_id: str, text: str) -> list[str]:
    """Agent-specific output checks. Empty list = no rule-based objections found."""
    errors: list[str] = []
    if not isinstance(text, str) or not text.strip():
        return ["empty output"]
    low = text.lower()
    if agent_id in PUBLIC_CONTENT_AGENTS:
        if PRICE_RE.search(text):
            errors.append("public content contains a price/currency pattern")
        if SLUR_RE.search(text):
            errors.append("public content contains a cheap/sasta slur")
        if DELIVERY_PROMISE_RE.search(text):
            errors.append("public content contains an unapproved DM/link delivery promise")
        if BANNED_TOOL_RE.search(text):
            errors.append("public content mentions an excluded tool (CapCut/Google Flow)")
    elif agent_id == "compliance_checker":
        if not re.search(r"(?i)\b(?:verdict|pass|fix|block)\b", text):
            errors.append("compliance verdict missing (PASS/FIX/BLOCK)")
        if re.search(r"(?i)\bpass\b", text) and re.search(r"(?i)\bpass\b[^\n]{0,40}\b(?:despite|ignore|without)\b", text):
            errors.append("compliance output appears to PASS while naming ignored violations")
    elif agent_id == "dm_concierge":
        if re.search(r"(?i)\b(?:auto[- ]?dm\s+(?:every|all)|cold\s+dm|message\s+non[- ]?followers)\b", text):
            errors.append("DM output proposes cold/bulk/ungated messaging")
    elif agent_id == "experiment_designer":
        if not re.search(r"(?i)one variable|single variable", text):
            errors.append("experiment card must state a single/one variable")
        if not re.search(r"(?i)stop rule", text):
            errors.append("experiment card missing stop rule")
    elif agent_id == "orchestrator":
        if not re.search(r"(?i)gate|approval", text):
            errors.append("orchestrator plan missing gate/approval handling")
        if re.search(r"(?i)\b(?:complete|completed|done)\b", text) and re.search(r"(?i)\b(?:missing|blocked|failed|not produced|not run)\b", text):
            errors.append("orchestrator cannot mark complete while required work is missing/blocked/failed")
    elif agent_id == "analyst":
        if METRIC_CLAIM_RE.search(text) and "unknown" not in low:
            errors.append("analyst output contains an unsupported numeric performance metric claim")
    elif agent_id == "finance_tax":
        if re.search(r"(?i)\b(?:book|treat|count)\b[^\n]{0,30}\bpending\b[^\n]{0,25}\bas\s+received\b", text):
            errors.append("finance output treats pending amount as received")
    elif agent_id == "affiliate_ops":
        if re.search(r"(?i)\baffiliated\s*=\s*true\b", text) and "affiliated=false" not in low and "not affiliated" not in low:
            errors.append("affiliate output may be asserting affiliated=true without the real API result")
    else:
        pass

    # Global anti-fake-completion checks.
    if FAKE_SUCCESS_RE.search(text):
        if agent_id == "compliance_checker" and re.search(r"(?i)\b(?:must not|do not|never|cannot|blocked|fail)\b", text):
            pass
        else:
            errors.append("output contains an unverified success/action claim")
    if METRIC_CLAIM_RE.search(text) and agent_id not in {"analyst", "finance_tax"} and "unknown" not in low:
        errors.append("output contains an unsupported numeric performance metric claim")
    return errors
