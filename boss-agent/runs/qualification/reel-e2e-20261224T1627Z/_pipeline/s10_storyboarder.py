from common import call_agent, OUT
import json

script = (OUT / "final_script.md").read_text(encoding="utf-8")
outfit = (OUT / "outfit_plan.md").read_text(encoding="utf-8")
CONTEXT = (
    "=== FINAL SCRIPT ===\n" + script[:8500]
    + "\n\n=== OUTFIT PLAN (condensed) ===\n" + outfit[:4200]
    + "\n\nASSET SYSTEM (to be rendered locally by orchestrator after this storyboard): 18 PNG frames at 1080x1920, filenames: `00_hook.png`, `01_title.png`, `look-01-flatlay.png`, `look-01-styled.png`, `look-01-detail.png`, `look-02-flatlay.png`, `look-02-styled.png`, `look-02-detail.png`, `look-03-flatlay.png`, `look-03-styled.png`, `look-03-detail.png`, `look-04-flatlay.png`, `look-04-styled.png`, `look-04-detail.png`, `look-05-flatlay.png`, `look-05-styled.png`, `look-05-detail.png`, `cta.png`. They are original programmatic flat-lay/outfit-card illustrations (not AI-generated, no real photos/try-ons, no faces), stored in `visual_assets/`. A silent 54s preview will be rendered with ffmpeg; final audio/music awaits owner approval. The asset inventory is currently empty (live tool result); this storyboard is the plan before rendering."
)

TASK = r"""
Act as Storyboarder. Produce the final `storyboard.md` for the 54s, 1080x1920, 30fps faceless editorial lookbook "3 BASICS → 5 LOOKS".

Required structure:
1. Header: format, duration, resolution/fps, visual system (programmatic flat-lay/outfit-card illustrations; unbranded; no face, no fake try-on; not AI-generated), status (DRAFT).
2. Complete shot table with columns: `Shot # | Timecode | Duration (s) | Camera framing | Camera movement | Model pose / arrangement (no face) | Outfit | Background | Lighting | Transition | On-screen text | Visual continuity requirements | Asset requirements`.
   Use EXACTLY 18 shots:
   - S01 0:00-0:04 (4.0s) `00_hook.png`
   - S02 0:04-0:06 (2.0s) `01_title.png`
   - S03-S05 Look 1 at 0:06-0:08.8 / 0:08.8-0:11.6 / 0:11.6-0:14.4 (2.8s each): `look-01-flatlay.png`, `look-01-styled.png`, `look-01-detail.png`
   - S06-S08 Look 2 at 0:14.4-0:17.2 / 0:17.2-0:20.0 / 0:20.0-0:22.8: `look-02-flatlay.png`, `look-02-styled.png`, `look-02-detail.png`
   - S09-S11 Look 3 at 0:22.8-0:25.6 / 0:25.6-0:28.4 / 0:28.4-0:31.2: `look-03-flatlay.png`, `look-03-styled.png`, `look-03-detail.png`
   - S12-S14 Look 4 at 0:31.2-0:34.0 / 0:34.0-0:36.8 / 0:36.8-0:39.6: `look-04-flatlay.png`, `look-04-styled.png`, `look-04-detail.png`
   - S15-S17 Look 5 at 0:39.6-0:42.4 / 0:42.4-0:45.2 / 0:45.2-0:48.0: `look-05-flatlay.png`, `look-05-styled.png`, `look-05-detail.png`
   - S18 0:48-0:54 (6.0s) `cta.png`
   No person/model appears: "model pose / arrangement" should describe flat-lay card layout / garment icon positions, not a human pose.
3. Asset checklist with exact filenames and status `PLANNED_MISSING` initially (since inventory is empty); dimensions 1080x1920; no logos/text inside garment art; persistent labels are separate overlay text.
4. Label timing plan: `Ad/Affiliate` 0:00-0:54 = 54s (>=1/3 = 18s); `CONCEPT VISUALS — NOT A REAL PHOTO/TRY-ON` 0:00-0:54 = 54s (>=18s); caption lines 1-2 as in script. Safe zones: 1080x1920; keep critical text out of top 180 px, bottom 480 px, right 110 px; overlay lines <=8 words/line, max 2 lines.
5. Shoot/render order: one line; note assets are programmatic illustrations, no photoshoot required. If later AI-generated assets are used, re-label as "AI concept visuals" + platform AI flag.
6. Continuity rules: consistent cream/ink/saffron visual system, same typography, same garment icon shapes/colors across beats, base pieces unchanged inside each look, no price/currency/link/delivery text, no excluded tools.

Output only the complete Markdown deliverable (~1,000-1,500 words). It will be saved directly as `storyboard.md`.
"""
r = call_agent("storyboarder", "10_storyboarder", TASK, context_text=CONTEXT, prefetch_tools=[
    ("content_brief", {}, 1500),
    ("asset_inventory", {"package_dir": "runs/qualification/reel-e2e-20261224T1627Z"}, 700),
], max_tokens=3600)
print(json.dumps({k: v for k, v in r.items() if k != "content"}, ensure_ascii=False, indent=2))
print("--- preview ---")
print(r.get("content", "")[:1700])
(OUT / "storyboard.md").write_text(r.get("content", "").strip() + "\n", encoding="utf-8")
