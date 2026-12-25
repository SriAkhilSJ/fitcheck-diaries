"""Live-data tools injected into content agents (bounded, read-only).

Instead of trusting the model's memory for facts or files, the boss agent runs
these Python tools and appends the result to the agent prompt:

  * verified truth lookup (`verify_price`, `truth_table`) — the ONLY price facts allowed
  * asset inventory (`asset_inventory`) — which lookbook images/videos actually exist
  * image tool status — OpenCode CLI balance is empty as of 2026-12-23, so no fake "image generated" claims

Write/publish actions stay outside the content pod (existing approval gates).

CLI:
    python -m boss_agent.agent_tools --truth
    python -m boss_agent.agent_tools --verify levis
    python -m boss_agent.agent_tools --inventory runs/lookbook/<stamp>
"""

from __future__ import annotations

import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]


def _log_tool_failure(agent_id: str, name: str, error: str, env: dict[str, str] | None = None) -> None:
    """Record failed tool calls without credentials or argument values."""
    values = env or {}
    raw_path = str(values.get("FITCHECK_TOOL_LOG") or os.environ.get("FITCHECK_TOOL_LOG") or (ROOT / "state" / "tool_failures.log"))
    row = {
        "ts": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "agent_id": agent_id,
        "tool": name,
        "error": str(error)[:300],
    }
    try:
        p = Path(raw_path)
        p.parent.mkdir(parents=True, exist_ok=True)
        with p.open("a", encoding="utf-8") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    except OSError:
        pass

IMAGE_SUFFIXES = (".png", ".jpg", ".jpeg", ".webp")
VIDEO_SUFFIXES = (".mp4", ".mov", ".webm")

# Verified 23 Dec 2026 IST. Never add prices here without a fresh verified source.
VERIFIED_SKUS: list[dict[str, Any]] = [
    {
        "id": "levis_white_tee",
        "name": "Levi's Men Soft Pure Cotton Round Neck T-Shirt (white)",
        "price": 421,
        "mrp": 649,
        "discount": "35% off",
        "source": "Myntra via Earnly",
        "note": "tracked link needs affiliated=true check before use",
        "verified": "23 Dec 2026 IST",
        "tags": ["levi", "levis", "levi's", "white tee", "tee", "t-shirt", "tshirt", "cotton"],
    },
    {
        "id": "beyoung_black_jeans",
        "name": "Beyoung Black Regular Fit Mens Jeans",
        "price": 998,
        "mrp": 2499,
        "discount": "60% off",
        "source": "Cuelinks open campaign (Beyoung, social allowed)",
        "note": "affiliated=true verified via Cuelinks convert in campaign",
        "verified": "23 Dec 2026 IST",
        "tags": ["beyoung", "black jeans", "jeans", "denim", "black denim"],
    },
    {
        "id": "beyoung_white_polo",
        "name": "Beyoung Classic White Polo T-Shirt",
        "price": 599,
        "mrp": 915,
        "discount": "35% off",
        "source": "Cuelinks open campaign (Beyoung, social allowed)",
        "note": "poly pique, 7-day returns",
        "verified": "23 Dec 2026 IST",
        "tags": ["beyoung", "white polo", "polo", "polo t-shirt"],
    },
    {
        "id": "spectator_white_tee",
        "name": "SPECTATOR Men Solid Round Neck Cotton Blend White T-Shirt",
        "price": 100,
        "mrp": 999,
        "discount": "90% off",
        "source": "Flipkart via Earnly (manual link only)",
        "note": "rating 3.8 mixed - mention honestly if referenced",
        "verified": "23 Dec 2026 IST",
        "tags": ["spectator", "white tee", "tee", "tshirt", "cotton blend"],
    },
]

from . import products, research_tools

# Content pod gets a price-FREE brief (selected product images + cloth facts).
CONTENT_AGENTS = {
    "hook_writer",
    "scriptwriter",
    "storyboarder",
    "outfit_planner",
    "editor_copilot",
    "caption_seo",
    "ai_lookbook_producer",
}
# Private roles get the verified truth table (prices are shown to the buyer by the merchant page).
PRIVATE_TRUTH_AGENTS = {
    "product_sourcer",
    "affiliate_ops",
    "dm_concierge",
    "compliance_checker",
    "analyst",
    "finance_tax",
    "merchant_relations",
}
ASSET_AGENTS = {"storyboarder", "editor_copilot", "ai_lookbook_producer"}


def load_truth() -> list[dict[str, Any]]:
    return [dict(row) for row in VERIFIED_SKUS]


def truth_table() -> str:
    lines = ["VERIFIED TRUTH (checked 23 Dec 2026 IST — the ONLY prices/facts allowed):"]
    for i, sku in enumerate(VERIFIED_SKUS, 1):
        lines.append(
            f"{i}. [VERIFIED] {sku['name']} - Rs {sku['price']}, MRP Rs {sku['mrp']}, "
            f"{sku['discount']} ({sku['source']}; note: {sku['note']})"
        )
    lines.append("Everything else (price, rating, stock, brand) is UNKNOWN - do not state it as fact.")
    return "\n".join(lines)


def verify_price(query: str) -> dict[str, Any]:
    """Look up a garment in the verified truth list. Unknown queries return found=False."""
    q = (query or "").strip().lower()
    if not q:
        return {"query": query, "found": False, "matches": [], "note": "empty query"}
    matches: list[dict[str, Any]] = []
    tokens = [t for t in q.replace("-", " ").replace("'", "").split() if len(t) > 2]
    for sku in VERIFIED_SKUS:
        haystack = " ".join([sku["name"], sku["source"], sku["id"], *[str(t) for t in sku["tags"]]]).lower().replace("'", "")
        matched = all(tok in haystack for tok in tokens) if tokens else (q in haystack)
        if matched:
            matches.append(
                {
                    "id": sku["id"],
                    "name": sku["name"],
                    "price": sku["price"],
                    "source": sku["source"],
                    "verified": sku["verified"],
                    "note": sku["note"],
                }
            )
    return {
        "query": query,
        "found": bool(matches),
        "matches": matches,
        "note": "" if matches else "UNKNOWN - not in verified truth; do not state any price",
    }


def asset_inventory(folder: str | Path, *, suffixes: tuple[str, ...] = IMAGE_SUFFIXES) -> list[dict[str, Any]]:
    target = Path(folder)
    if not target.is_dir():
        return []
    rows: list[dict[str, Any]] = []
    for path in sorted(target.iterdir()):
        if path.is_file() and path.suffix.lower() in suffixes and path.stat().st_size > 500:
            rows.append({"name": path.name, "bytes": path.stat().st_size})
    return rows


def tool_brief(agent_id: str, *, package_dir: str | Path | None = None) -> str:
    """Live tool results for one agent (content brief / private truth / asset inventory)."""
    blocks: list[str] = []
    if agent_id in CONTENT_AGENTS:
        blocks.append(products.content_brief_block())
    if agent_id in PRIVATE_TRUTH_AGENTS:
        blocks.append(truth_table())
    if agent_id in ASSET_AGENTS and package_dir is not None:
        pkg = Path(package_dir)
        images = asset_inventory(pkg / "images")
        lines = [f"ASSET INVENTORY (live) - {pkg / 'images'}"]
        if images:
            lines += [f"- {row['name']} ({row['bytes']} bytes)" for row in images]
        else:
            lines.append("- (empty - no images generated yet)")
        videos = asset_inventory(pkg, suffixes=VIDEO_SUFFIXES)
        if videos:
            lines.append("videos: " + ", ".join(row["name"] for row in videos))
        blocks.append("\n".join(lines))
    if agent_id == "ai_lookbook_producer":
        blocks.append(
            "IMAGE TOOL STATUS (live): OpenCode CLI generate_image tool exists, but OpenCode workspace balance is empty "
            "as of 2026-12-23 (add balance at https://opencode.ai/console/org_01M6VRK4CH8B3JYAAQNQ4SEFCE). "
            "Copilot CLI has no image tool on the Education quota. Do NOT claim images were generated; output prompts + asset checklist only."
        )
    return "\n\n".join(blocks)


def inject_tools(agent_id: str, user_prompt: str, *, package_dir: str | Path | None = None) -> str:
    """Append live tool results to a user prompt when the agent has tools."""
    brief = tool_brief(agent_id, package_dir=package_dir)
    if not brief:
        return user_prompt
    return user_prompt.rstrip() + "\n\n## TOOL RESULTS (live data — use these facts; never contradict)\n" + brief


# =============================================================== tool registry
# Allowlist + dispatcher: agents can CALL these connectors themselves (tool loop).
TOOL_ALLOWLIST: dict[str, list[str]] = {
    "orchestrator": ["content_brief", "list_selected_products", "skills_list", "competitor_intel"],
    "hook_writer": ["content_brief", "product_images", "competitor_intel"],
    "scriptwriter": ["content_brief", "product_images", "competitor_intel"],
    "storyboarder": ["content_brief", "product_images", "asset_inventory", "competitor_intel"],
    "outfit_planner": ["content_brief", "product_images", "asset_inventory", "competitor_intel"],
    "editor_copilot": ["content_brief", "product_images", "asset_inventory", "image_tool_status", "competitor_intel"],
    "caption_seo": ["content_brief", "product_images", "competitor_intel"],
    "ai_lookbook_producer": ["content_brief", "product_images", "asset_inventory", "image_tool_status", "supabase_upload", "competitor_intel"],
    "product_sourcer": ["read_truth", "verify_price", "cuelinks_search_campaigns", "list_selected_products", "product_images"],
    "affiliate_ops": ["read_truth", "verify_price", "list_selected_products", "product_images", "cuelinks_search_campaigns", "cuelinks_convert_link"],
    "dm_concierge": ["read_truth", "verify_price", "list_selected_products"],
    "compliance_checker": ["read_truth", "verify_price", "list_selected_products", "content_brief", "product_images"],
    "analyst": ["instagram_status", "read_truth", "list_selected_products", "competitor_intel"],
    "experiment_designer": ["list_selected_products", "competitor_intel"],
    "competitor_scout": [
        "reel_discovery",
        "research_evidence",
        "video_extract",
        "inspect_frames",
        "audio_transcribe",
        "save_research_report",
        "web_search_fetch",
        "competitor_intel",
    ],
    "customer_listener": [],
    "community_manager": [],
    "merchant_relations": ["read_truth", "list_selected_products"],
    "finance_tax": ["read_truth", "verify_price"],
}

TOOL_DESCRIPTIONS: dict[str, str] = {
    "content_brief": "Price-free content brief: selected products + cloth facts + image paths (NO prices/links).",
    "product_images": "List saved product images for a selected sku_id (args: {sku_id}).",
    "asset_inventory": "List existing lookbook images/videos (args: {package_dir}).",
    "read_truth": "Private verified truth table (price/MRP/discount/source) — PRIVATE agents only.",
    "verify_price": "Look up a garment in the verified truth list (args: {query}). Unknown → found=false.",
    "list_selected_products": "Ids of products the owner selected via /pick.",
    "image_tool_status": "Current status of OpenCode/Copilot image generation tools.",
    "skills_list": "Skill packs mapped to all 19 agents (orchestrator capability discovery).",
    "cuelinks_search_campaigns": "Search Cuelinks campaigns (args: {query, social_only, limit}). Read-only.",
    "cuelinks_convert_link": "Convert a product URL to a tracked Cuelinks link (args: {url, subid}). Check result.affiliated.",
    "instagram_status": "Instagram account + publishing quota (read-only).",
    "supabase_upload": "Upload a local file to the public ig-media bucket (args: {path, name}); requires owner gate 'media_generation'.",
    "reel_discovery": "Competitor Scout: list discovered Reels from preserved Phase 1 inventory (args: {query?, limit?}) or fetch PUBLIC metadata for one Reel URL (args: {url}); views remain UNKNOWN.",
    "research_evidence": "Competitor Scout: retrieve preserved Phase 1 evidence for a reel (args: {reel_id}) or search research docs (args: {query, limit?}); read-only.",
    "video_extract": "Competitor Scout: run local WatchReel on a PUBLIC Instagram Reel URL into the research tree (args: {url, reel_id?, out_dir?, force?}); preserves existing evidence unless force=true; fails honestly if watchreel missing.",
    "inspect_frames": "Competitor Scout: list sampled keyframes + OCR spans for a reel from its preserved report.json (args: {reel_id, start?, end?, limit?}); keyframes only, OCR draft.",
    "audio_transcribe": "Competitor Scout: transcribe a local media file inside the research root with the configured audio provider (args: {audio_path, provider?: local|elevenlabs|compare|auto, language?, save_to?}); default local/free, ElevenLabs requires explicit opt-in.",
    "save_research_report": "Competitor Scout: save a markdown report into derived/agent_reports/<reel_id>/ (args: {reel_id, content, filename?, overwrite?}); never touches original Phase 1 evidence.",
    "web_search_fetch": "Competitor Scout: fetch public web page text or run a keyword search as UNTRUSTED data (args: {url?|query?, max_chars?}); private/localhost URLs blocked.",
    "competitor_intel": "Read-only query against the shared @wearing.diaries 18-Reel Creative Intelligence Store + learning loop (args: {topic?, limit?, agent_id?}); returns role-scoped cited patterns, sample reels (views=UNKNOWN), and recent learnings.",
}

# Tools that need an explicit owner approval gate before they can run.
TOOL_GATES: dict[str, str] = {
    "supabase_upload": "media_generation",
    "instagram_publish": "external_publish",  # not exposed to any agent — publish stays human/owner-gated
    "cuelinks_convert_link": "link_activate",
}


def tool_names_for(agent_id: str) -> list[str]:
    return list(TOOL_ALLOWLIST.get(agent_id, []))


def _tool_content_brief(args: dict[str, Any], env: dict[str, str]) -> Any:
    return products.content_brief_block()


def _tool_product_images(args: dict[str, Any], env: dict[str, str]) -> Any:
    sku_id = str(args.get("sku_id") or "").strip()
    if not sku_id:
        raise ValueError("sku_id is required")
    return {"sku_id": sku_id, "images": products.images_for(sku_id)}


def _tool_asset_inventory(args: dict[str, Any], env: dict[str, str]) -> Any:
    raw = str(args.get("package_dir") or args.get("folder") or "").strip()
    if not raw:
        raise ValueError("package_dir is required")
    folder = Path(raw)
    if not folder.is_absolute():
        folder = ROOT / folder
    folder = folder.resolve()
    root_resolved = ROOT.resolve()
    if root_resolved != folder and root_resolved not in folder.parents:
        raise ValueError("path must stay inside the boss-agent folder")
    images = asset_inventory(folder / "images") if (folder / "images").is_dir() else asset_inventory(folder)
    videos = asset_inventory(folder, suffixes=VIDEO_SUFFIXES)
    return {"folder": str(folder), "images": images, "videos": videos}


def _tool_read_truth(args: dict[str, Any], env: dict[str, str]) -> Any:
    return truth_table()


def _tool_verify_price(args: dict[str, Any], env: dict[str, str]) -> Any:
    return verify_price(str(args.get("query") or ""))


def _tool_list_selected(args: dict[str, Any], env: dict[str, str]) -> Any:
    return {"selected": products.selected_ids()}


def _tool_image_tool_status(args: dict[str, Any], env: dict[str, str]) -> Any:
    return (
        "OpenCode CLI generate_image tool exists but workspace balance is empty (as of 2026-12-23); "
        "Copilot CLI has no image tool on the Education quota. Do NOT claim images were generated."
    )


def _tool_skills_list(args: dict[str, Any], env: dict[str, str]) -> Any:
    from . import skills

    return {
        "agents": skills.available_skills_summary(),
        "errors": skills.validate_registry(),
    }


def _tool_cuelinks_search(args: dict[str, Any], env: dict[str, str]) -> Any:
    from .cuelinks import CuelinksClient

    client = CuelinksClient.from_env(env or None)
    rows = client.search_campaigns(
        str(args.get("query") or ""),
        social_only=bool(args.get("social_only", True)),
        per_page=50,
        max_pages=1,
    )
    limit = int(args.get("limit") or 8)
    return {"count": len(rows), "campaigns": rows[:limit]}


def _tool_cuelinks_convert(args: dict[str, Any], env: dict[str, str]) -> Any:
    from .cuelinks import CuelinksClient

    url = str(args.get("url") or "").strip()
    if not url:
        raise ValueError("url is required")
    client = CuelinksClient.from_env(env or None)
    data = client.convert_link(url, subid=str(args.get("subid") or ""), shorten=bool(args.get("shorten", False)))
    return {
        "tracking_url": data.get("tracking_url"),
        "affiliated": bool(data.get("affiliated")),
        "campaign": (data.get("campaign") or {}).get("name") if isinstance(data.get("campaign"), dict) else data.get("campaign"),
    }


def _tool_instagram_status(args: dict[str, Any], env: dict[str, str]) -> Any:
    from .instagram import InstagramClient

    client = InstagramClient.from_env(env or None)
    account = client.account()
    limit = client.publishing_limit()
    return {"account": account, "publishing_limit": limit}


def _tool_supabase_upload(args: dict[str, Any], env: dict[str, str]) -> Any:
    from .supabase_storage import SupabaseStorage

    path = str(args.get("path") or "").strip()
    if not path:
        raise ValueError("path is required")
    local = Path(path)
    if not local.is_absolute():
        local = ROOT / local
    local = local.resolve()
    root_resolved = ROOT.resolve()
    if root_resolved != local and root_resolved not in local.parents:
        raise ValueError("path must stay inside the boss-agent folder")
    storage = SupabaseStorage.from_env(env or None)
    res = storage.upload(local, args.get("name") or None)
    return {"public_url": res.get("public_url"), "key": res.get("key")}


def _tool_competitor_intel(args: dict[str, Any], env: dict[str, str]) -> Any:
    from . import creative_intel

    agent_id = str(args.get("agent_id") or "orchestrator").strip()
    topic = str(args.get("topic") or "").strip()
    limit = int(args.get("limit") or 8)
    return creative_intel.brief_for_agent(agent_id, topic=topic, limit=limit, env=env or None)


_TOOL_FUNCS = {
    "content_brief": _tool_content_brief,
    "product_images": _tool_product_images,
    "asset_inventory": _tool_asset_inventory,
    "read_truth": _tool_read_truth,
    "verify_price": _tool_verify_price,
    "list_selected_products": _tool_list_selected,
    "image_tool_status": _tool_image_tool_status,
    "skills_list": _tool_skills_list,
    "cuelinks_search_campaigns": _tool_cuelinks_search,
    "cuelinks_convert_link": _tool_cuelinks_convert,
    "instagram_status": _tool_instagram_status,
    "supabase_upload": _tool_supabase_upload,
    "reel_discovery": research_tools.tool_reel_discovery,
    "research_evidence": research_tools.tool_research_evidence,
    "video_extract": research_tools.tool_video_extract,
    "inspect_frames": research_tools.tool_inspect_frames,
    "audio_transcribe": research_tools.tool_audio_transcribe,
    "save_research_report": research_tools.tool_save_research_report,
    "web_search_fetch": research_tools.tool_web_search_fetch,
    "competitor_intel": _tool_competitor_intel,
}


def run_tool(
    agent_id: str,
    name: str,
    args: dict[str, Any] | None = None,
    *,
    approvals: set[str] | list[str] | tuple[str, ...] | None = None,
    approval_token: Any = None,
    env: dict[str, str] | None = None,
    stage_id: str = "",
    task_id: str = "",
    retry_number: int = 0,
    delegated_from: str = "",
    is_legacy: bool = False,
) -> dict[str, Any]:
    """Execute one allowlisted tool for an agent. Returns {"ok": bool, ...}.

    Every invocation is recorded in the structured tool-evidence ledger when a
    ledger path is configured (FITCHECK_TOOL_LEDGER or FITCHECK_RUN_DIR). The
    ledger is written by this execution layer, not by the agent, so tool
    success cannot be fabricated from agent text.
    """
    from .tool_evidence import record_execution

    name = (name or "").strip()
    started_at = None
    try:
        from datetime import datetime, timezone
        started_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    except Exception:  # noqa: BLE001
        started_at = None
    allowed = TOOL_ALLOWLIST.get(agent_id, [])
    if name not in allowed:
        err = f"tool '{name}' is not allowed for {agent_id}"
        _log_tool_failure(agent_id, name, err, env)
        record_execution(
            stage_id=stage_id, task_id=task_id, agent_id=agent_id, tool_name=name,
            provider="local", started_at=started_at, status="blocked", success=False,
            error=err, retry_number=retry_number, provenance={"reason": "not_allowlisted"}, env=env,
        )
        return {"ok": False, "tool": name, "error": err, "allowed": allowed}
    func = _TOOL_FUNCS.get(name)
    if func is None:
        err = f"unknown tool '{name}'"
        _log_tool_failure(agent_id, name, err, env)
        record_execution(
            stage_id=stage_id, task_id=task_id, agent_id=agent_id, tool_name=name,
            provider="local", started_at=started_at, status="failure", success=False,
            error=err, retry_number=retry_number, provenance={"reason": "unknown_tool"}, env=env,
        )
        return {"ok": False, "tool": name, "error": err}
    gate = TOOL_GATES.get(name)
    if gate:
        # RB-5: Central execution-layer policy check (non-forgeable, action- & target-scoped).
        # Bare string sets in `approvals` are rejected; an owner-signed ApprovalToken is required.
        from .action_policy import GATE_TO_ACTION, check_external_action

        action = GATE_TO_ACTION.get(gate, "delegated_external_tool")
        target = str((args or {}).get("path") or (args or {}).get("target") or (args or {}).get("url") or name)
        decision = check_external_action(
            action,
            target,
            agent_id=agent_id,
            approval_token=approval_token,
            env=env,
            stage_id=stage_id,
            task_id=task_id,
            is_retry=retry_number > 0,
            delegated_from=delegated_from,
            is_legacy=is_legacy,
        )
        if not decision["allowed"]:
            err = f"tool '{name}' requires owner approval gate '{gate}': " + "; ".join(decision["errors"])
            _log_tool_failure(agent_id, name, err, env)
            return {"ok": False, "tool": name, "error": err}
    try:
        call_args = dict(args or {})
        if name == "competitor_intel" and not call_args.get("agent_id"):
            call_args["agent_id"] = agent_id
        result = func(call_args, env or {})
    except Exception as exc:  # noqa: BLE001 - report tool errors back to the agent
        err = f"{type(exc).__name__}: {str(exc)[:300]}"
        _log_tool_failure(agent_id, name, err, env)
        record_execution(
            stage_id=stage_id, task_id=task_id, agent_id=agent_id, tool_name=name,
            provider="local", started_at=started_at, status="failure", success=False,
            error=err, retry_number=retry_number, provenance={"args_keys": sorted((args or {}).keys())}, env=env,
        )
        return {"ok": False, "tool": name, "error": err}
    # infer output path if the tool result contains one
    output_path = ""
    artifact_type = ""
    if isinstance(result, dict):
        for key in ("path", "output_path", "file", "saved", "screenshot_path"):
            if result.get(key):
                output_path = str(result.get(key))
                break
        if not artifact_type:
            low = name.lower()
            if "image" in low:
                artifact_type = "image"
            elif "video" in low or "reel" in low:
                artifact_type = "video"
            elif "audio" in low or "voice" in low:
                artifact_type = "audio"
            elif "screenshot" in low:
                artifact_type = "image"
            else:
                artifact_type = "data"
    record_execution(
        stage_id=stage_id, task_id=task_id, agent_id=agent_id, tool_name=name,
        provider="local", started_at=started_at, status="success", success=True,
        error="", output_path=output_path, artifact_type=artifact_type,
        validation_result="ok" if output_path else "unverified",
        retry_number=retry_number, provenance={"args_keys": sorted((args or {}).keys())}, env=env,
    )
    return {"ok": True, "tool": name, "result": result}


def _utf8_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def main(argv: list[str] | None = None) -> int:  # pragma: no cover - CLI helper
    import argparse

    _utf8_stdio()
    parser = argparse.ArgumentParser(description="Live-data tools for content agents")
    parser.add_argument("--truth", action="store_true")
    parser.add_argument("--verify", default="")
    parser.add_argument("--inventory", default="")
    parser.add_argument("--brief", default="", help="agent id to print its injected tool brief")
    parser.add_argument("--package-dir", default="")
    args = parser.parse_args(argv)
    if args.truth or not (args.verify or args.inventory or args.brief):
        print(truth_table())
    if args.verify:
        print(json.dumps(verify_price(args.verify), ensure_ascii=False, indent=2))
    if args.inventory:
        print(json.dumps(asset_inventory(args.inventory), ensure_ascii=False, indent=2))
    if args.brief:
        print(tool_brief(args.brief, package_dir=args.package_dir or None))
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
