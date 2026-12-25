"""One-shot validator & renderer for the owner-assisted ChatGPT Images Reel.

Run once the 4 images are saved in `chatgpt_images/`:
    python runs/qualification-p2-product-20261224/render_qualification_reel.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

RUN_DIR = Path(__file__).resolve().parent
BOSS_ROOT = RUN_DIR.parents[1]
if str(BOSS_ROOT) not in sys.path:
    sys.path.insert(0, str(BOSS_ROOT))

from boss_agent.chatgpt_asset_ingest import SceneAssetRequest, build_asset_manifest  # noqa: E402
from boss_agent.env import load_env  # noqa: E402
from boss_agent.reel_engine import ReelBeat, render_reel  # noqa: E402

IMG_DIR = RUN_DIR / "chatgpt_images"
EXPECTED = [
    ("scene_01_hook", "3 EVERYDAY FITS", "3 wardrobe basics se roz clean look — sorted!", True),
    ("scene_02_black_jeans", "FIT 1: BLACK JEANS", "Regular-fit black jeans: clean straight line.", False),
    ("scene_03_white_polo", "FIT 2: WHITE POLO", "Classic white polo: smart collar for college & cafe.", True),
    ("scene_04_white_tee_cta", "FIT 3 + CTA", "Pure cotton white tee layer. Follow & comment FIT!", False),
]


def main() -> int:
    pack = json.loads((RUN_DIR / "chatgpt_prompt_pack.json").read_text(encoding="utf-8"))
    by_scene = {s["scene_id"]: s for s in pack["scenes"]}
    requests = [
        SceneAssetRequest(
            scene_id=sid,
            image_path=str(IMG_DIR / f"{sid}.png"),
            prompt_used=by_scene[sid]["prompt"],
            outfit_summary=by_scene[sid]["outfit_description"],
        )
        for sid, _, _, _ in EXPECTED
    ]
    manifest = build_asset_manifest(
        concept_id=pack["concept_id"],
        requests=requests,
        expected_scene_ids=[sid for sid, _, _, _ in EXPECTED],
        out_manifest=RUN_DIR / "chatgpt_asset_manifest.json",
    )
    if not manifest["complete"]:
        print("STOP — ChatGPT Images manifest incomplete:", json.dumps(manifest["errors"], indent=2))
        return 1

    script_text = (RUN_DIR / "script_hinglish.txt").read_text(encoding="utf-8").strip()
    beats = [
        ReelBeat(
            image_path=str(IMG_DIR / f"{sid}.png"),
            duration_s=6.0,
            header_tag=tag,
            caption_line=cap,
            zoom_in=zoom_in,
        )
        for sid, tag, cap, zoom_in in EXPECTED
    ]
    env = load_env()
    env["FITCHECK_RUN_DIR"] = str(RUN_DIR)
    res = render_reel(
        beats=beats,
        out_dir=RUN_DIR / "final_output",
        script_text=script_text,
        tts_provider="auto",  # ElevenLabs if opted in via FITCHECK_USE_ELEVENLABS_TTS=1, else edge-tts
        tts_rate="+18%",
        sync_to_vo=True,
        burn_captions=True,
        env=env,
    )
    print(json.dumps({
        "ok": res["ok"],
        "video_path": res["video_path"],
        "duration_s": res["probe"]["duration_s"],
        "vo_duration_s": res["voiceover"]["duration_s"],
        "inspection_ok": res["inspection"]["ok"],
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
