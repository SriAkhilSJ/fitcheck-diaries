"""Step handlers for the FitCheck boss agent.

Every handler returns a StepResult. Handlers only do local work that this
Python runtime can actually perform; anything that needs an external
connector is left to the executor (BLOCKED_*) or to the boss agent's own
tools (AGENT_READY). Drafts are labelled as drafts in the artifacts.
"""

from __future__ import annotations

import csv
import json
import re
import statistics
from pathlib import Path

from .cycle import (
    AGENT_READY,
    BLOCKED_APPROVAL,
    BLOCKED_CONNECTOR,
    BLOCKED_INPUT,
    DONE,
    EXCLUDED,
    FAILED,
    RunContext,
    Step,
    StepResult,
)

try:  # Python 3.8+; works on the Windows build here too
    import tomllib  # type: ignore
except ModuleNotFoundError:  # pragma: no cover
    tomllib = None  # type: ignore

DAY_ROW = re.compile(r"^\|\s*\*\*(\d+)\*\*\s*\|")


# --------------------------------------------------------------------------
# helpers
# --------------------------------------------------------------------------


def _research(ctx: RunContext) -> Path:
    return ctx.research_dir


def _calendar(ctx: RunContext) -> dict[int, dict]:
    if not ctx.calendar:
        ctx.calendar = _load_calendar(_research(ctx) / "07-30-day-content-calendar.md")
    return ctx.calendar


def _load_calendar(path: Path) -> dict[int, dict]:
    days: dict[int, dict] = {}
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        if not DAY_ROW.match(line):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 8:
            continue
        pillars = cells[2]
        if pillars.startswith("Community"):
            pillars = "Community"
        day = int(re.sub(r"\W", "", cells[0]))
        days[day] = {
            "day": day,
            "week": cells[1],
            "pillar": pillars,
            "format": cells[3],
            "title": cells[4],
            "aesthetic": cells[5],
            "cta": cells[6],
            "success": cells[7],
        }
    return days


def _keyword(cta: str) -> str | None:
    """Extract a DM keyword only from a genuine 'Comment `X`' CTA.

    Debate prompts (e.g. "Comment `1` or `2` — not a DM keyword") and open
    asks ("Comment specs") are deliberately not treated as DM keywords.
    """
    if "not a dm keyword" in cta.lower() or "debate" in cta.lower():
        return None
    m = re.match(r"^\s*comment\s+`([^`]+)`", cta, re.IGNORECASE)
    return m.group(1) if m else None


def _add(ctx: RunContext, day: int, line: str) -> None:
    ctx.card(day).append(line)


def _research_evidence(ctx: RunContext) -> dict:
    live = _research(ctx) / "03-live-ig-reels-verified.csv"
    with live.open(encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))
    likes = [int(r["likes"]) for r in rows if r["likes"].strip()]
    cta = [r for r in rows if (r.get("cta_in_caption") or "").strip().lower() == "yes"]
    hidden = [r for r in rows if not r["likes"].strip()]
    watch = []
    wl = _research(ctx) / "data" / "watchlog-top10.csv"
    if wl.exists():
        with wl.open(encoding="utf-8-sig", newline="") as fh:
            watch = list(csv.DictReader(fh))
    return {
        "reels": len(rows),
        "visible_like_reels": len(likes),
        "hidden_like_reels": len(hidden),
        "median_likes": statistics.median(likes) if likes else None,
        "mean_likes": statistics.mean(likes) if likes else None,
        "cta_caption_reels": len(cta),
        "watched_reels": len(watch),
        "watch_notes": [r.get("notes", "") for r in watch],
    }


# --------------------------------------------------------------------------
# week-level handlers
# --------------------------------------------------------------------------


def week_setup(ctx: RunContext, step: Step) -> StepResult:
    cal = _calendar(ctx)
    missing = [d for d in range(ctx.week * 7 - 6, ctx.week * 7 + 1) if d not in cal]
    out = ctx.run_dir / "plan"
    out.mkdir(parents=True, exist_ok=True)
    payload = {
        "week": ctx.week,
        "days": [cal[d] for d in sorted(cal) if d in range(ctx.week * 7 - 6, ctx.week * 7 + 1)],
        "missing_days": missing,
        "connectors": ctx.registry.summary(),
    }
    path = out / f"week-{ctx.week}-calendar.json"
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    if missing:
        return StepResult(step, BLOCKED_INPUT, f"calendar missing days: {missing}", [str(path)])
    return StepResult(
        step,
        DONE,
        f"loaded {len(payload['days'])} days; connectors: {ctx.registry.summary()}",
        [str(path)],
    )


def week_research(ctx: RunContext, step: Step) -> StepResult:
    ev = _research_evidence(ctx)
    lines = [
        f"# Week {ctx.week} — format evidence brief",
        "",
        "Source: `03-live-ig-reels-verified.csv` (public metadata) and `data/watchlog-top10.csv` (keyframe pass).",
        "",
        f"- Sampled live Reels: **{ev['reels']}**; visible likes: **{ev['visible_like_reels']}**; hidden likes: **{ev['hidden_like_reels']}**",
        f"- Median visible likes: **{ev['median_likes']:,.0f}**" if ev["median_likes"] else "- Median visible likes: n/a",
        f"- Captions with an explicit link/comment/DM/shop CTA: **{ev['cta_caption_reels']}** of {ev['reels']}",
        f"- Top Reels frame-watched: **{ev['watched_reels']}** (keyframes only; ASR unreliable on Hindi/music; OCR unavailable)",
        "",
        "## Observed patterns to apply (hypotheses to test, not proven laws)",
        "",
        "1. Text on screen in the first frame is the default (7/10 watched). Write the hook for muted viewing.",
        "2. One explicit, one-word CTA works (\"COMMENT Yes\", \"comment Link\"). Put it in caption + end card.",
        "3. Fast pacing: 2-7 scene changes in the first 10 seconds (lower bound, keyframes).",
        "4. Music-only suits aesthetic/product montages; voiceover suits advice/makeover.",
        "5. None of the 10 watched showed an ASCI disclosure in sampled frames. Add ours.",
        "6. Reach-lane (5 of 10 watched) and conversion-lane (3 product showcases) are different Reels.",
        "",
        "## Limits",
        "",
        "This brief is derived from a non-random sample of the latest visible Reels; likes are not reach; no view counts are public. Treat it as inputs to the next experiment, not as a forecast.",
    ]
    out = ctx.run_dir / "plan"
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"week-{ctx.week}-format-evidence.md"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    ctx.shared["evidence"] = ev
    return StepResult(step, DONE, "format evidence computed from live sample", [str(path)])


def week_plan(ctx: RunContext, step: Step) -> StepResult:
    cal = _calendar(ctx)
    days = sorted(d for d in cal if (ctx.week - 1) * 7 + 1 <= d <= ctx.week * 7)
    lines = [
        f"# Week {ctx.week} — boss-agent plan",
        "",
        "Generated by `boss-agent` from the 30-day calendar and the live-Reel sample. Drafts only; nothing here is published without a human.",
        "",
        "| Day | Pillar | Template | Working title | CTA / keyword | Success signal |",
        "|---:|---|---|---|---|---|",
    ]
    for d in days:
        c = cal[d]
        lines.append(
            f"| {d} | {c['pillar']} | {c['format']} | {c['title']} | {c['cta']} | {c['success']} |"
        )
    n_kw = sum(1 for d in days if _keyword(cal[d]["cta"]))
    lines += [
        "",
        f"Days this week: **{len(days)}**; DM-keyword days: **{n_kw}**.",
        "",
        "## Standing rules",
        "",
        "- One variable per test. Keep the format constant and change only the hook, or vice versa.",
        "- Product facts (price, stock, fabric, returns, commission) must be verified on the day and time-stamped; otherwise write `UNKNOWN`.",
        "- ASCI disclosure in the first caption line plus an on-screen overlay for the required duration whenever a tracked link or brand material appears.",
        "- Human publishes. Agents draft and check.",
    ]
    out = ctx.run_dir / "plan"
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"week-{ctx.week}-plan.md"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return StepResult(step, DONE, f"planned {len(days)} days", [str(path)])


# --------------------------------------------------------------------------
# day handlers (local drafting only)
# --------------------------------------------------------------------------


def day_brief(ctx: RunContext, step: Step) -> StepResult:
    cal = _calendar(ctx)
    day = step.day
    assert day is not None
    c = cal[day]
    ctx.card(day).append(f"# Day {day} — {c['title']}")
    ctx.card(day).append("")
    ctx.card(day).append(f"- **Week:** {c['week']} · **Pillar:** {c['pillar']}")
    ctx.card(day).append(f"- **Template:** {c['format']}")
    ctx.card(day).append(f"- **Aesthetic/segment:** {c['aesthetic']}")
    ctx.card(day).append(f"- **CTA / keyword:** {c['cta']}")
    ctx.card(day).append(f"- **Success signal:** {c['success']}")
    ctx.card(day).append("")
    return StepResult(step, DONE, f"day {day} brief loaded")


def hooks(ctx: RunContext, step: Step) -> StepResult:
    cal = _calendar(ctx)
    day = step.day
    assert day is not None
    c = cal[day]
    title = c["title"]
    pillar = c["pillar"].lower()
    lines = [
        "## Hook drafts (5 variants — human picks and edits)",
        "",
        f"Working title: *{title}*",
        "",
    ]
    if pillar.startswith("trust") or "mistake" in title.lower():
        lines += [
            "1. `Stop doing this — it makes your outfit look cheaper than it is.`",
            f"2. `{title.split('(')[0].strip()} — here's the fix.`",
            "3. `3 mistakes I see every week (and the 30-second fix).`",
            "4. `Your fit isn't the problem. This is.`",
            "5. `Save this before your next purchase.`",
        ]
    elif pillar.startswith("discovery") or pillar.startswith("conversion"):
        lines += [
            f"1. `{title} — piece by piece.`",
            "2. `Everything you need for this look.`",
            "3. `The exact fit under budget.`",
            "4. `No guesswork. Here's the list.`",
            "5. `Comment below and I'll send the links.`",
        ]
    elif pillar.startswith("community"):
        lines += [
            f"1. `{title}`",
            "2. `You asked. Here's the answer.`",
            "3. `Drop your details and I'll build your fit.`",
            "4. `This one is for you.`",
            "5. `Let's fix your next outfit together.`",
        ]
    else:  # reach / comparison / upgrade
        lines += [
            f"1. `{title}`",
            "2. `Which one would you actually wear?`",
            "3. `Same budget. Completely different energy.`",
            "4. `Pick 1 or 2 — be honest.`",
            "5. `Watch till the end before you decide.`",
        ]
    lines += [
        "",
        "> Drafts generated from the calendar title and pillar, not from the live video. Hook performance must be tested on the account; use one variable at a time.",
    ]
    _add(ctx, day, "\n".join(lines))
    return StepResult(step, DONE, "5 hook drafts written")


def script(ctx: RunContext, step: Step) -> StepResult:
    cal = _calendar(ctx)
    day = step.day
    assert day is not None
    c = cal[day]
    kw = _keyword(c["cta"])
    cta_line = f"Comment {kw} and I'll send it." if kw else c["cta"]
    lines = [
        "## Script skeleton (draft, 20–40s)",
        "",
        "| Time | Beat | Visual | Spoken / on-screen |",
        "|---|---|---|---|",
        f"| 0–3s | Hook | Full-frame visual + text on first frame | One of the 5 hook variants (human picks) |",
        f"| 3–9s | Problem / context | Close-up or before state | {c['title']} |",
        "| 9–18s | Value 1–2 | 2–3 fast cuts, each with one idea | One idea per cut; no more than 2 lines of text |",
        "| 18–26s | Proof / demo | Real garment, real fit, real price tag if visible | Show, don't claim; state only verified facts |",
        f"| 26–32s | CTA + disclosure | End card with keyword/CTA | {cta_line} · on-screen disclosure label |",
        "",
        "**Production notes**",
        "",
        "- Text placed in the upper-middle safe zone; keep the bottom 25% clear.",
        "- Check each claim against the verified truth block; if a field is missing, say `UNKNOWN` or cut it.",
        "- If a tracked link or brand material appears, add the ASCI disclosure overlay (≥1/3 of runtime) and the disclosure line in the caption's first line.",
        "",
        "> This is a structure, not a finished script. Human edits the wording, shoots, and approves.",
    ]
    _add(ctx, day, "\n".join(lines))
    return StepResult(step, DONE, "script skeleton written")


def caption(ctx: RunContext, step: Step) -> StepResult:
    cal = _calendar(ctx)
    day = step.day
    assert day is not None
    c = cal[day]
    tags = ["#mensfashionindia", "#budgetoutfitsmen", "#fitcheckdiaries", "#collegefits", "#styleTipsIndia"]
    lines = [
        "## Caption draft",
        "",
        "```text",
        "[DISCLOSURE — first line: 'Ad/#Affiliate' if a tracked link or brand material appears; otherwise 'Not a paid ad' only if true]",
        "",
        f"{c['title']}",
        "",
        "One line of value from the script. One line of proof from the verified truth block.",
        "",
        f"{c['cta']}",
        "",
        " ".join(tags),
        "```",
        "",
        "- First two lines carry the disclosure + the search term.",
        "- Hashtags: 3–5 relevant only; these are placeholders to edit per post.",
        "- Alt text: describe the outfit and the before/after in one sentence.",
        "",
        "> Not ready to publish: the disclosure placeholder must be replaced and checked against the truth block.",
    ]
    _add(ctx, day, "\n".join(lines))
    return StepResult(step, DONE, "caption draft written")


def dm(ctx: RunContext, step: Step) -> StepResult:
    cal = _calendar(ctx)
    day = step.day
    assert day is not None
    c = cal[day]
    kw = _keyword(c["cta"])
    if not kw:
        lines = [
            "## DM / CTA note",
            "",
            f"No comment-to-DM keyword on this day. Planned CTA: *{c['cta']}*.",
            "Do not invent a keyword here; if a keyword is added later, create the auto-DM text and test it from another account.",
        ]
        _add(ctx, day, "\n".join(lines))
        return StepResult(step, DONE, "no DM keyword for this day")

    lines = [
        "## DM draft (human sends)",
        "",
        f"- Keyword: **{kw}**",
        "",
        "```text",
        f"Here's the link/list from this Reel: [tracked link with sub-ID]. Check Message Requests if you don't see it.",
        "What's your height and budget? Reply and I'll shortlist finds.",
        "```",
        "",
        "- One private reply per comment, within 7 days; the comment does not open a 24-hour window.",
        "- Link format: tracked link with sub-ID `ig_d{day:02d}_dm`.",
        "- Log every DM in the tracking sheet (09 §6).",
    ]
    _add(ctx, day, "\n".join(lines))
    return StepResult(step, DONE, f"DM draft for keyword {kw}")


def qa(ctx: RunContext, step: Step) -> StepResult:
    cal = _calendar(ctx)
    day = step.day
    assert day is not None
    c = cal[day]
    kw = _keyword(c["cta"])
    lines = [
        "## Compliance QA (draft gate)",
        "",
        "- [ ] Product facts (price, stock, fabric, returns) verified today and time-stamped",
        "- [ ] No fake price, discount, or stock claim",
        "- [ ] Disclosure placeholder replaced; first caption line carries it",
        "- [ ] If a tracked link or brand material appears: on-screen disclosure ≥1/3 of runtime",
        "- [ ] AI visuals (if any) labelled; no AI garment misrepresentation",
        "- [ ] Hook readable with sound off; CTA visible ≥2s",
        f"- [ ] Keyword {('`' + kw + '`') if kw else '(none — no DM flow to test)'}",
        "- [ ] Link (if any) opens the exact product, correct variant, tracked sub-ID",
        "",
        "**Status:** DRAFT — not passed. A human and the product-truth step must complete the unchecked items before publish.",
    ]
    _add(ctx, day, "\n".join(lines))
    return StepResult(step, DONE, "QA checklist drafted; awaiting product truth and human approval")


def media_brief(ctx: RunContext, step: Step) -> StepResult:
    cal = _calendar(ctx)
    day = step.day
    assert day is not None
    c = cal[day]
    lines = [
        "## Media brief (if AI/graphic assets are used)",
        "",
        "- Default is real footage or a flat-lay. Use generated images only for graphic cards or clearly labelled styling concepts.",
        "- Never generate a garment and present it as the real product. Label AI visuals.",
        f"- Day theme: {c['title']}.",
        "- Free, commercial-safe tools only; no Google Flow.",
    ]
    _add(ctx, day, "\n".join(lines))
    return StepResult(step, DONE, "media brief written")


def edit_brief(ctx: RunContext, step: Step) -> StepResult:
    cal = _calendar(ctx)
    day = step.day
    assert day is not None
    lines = [
        "## Edit brief",
        "",
        "- Import clips in script order; trim to the beat timings.",
        "- 4+ hard cuts in the first 15 seconds; hook is the fastest edit.",
        "- Auto-caption, then fix text; 1–2 lines per overlay in the upper-middle safe zone.",
        "- Voice louder than music; duck the track under speech.",
        "- Add the disclosure overlay for the required duration whenever a link/brand appears.",
        "- Export 1080×1920, 30 fps, high quality, no watermark (VN / Instagram Edits / DaVinci).",
    ]
    _add(ctx, day, "\n".join(lines))
    return StepResult(step, DONE, "edit brief written")


def publish(ctx: RunContext, step: Step) -> StepResult:  # executor normally blocks first
    # The weekly cycle stays draft-only: the per-day step has no release manifest/video.
    # Actual publishing happens only through the owner-gated `/publish` command (publisher.py).
    return StepResult(step, BLOCKED_INPUT, "cycle publish is disabled — use the owner-gated /publish command with a release manifest")


def measure(ctx: RunContext, step: Step) -> StepResult:
    return StepResult(step, BLOCKED_CONNECTOR, "instagram_insights not connected")


def day_card(ctx: RunContext, step: Step) -> StepResult:
    day = step.day
    assert day is not None
    body = "\n".join(ctx.card(day)) + "\n"
    out = ctx.run_dir / "days"
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"day-{day:02d}.md"
    path.write_text(body, encoding="utf-8")
    return StepResult(step, DONE, f"day card written ({len(body)} chars)", [str(path)])


# --------------------------------------------------------------------------
# week review
# --------------------------------------------------------------------------


def week_review(ctx: RunContext, step: Step) -> StepResult:
    from collections import Counter

    counts = Counter(r.status for r in ctx.results)
    counts[DONE] += 1  # this week_review step itself finishes DONE
    blockers = [r for r in ctx.results if r.blocked]
    by_connector: Counter = Counter()
    for r in blockers:
        by_connector[f"{r.step.connector}:{r.status}"] += 1

    lines = [
        f"# Week {ctx.week} — boss-agent run report",
        "",
        f"Run dir: `{ctx.run_dir}`",
        "",
        "## Step status",
        "",
        "| Status | Count |",
        "|---|---:|",
    ]
    for status in sorted(counts):
        lines.append(f"| {status} | {counts[status]} |")

    lines += ["", "## What is blocked, and why", ""]
    if not blockers:
        lines.append("Nothing blocked.")
    else:
        lines += [
            "| Step | Connector | Status | Why |",
            "|---|---|---|---|",
        ]
        for r in blockers:
            lines.append(
                f"| {r.step.id} | {r.step.connector} | {r.status} | {r.detail.replace('|', '/')} |"
            )

    lines += [
        "",
        "## What this run did and did not do",
        "",
        "- Drafted hooks, script skeletons, captions, DM drafts, QA checklists and day cards **locally**.",
        "- Did **not** verify any product price/stock/fabric, generate media, edit or publish a Reel, or pull metrics.",
        "- Every one of those needs either the boss agent's browser/media tools (with approval) or an authenticated Instagram/affiliate connector.",
        "",
        "## Unblock list",
        "",
        "1. Product truth: open each SKU on the merchant page and record price, stock, rating, fabric, returns, commission with a timestamp.",
        "2. Instagram: connect a Professional account + Graph API app (publish) or publish manually from the day card.",
        "3. Insights: pull 24h/72h/7d metrics from the app or Graph API; do not estimate views.",
        "4. Affiliate: sign up to the networks; export commission and payout reports manually.",
    ]
    out = ctx.run_dir / "weekly_review.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    (ctx.run_dir / "status.json").write_text(
        json.dumps(
            {
                "week": ctx.week,
                "counts": dict(counts),
                "blocked": [
                    {
                        "step": r.step.id,
                        "connector": r.step.connector,
                        "status": r.status,
                        "detail": r.detail,
                    }
                    for r in blockers
                ],
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    return StepResult(step, DONE, f"{counts.get(DONE, 0)} done, {len(blockers)} blocked", [str(out)])


HANDLERS = {
    "week_setup": week_setup,
    "week_research": week_research,
    "week_plan": week_plan,
    "day_brief": day_brief,
    "hooks": hooks,
    "script": script,
    "caption": caption,
    "dm": dm,
    "qa": qa,
    "media_brief": media_brief,
    "edit_brief": edit_brief,
    "publish": publish,
    "measure": measure,
    "day_card": day_card,
    "week_review": week_review,
}
