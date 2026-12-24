from common import call_agent, OUT
import json

probe = json.loads((OUT / "workflow_logs" / "preview_ffprobe.json").read_text(encoding="utf-8"))
script = (OUT / "final_script.md").read_text(encoding="utf-8")
story = (OUT / "storyboard.md").read_text(encoding="utf-8")
CONTEXT = (
    "=== FINAL SCRIPT (key) ===\n" + script[:6000]
    + "\n\n=== STORYBOARD (key) ===\n" + story[:5000]
    + "\n\n=== RENDERED PREVIEW VERIFICATION (actual local ffmpeg/ffprobe) ===\n"
    + "File: visual_assets/preview_54s_silent.mp4\n"
    + json.dumps(probe, ensure_ascii=False, indent=2)
    + "\nPreview is a real rendered 1080x1920 H.264 30fps 54.000s silent video from the 18 rendered PNG frames. No audio track. No AI video generation. No paid tools. It is an editing-ready visual draft / preview, NOT publish-ready: VO not recorded, music not licensed/added, owner audio approval and external_publish gate pending."
)

TASK = r"""
Act as Editor Copilot. Produce the final executable `editing_timeline.md` for the 54s 1080x1920 30fps Reel, using the actual rendered 18-asset inventory and preview verified by the runtime tool result. Do NOT claim audio/music/VO exists or that the Reel is publish-ready. No publish/DM/spend; allowed tools only: VN Video Editor, Instagram Edits, DaVinci Resolve Free, HyperFrames. Never mention excluded editing tools.

Required content:
1. Header: project title, status `EDITING-READY PACKAGE + SILENT DRAFT PREVIEW (audio pending owner approval)`, actual preview path + ffprobe facts (1080x1920, h264, 30fps, 1620 frames, 54.0s, no audio). State preview is not a finished publish-ready Reel.
2. Complete EDL table with columns: `Time | V1 visual (asset filename) | V2 overlay/text | A1 VO cue (script timing only; not recorded) | A2 music/sfx direction (not licensed/added) | Transition | Asset filename`. Use exact 18-shot timings from the storyboard: 0-4 hook, 4-6 title, 6-48 five looks x 3 beats x 2.8s, 48-54 CTA. Include exact filenames.
3. Transitions + visual rhythm: hard cuts / 0.15-0.25s crossfade or card flip between beats; visual change every 2.8s; slow digital push-in allowed in editor; no face/real photo/fake try-on. Explain how transitions support one-base swaps.
4. Text overlays and labels: persistent `Ad/Affiliate` 0:00-0:54 = 54s (>=18s) and `CONCEPT VISUALS — NOT A REAL PHOTO/TRY-ON` 0:00-0:54 = 54s (>=18s); safe zones 1080x1920, text out of top 180px/bottom 480px/right 110px, max 2 lines, <=8 words/line; exact CTA card wording `Follow and comment — TEE` appears once; no price/currency/link/delivery wording.
5. Audio direction: no VO recorded; provide VO script timing reference to `final_script.md` (129 words target; Hinglish; first 10s says affiliate + concept disclosure); no music/SFX has been added or licensed; propose a quiet, no-lyrics, licensed/owned bed with ducking under VO only after owner approval; no paid asset/music purchase; no dead air; no fake claims. If audio cannot be cleared, ship silent with burned-in text for owner review only, not publish.
6. Crop/aspect/colour: 1080x1920 9:16; cream #F5EFE1, ink #252525, saffron #D9822B, olive/beige/black garment palette; keep contrast/readability; no filters that alter product colours; cover frame from hook/title centered for 4:5 crop.
7. Ending frame + export settings: end on CTA card hold; H.264 high bitrate MP4, 1080x1920, 30fps, yuv420p, AAC audio only if approved later; no watermark; verify duration/loudness after audio.
8. Honest missing/blocked checklist: all 18 visual assets exist in `visual_assets/` (verified by tool); audio/VO/music MISSING; owner audio approval and external_publish gate BLOCKED/PENDING; no final publish export yet. Preview file verified as silent draft.
9. Pre-export QA checklist.

Output only the complete Markdown deliverable (~1,000-1,500 words). It will be saved directly as `editing_timeline.md`.
"""
r = call_agent("editor_copilot", "12_editor_copilot", TASK, context_text=CONTEXT, prefetch_tools=[
    ("content_brief", {}, 1500),
    ("asset_inventory", {"package_dir": "runs/qualification/reel-e2e-20261224T1627Z/visual_assets"}, 5500),
], max_tokens=3600)
print(json.dumps({k: v for k, v in r.items() if k != "content"}, ensure_ascii=False, indent=2))
print("--- preview ---")
print(r.get("content", "")[:1800])
(OUT / "editing_timeline.md").write_text(r.get("content", "").strip() + "\n", encoding="utf-8")
