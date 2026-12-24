from pathlib import Path
import sys
sys.path.insert(0, r"C:\Users\Administrator\Downloads\Affiliate-Marketting\boss-agent")
from boss_agent.creative_pipeline import build_srt

OUT = Path(__file__).resolve().parents[1]
cues = [
    {"start": 0.0, "end": 2.8, "text": "1 WHITE TEE\n5 WINTER MOODS\nGen Z winter lookbook · faceless AI concept · not exact products"},
    {"start": 2.8, "end": 5.2, "text": "01 / 05 — COLLEGE\nBrown jacket · white tee · blue jeans"},
    {"start": 5.2, "end": 7.0, "text": "01 / COLLEGE — DETAIL\nLayer + white tee: open jacket, clean white tee base"},
    {"start": 7.0, "end": 9.4, "text": "02 / 05 — EVENING\nBlack puffer · white tee · black jeans"},
    {"start": 9.4, "end": 11.2, "text": "02 / EVENING — DETAIL\nBlack layer + jeans: black layer, white tee, black jeans"},
    {"start": 11.2, "end": 13.6, "text": "03 / 05 — SMART CASUAL\nOlive overshirt · white tee · beige chinos"},
    {"start": 13.6, "end": 15.4, "text": "03 / SMART CASUAL — DETAIL\nOlive + chino: utility overshirt, clean white layer"},
    {"start": 15.4, "end": 17.8, "text": "04 / 05 — COZY\nGrey sweater · white tee · charcoal trousers"},
    {"start": 17.8, "end": 19.6, "text": "04 / COZY — DETAIL\nGrey layer + collar: grey layer, white collar, soft drape"},
    {"start": 19.6, "end": 22.0, "text": "05 / 05 — STATEMENT\nCamel coat · white tee · dark jeans · Chelsea boots"},
    {"start": 22.0, "end": 23.8, "text": "05 / STATEMENT — DETAIL\nCamel + long coat: long coat, white tee, dark jeans"},
    {"start": 23.8, "end": 25.0, "text": "5 LOOKS · 1 WHITE TEE\nFive looks. One white tee. Quick recap."},
    {"start": 25.0, "end": 30.0, "text": "5 LOOKS · 1 WHITE TEE\nWhich one is your vibe?\nFollow and comment — TEE\nFITCHECK DIARIES"},
]
srt = build_srt(cues)
(OUT / "subtitles.srt").write_text(srt, encoding="utf-8", newline="\n")
print("wrote", len(srt), "chars; cues", len(cues))
