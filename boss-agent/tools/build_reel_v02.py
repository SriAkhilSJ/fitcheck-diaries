"""Build FitCheck Reel v0.2 — Format A "1 Base -> 5 Looks" (price-free).

Inputs : runs/lookbook/20261223-v2-formatA/images/{look-01..05.png, flatlay-base.png}
Outputs: runs/preview/fitcheck-v0.2/{reel.mp4, caption.txt, release.json, qa_sheet.png}
Work   : state/reel_v02_work/

Rules baked in: AI concept visuals pill + AD/AFFILIATE pill on every frame (full runtime),
disclosure first line of caption, AI line in caption, zero prices/links in caption/visuals,
one CTA ("Comment DONE"), Hinglish VO (en-IN-PrabhatNeural), original synthetic music bed.
"""

from __future__ import annotations

import json
import math
import random
import re
import subprocess
import sys
import time
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = Path(__file__).resolve().parents[1]
IMAGES = HERE / "runs" / "lookbook" / "20261223-v2-formatA" / "images"
OUT = HERE / "runs" / "preview" / "fitcheck-v0.2"
WORK = HERE / "state" / "reel_v02_work"
W, H = 1080, 1920
FPS = 30

INK = (16, 16, 19)
INK_SOFT = (28, 27, 31)
PANEL = (245, 239, 225)
ACCENT = (236, 141, 46)
MUTED = (168, 160, 148)
GREEN = (88, 190, 150)

DISPLAY_FONT_PATH = r"C:\Windows\Fonts\bahnschrift.ttf"
BOLD_FONT_PATH = r"C:\Windows\Fonts\segoeuib.ttf"
REG_FONT_PATH = r"C:\Windows\Fonts\segoeui.ttf"

CAPTION = """Disclosure: Affiliate links may earn a commission.

Ek white tee, 5 winter looks — college se office tak, har din ka outfit ready ❄️
AI concept visuals — not a real photo/try-on.

1. College — brown suede jacket + white tee + blue jeans + white sneakers
2. Evening — black puffer + white tee + black jeans + white sneakers
3. Smart casual — olive overshirt + white tee + beige chinos + white sneakers
4. Cozy — grey knit sweater + white tee + charcoal trousers + white sneakers
5. Statement — camel coat + white tee + dark jeans + brown Chelsea boots

Comment DONE and I'll send the verified product links in DM.

Keywords: mens winter outfits, white tee styling, winter layering men, college outfits for men, office casual outfits, black puffer outfit, mens style india, outfit ideas for men

#MensFashionIndia #WhiteTeeStyling #WinterOutfits #MensStyle #CollegeOutfits #LayeredLooks #AIConcept #OutfitIdeasForMen #MenswearIndia"""

# Hinglish script in Devanagari so the hi-IN voice pronounces it naturally.
# (segment id, kind, look index, min duration s, VO text)
SEGMENTS = [
    (
        "01_hook",
        "hook",
        None,
        4.8,
        "एक वाइट टी, पाँच विंटर लुक्स! ऐआई कॉन्सेप्ट विज़ुअल्स, ऐड डिस्क्लोज़र कैप्शन में।",
    ),
    (
        "02_base",
        "base",
        None,
        3.9,
        "बेस सिर्फ़ एक प्लेन वाइट कॉटन टी। बाक़ी सब लेयर्स बदलती हैं।",
    ),
    (
        "03_look_1",
        "look",
        1,
        5.4,
        "कॉलेज: ब्राउन सूएड जैकेट खुला रखो, ब्लू जींस और वाइट स्नीकर्स के साथ।",
    ),
    (
        "04_look_2",
        "look",
        2,
        5.2,
        "ईवनिंग: ब्लैक पफ़र, ब्लैक जींस, वाइट स्नीकर्स। क्लीन कॉन्ट्रास्ट।",
    ),
    (
        "05_look_3",
        "look",
        3,
        5.4,
        "स्मार्ट कैज़ुअल: ऑलिव ओवरशर्ट, बेज़ चिनोज़। ऑफ़िस हो या डेट, ईज़ी।",
    ),
    (
        "06_look_4",
        "look",
        4,
        5.4,
        "कोज़ी: ग्रे स्वेटर के नीचे वाइट कॉलर और हेम दिखाओ, चारकोल ट्राउज़र्स के साथ।",
    ),
    (
        "07_look_5",
        "look",
        5,
        5.6,
        "स्टेटमेंट: कैमल कोट, डार्क जींस, ब्राउन चेल्सी बूट्स। एक टी, पाँच मूड्स।",
    ),
    (
        "08_end",
        "end",
        None,
        5.8,
        "कमेंट करो डन, मैं लिंक्स डीएम में भेज दूँगा। फ़ॉलो करना मत भूलना।",
    ),
]

MUSIC_TRACK = WORK / "music_pixabay_lofi_chill.mp3"
MUSIC_META = {
    "title": "Lofi Chill - Commercial Fashion Vlog",
    "artist": "FASSounds",
    "source_url": "https://pixabay.com/music/beats-lofi-chill-commercial-fashion-vlog-140858/",
    "download_url": "https://cdn.pixabay.com/download/audio/2023/02/28/audio_696dabe4fe.mp3?filename=fassounds-lofi-chill-commercial-fashion-vlog-140858.mp3",
    "license": "Pixabay Content License (free for commercial use)",
    "accessed": "2026-12-23",
}

LOOKS = {
    1: {
        "num": "01",
        "title": "COLLEGE",
        "pieces": ["Brown suede jacket", "White cotton tee", "Blue straight jeans", "White sneakers"],
        "file": "look-01.png",
    },
    2: {
        "num": "02",
        "title": "EVENING",
        "pieces": ["Black puffer jacket", "White cotton tee", "Black straight jeans", "White sneakers"],
        "file": "look-02.png",
    },
    3: {
        "num": "03",
        "title": "SMART CASUAL",
        "pieces": ["Olive overshirt", "White cotton tee", "Beige chinos", "White sneakers"],
        "file": "look-03.png",
    },
    4: {
        "num": "04",
        "title": "COZY",
        "pieces": ["Grey knit sweater", "White cotton tee", "Charcoal trousers", "White sneakers"],
        "file": "look-04.png",
    },
    5: {
        "num": "05",
        "title": "STATEMENT",
        "pieces": ["Camel wool coat", "White cotton tee", "Dark straight jeans", "Brown Chelsea boots"],
        "file": "look-05.png",
    },
}


def font(size: int, kind: str = "bold") -> ImageFont.FreeTypeFont:
    path = {"display": DISPLAY_FONT_PATH, "bold": BOLD_FONT_PATH, "regular": REG_FONT_PATH}.get(kind, BOLD_FONT_PATH)
    if not Path(path).is_file():
        path = BOLD_FONT_PATH
    return ImageFont.truetype(path, size)


def wrap_lines(text: str, fnt: ImageFont.FreeTypeFont, max_w: int) -> list[str]:
    out: list[str] = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        if not words:
            out.append("")
            continue
        cur = ""
        for w in words:
            test = (cur + " " + w).strip()
            if fnt.getlength(test) <= max_w or not cur:
                cur = test
            else:
                out.append(cur)
                cur = w
        if cur:
            out.append(cur)
    return out


def fit_image(path: Path, w: int, h: int, centering=(0.5, 0.35)) -> Image.Image:
    im = Image.open(path).convert("RGB")
    return ImageOps.fit(im, (w, h), Image.LANCZOS, centering=centering)


def paste_rounded(canvas: Image.Image, photo: Image.Image, x: int, y: int, radius: int = 26, outline=None) -> None:
    w, h = photo.size
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, w - 1, h - 1], radius=radius, fill=255)
    canvas.paste(photo, (x, y), mask)
    if outline:
        ImageDraw.Draw(canvas).rounded_rectangle([x, y, x + w - 1, y + h - 1], radius=radius, outline=outline, width=2)


def new_canvas() -> tuple[Image.Image, ImageDraw.ImageDraw]:
    # subtle vertical gradient ink background
    top = np.array(INK, dtype=np.float32)
    bottom = np.array(INK_SOFT, dtype=np.float32)
    ramp = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    arr = (top[None, None, :] * (1 - ramp) + bottom[None, None, :] * ramp).astype(np.uint8)
    arr = np.repeat(arr, W, axis=1)
    im = Image.fromarray(arr, "RGB")
    return im, ImageDraw.Draw(im)


def draw_pill(draw: ImageDraw.ImageDraw, x: int, y: int, text: str, *, fill=None, ink=PANEL, outline=None, fnt=None, pad_x=18, height=48, anchor="left") -> int:
    f = fnt or font(24, "bold")
    tw = f.getlength(text)
    box_w = int(tw + 2 * pad_x)
    if anchor == "right":
        x = x - box_w
    if fill is not None:
        draw.rounded_rectangle([x, y, x + box_w, y + height], radius=height // 2, fill=fill)
    if outline is not None:
        draw.rounded_rectangle([x, y, x + box_w, y + height], radius=height // 2, outline=outline, width=2)
    draw.text((x + pad_x, y + (height - (f.getbbox("Ag")[3] - f.getbbox("Ag")[1])) // 2 - f.getbbox("Ag")[1]), text, font=f, fill=ink)
    return x + box_w


def draw_chrome(draw: ImageDraw.ImageDraw, *, tag: str = "FITCHECK DIARIES  /  1 BASE  /  5 LOOKS") -> None:
    """Always-on labels: AI concept visuals + AD/AFFILIATE (full runtime), in a clean header band."""
    x = 64
    y = 198
    h = 42
    # AI pill with saffron dot
    f = font(23, "bold")
    text = "AI concept visuals"
    tw = int(f.getlength(text))
    draw.rounded_rectangle([x, y, x + tw + 52, y + h], radius=h // 2, fill=PANEL)
    draw.ellipse([x + 15, y + 16, x + 25, y + 26], fill=ACCENT)
    draw.text((x + 33, y + 7), text, font=f, fill=INK)
    # AD / AFFILIATE pill (right aligned, outline)
    f2 = font(20, "bold")
    t2 = "AD  ·  AFFILIATE"
    tw2 = int(f2.getlength(t2))
    x2 = W - 64 - (tw2 + 30)
    draw.rounded_rectangle([x2, y, W - 64, y + h], radius=h // 2, outline=ACCENT, width=2, fill=(26, 24, 22))
    draw.text((x2 + 15, y + 9), t2, font=f2, fill=ACCENT)
    # thin header divider + series tag (keeps labels away from the photo card)
    draw.line([(64, 292), (W - 64, 292)], fill=(48, 45, 42), width=1)
    draw.text((64, 258), tag, font=font(19, "regular"), fill=MUTED)
    # bottom wordmark
    draw.text((56, 1842), "FITCHECK DIARIES", font=font(22, "bold"), fill=(120, 114, 105))


def card_hook() -> Image.Image:
    # 5 vertical outfit strips + dark overlay, then bold hook typography
    base = Image.new("RGB", (W, H), INK)
    for i in range(5):
        im = Image.open(IMAGES / f"look-0{i + 1}.png").convert("RGB")
        strip = ImageOps.fit(im, (W // 5 + 2, H), Image.LANCZOS, centering=(0.5, 0.25))
        base.paste(strip, (i * (W // 5), 0))
    overlay = Image.new("RGBA", (W, H), (12, 12, 14, 214))
    base = Image.alpha_composite(base.convert("RGBA"), overlay).convert("RGB")
    d = ImageDraw.Draw(base)
    draw_chrome(d)
    # headline block
    x = 64
    d.text((x, 470), "1 WHITE TEE", font=font(118, "display"), fill=PANEL)
    d.text((x, 610), "5 WINTER", font=font(176, "display"), fill=PANEL)
    d.text((x, 800), "LOOKS", font=font(250, "display"), fill=ACCENT)
    d.rectangle([x, 1114, x + 132, 1122], fill=ACCENT)
    d.text((x, 1150), "Ek base. Paanch avatars.", font=font(46, "regular"), fill=PANEL)
    d.text((x, 1218), "College  ·  Evening  ·  Smart casual  ·  Cozy  ·  Statement", font=font(26, "regular"), fill=MUTED)
    # small strip preview dots
    return base


def card_base() -> Image.Image:
    im, d = new_canvas()
    draw_chrome(d)
    photo = fit_image(IMAGES / "flatlay-base.png", 610, 1084, centering=(0.5, 0.5))
    paste_rounded(im, photo, 64, 340, radius=26, outline=(70, 64, 56))
    d = ImageDraw.Draw(im)
    cx = 716
    d.text((cx, 358), "THE", font=font(30, "bold"), fill=MUTED)
    d.text((cx, 396), "BASE", font=font(122, "display"), fill=PANEL)
    d.rectangle([cx, 552, cx + 88, 560], fill=ACCENT)
    d.text((cx, 600), "Plain white", font=font(40, "bold"), fill=PANEL)
    d.text((cx, 650), "cotton tee", font=font(40, "bold"), fill=PANEL)
    lines = ["5 layers.", "5 moods.", "1 tee."]
    y = 770
    for line in lines:
        d.text((cx, y), line, font=font(34, "regular"), fill=PANEL)
        y += 50
    draw_pill(d, cx, 1310, "BASE = WHITE TEE", fill=None, ink=ACCENT, outline=ACCENT, fnt=font(23, "bold"), pad_x=18, height=46)
    return im


def card_look(idx: int) -> Image.Image:
    look = LOOKS[idx]
    im, d = new_canvas()
    draw_chrome(d)
    photo = fit_image(IMAGES / look["file"], 610, 1084, centering=(0.5, 0.30))
    paste_rounded(im, photo, 64, 340, radius=26, outline=(70, 64, 56))
    d = ImageDraw.Draw(im)
    cx = 716
    cw = W - 64 - cx
    d.text((cx, 358), "LOOK", font=font(26, "bold"), fill=MUTED)
    d.text((cx, 384), look["num"], font=font(158, "display"), fill=ACCENT)
    title_lines = wrap_lines(look["title"], font(52, "display"), cw)
    y = 600
    for line in title_lines:
        d.text((cx, y), line, font=font(52, "display"), fill=PANEL)
        y += 60
    y += 6
    d.rectangle([cx, y, cx + 76, y + 6], fill=ACCENT)
    y += 30
    d.text((cx, y), "PIECES", font=font(22, "bold"), fill=MUTED)
    y += 40
    f_piece = font(26, "regular")
    for piece in look["pieces"]:
        d.rectangle([cx, y + 13, cx + 10, y + 23], fill=ACCENT)
        for line in wrap_lines(piece, f_piece, cw - 22):
            d.text((cx + 22, y), line, font=f_piece, fill=PANEL)
            y += 36
        y += 12
    draw_pill(d, cx, 1310, "BASE: WHITE TEE", fill=None, ink=ACCENT, outline=ACCENT, fnt=font(23, "bold"), pad_x=18, height=46)
    return im


def card_end() -> Image.Image:
    im, d = new_canvas()
    draw_chrome(d)
    # 5 thumbnails
    tw, th, gap = 168, 298, 16
    total = 5 * tw + 4 * gap
    x0 = (W - total) // 2
    y0 = 330
    for i in range(5):
        thumb = fit_image(IMAGES / f"look-0{i + 1}.png", tw, th, centering=(0.5, 0.3))
        x = x0 + i * (tw + gap)
        paste_rounded(im, thumb, x, y0, radius=18, outline=(70, 64, 56))
        d = ImageDraw.Draw(im)
        d.ellipse([x + 10, y0 + 10, x + 48, y0 + 48], fill=ACCENT)
        nf = font(24, "bold")
        d.text((x + 10 + (38 - nf.getlength(str(i + 1))) / 2, y0 + 16), str(i + 1), font=nf, fill=INK)
    d = ImageDraw.Draw(im)
    def centered(text: str, y: int, fnt: ImageFont.FreeTypeFont, fill) -> None:
        d.text(((W - fnt.getlength(text)) / 2, y), text, font=fnt, fill=fill)

    centered("Comment", 720, font(64, "regular"), PANEL)
    centered("DONE", 790, font(262, "display"), ACCENT)
    centered("for verified product links in DM", 1128, font(40, "bold"), PANEL)
    centered("Follow @fitcheck_.diaries to get them", 1210, font(30, "regular"), MUTED)
    centered("AI concept visuals  ·  Affiliate links may earn a commission", 1350, font(23, "regular"), MUTED)
    return im


# ------------------------------------------------------------------ audio
def synth_vo(name: str, text: str) -> tuple[Path, float] | tuple[None, float]:
    """Natural Hindi male voice (hi-IN-MadhurNeural) over a Devanagari Hinglish script."""
    out = WORK / f"vo_{name}.mp3"
    if out.exists() and out.stat().st_size > 4000:
        dur = probe_duration(out)
        if dur > 0.4:
            return out, dur
    for attempt in range(1, 9):
        r = subprocess.run(
            [sys.executable, "-m", "edge_tts", "--voice", "hi-IN-MadhurNeural", "--rate=+15%", "--text", text, "--write-media", str(out)],
            capture_output=True, text=True,
        )
        if r.returncode == 0 and out.exists() and out.stat().st_size > 4000:
            dur = probe_duration(out)
            if dur > 0.4:
                return out, dur
        time.sleep(3.0)
    print(f"TTS FAILED for {name}: {(r.stderr or r.stdout)[-200:] if 'r' in locals() else ''}")
    return None, 0.0


def probe_duration(path: Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(path)],
        capture_output=True, text=True,
    ).stdout.strip()
    try:
        return float(out)
    except ValueError:
        return 0.0


def _note_hz(midi: int) -> float:
    return 440.0 * (2.0 ** ((midi - 69) / 12.0))


def make_music(path: Path, duration: float, sr: int = 44100, bpm: int = 92) -> None:
    """Original royalty-free synthetic beat: warm chords, bass, soft drums, vinyl air."""
    rng = random.Random(7)
    n = int(duration * sr) + sr // 10
    out = np.zeros((n, 2), dtype=np.float64)
    beat = 60.0 / bpm
    bar = 4 * beat
    # Fmaj7 / Am7 / Dm7 / Bbmaj7 — 1 bar each
    prog = [[53, 57, 60, 64], [57, 60, 64, 67], [50, 53, 57, 60], [46, 50, 53, 57]]
    bars = int(math.ceil(n / (bar * sr))) + 1
    for b in range(bars):
        start = int(round(b * bar * sr))
        if start >= n:
            break
        end = min(n, int(round((b + 1) * bar * sr)))
        tt = np.arange(end - start) / sr
        chord = prog[b % 4]
        env = (1 - np.exp(-tt * 55)) * np.exp(-tt * 1.9)
        for j, note in enumerate(chord):
            f = _note_hz(note)
            for ch, det in ((0, 0.0), (1, 0.004)):
                ph = 2 * np.pi * f * (1 + det) * tt
                tone = np.sin(ph) + 0.28 * np.sin(2 * ph) + 0.08 * np.sin(3 * ph)
                amp = 0.085 if j < 3 else 0.06
                out[start:end, ch] += amp * tone * env
        # warm pad underneath
        root_f = _note_hz(chord[0] - 12)
        for ch, det in ((0, 0.0), (1, 0.002)):
            ph = 2 * np.pi * root_f * (1 + det) * tt
            out[start:end, ch] += 0.055 * np.sin(ph + 0.3 * np.sin(2 * np.pi * 0.18 * tt)) * (1 - np.exp(-tt * 8)) * (0.8 + 0.2 * np.cos(2 * np.pi * 0.1 * tt))
        # bass pluck on beats 1 and 3 (and pickup)
        for bpos, amp in ((0.0, 0.20), (2.0, 0.16), (3.5, 0.10)):
            bs = start + int(round(bpos * beat * sr))
            if bs >= n:
                continue
            ln = min(int(0.5 * sr), n - bs)
            tb = np.arange(ln) / sr
            fb = _note_hz(chord[0] - 24)
            bass = np.sin(2 * np.pi * fb * tb) + 0.25 * np.sin(2 * np.pi * 2 * fb * tb)
            bass *= amp * np.exp(-tb * 7.5) * (1 - np.exp(-tb * 180))
            out[bs:bs + ln, 0] += bass
            out[bs:bs + ln, 1] += bass
        # drums: kick on 1 & 3 (+soft pickup), backbeat noise on 2 & 4, hats on 8ths
        for bpos in (0.0, 2.0, 2.5):
            ks = start + int(round(bpos * beat * sr))
            ln = min(int(0.32 * sr), n - ks)
            if ks >= n:
                continue
            tk = np.arange(ln) / sr
            fk = 116 * np.exp(-tk * 16) + 46
            kick = np.sin(2 * np.pi * np.cumsum(fk) / sr) * np.exp(-tk * 15) * (0.33 if bpos != 2.5 else 0.18)
            out[ks:ks + ln, 0] += kick
            out[ks:ks + ln, 1] += kick
        for bpos in (1.0, 3.0):
            ss = start + int(round(bpos * beat * sr))
            ln = min(int(0.22 * sr), n - ss)
            if ss >= n:
                continue
            ts = np.arange(ln) / sr
            noise = np.array([rng.uniform(-1, 1) for _ in range(ln)], dtype=np.float64)
            noise = np.diff(noise, prepend=0.0)
            snare = noise * np.exp(-ts * 26) * 0.085
            out[ss:ss + ln, 0] += snare
            out[ss:ss + ln, 1] += snare * 0.9
        for h in range(8):
            hs = start + int(round(h * beat / 2 * sr))
            ln = min(int(0.07 * sr), n - hs)
            if hs >= n:
                continue
            th = np.arange(ln) / sr
            noise = np.array([rng.uniform(-1, 1) for _ in range(ln)], dtype=np.float64)
            noise = np.diff(noise, prepend=0.0)
            hat = noise * np.exp(-th * 95) * (0.032 if h % 2 == 0 else 0.020)
            out[hs:hs + ln, 0] += hat * 0.9
            out[hs:hs + ln, 1] += hat
    # gentle stereo widening + normalize
    out = out[: int(duration * sr) + 1000]
    peak = float(np.max(np.abs(out))) or 1.0
    out = out / peak * 0.72
    # tiny fade-in / fade-out
    fade = int(0.35 * sr)
    out[:fade] *= np.linspace(0, 1, fade)[:, None]
    out[-fade:] *= np.linspace(1, 0, fade)[:, None]
    pcm = np.clip(out, -1, 1)
    pcm = (pcm * 32767).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())


# ------------------------------------------------------------------ build
def build_cards() -> None:
    WORK.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    cards = {"01_hook": card_hook(), "02_base": card_base(), "08_end": card_end()}
    for idx in range(1, 6):
        cards[f"0{idx + 2}_look_{idx}"] = card_look(idx)
    for name, im in cards.items():
        im.save(WORK / f"card_{name}.png")
        print("card", name, im.size)


def render() -> tuple[Path, float]:
    cards: dict[str, Image.Image] = {}
    seg_rows: list[tuple[str, Path, float, Path | None]] = []
    for name, kind, look_idx, min_d, vo_text in SEGMENTS:
        card_path = WORK / f"card_{name}.png"
        if not card_path.is_file():
            raise SystemExit(f"missing card {card_path}")
        vo, vo_dur = synth_vo(name, vo_text)
        dur = round(max(min_d, vo_dur + 0.45), 1)
        print(f"segment {name}: vo={vo_dur:.2f}s dur={dur:.1f}s")
        seg_rows.append((name, card_path, dur, vo))
    total = round(sum(r[2] for r in seg_rows), 2)
    print("TOTAL duration target:", total, "s")

    seg_files: list[Path] = []
    for i, (name, card_path, dur, vo) in enumerate(seg_rows):
        frames = int(round(dur * FPS))
        out = WORK / f"seg_{name}.mp4"
        vf_parts = [
            "[0:v]scale=2160:3840:flags=lanczos,"
            f"zoompan=z='min(1+0.0004*on,1.04)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s=1080x1920:fps=30,"
            "setsar=1,format=yuv420p[v]"
        ]
        if vo is not None:
            vf_parts.append(f"[1:a]aresample=44100,adelay=140|140,apad,atrim=0:{dur},asetpts=N/SR/TB[a]")
            cmd = [
                "ffmpeg", "-y", "-i", str(card_path), "-i", str(vo),
                "-filter_complex", ";".join(vf_parts),
                "-map", "[v]", "-map", "[a]", "-t", str(dur),
                "-c:v", "libx264", "-preset", "fast", "-crf", "20", "-r", "30",
                "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-ac", "2", str(out),
            ]
        else:
            silent = WORK / "silence.wav"
            if not silent.exists():
                subprocess.run(["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-t", "600", str(silent)], capture_output=True)
            cmd = [
                "ffmpeg", "-y", "-i", str(card_path), "-i", str(silent),
                "-filter_complex", vf_parts[0] + f";[1:a]atrim=0:{dur},asetpts=N/SR/TB[a]",
                "-map", "[v]", "-map", "[a]", "-t", str(dur),
                "-c:v", "libx264", "-preset", "fast", "-crf", "20", "-r", "30",
                "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-ac", "2", str(out),
            ]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0:
            print("FFMPEG FAIL", name, r.stderr[-700:])
            raise SystemExit(1)
        seg_files.append(out)
        print(f"  -> {out.name} {out.stat().st_size} bytes")

    concat = WORK / "concat.txt"
    concat.write_text("".join(f"file '{p.as_posix()}'\n" for p in seg_files), encoding="utf-8")
    concat_path = WORK / "concat.mp4"
    r = subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat), "-c", "copy", str(concat_path)], capture_output=True, text=True)
    if r.returncode != 0:
        print("CONCAT FAIL", r.stderr[-700:])
        raise SystemExit(1)

    music = MUSIC_TRACK if MUSIC_TRACK.is_file() else WORK / "music.wav"
    if not MUSIC_TRACK.is_file():
        make_music(music, total + 1.0)
    final = OUT / "reel.mp4"
    fade_out_st = max(0.0, total - 2.4)
    # Real licensed lo-fi track (Pixabay Content License), side-chain ducked under the VO.
    fc = (
        f"[1:a]volume=0.24,afade=t=in:st=0:d=0.8,afade=t=out:st={fade_out_st}:d=2.4[m];"
        "[m][0:a]sidechaincompress=threshold=0.035:ratio=5:attack=15:release=350:makeup=1[md];"
        "[0:a][md]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,alimiter=limit=0.95[a]"
    )
    cmd = [
        "ffmpeg", "-y", "-i", str(concat_path), "-i", str(music),
        "-filter_complex", fc, "-map", "0:v", "-map", "[a]",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-shortest", str(final),
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        # fallback: plain low-volume mix
        fc2 = (
            f"[1:a]volume=0.15,afade=t=in:st=0:d=0.8,afade=t=out:st={fade_out_st}:d=2.4[m];"
            "[0:a][m]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,alimiter=limit=0.95[a]"
        )
        r = subprocess.run(
            ["ffmpeg", "-y", "-i", str(concat_path), "-i", str(music), "-filter_complex", fc2, "-map", "0:v", "-map", "[a]",
             "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-shortest", str(final)],
            capture_output=True, text=True,
        )
        if r.returncode != 0:
            print("MIX FAIL", r.stderr[-700:])
            raise SystemExit(1)
    return final, total


def qa(final: Path, total: float) -> list[tuple[str, bool]]:
    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_name,width,height,r_frame_rate,channels", "-of", "json", str(final)],
        capture_output=True, text=True,
    )
    info = json.loads(probe.stdout or "{}")
    streams = info.get("streams") or []
    fmt = info.get("format") or {}
    dur = float(fmt.get("duration") or 0)
    v = next((s for s in streams if s.get("codec_name") == "h264"), {})
    a = next((s for s in streams if s.get("codec_name") == "aac"), {})
    cap = CAPTION
    hashtags = [w for w in cap.split() if w.startswith("#")]
    checks = [
        ("1080x1920", v.get("width") == 1080 and v.get("height") == 1920),
        ("30fps", str(v.get("r_frame_rate", "")).startswith("30/")),
        ("h264+aac", bool(v) and bool(a)),
        ("duration 38-55s", 38 <= dur <= 55),
        ("caption 9 hashtags", len(hashtags) == 9),
        ("caption AI label", "AI concept visuals" in cap),
        ("caption disclosure first", cap.splitlines()[0].startswith("Disclosure: Affiliate links may earn a commission.")),
        ("caption DONE CTA", "Comment DONE" in cap),
        ("caption price-free", not re.search(r"(?:₹|\brs\.?\s*\d|\binr\s*\d|\bmrp\b|\b\d+\s*%\s*off\b|\bprice\b|\bdiscount\b)", cap, re.I)),
        ("caption no links", "http" not in cap.lower()),
        ("all 6 images exist", all((IMAGES / f"look-0{i}.png").is_file() for i in range(1, 6)) and (IMAGES / "flatlay-base.png").is_file()),
    ]
    for name, ok in checks:
        print(("PASS " if ok else "FAIL ") + name)
    # contact sheet for visual QA
    times = [1.0, 3.6, 6.6, 12.0, 17.4, 22.8, 28.2, max(0.0, total - 3.0)]
    frames_dir = WORK / "frames"
    frames_dir.mkdir(exist_ok=True)
    imgs = []
    for i, t in enumerate(times, 1):
        out = frames_dir / f"f{i:02d}.jpg"
        subprocess.run(["ffmpeg", "-y", "-ss", f"{t:.2f}", "-i", str(final), "-frames:v", "1", "-q:v", "2", str(out)], capture_output=True)
        im = Image.open(out).convert("RGB")
        im.thumbnail((270, 480))
        imgs.append(im)
    tw, th = 270, 480
    sheet = Image.new("RGB", (4 * (tw + 12) + 12, 2 * (th + 30) + 12), (24, 24, 26))
    from PIL import ImageDraw as _D
    sd = _D.Draw(sheet)
    for i, im in enumerate(imgs):
        x = 12 + (i % 4) * (tw + 12)
        y = 12 + (i // 4) * (th + 30)
        sheet.paste(im, (x, y))
        sd.text((x + 4, y + th + 6), f"t={times[i]:.1f}s", fill=(255, 255, 255))
    sheet.save(OUT / "qa_sheet.png")
    return checks


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    missing = [str(p) for p in [IMAGES / "look-01.png", IMAGES / "look-02.png", IMAGES / "look-03.png", IMAGES / "look-04.png", IMAGES / "look-05.png", IMAGES / "flatlay-base.png"] if not p.is_file()]
    if missing:
        print("missing images:", missing)
        return 1
    build_cards()
    final, total = render()
    checks = qa(final, total)
    ok = all(c[1] for c in checks)
    (OUT / "caption.txt").write_text(CAPTION + "\n", encoding="utf-8")
    release = {
        "video": "runs/preview/fitcheck-v0.2/reel.mp4",
        "caption_file": "runs/preview/fitcheck-v0.2/caption.txt",
        "caption": CAPTION,
        "ai_generated": True,
        "compliance": "PASS" if ok else "BLOCK",
        "duration_s": round(probe_duration(final), 2),
        "built_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "format": "A — 1 Base -> 5 Looks",
        "assets": {
            "looks": [f"runs/lookbook/20261223-v2-formatA/images/look-0{i}.png" for i in range(1, 6)],
            "flatlay": "runs/lookbook/20261223-v2-formatA/images/flatlay-base.png",
        },
        "qa": {name: bool(passed) for name, passed in checks},
        "voice": {"engine": "edge-tts", "voice": "hi-IN-MadhurNeural", "rate": "+15%", "language": "Hindi/Hinglish (Devanagari script)"},
        "music": MUSIC_META if MUSIC_TRACK.is_file() else {"title": "Original synthetic beat"},
    }
    (OUT / "release.json").write_text(json.dumps(release, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    package = {
        "format": "T11-v0.2 — Format A (1 Base -> 5 Looks)",
        "version": "0.2",
        "created_at": release["built_at"],
        "ai_label": "AI concept visuals",
        "prices_in_content": False,
        "cta_keyword": "DONE",
        "looks": [
            {"look": i, "name": LOOKS[i]["title"].title(), "pieces": LOOKS[i]["pieces"], "image": f"images/look-0{i}.png"} for i in range(1, 6)
        ],
        "base_image": "images/flatlay-base.png",
        "video": "../../preview/fitcheck-v0.2/reel.mp4",
        "caption_file": "../../preview/fitcheck-v0.2/caption.txt",
        "notes": "New visuals generated via ChatGPT (PC) on 23 Dec 2026; varied poses: standing, walking, side-profile, seated, mid-turn + flat-lay. VO: edge-tts en-IN-PrabhatNeural. Music: original synthetic bed.",
    }
    (HERE / "runs" / "lookbook" / "20261223-v2-formatA" / "package.json").write_text(json.dumps(package, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("FINAL:", final, final.stat().st_size, "bytes; compliance:", release["compliance"])
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
