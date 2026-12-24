from pathlib import Path
import hashlib, json, sys
OUT=Path(__file__).resolve().parents[1]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

files=[]
for p in sorted(OUT.rglob("*")):
    if not p.is_file(): continue
    rel=p.relative_to(OUT).as_posix()
    if rel=="provenance.json" or "__pycache__" in rel: continue
    files.append({"path":rel,"bytes":p.stat().st_size,"sha256":sha(p)})

manifest={
 "package":"FitCheck Shark Mode — 19-Agent Creative War Room (post-audit corrected v2/v3)",
 "date":"2026-12-24",
 "branch":"feat/shark-mode-reel",
 "status":"BLOCKED BY REAL CAPABILITY — character qualification FAILED; no final Reel produced; compliance preflight BLOCK; independent audit NOT QUALIFIED",
 "character_requirement":"mid/average male build, bright modern Gen Z, natural non-oval face with jawline, consistent identity, believable fit/drape",
 "character_assets":[],
 "visual_assets":[],
 "final_reel":None,
 "actual_voiceover":{"file":"voiceover.mp3","source":"edge-tts en-IN-PrabhatNeural +32% +3Hz","duration_s":35.904,"proxy":"TTS, not human-recorded","subtitles":"subtitles.srt","raw_subtitles":"audio/voiceover_raw_edgetts.srt","cues":14},
 "audit":{"report":"evaluation/independent_shark_audit.md","status":"NOT QUALIFIED; pre-production scores updated after corrections; final video qualification NOT_RUN/BLOCKED"},
 "compliance_preflight":{"report":"evaluation/final_compliance_preflight.md","verdict":"BLOCK"},
 "corrections_applied":[
   "orchestrator re-scored all 3 complete scripts (no proxy/missing-concept caveat)",
   "timing_map.md from actual SRT; script/storyboard/edit cue-exact; SRT 50ms cue-1 overlap trimmed; raw kept",
   "storyboard v3 stages locked face-visible character on-body; faceless/blank-face substitution rejected",
   "edit blueprint regenerated for 35.904s TTS; stale 34s edition archived",
   "caption/alt de-facelessed; affiliate disclosure withheld (no approved link/brand material)",
   "Google Flow recorded as banned tool; attempts abandoned with no asset"
 ],
 "missing":[
   "compliant mid-build bright Gen Z natural-non-oval-face character assets",
   "visual look assets / motion clips / final rendered Reel",
   "final edit timeline verified against rendered video",
   "music/SFX assets and actual audio mix",
   "human/owner-approved VO (current is edge-tts)",
   "exact selected-product visual matches",
   "platform AI-content label / human legal-ASCI review",
   "live affiliate funnel, approved links, real-comment follow-gate test, Insights/performance data",
   "owner resolution of face-visible character vs faceless-channel policy",
   "raw generate_image provider error payload captured inside workflow_logs (generation failure is narrative-only)"
 ],
 "original_research_preserved":"compititor-research/phase1-wearing-diaries and phase2-wearing-diaries untouched; read-only",
 "no_external_actions":"No publish/DM/comment/spend/link activation/merchant contact/account change/merge main.",
 "files":files
}
(OUT/"provenance.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print("provenance files",len(files))
