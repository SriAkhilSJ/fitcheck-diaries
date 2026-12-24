from pathlib import Path
import hashlib, json, subprocess, sys
sys.path.insert(0, r"C:\Users\Administrator\Downloads\Affiliate-Marketting\boss-agent")
from boss_agent.creative_pipeline import sha256_file
from PIL import Image

OUT = Path(__file__).resolve().parents[1]
asset_sources = json.loads((OUT / "workflow_logs" / "asset_sources.json").read_text(encoding="utf-8"))
looks = {1:"College",2:"Evening",3:"Smart Casual",4:"Cozy",5:"Statement"}

def probe(p):
    pr = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration,size,bit_rate:stream=codec_name,codec_type,width,height,r_frame_rate,nb_frames","-of","json",str(p)],capture_output=True,text=True)
    return json.loads(pr.stdout or "{}")

assets=[]
for d in asset_sources["derivatives"]:
    rel=d["asset"]; p=OUT/rel
    fn=p.name
    if "detail" in rel:
        aid=f"detail-{int(d['look']):02d}"; typ="derived_detail_crop"
        intended=f"Look {d['look']} {d['look_name']} texture detail"
    elif "flatlay" in rel:
        aid="flatlay"; typ="ai_concept_image"; intended="CTA flat-lay recap"
    else:
        aid=f"hero-{int(d['look']):02d}"; typ="ai_concept_image"; intended=f"Look {d['look']} {d['look_name']} full look"
    assets.append({
        "asset_id": aid,
        "filename": fn,
        "path": rel,
        "type": typ,
        "source_or_tool": "FitCheck-owned v0.2 AI concept image (v0.2 package note: generated externally via ChatGPT PC; source file mtimes 2026-12-23 20:00 UTC for look-01 and 2026-12-24 06:20-06:28 UTC for look-02-05/flatlay; no prompt/export log preserved); normalized/cropped locally with Pillow in Stage 2",
        "source_file": d["source"],
        "source_sha256": d["source_sha256"],
        "model_prompt_version": "Original v0.2 FitCheck lookbook asset (external ChatGPT/PC export per package note); no prompt/export log preserved; no new generative model call in Stage 2",
        "rights_status": "FitCheck_owned_AI_concept_assets_v0.2 (ownership asserted by project docs; no prompt/export log preserved)",
        "ai_flag": True,
        "label_required": True,
        "product_truth_ref": "white tee styling concept only; not exact branded product photo; other garments generic styling concepts, brand/material UNKNOWN",
        "sha256": sha256_file(p),
        "bytes": p.stat().st_size,
        "dimensions": "1080x1920",
        "intended_shot": intended,
        "status": "verified_ready_for_draft_review",
        "notes": "AI concept visual; faceless blank-face model; not real photo/try-on; no logos/prices."
    })

# video
for fn, typ, status, notes in [
    ("final_reel.mp4","owned_preview_video","draft_owner_review","30.0s 1080x1920 30fps H.264 + AAC licensed music-only; AI concept visuals; not publish-ready."),
    ("silent_preview.mp4","owned_preview_video","draft_owner_review","30.0s 1080x1920 30fps H.264; no audio; AI concept visuals; not publish-ready."),
]:
    p=OUT/fn
    assets.append({
        "asset_id": fn.replace(".mp4",""),
        "filename": fn,
        "path": fn,
        "type": typ,
        "source_or_tool": "FitCheck local Python/Pillow frame renderer + ffmpeg/libx264 (Stage 2); no cloud/paid video tool",
        "model_prompt_version": "render_stage2_reel.py Iteration 3; 30.0s timeline; 17 shots",
        "rights_status": "FitCheck_owned_derivative",
        "ai_flag": True,
        "label_required": True,
        "product_truth_ref": "same as source AI concept images; white tee anchor concept only; not exact products",
        "sha256": sha256_file(p),
        "bytes": p.stat().st_size,
        "dimensions": "1080x1920",
        "intended_shot": "all 17 shots / 30.0s",
        "status": status,
        "notes": notes,
        "ffprobe": probe(p),
    })
# music
music=OUT/"audio"/"pixabay_fassounds_lofi_chill.mp3"
if music.is_file():
    assets.append({
        "asset_id":"music-pixabay-fassounds",
        "filename":music.name,
        "path":"audio/"+music.name,
        "type":"licensed_music",
        "source_or_tool":"Pixabay CDN download; FASSounds 'Lofi Chill - Commercial Fashion Vlog'",
        "model_prompt_version":"n/a",
        "rights_status":"Pixabay Content License (free for commercial use); license/source in audio/AUDIO_LICENSE.txt",
        "ai_flag":False,
        "label_required":False,
        "product_truth_ref":"n/a",
        "sha256":sha256_file(music),
        "bytes":music.stat().st_size,
        "dimensions":"n/a",
        "intended_shot":"music-only bed 30.0s",
        "status":"licensed",
        "notes":"No TTS/VO in final; prior TTS rejected/parked; track trimmed and faded."
    })

support=[]
for rel in ["README.md","script.md","subtitles.srt","final_caption.txt","storyboard.md","edit_timeline.md","caption.md","product_reference_catalog.csv","product_accuracy_report.md","concept.md","creative_research.md","baseline_audit.md","experiment_hypothesis.md","experiment_plan.md","affiliate_funnel_status.md","competitor_comparison.md","code_change_log.md","quality_audit.md","owner_handoff.md","audio/AUDIO_LICENSE.txt","workflow_logs/stage2_contact_sheet.jpg","workflow_logs/technical_checks.txt"]:
    p=(OUT/rel).resolve()
    if p.is_file():
        support.append({"path":rel,"sha256":sha256_file(p),"bytes":p.stat().st_size})

manifest={
    "package":"FitCheck Stage 2 — 1 WHITE TEE. 5 WINTER MOODS.",
    "created_at_utc":"2026-12-24",
    "status":"DRAFT_FOR_OWNER_REVIEW — no publish/DM/spend/account/link change",
    "generative_note":"No new AI image was generated in Stage 2. Source photoreal images are FitCheck-owned AI concept assets from v0.2 (ChatGPT PC, 23 Dec 2026); Stage 2 created normalized derivatives, detail crops, motion edit, overlays and music mux locally.",
    "assets":assets,
    "support_files":support,
    "label_plan":[
        {"label":"AI CONCEPT VISUALS — NOT A REAL TRY-ON","start":"0:00","end":"0:30","total_seconds":30.0,"minimum_required_seconds":10.0,"status":"present_full_runtime","caption_required":True},
        {"label":"Affiliate","start":"0:00","end":"0:30","total_seconds":30.0,"minimum_required_seconds":10.0,"status":"present_full_runtime","caption_required":True}
    ],
    "missing_assets":[
        "new AI-generated images for white polo / exact selected products (live image generation unavailable; not faked)",
        "recorded voiceover/TTS (prior owner-rejected TTS not reused; optional VO script only)",
        "exact product photos / merchant-permission visual assets (not obtained)",
        "real-comment follow-gate live test and live affiliate link delivery (not authorized/not run)",
        "actual audience/performance data (0 posts; Insights not connected)"
    ],
    "known_limitations":[
        "Visuals are AI concept styling, not real photos/try-ons and not exact selected-SKU photos.",
        "White polo is verified in ledger but excluded from this Reel visuals; black jeans visual is generic approximation; only white tee is anchored as a selected product concept.",
        "Music license is Pixabay Content License (scope/territory limits not legally reviewed); no TTS final; no owner audio approval yet. AI asset ownership is asserted by project docs; no ChatGPT prompt/export log preserved; source files written 23-24 Dec 2026.",
        "Levi's live page recheck timed out; sizes/stock UNKNOWN; Levi's link affiliated=false/tracking pending; Beyoung links not approved for this Reel.",
        "No publication, no performance metrics, no conversion evidence.",
        "Evaluation is independent agent/visual review, not a human panel or legal certification."
    ]
}
(OUT/"provenance.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print("wrote provenance.json assets",len(assets),"support",len(support))
