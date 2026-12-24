"""Assemble the 18 rendered PNG frames into a silent 54s 1080x1920 preview MP4 using local ffmpeg."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]
ASSETS = OUT / "visual_assets"
SPECS = json.loads((OUT / "workflow_logs" / "visual_asset_specs.json").read_text(encoding="utf-8"))

DURATIONS = {
    "00_hook.png": 4.0, "01_title.png": 2.0,
    "look-01-flatlay.png": 2.8, "look-01-styled.png": 2.8, "look-01-detail.png": 2.8,
    "look-02-flatlay.png": 2.8, "look-02-styled.png": 2.8, "look-02-detail.png": 2.8,
    "look-03-flatlay.png": 2.8, "look-03-styled.png": 2.8, "look-03-detail.png": 2.8,
    "look-04-flatlay.png": 2.8, "look-04-styled.png": 2.8, "look-04-detail.png": 2.8,
    "look-05-flatlay.png": 2.8, "look-05-styled.png": 2.8, "look-05-detail.png": 2.8,
    "cta.png": 6.0,
}

concat_lines = []
for asset in SPECS["assets"]:
    path = (ASSETS / asset["filename"]).resolve().as_posix()
    dur = DURATIONS[asset["filename"]]
    concat_lines.append(f"file '{path}'")
    concat_lines.append(f"duration {dur}")
# concat demuxer needs the final file repeated so its duration is honoured
concat_lines.append(f"file '{(ASSETS / SPECS['assets'][-1]['filename']).resolve().as_posix()}'")
concat = OUT / "workflow_logs" / "ffmpeg_concat.txt"
concat.write_text("\n".join(concat_lines) + "\n", encoding="utf-8")

out_video = ASSETS / "preview_54s_silent.mp4"
cmd = [
    "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
    "-f", "concat", "-safe", "0", "-i", str(concat),
    "-vf", "fps=30,fade=t=in:st=0:d=0.35,fade=t=out:st=53.4:d=0.6,format=yuv420p",
    "-t", "54", "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "19",
    "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out_video),
]
proc = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
print("ffmpeg returncode", proc.returncode)
if proc.stderr:
    print(proc.stderr[-2000:])
if proc.returncode != 0:
    sys.exit(proc.returncode)
# verify with ffprobe
probe = subprocess.run(
    ["ffprobe", "-v", "error", "-show_entries",
     "format=duration,size,format_name:stream=codec_name,width,height,r_frame_rate,nb_frames,codec_type",
     "-of", "json", str(out_video)],
    capture_output=True, text=True, timeout=60,
)
print(probe.stdout)
info = json.loads(probe.stdout or "{}")
(OUT / "workflow_logs" / "preview_ffprobe.json").write_text(json.dumps(info, indent=2), encoding="utf-8")
