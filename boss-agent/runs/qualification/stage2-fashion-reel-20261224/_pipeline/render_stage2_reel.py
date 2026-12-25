"""Stage 2 Iteration 2 fashion-first Reel renderer.

30.0s 1080x1920 30fps full-bleed fashion edit from FitCheck-owned photoreal AI
concept assets + derivative detail crops. No generative call is made here.
Fixes from independent evaluation:
- base-only crossfades (no dual text ghosting);
- full-body hero framing (no head/shoe crop);
- lighter bottom scrim for outfit visibility; larger/high-contrast labels/text;
- faster 30s pacing, 5-look recap flashes, brighter/moving CTA with animated thumbnails;
- neutral on-screen descriptors (no material claims for generic garments).
"""
from __future__ import annotations

import json, math, subprocess, sys, time
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance

OUT = Path(__file__).resolve().parents[1]
BOSS = OUT.parents[2]
if str(BOSS) not in sys.path:
    sys.path.insert(0, str(BOSS))
from boss_agent.legacy_guard import require_legacy_draft_only  # noqa: E402

require_legacy_draft_only("stage2-fashion-reel-20261224/_pipeline/render_stage2_reel.py")
ASSETS = OUT / "assets"
W, H = 1080, 1920
FPS = 30
DURATION = 30.0
N_FRAMES = int(DURATION * FPS)

TITLE_FONT = r"C:\Windows\Fonts\impact.ttf"
BOLD_FONT = r"C:\Windows\Fonts\segoeuib.ttf"
REG_FONT = r"C:\Windows\Fonts\segoeui.ttf"

WHITE = (255, 252, 246)
CREAM = (245, 239, 225)
INK = (18, 17, 18)
ORANGE = (245, 151, 52)

# (start, end, asset, kind, zoom_start, zoom_end, text_spec)
SHOTS = [
    (0.0, 2.8, "look-05-hero.jpg", "hook", 1.0, 1.05, {"style": "hook"}),
    (2.8, 5.2, "look-01-hero.jpg", "hero", 1.0, 1.045, {"num":"01 / 05", "title":"COLLEGE", "sub":"BROWN JACKET · WHITE TEE · BLUE JEANS"}),
    (5.2, 7.0, "look-01-detail.jpg", "detail", 1.02, 1.085, {"num":"01 / COLLEGE · DETAIL", "title":"LAYER + WHITE TEE", "sub":"Open jacket · clean white tee base"}),
    (7.0, 9.4, "look-02-hero.jpg", "hero", 1.0, 1.045, {"num":"02 / 05", "title":"EVENING", "sub":"BLACK PUFFER · WHITE TEE · BLACK JEANS"}),
    (9.4, 11.2, "look-02-detail.jpg", "detail", 1.02, 1.085, {"num":"02 / EVENING · DETAIL", "title":"BLACK LAYER + JEANS", "sub":"Black layer · white tee · black jeans"}),
    (11.2, 13.6, "look-03-hero.jpg", "hero", 1.0, 1.045, {"num":"03 / 05", "title":"SMART CASUAL", "sub":"OLIVE OVERSHIRT · WHITE TEE · BEIGE CHINOS"}),
    (13.6, 15.4, "look-03-detail.jpg", "detail", 1.02, 1.085, {"num":"03 / SMART CASUAL · DETAIL", "title":"OLIVE + CHINO", "sub":"Utility overshirt · clean white layer"}),
    (15.4, 17.8, "look-04-hero.jpg", "hero", 1.0, 1.045, {"num":"04 / 05", "title":"COZY", "sub":"GREY SWEATER · WHITE TEE · CHARCOAL TROUSERS"}),
    (17.8, 19.6, "look-04-detail.jpg", "detail", 1.02, 1.085, {"num":"04 / COZY · DETAIL", "title":"GREY LAYER + COLLAR", "sub":"Grey layer · white collar · soft drape"}),
    (19.6, 22.0, "look-05-hero.jpg", "hero", 1.0, 1.045, {"num":"05 / 05", "title":"STATEMENT", "sub":"CAMEL COAT · WHITE TEE · DARK JEANS · CHELSEA BOOTS"}),
    (22.0, 23.8, "look-05-detail.jpg", "detail", 1.02, 1.085, {"num":"05 / STATEMENT · DETAIL", "title":"CAMEL + LONG COAT", "sub":"Long coat · white tee · dark jeans"}),
    # Recap flashes: 5 x 0.24s = 1.2s
    (23.8, 24.04, "look-01-hero.jpg", "recap", 1.0, 1.0, {"style": "recap", "num": "01"}),
    (24.04, 24.28, "look-02-hero.jpg", "recap", 1.0, 1.0, {"style": "recap", "num": "02"}),
    (24.28, 24.52, "look-03-hero.jpg", "recap", 1.0, 1.0, {"style": "recap", "num": "03"}),
    (24.52, 24.76, "look-04-hero.jpg", "recap", 1.0, 1.0, {"style": "recap", "num": "04"}),
    (24.76, 25.0, "look-05-hero.jpg", "recap", 1.0, 1.0, {"style": "recap", "num": "05"}),
    # Bright moving CTA with animated 5-look thumbnails
    (25.0, 30.0, "flatlay.jpg", "cta", 1.0, 1.10, {"style": "cta"}),
]

def bright_genz_grade(im: Image.Image) -> Image.Image:
    """Bright, airy editorial grade: lift shadows/midtones, clean whites, gentle warmth; keeps lean natural look."""
    lut = []
    for i in range(256):
        x = i / 255
        y = (x ** 0.90) * 0.94 + 0.06
        lut.append(min(255, int(round(y * 255))))
    out = im.point(lut * 3)
    out = ImageEnhance.Brightness(out).enhance(1.05)
    out = ImageEnhance.Contrast(out).enhance(0.97)
    out = ImageEnhance.Color(out).enhance(1.03)
    return out

BASES = {name: Image.open(ASSETS / name).convert("RGB") for name in sorted({s[2] for s in SHOTS})}  # assets are pre-graded
THUMB_NAMES = [f"look-{i:02d}-hero.jpg" for i in range(1, 6)]

def font(path, size):
    return ImageFont.truetype(path, size)

def text_width(draw, text, fnt):
    b = draw.textbbox((0, 0), text, font=fnt)
    return b[2] - b[0]

def draw_text_fit(draw, xy, text, fnt_path, size, fill, max_width, anchor="la", stroke=2, stroke_fill=(0, 0, 0)):
    while size > 18:
        f = font(fnt_path, size)
        b = draw.textbbox((0, 0), text, font=f)
        if b[2] - b[0] <= max_width:
            draw.text((xy[0], xy[1]), text, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=stroke_fill)
            return size
        size -= 2
    draw.text((xy[0], xy[1]), text, font=font(fnt_path, size), fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=stroke_fill)
    return size

def make_label_layer():
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    f = font(BOLD_FONT, 28)
    text = "AI CONCEPT VISUALS — NOT A REAL TRY-ON"
    tw = text_width(d, text, f)
    x, y = 34, 178
    d.rounded_rectangle([x, y, x + tw + 40, y + 54], radius=27, fill=(15, 14, 15, 225))
    d.text((x + 20, y + 11), text, font=f, fill=(255, 252, 246, 255))
    text2 = "Affiliate"
    tw2 = text_width(d, text2, f)
    x2 = W - 34 - (tw2 + 40)
    d.rounded_rectangle([x2, y, x2 + tw2 + 40, y + 54], radius=27, fill=(15, 14, 15, 225))
    d.text((x2 + 20, y + 11), text2, font=f, fill=(255, 252, 246, 255))
    return layer

LABEL_LAYER = make_label_layer()

def make_bottom_scrim(max_alpha=145, start_y=1110, end_y=1410):
    grad = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gp = grad.load()
    for y in range(start_y, H):
        if y <= end_y:
            a = int(max_alpha * ((y - start_y) / (end_y - start_y)) ** 0.9)
        else:
            a = max_alpha
        for x in range(W):
            gp[x, y] = (10, 9, 10, a)
    return grad

BOTTOM_SCRIM = make_bottom_scrim()

def make_hook_overlay():
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    top = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    tp = top.load()
    for y in range(0, 920):
        a = int(100 * (1 - y / 920) ** 1.3)
        for x in range(W):
            tp[x, y] = (10, 9, 10, a)
    layer.alpha_composite(top)
    d = ImageDraw.Draw(layer)
    d.text((64, 330), "FITCHECK DIARIES", font=font(BOLD_FONT, 30), fill=ORANGE, stroke_width=1, stroke_fill=(0, 0, 0))
    draw_text_fit(d, (54, 385), "1 WHITE TEE", TITLE_FONT, 152, WHITE, 970)
    draw_text_fit(d, (54, 540), "5 WINTER MOODS", TITLE_FONT, 136, ORANGE, 975)
    draw_text_fit(d, (62, 748), "College → Evening → Smart casual → Cozy → Statement", BOLD_FONT, 30, WHITE, 960, stroke=2)
    d.line([(64, 815), (470, 815)], fill=ORANGE, width=6)
    d.text((62, 1250), "Gen Z winter lookbook · faceless AI concept", font=font(BOLD_FONT, 31), fill=WHITE, stroke_width=1, stroke_fill=(0, 0, 0))
    d.text((62, 1298), "AI styling concepts · not exact products", font=font(REG_FONT, 29), fill=(240, 234, 224), stroke_width=2, stroke_fill=(0, 0, 0))
    return layer

def make_text_overlay(spec):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    style = spec.get("style")
    if style == "hook":
        return make_hook_overlay()
    if style == "recap":
        # pure flash montage; labels are added by frame_at; no tiny unreadable chips
        return layer
    layer.alpha_composite(BOTTOM_SCRIM)
    d = ImageDraw.Draw(layer)
    num = spec.get("num", "")
    title = spec.get("title", "")
    sub = spec.get("sub", "")
    d.text((64, 1186), num, font=font(BOLD_FONT, 33), fill=ORANGE, stroke_width=1, stroke_fill=(0, 0, 0))
    draw_text_fit(d, (60, 1226), title, TITLE_FONT, 112, WHITE, 960)
    draw_text_fit(d, (64, 1360), sub, BOLD_FONT, 31, (255, 250, 241), 952, stroke=1)
    return layer

SHOT_OVERLAYS = {i: make_text_overlay(s[6]) for i, s in enumerate(SHOTS)}
RECAP_OVERLAYS = {i: SHOT_OVERLAYS[i] for i, s in enumerate(SHOTS) if s[3] == "recap"}

# Precompute CTA thumbnails (186x330, rounded mask)
THUMB_W, THUMB_H, THUMB_GAP = 182, 322, 14
THUMBS = []
for name in THUMB_NAMES:
    im = ImageOps.fit(BASES[name], (THUMB_W, THUMB_H), method=Image.LANCZOS)
    mask = Image.new("L", (THUMB_W, THUMB_H), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, THUMB_W - 1, THUMB_H - 1], radius=18, fill=255)
    THUMBS.append((im.convert("RGBA"), mask))

def get_shot_index(t):
    for i, s in enumerate(SHOTS):
        if s[0] <= t < s[1]:
            return i
    return len(SHOTS) - 1

def render_shot_visual(i, t):
    s = SHOTS[i]
    start, end, name, kind, z0, z1 = s[0], s[1], s[2], s[3], s[4], s[5]
    p = min(1.0, max(0.0, (t - start) / max(0.001, (end - start))))
    p = 0.5 - 0.5 * math.cos(math.pi * p)
    z = z0 + (z1 - z0) * p
    im = BASES[name]
    cw, ch = int(round(W / z)), int(round(H / z))
    x0 = (W - cw) // 2
    if kind in ("hook", "cta"):
        y0 = (H - ch) // 2
    elif kind == "hero":
        y0 = (H - ch) // 2 - int(8 * p)  # padded heroes stay head-to-toe
    else:
        y0 = (H - ch) // 2 - int(6 * p)
    y0 = max(0, min(H - ch, y0))
    base = im.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.BICUBIC)
    return base.convert("RGBA")

def render_cta_frame(t):
    # visual base (flatlay) already rendered by caller? build here
    i = get_shot_index(t)
    visual = render_shot_visual(i, t)
    # lighter dark panel than iteration 1
    dark = Image.new("RGBA", (W, H), (10, 9, 10, 100))
    visual.alpha_composite(dark)
    d = ImageDraw.Draw(visual)
    local = t - SHOTS[i][0]
    # animated thumbnail strip: each card slides/fades in
    total_w = 5 * THUMB_W + 4 * THUMB_GAP
    x_start = (W - total_w) // 2
    y_base = 350
    for k, (thumb, mask) in enumerate(THUMBS):
        appear = k * 0.16
        alpha_p = min(1.0, max(0.0, (local - appear) / 0.22))
        if alpha_p <= 0:
            continue
        eased = 1 - (1 - alpha_p) ** 3
        slide = int((1 - eased) * 24)
        x = x_start + k * (THUMB_W + THUMB_GAP)
        y = y_base + slide
        layer = Image.new("RGBA", (THUMB_W, THUMB_H), (0, 0, 0, 0))
        layer.paste(thumb, (0, 0), mask)
        # fade alpha
        a = layer.getchannel("A").point(lambda v: int(v * eased))
        layer.putalpha(a)
        visual.alpha_composite(layer, (x, y))
        d = ImageDraw.Draw(visual)
        d.rounded_rectangle([x, y, x + THUMB_W, y + THUMB_H], radius=18, outline=(255, 252, 246, 220), width=3)
    # CTA copy
    d = ImageDraw.Draw(visual)
    d.text((W / 2, 712), "5 LOOKS · 1 WHITE TEE", font=font(BOLD_FONT, 31), fill=ORANGE, anchor="ma", stroke_width=2, stroke_fill=(0, 0, 0))
    draw_text_fit(d, (W / 2, 785), "WHICH ONE", TITLE_FONT, 106, WHITE, 980, anchor="ma", stroke=2)
    draw_text_fit(d, (W / 2, 895), "IS YOUR VIBE?", TITLE_FONT, 106, WHITE, 980, anchor="ma", stroke=2)
    d.line([(280, 1035), (800, 1035)], fill=ORANGE, width=5)
    d.text((W / 2, 1070), "Follow and comment", font=font(BOLD_FONT, 54), fill=WHITE, anchor="ma", stroke_width=1, stroke_fill=(0, 0, 0))
    draw_text_fit(d, (W / 2, 1148), "— TEE", TITLE_FONT, 162, ORANGE, 700, anchor="ma")
    d.text((W / 2, 1340), "FITCHECK DIARIES", font=font(BOLD_FONT, 26), fill=(240, 234, 224), anchor="ma", stroke_width=2, stroke_fill=(0, 0, 0))
    visual.alpha_composite(LABEL_LAYER)
    return visual.convert("RGB")

def frame_at(t):
    i = get_shot_index(t)
    if SHOTS[i][3] == "cta":
        return render_cta_frame(t)
    visual = render_shot_visual(i, t)
    # Clean hard cuts: no photo/text double exposure at boundaries.
    visual.alpha_composite(SHOT_OVERLAYS[i])
    visual.alpha_composite(LABEL_LAYER)
    return visual.convert("RGB")

def save_sample_frames():
    dirp = OUT / "evaluation" / "frames"
    dirp.mkdir(parents=True, exist_ok=True)
    for old in dirp.glob("frame_*.jpg"):
        old.unlink()
    times = [0.0, 1.4, 2.9, 4.2, 5.4, 6.4, 7.2, 8.8, 9.6, 10.8, 11.4, 13.0, 13.8, 15.2, 15.6, 17.2, 18.0, 19.2, 19.8, 21.4, 22.2, 23.4, 24.0, 24.6, 25.2, 26.5, 28.5, 29.8]
    for t in times:
        frame_at(t).save(dirp / f"frame_{t:05.2f}.jpg", quality=92)

def render_video(out_path: Path):
    cmd = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        "-movflags", "+faststart", str(out_path),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    assert proc.stdin is not None
    t0 = time.time()
    for n in range(N_FRAMES):
        fr = frame_at(n / FPS)
        proc.stdin.write(fr.tobytes())
        if n % 120 == 0:
            print(f"frame {n}/{N_FRAMES} ({time.time()-t0:.1f}s)", flush=True)
    proc.stdin.close()
    code = proc.wait()
    print("ffmpeg exit", code, "elapsed", round(time.time() - t0, 1))
    if code != 0:
        raise SystemExit(code)

def mux_audio(silent: Path, music: Path, final: Path, start_s: float = 6.0):
    cmd = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", str(silent), "-ss", str(start_s), "-t", str(DURATION), "-i", str(music),
        "-filter_complex", "[1:a]afade=t=in:st=0:d=0.7,afade=t=out:st=28.8:d=1.2,volume=0.72[a]",
        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
        "-t", str(DURATION), "-movflags", "+faststart", str(final),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    print("mux exit", proc.returncode, proc.stderr[-400:] if proc.stderr else "")
    if proc.returncode != 0:
        raise SystemExit(proc.returncode)

if __name__ == "__main__":
    save_sample_frames()
    silent = OUT / "silent_preview.mp4"
    render_video(silent)
    music = OUT / "audio" / "pixabay_fassounds_lofi_chill.mp3"
    final = OUT / "final_reel.mp4"
    if music.is_file():
        mux_audio(silent, music, final)
    for p in [silent, final]:
        if p.is_file():
            pr = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration,size,bit_rate:stream=codec_name,codec_type,width,height,r_frame_rate,nb_frames", "-of", "json", str(p)], capture_output=True, text=True)
            (OUT / "workflow_logs" / f"{p.stem}_ffprobe.json").write_text(pr.stdout, encoding="utf-8")
            print(p.name, pr.stdout)
