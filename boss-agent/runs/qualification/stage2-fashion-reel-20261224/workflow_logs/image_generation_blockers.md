# Image / Video Generation Capability Check — Stage 2

**Date:** 2026-12-24 · **Purpose:** document what was actually available before choosing the visual pipeline. No paid provider, account change, spend or unauthorized generation was attempted.

| Route | What happened | Status |
|---|---|---|
| Harness `generate_image` tool (OpenRouter/sourceful riverflow-v2.7-pro) | One real generation request submitted for a fashion editorial hero image (`look-01-college`); job returned error: **`User not found.`** No image file was saved. | **UNAVAILABLE — provider/auth error** |
| Repo `boss_agent/image_gen.py` (OpenCode `generate_image`) | Existing repo documentation and runtime `image_tool_status` report: OpenCode workspace balance empty; Copilot CLI has no image tool. Not called to avoid paid spend/authorization issue. | **BLOCKED — empty balance / not authorized** |
| Google Flow via `flow-auto` (connected extension) | `flow-auto status --site flow`: extension connected, **plan: free (0/40 images today)**, **flow tab: HIDDEN — bring it to the front**, **queue: PAUSED — keep side-panel open**. Desktop control was not taken over from the user; generation was not submitted because the Flow tab was hidden/paused. | **BLOCKED — Flow tab hidden/side panel paused; requires user desktop arrangement** |
| Existing FitCheck-owned photoreal AI concept images | `runs/lookbook/20261223-v2-formatA/images/`: 5 look images + flat-lay, generated via ChatGPT (PC) on 23 Dec 2026 for FitCheck, documented in package.json/release.json. | **AVAILABLE — owned assets; honest fallback** |
| Local Pillow/ffmpeg/numpy pipeline | Immediate, deterministic, free; can create derivative detail crops, motion (pan/zoom/cuts), typography, transitions, SRT, music mux. | **AVAILABLE — used for Stage 2 re-edit** |

## Decision

Live text-to-image generation was **not available** in this runtime session. Rather than pretend the old programmatic icon cards are fashion content or hardcode a fake generation result, Stage 2 uses the **already-owned FitCheck photoreal AI concept images** as source photography, creates new derivative detail crops/motion/typography/music edit, and clearly labels every visual as **AI concept visuals — not a real photo/try-on / not exact product representation**. No new AI image is claimed. The existing visual limitations are disclosed in the quality audit and product accuracy report.
