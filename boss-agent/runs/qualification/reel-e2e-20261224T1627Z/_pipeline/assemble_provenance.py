from pathlib import Path
import hashlib, json

OUT = Path(__file__).resolve().parents[1]
specs = json.loads((OUT / "workflow_logs" / "visual_asset_specs.json").read_text(encoding="utf-8"))
hashes = json.loads((OUT / "workflow_logs" / "asset_hashes.json").read_text(encoding="utf-8"))
probe = json.loads((OUT / "workflow_logs" / "preview_ffprobe.json").read_text(encoding="utf-8"))

assets = []
for a in specs["assets"]:
    fn = a["filename"]
    h = hashes[fn]
    assets.append({
        "asset_id": a["shot"],
        "filename": fn,
        "path": f"visual_assets/{fn}",
        "type": "programmatic_illustration",
        "source_or_tool": "FitCheck original programmatic renderer (Pillow) — no generative model, no external images",
        "model_prompt_version": "visual_asset_specs.json by ai_lookbook_producer; renderer render_assets.py; no AI model/prompt executed",
        "rights_status": "owned_original_generated",
        "ai_flag": False,
        "product_truth_ref": "styling representation of verified product colour/type only; not an exact product photo; generic props brand/material UNKNOWN",
        "label_required": True,
        "sha256": h["sha256"],
        "bytes": h["bytes"],
        "dimensions": f"{h['width']}x{h['height']}",
        "intended_shot": a["shot"],
        "timecode": a["timecode"],
        "status": "verified_ready",
        "notes": a.get("notes", ""),
    })

video = OUT / "visual_assets" / "preview_54s_silent.mp4"
vbytes = video.read_bytes()
assets.append({
    "asset_id": "PREVIEW",
    "filename": "preview_54s_silent.mp4",
    "path": "visual_assets/preview_54s_silent.mp4",
    "type": "owned_preview_video",
    "source_or_tool": "Local ffmpeg concat from the 18 programmatic PNG frames (render_video.py); no paid/cloud tool, no AI video model",
    "model_prompt_version": "ffmpeg/libx264; 54.0s, 1080x1920, 30fps, yuv420p, silent",
    "rights_status": "owned_original_generated",
    "ai_flag": False,
    "product_truth_ref": "same as source frames; no exact product photo claim",
    "label_required": True,
    "sha256": hashlib.sha256(vbytes).hexdigest(),
    "bytes": len(vbytes),
    "dimensions": "1080x1920",
    "intended_shot": "all 18 shots (54.0s silent visual draft)",
    "timecode": "0:00-0:54",
    "status": "editing_ready_preview_not_publish_ready",
    "notes": "Burned-in persistent labels; no audio stream; VO/music not recorded/licensed; owner audio approval and external_publish gate pending.",
    "ffprobe": probe,
})

manifest = {
    "package": "FitCheck Reels E2E qualification — 3 BASICS → 5 LOOKS",
    "generated_at_utc": "2026-12-24T16:55:00Z",
    "scope": "Visual assets produced for owner review only; no publishing, spending, account change or AI generation.",
    "visual_system": specs.get("visual_system", {}),
    "production_note": (
        "All 18 stills are original programmatic flat-lay/outfit-card illustrations drawn locally with Python Pillow. "
        "They are NOT AI-generated images and do not depict real people, faces, real photos or true try-ons. "
        "No paid image-generation tool was called; the OpenCode image tool status reported empty workspace balance, "
        "and the future AI prompt pack is prompt-only (IMAGE GENERATION BLOCKED)."
    ),
    "assets": assets,
    "missing_assets": [
        "recorded voiceover audio (planned; not recorded)",
        "licensed/owned music bed and SFX (not added/licensed)",
        "captioned SRT file for final edit (not yet produced; caption text available)",
        "publish-ready 1080x1920 MP4 with approved audio (not produced; only silent visual preview exists)",
        "real product-reference photographs for the selected SKUs (not supplied; local screenshot proof exists but not used as public asset)"
    ],
    "blocked_assets": [
        {
            "asset": "AI-generated lookbook images (optional future route)",
            "status": "BLOCKED — image generation tool/workspace balance empty; paid generation not authorized",
            "note": "Prompt-only pack exists in agent_outputs/11_ai_lookbook_producer.md; if later used, label 'AI concept visuals' >=1/3 runtime + caption + platform AI flag; no brand logos/price."
        }
    ],
    "label_plan": [
        {
            "label": "Affiliate",
            "on_screen_start": "0:00",
            "on_screen_end": "0:54",
            "total_seconds": 54,
            "minimum_required_seconds": 18,
            "caption_required": True,
            "status": "present_full_54s"
        },
        {
            "label": "CONCEPT VISUALS — NOT A REAL PHOTO/TRY-ON",
            "on_screen_start": "0:00",
            "on_screen_end": "0:54",
            "total_seconds": 54,
            "minimum_required_seconds": 18,
            "caption_required": True,
            "status": "present_full_54s"
        }
    ],
    "known_limitations": [
        "Illustrations are generic/unbranded and do not show exact branded product appearance.",
        "No audio/VO/music in preview; silent draft only.",
        "No real photos/try-ons; no AI image generation performed.",
        "Generic props (overshirts, chinos, shoes, accessories) are styling ideas; brand/material UNKNOWN and not affiliate SKUs."
    ],
    "truth_evidence_references": [
        "boss-agent/runs/truth/2026-12-22_myntra_levis-soft-cotton-tee.png",
        "boss-agent/runs/truth/2026-12-22_beyoung_black-regular-fit-jeans.png",
        "boss-agent/runs/truth/2026-12-22_beyoung_classic-white-polo.png"
    ]
}
(OUT / "asset_provenance.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("wrote asset_provenance.json assets", len(assets))
