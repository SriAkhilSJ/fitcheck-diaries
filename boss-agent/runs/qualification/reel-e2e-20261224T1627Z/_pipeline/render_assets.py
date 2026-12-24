"""Render original programmatic flat-lay/outfit-card visual assets for the qualification Reel.

No generative model, no external images, no faces, no brand logos.
Input: workflow_logs/visual_asset_specs.json (AI Lookbook Producer design spec).
Output: visual_assets/*.png (1080x1920) + workflow_logs/asset_hashes.json.
"""
from __future__ import annotations

import hashlib
import json
import math
import random
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = Path(__file__).resolve().parents[1]
ASSETS = OUT / "visual_assets"
ASSETS.mkdir(parents=True, exist_ok=True)
SPECS = json.loads((OUT / "workflow_logs" / "visual_asset_specs.json").read_text(encoding="utf-8"))

W, H = 1080, 1920
SCALE = 2
SW, SH = W * SCALE, H * SCALE

PALETTE = {
    "bg": "#F5EFE1",
    "ink": "#252525",
    "accent": "#D9822B",
    "muted": "#8B8175",
    "card": "#FFFDF8",
    "olive": "#737A56",
    "beige": "#D8C3A5",
    "white": "#FFFDF8",
    "black": "#1F1F22",
    "navy": "#27323A",
    "brown": "#7A5236",
    "grey": "#C9C4BA",
}


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    mapping = {
        "impact": r"C:\Windows\Fonts\impact.ttf",
        "sans": r"C:\Windows\Fonts\segoeui.ttf",
        "sansb": r"C:\Windows\Fonts\segoeuib.ttf",
        "arialb": r"C:\Windows\Fonts\arialbd.ttf",
        "arial": r"C:\Windows\Fonts\arial.ttf",
    }
    return ImageFont.truetype(mapping[name], size * SCALE)


def s(v: float) -> int:
    return int(round(v * SCALE))


def text_size(draw: ImageDraw.ImageDraw, text: str, fnt: ImageFont.FreeTypeFont) -> tuple[int, int]:
    box = draw.textbbox((0, 0), text, font=fnt)
    return box[2] - box[0], box[3] - box[1]


def draw_text(draw: ImageDraw.ImageDraw, xy: tuple[float, float], text: str, fnt: ImageFont.FreeTypeFont,
              fill: str, anchor: str = "la", spacing: int = 4) -> None:
    draw.text((s(xy[0]), s(xy[1])), text, font=fnt, fill=fill, anchor=anchor, spacing=s(spacing))


def rounded(draw, box, radius, fill, outline=None, width=1):
    draw.rounded_rectangle([s(box[0]), s(box[1]), s(box[2]), s(box[3])], radius=s(radius), fill=fill,
                           outline=outline, width=s(width))


def shadow_card(img: Image.Image, box, radius=38, fill="#FFFDF8", shadow_offset=14, shadow_alpha=42):
    # soft shadow layer
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(sh)
    d.rounded_rectangle([s(box[0] + 6), s(box[1] + shadow_offset), s(box[2] + 6), s(box[3] + shadow_offset)],
                        radius=s(radius), fill=(30, 26, 20, shadow_alpha))
    sh = sh.filter(ImageFilter.GaussianBlur(s(12)))
    img.alpha_composite(sh)
    d2 = ImageDraw.Draw(img)
    rounded(d2, box, radius, fill, outline="#E7DFD0", width=2)


def paper_texture(img: Image.Image) -> None:
    rng = random.Random(24122026)
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    for _ in range(18000):
        x = rng.randrange(0, SW)
        y = rng.randrange(0, SH)
        r = rng.choice([0, 0, 1, 1, 2])
        alpha = rng.randrange(3, 12)
        c = rng.choice([(37, 37, 37, alpha), (255, 255, 255, alpha), (217, 130, 43, max(2, alpha - 4))])
        d.ellipse([x, y, x + r, y + r], fill=c)
    img.alpha_composite(overlay)


def garment_tee(img, cx, cy, w, h, fill="#FFFDF8", outline="#252525", polo=False, label=""):
    d = ImageDraw.Draw(img)
    ow = 5
    # sleeves + body silhouette
    body = [
        (cx - 0.30 * w, cy - 0.30 * h), (cx - 0.44 * w, cy - 0.22 * h),
        (cx - 0.54 * w, cy + 0.02 * h), (cx - 0.40 * w, cy + 0.10 * h),
        (cx - 0.30 * w, cy - 0.02 * h), (cx - 0.30 * w, cy + 0.42 * h),
        (cx + 0.30 * w, cy + 0.42 * h), (cx + 0.30 * w, cy - 0.02 * h),
        (cx + 0.40 * w, cy + 0.10 * h), (cx + 0.54 * w, cy + 0.02 * h),
        (cx + 0.44 * w, cy - 0.22 * h), (cx + 0.30 * w, cy - 0.30 * h),
    ]
    d.polygon([(s(x), s(y)) for x, y in body], fill=fill, outline=outline, width=s(ow))
    # neck opening / collar
    if polo:
        # collar wings
        d.polygon([(s(cx - 0.13 * w), s(cy - 0.31 * h)), (s(cx - 0.03 * w), s(cy - 0.15 * h)),
                   (s(cx - 0.17 * w), s(cy - 0.13 * h))], fill=fill, outline=outline, width=s(ow))
        d.polygon([(s(cx + 0.13 * w), s(cy - 0.31 * h)), (s(cx + 0.03 * w), s(cy - 0.15 * h)),
                   (s(cx + 0.17 * w), s(cy - 0.13 * h))], fill=fill, outline=outline, width=s(ow))
        d.line([(s(cx), s(cy - 0.22 * h)), (s(cx), s(cy - 0.02 * h))], fill=outline, width=s(4))
        for yy in (0.00, 0.05):
            d.ellipse([s(cx - 0.025 * w), s(cy + yy * h - 0.015 * h), s(cx + 0.025 * w), s(cy + yy * h + 0.015 * h)],
                      fill=outline)
    else:
        # crew neck
        d.arc([s(cx - 0.15 * w), s(cy - 0.35 * h), s(cx + 0.15 * w), s(cy - 0.11 * h)],
              start=15, end=165, fill=outline, width=s(ow))
        d.arc([s(cx - 0.11 * w), s(cy - 0.31 * h), s(cx + 0.11 * w), s(cy - 0.15 * h)],
              start=15, end=165, fill=outline, width=s(3))
    # subtle fold/shading lines
    d.line([(s(cx - 0.18 * w), s(cy + 0.12 * h)), (s(cx - 0.18 * w), s(cy + 0.35 * h))], fill="#E8E1D4", width=s(3))
    d.line([(s(cx + 0.18 * w), s(cy + 0.12 * h)), (s(cx + 0.18 * w), s(cy + 0.35 * h))], fill="#E8E1D4", width=s(3))
    if label:
        text_label(img, cx, cy + 0.58 * h, label)


def garment_jeans(img, cx, cy, w, h, fill="#1F1F22", outline="#111111", label="", chinos=False):
    d = ImageDraw.Draw(img)
    ow = 5
    stitch = "#6F665C" if not chinos else "#8F7D62"
    # hip + legs silhouette
    top_y = cy - 0.38 * h
    hip_bottom = cy - 0.07 * h
    bottom_y = cy + 0.42 * h
    hip_w = 0.29 * w
    gap = 0.035 * w
    # left leg
    left = [
        (cx - hip_w, top_y), (cx - gap, top_y), (cx - gap, hip_bottom),
        (cx - 0.06 * w, bottom_y), (cx - 0.27 * w, bottom_y),
        (cx - 0.27 * w, hip_bottom), (cx - hip_w, hip_bottom),
    ]
    right = [
        (cx + gap, top_y), (cx + hip_w, top_y), (cx + hip_w, hip_bottom),
        (cx + 0.27 * w, hip_bottom), (cx + 0.27 * w, bottom_y),
        (cx + 0.06 * w, bottom_y), (cx + gap, hip_bottom),
    ]
    for poly in (left, right):
        d.polygon([(s(x), s(y)) for x, y in poly], fill=fill, outline=outline, width=s(ow))
    # waistband
    d.rectangle([s(cx - hip_w), s(top_y), s(cx + hip_w), s(top_y + 0.075 * h)], fill=fill, outline=outline, width=s(ow))
    d.line([(s(cx - hip_w), s(top_y + 0.045 * h)), (s(cx + hip_w), s(top_y + 0.045 * h))], fill=stitch, width=s(3))
    # button + fly
    d.ellipse([s(cx - 0.025 * w), s(top_y + 0.025 * h), s(cx + 0.025 * w), s(top_y + 0.075 * h)], fill=stitch, outline=outline,
              width=s(2))
    d.line([(s(cx + 0.02 * w), s(top_y + 0.08 * h)), (s(cx + 0.02 * w), s(cy + 0.04 * h))], fill=stitch, width=s(3))
    # pockets
    d.arc([s(cx - 0.24 * w), s(top_y + 0.09 * h), s(cx - 0.06 * w), s(top_y + 0.27 * h)], start=10, end=150, fill=stitch,
          width=s(3))
    d.arc([s(cx + 0.06 * w), s(top_y + 0.09 * h), s(cx + 0.24 * w), s(top_y + 0.27 * h)], start=30, end=170, fill=stitch,
          width=s(3))
    # hem stitch
    for side in (-1, 1):
        x0 = cx + side * 0.24 * w
        x1 = cx + side * 0.09 * w
        d.line([(s(x0), s(bottom_y - 0.035 * h)), (s(x1), s(bottom_y - 0.035 * h))], fill=stitch, width=s(3))
    if label:
        text_label(img, cx, bottom_y + 0.10 * h, label)


def garment_overshirt(img, cx, cy, w, h, fill="#D8C3A5", outline="#252525", label=""):
    d = ImageDraw.Draw(img)
    ow = 5
    # back body + sleeves silhouette
    body = [
        (cx - 0.27 * w, cy - 0.31 * h), (cx - 0.43 * w, cy - 0.23 * h),
        (cx - 0.52 * w, cy + 0.02 * h), (cx - 0.38 * w, cy + 0.11 * h),
        (cx - 0.28 * w, cy - 0.01 * h), (cx - 0.29 * w, cy + 0.43 * h),
        (cx + 0.29 * w, cy + 0.43 * h), (cx + 0.28 * w, cy - 0.01 * h),
        (cx + 0.38 * w, cy + 0.11 * h), (cx + 0.52 * w, cy + 0.02 * h),
        (cx + 0.43 * w, cy - 0.23 * h), (cx + 0.27 * w, cy - 0.31 * h),
    ]
    d.polygon([(s(x), s(y)) for x, y in body], fill=fill, outline=outline, width=s(ow))
    # inner opening: two front panels with gap showing cream inner
    inner_fill = "#F3EDE1"
    d.polygon([(s(cx - 0.12 * w), s(cy - 0.27 * h)), (s(cx - 0.01 * w), s(cy - 0.27 * h)),
               (s(cx - 0.01 * w), s(cy + 0.40 * h)), (s(cx - 0.15 * w), s(cy + 0.40 * h))], fill=inner_fill, outline=outline,
              width=s(4))
    # collar
    d.polygon([(s(cx - 0.26 * w), s(cy - 0.32 * h)), (s(cx - 0.10 * w), s(cy - 0.19 * h)),
               (s(cx - 0.18 * w), s(cy - 0.12 * h)), (s(cx - 0.31 * w), s(cy - 0.24 * h))], fill=fill, outline=outline,
              width=s(ow))
    d.polygon([(s(cx + 0.26 * w), s(cy - 0.32 * h)), (s(cx + 0.10 * w), s(cy - 0.19 * h)),
               (s(cx + 0.18 * w), s(cy - 0.12 * h)), (s(cx + 0.31 * w), s(cy - 0.24 * h))], fill=fill, outline=outline,
              width=s(ow))
    # placket + buttons on left front panel
    px = cx - 0.085 * w
    d.line([(s(px), s(cy - 0.10 * h)), (s(px), s(cy + 0.37 * h))], fill=outline, width=s(3))
    for i in range(4):
        yy = cy - 0.02 * h + i * 0.11 * h
        d.ellipse([s(px - 0.018 * w), s(yy - 0.018 * w), s(px + 0.018 * w), s(yy + 0.018 * w)], fill=outline)
    # shade line
    d.line([(s(cx + 0.18 * w), s(cy + 0.05 * h)), (s(cx + 0.18 * w), s(cy + 0.38 * h))], fill="#00000018", width=s(4))
    if label:
        text_label(img, cx, cy + 0.58 * h, label)


def garment_sneaker(img, cx, cy, w, h, fill="#FFFDF8", outline="#252525", label="", loafer=False):
    d = ImageDraw.Draw(img)
    ow = 5
    if loafer:
        # slip-on profile
        upper = [(cx - 0.36 * w, cy + 0.10 * h), (cx - 0.26 * w, cy - 0.14 * h),
                 (cx + 0.10 * w, cy - 0.16 * h), (cx + 0.34 * w, cy - 0.03 * h),
                 (cx + 0.40 * w, cy + 0.12 * h)]
        d.polygon([(s(x), s(y)) for x, y in upper], fill=fill, outline=outline, width=s(ow))
        d.rounded_rectangle([s(cx - 0.40 * w), s(cy + 0.06 * h), s(cx + 0.42 * w), s(cy + 0.20 * h)], radius=s(0.06 * h),
                            fill=fill, outline=outline, width=s(ow))
        d.arc([s(cx - 0.15 * w), s(cy - 0.09 * h), s(cx + 0.12 * w), s(cy + 0.05 * h)], start=200, end=340, fill=outline,
              width=s(4))
        d.line([(s(cx - 0.20 * w), s(cy + 0.02 * h)), (s(cx + 0.12 * w), s(cy + 0.02 * h))], fill=outline, width=s(4))
    else:
        # sneaker profile
        upper = [(cx - 0.38 * w, cy + 0.05 * h), (cx - 0.30 * w, cy - 0.10 * h),
                 (cx - 0.10 * w, cy - 0.19 * h), (cx + 0.10 * w, cy - 0.08 * h),
                 (cx + 0.30 * w, cy - 0.03 * h), (cx + 0.40 * w, cy + 0.08 * h)]
        d.polygon([(s(x), s(y)) for x, y in upper], fill=fill, outline=outline, width=s(ow))
        d.rounded_rectangle([s(cx - 0.42 * w), s(cy + 0.05 * h), s(cx + 0.44 * w), s(cy + 0.20 * h)], radius=s(0.07 * h),
                            fill=fill, outline=outline, width=s(ow))
        # sole line
        d.line([(s(cx - 0.40 * w), s(cy + 0.15 * h)), (s(cx + 0.42 * w), s(cy + 0.15 * h))], fill=outline, width=s(4))
        # laces
        for i in range(3):
            xx = cx - 0.08 * w + i * 0.08 * w
            d.line([(s(xx), s(cy - 0.08 * h + i * 0.01 * h)), (s(xx + 0.07 * w), s(cy - 0.01 * h + i * 0.015 * h))],
                   fill=outline, width=s(4))
        d.arc([s(cx - 0.22 * w), s(cy - 0.11 * h), s(cx - 0.03 * w), s(cy + 0.04 * h)], start=190, end=290, fill=outline,
              width=s(4))
    if label:
        text_label(img, cx, cy + 0.36 * h, label)


def garment_accessory(img, cx, cy, w, h, kind: str, label=""):
    d = ImageDraw.Draw(img)
    ink = "#252525"
    ow = 5
    if kind == "backpack":
        # straps
        d.arc([s(cx - 0.24 * w), s(cy - 0.38 * h), s(cx - 0.02 * w), s(cy + 0.05 * h)], start=90, end=270, fill=ink,
              width=s(8))
        d.arc([s(cx + 0.02 * w), s(cy - 0.38 * h), s(cx + 0.24 * w), s(cy + 0.05 * h)], start=270, end=90, fill=ink,
              width=s(8))
        # body
        d.rounded_rectangle([s(cx - 0.28 * w), s(cy - 0.22 * h), s(cx + 0.28 * w), s(cy + 0.34 * h)], radius=s(0.12 * w),
                            fill="#3A4A42", outline=ink, width=s(ow))
        # top handle
        d.arc([s(cx - 0.10 * w), s(cy - 0.34 * h), s(cx + 0.10 * w), s(cy - 0.16 * h)], start=180, end=360, fill=ink,
              width=s(6))
        # front pocket
        d.rounded_rectangle([s(cx - 0.16 * w), s(cy + 0.05 * h), s(cx + 0.16 * w), s(cy + 0.25 * h)], radius=s(0.04 * w),
                            fill="#2F3D37", outline=ink, width=s(4))
        d.line([(s(cx - 0.16 * w), s(cy + 0.10 * h)), (s(cx + 0.16 * w), s(cy + 0.10 * h))], fill="#D9C9A3", width=s(4))
    elif kind == "watch":
        # straps
        d.rounded_rectangle([s(cx - 0.08 * w), s(cy - 0.46 * h), s(cx + 0.08 * w), s(cy + 0.46 * h)], radius=s(0.04 * w),
                            fill="#5A4637", outline=ink, width=s(4))
        # face
        d.ellipse([s(cx - 0.26 * w), s(cy - 0.26 * w), s(cx + 0.26 * w), s(cy + 0.26 * w)], fill="#FFFDF8", outline=ink,
                  width=s(ow))
        d.ellipse([s(cx - 0.19 * w), s(cy - 0.19 * w), s(cx + 0.19 * w), s(cy + 0.19 * w)], outline="#B9B2A4", width=s(3))
        d.line([(s(cx), s(cy)), (s(cx), s(cy - 0.13 * w))], fill=ink, width=s(4))
        d.line([(s(cx), s(cy)), (s(cx + 0.09 * w), s(cy + 0.04 * w))], fill=ink, width=s(4))
    elif kind == "belt":
        # coiled belt
        d.rounded_rectangle([s(cx - 0.36 * w), s(cy - 0.10 * h), s(cx + 0.32 * w), s(cy + 0.08 * h)], radius=s(0.03 * h),
                            fill=PALETTE["brown"], outline=ink, width=s(ow))
        d.rounded_rectangle([s(cx + 0.30 * w), s(cy - 0.15 * h), s(cx + 0.46 * w), s(cy + 0.13 * h)], radius=s(0.03 * h),
                            fill="#C9B27A", outline=ink, width=s(4))
        d.rectangle([s(cx + 0.35 * w), s(cy - 0.07 * h), s(cx + 0.41 * w), s(cy + 0.05 * h)], fill=PALETTE["bg"], outline=ink,
                    width=s(2))
        # coil hint
        d.arc([s(cx - 0.42 * w), s(cy - 0.02 * h), s(cx - 0.20 * w), s(cy + 0.20 * h)], start=40, end=300, fill=PALETTE["brown"],
              width=s(12))
    else:
        # generic tag/box
        d.rounded_rectangle([s(cx - 0.20 * w), s(cy - 0.20 * h), s(cx + 0.20 * w), s(cy + 0.20 * h)], radius=s(0.05 * w),
                            fill="#D8C3A5", outline=ink, width=s(ow))
    if label:
        text_label(img, cx, cy + 0.50 * h, label)


def text_label(img, cx, y, text):
    d = ImageDraw.Draw(img)
    fnt = font("sansb", 22)
    tw, th = text_size(d, text.upper(), fnt)
    # wrap if too wide
    if tw / SCALE > 420:
        words = text.upper().split()
        mid = max(1, len(words) // 2)
        lines = [" ".join(words[:mid]), " ".join(words[mid:])]
    else:
        lines = [text.upper()]
    for i, line in enumerate(lines):
        draw_text(d, (cx, y + i * 27), line, fnt, PALETTE["muted"], anchor="ma")


def palette_swatches(img, cx, cy, colors):
    d = ImageDraw.Draw(img)
    n = len(colors)
    gap = 86
    start = cx - (n - 1) * gap / 2
    for i, c in enumerate(colors):
        x = start + i * gap
        d.ellipse([s(x - 26), s(cy - 26), s(x + 26), s(cy + 26)], fill=c, outline=PALETTE["ink"], width=s(3))


def draw_persistent(img):
    d = ImageDraw.Draw(img)
    # top label pills below 180px top safe zone
    f_pill = font("sansb", 26)
    pill_text = "Affiliate"
    tw, th = text_size(d, pill_text, f_pill)
    pw = tw / SCALE + 40
    rounded(d, (64, 196, 64 + pw, 252), 28, PALETTE["ink"])
    draw_text(d, (64 + pw / 2, 224), pill_text, f_pill, PALETTE["white"], anchor="mm")
    # concept label
    f_lab = font("sansb", 23)
    draw_text(d, (64 + pw + 20, 224), "CONCEPT VISUALS — NOT A REAL PHOTO/TRY-ON", f_lab, PALETTE["ink"], anchor="lm")
    # thin rule
    d.line([s(64), s(276), s(W - 64), s(276)], fill="#D9CEBC", width=s(2))
    # footer brand above bottom safe zone
    f_foot = font("sansb", 22)
    draw_text(d, (W / 2, 1392), "FITCHECK DIARIES", f_foot, PALETTE["muted"], anchor="mm")


def fit_headline(draw, text, max_width, start_size=92, min_size=44, fnt_name="impact"):
    size = start_size
    while size >= min_size:
        f = font(fnt_name, size)
        tw, _ = text_size(draw, text, f)
        if tw / SCALE <= max_width:
            return f
        size -= 2
    return font(fnt_name, min_size)


def card_garment(img, cx, cy, w, h, name, label=True):
    n = (name or "").lower()
    if "polo" in n:
        garment_tee(img, cx, cy, w, h, fill=PALETTE["white"], outline=PALETTE["ink"], polo=True, label=name if label else "")
    elif "tee" in n or "t-shirt" in n or "tshirt" in n:
        garment_tee(img, cx, cy, w, h, fill=PALETTE["white"], outline=PALETTE["ink"], polo=False, label=name if label else "")
    elif "jeans" in n:
        garment_jeans(img, cx, cy, w, h, fill=PALETTE["black"], outline="#111111", label=name if label else "")
    elif "chino" in n or "trouser" in n or "pants" in n:
        garment_jeans(img, cx, cy, w, h, fill="#D6C7AE", outline=PALETTE["ink"], label=name if label else "", chinos=True)
    elif "overshirt" in n or "shirt" in n or "layer" in n:
        col = PALETTE["beige"]
        if "olive" in n:
            col = PALETTE["olive"]
        elif "black" in n:
            col = "#2B2B2F"
        garment_overshirt(img, cx, cy, w, h, fill=col, outline=PALETTE["ink"], label=name if label else "")
    elif "sneaker" in n:
        garment_sneaker(img, cx, cy, w, h, fill=PALETTE["white"], outline=PALETTE["ink"], label=name if label else "", loafer=False)
    elif "loafer" in n or "shoe" in n:
        garment_sneaker(img, cx, cy, w, h, fill="#232326", outline="#0E0E10", label=name if label else "", loafer=True)
    elif "backpack" in n or "bag" in n or "tote" in n:
        garment_accessory(img, cx, cy, w, h, "backpack", label=name if label else "")
    elif "watch" in n:
        garment_accessory(img, cx, cy, w, h, "watch", label=name if label else "")
    elif "belt" in n:
        garment_accessory(img, cx, cy, w, h, "belt", label=name if label else "")
    else:
        garment_accessory(img, cx, cy, w, h, "box", label=name if label else "")


def new_canvas(bg=None):
    img = Image.new("RGBA", (SW, SH), bg or PALETTE["bg"])
    paper_texture(img)
    return img


def draw_hook(img, asset):
    d = ImageDraw.Draw(img)
    draw_text(d, (64, 330), "COLLEGE → WEEKEND", font("sansb", 34), PALETTE["accent"], anchor="la")
    f1 = font("impact", 168)
    draw_text(d, (64, 390), "3 BASICS", f1, PALETTE["ink"], anchor="la")
    draw_text(d, (64, 566), "5 LOOKS", f1, PALETTE["ink"], anchor="la")
    # orange arrow between the two headline lines
    draw_text(d, (690, 430), "→", font("impact", 130), PALETTE["accent"], anchor="la")
    # five look number chips
    for i in range(5):
        x = 64 + i * 150
        rounded(d, (x, 790, x + 126, 860), 35, PALETTE["ink"] if i == 0 else None, outline=PALETTE["ink"], width=3)
        draw_text(d, (x + 63, 825), f"0{i+1}", font("sansb", 30), PALETTE["white"] if i == 0 else PALETTE["ink"], anchor="mm")
    # three garment cards
    specs = [("white tee", 64), ("black jeans", 395), ("white polo", 726)]
    for name, x in specs:
        shadow_card(img, (x, 920, x + 290, 1330), radius=36)
        card_garment(img, x + 145, 1088, 190, 200, name, label=True)
    # subtitle
    draw_text(d, (W / 2, 1360), "THREE BASICS. FIVE WAYS.", font("sansb", 26), PALETTE["muted"], anchor="mm")
    draw_persistent(img)


def draw_title(img, asset):
    d = ImageDraw.Draw(img)
    draw_text(d, (W / 2, 360), "THE EDITORIAL LOOKBOOK", font("sansb", 32), PALETTE["accent"], anchor="ma")
    f = font("impact", 170)
    draw_text(d, (W / 2, 500), "3 BASICS", f, PALETTE["ink"], anchor="ma")
    draw_text(d, (W / 2, 690), "5 LOOKS", f, PALETTE["ink"], anchor="ma")
    d.line([s(300), s(930), s(780), s(930)], fill=PALETTE["accent"], width=s(8))
    draw_text(d, (W / 2, 990), "COLLEGE → WEEKEND", font("sansb", 50), PALETTE["ink"], anchor="ma")
    draw_text(d, (W / 2, 1080), "5 OUTFIT CARDS · 1 WHITE TEE · 1 POLO · 1 BLACK JEANS", font("sansb", 23), PALETTE["muted"], anchor="ma")
    # three mini cards
    for i, (name, x) in enumerate([("white tee", 170), ("black jeans", 420), ("white polo", 670)]):
        shadow_card(img, (x, 1160, x + 240, 1360), radius=28, shadow_offset=8)
        card_garment(img, x + 120, 1248, 150, 120, name, label=False)
    draw_persistent(img)


LOOK_NOTES = {
    1: "White + black base; the open beige layer adds light contrast.",
    2: "Light top, dark layer; black loafers ground the calm palette.",
    3: "Muted olive adds contrast to the white-and-black base.",
    4: "Reuse the white polo in a lighter, relaxed weekend palette.",
    5: "Black layers frame the white tee; brown belt breaks the dark.",
}


def draw_look_flatlay(img, asset):
    d = ImageDraw.Draw(img)
    look = int(asset["look_index"])
    draw_text(d, (64, 308), f"LOOK 0{look} / 05", font("sansb", 26), PALETTE["accent"], anchor="la")
    fh = fit_headline(d, asset["headline"].upper(), 952, start_size=94, fnt_name="impact")
    draw_text(d, (64, 352), asset["headline"].upper(), fh, PALETTE["ink"], anchor="la")
    draw_text(d, (64, 465), "FLAT-LAY BUILD", font("sansb", 24), PALETTE["muted"], anchor="la")
    shadow_card(img, (64, 520, 1016, 1320), radius=42)
    pieces = asset.get("pieces", [])
    cells = [(310, 625), (770, 625), (310, 905), (770, 905), (310, 1185)]
    if len(pieces) >= 5:
        cells = [(310, 620), (770, 620), (310, 890), (770, 890), (540, 1170)]
    types = []
    for i, name in enumerate(pieces[:5]):
        cx, cy = cells[i]
        n = name.lower()
        if i == 0:
            card_garment(img, cx, cy, 220, 200, name, label=True)
        elif i == 1:
            card_garment(img, cx, cy, 220, 220, name, label=True)
        elif i == 2:
            card_garment(img, cx, cy, 210, 170, name, label=True)
        elif i == 3:
            card_garment(img, cx, cy, 210, 110, name, label=True)
        else:
            card_garment(img, cx, cy, 170, 120, name, label=True)
    # show "5 pieces" chip? not necessary
    draw_persistent(img)


def draw_look_styled(img, asset):
    d = ImageDraw.Draw(img)
    look = int(asset["look_index"])
    draw_text(d, (64, 308), f"LOOK 0{look} / 05", font("sansb", 26), PALETTE["accent"], anchor="la")
    fh = fit_headline(d, asset["headline"].upper(), 952, start_size=94, fnt_name="impact")
    draw_text(d, (64, 352), asset["headline"].upper(), fh, PALETTE["ink"], anchor="la")
    draw_text(d, (64, 465), asset["look_name"].upper(), font("sansb", 26), PALETTE["muted"], anchor="la")
    shadow_card(img, (64, 520, 1016, 1320), radius=42)
    pieces = asset.get("pieces", [])
    # classify: top, bottom, outer, shoes, accessory
    top = next((p for p in pieces if "tee" in p.lower() or "polo" in p.lower()), pieces[0] if pieces else "")
    bottom = next((p for p in pieces if "jeans" in p.lower() or "chino" in p.lower()), pieces[1] if len(pieces) > 1 else "")
    outer = next((p for p in pieces if "overshirt" in p.lower() or "shirt" in p.lower()), "")
    shoes = next((p for p in pieces if "sneaker" in p.lower() or "loafer" in p.lower() or "shoe" in p.lower()), "")
    acc = next((p for p in pieces if p not in (top, bottom, outer, shoes)), "")
    # big hero layout
    if top:
        card_garment(img, 250, 700, 250, 230, top, label=True)
    if bottom:
        card_garment(img, 535, 760, 250, 250, bottom, label=True)
    if outer:
        card_garment(img, 820, 720, 230, 240, outer, label=True)
    if shoes:
        card_garment(img, 300, 1085, 250, 120, shoes, label=True)
    if acc:
        card_garment(img, 650, 1085, 170, 130, acc, label=True)
    # style note footer inside card
    note = LOOK_NOTES.get(look, "Wear the base; swap the layers.")
    d.line([s(120), s(1190), s(960), s(1190)], fill="#E7DFD0", width=s(2))
    draw_text(d, (120, 1214), "STYLE NOTE", font("sansb", 22), PALETTE["accent"], anchor="la")
    draw_text(d, (120, 1250), note, font("sans", 26), PALETTE["ink"], anchor="la")
    draw_persistent(img)


def draw_look_detail(img, asset):
    d = ImageDraw.Draw(img)
    look = int(asset["look_index"])
    draw_text(d, (64, 308), f"LOOK 0{look} / 05", font("sansb", 26), PALETTE["accent"], anchor="la")
    fh = fit_headline(d, asset["headline"].upper(), 952, start_size=94, fnt_name="impact")
    draw_text(d, (64, 352), asset["headline"].upper(), fh, PALETTE["ink"], anchor="la")
    draw_text(d, (64, 465), asset["look_name"].upper(), font("sansb", 26), PALETTE["muted"], anchor="la")
    shadow_card(img, (64, 520, 1016, 1320), radius=42)
    pieces = asset.get("pieces", [])[:3]
    xs = [240, 540, 840] if len(pieces) == 3 else ([310, 770] if len(pieces) == 2 else [540])
    for i, name in enumerate(pieces):
        cx = xs[i]
        card_garment(img, cx, 690, 220, 230, name, label=True)
    # palette swatches from look
    colors_by_look = {
        1: [PALETTE["white"], PALETTE["black"], PALETTE["beige"]],
        2: [PALETTE["white"], PALETTE["beige"], PALETTE["black"]],
        3: [PALETTE["white"], PALETTE["black"], PALETTE["olive"]],
        4: [PALETTE["white"], PALETTE["beige"], PALETTE["olive"]],
        5: [PALETTE["white"], PALETTE["black"], PALETTE["brown"]],
    }
    draw_text(d, (120, 890), "PALETTE", font("sansb", 22), PALETTE["accent"], anchor="la")
    palette_swatches(img, 540, 965, colors_by_look.get(look, [PALETTE["white"], PALETTE["black"], PALETTE["beige"]]))
    d.line([s(120), s(1040), s(960), s(1040)], fill="#E7DFD0", width=s(2))
    draw_text(d, (120, 1070), "WHY IT WORKS", font("sansb", 22), PALETTE["accent"], anchor="la")
    draw_text(d, (120, 1112), LOOK_NOTES.get(look, "Styling concept only."), font("sans", 29), PALETTE["ink"], anchor="la")
    draw_text(d, (120, 1220), "GENERIC PROPS: BRAND / MATERIAL UNKNOWN", font("sansb", 21), PALETTE["muted"], anchor="la")
    draw_persistent(img)


def draw_cta(img, asset):
    d = ImageDraw.Draw(img)
    draw_text(d, (W / 2, 400), "FIVE LOOKS. THREE BASICS.", font("sansb", 30), PALETTE["accent"], anchor="ma")
    # exact CTA split over lines
    draw_text(d, (W / 2, 520), "Follow and comment", font("sansb", 74), PALETTE["ink"], anchor="ma")
    draw_text(d, (W / 2, 650), "— TEE", font("impact", 230), PALETTE["accent"], anchor="ma")
    # underline
    d.line([s(150), s(960), s(930), s(960)], fill=PALETTE["ink"], width=s(6))
    # five look mini cards
    names = ["COLLEGE", "INTERNSHIP", "DATE", "WEEKEND", "MONO"]
    for i, name in enumerate(names):
        row = i // 3
        col = i % 3
        if row == 0:
            x = 72 + col * 322
        else:
            x = 233 + col * 322
        y = 1050 + row * 150
        rounded(d, (x, y, x + 270, y + 108), 28, PALETTE["card"], outline="#D9CEBC", width=2)
        draw_text(d, (x + 24, y + 30), f"0{i+1}", font("sansb", 24), PALETTE["accent"], anchor="la")
        draw_text(d, (x + 24, y + 62), name, font("sansb", 24), PALETTE["ink"], anchor="la")
    draw_persistent(img)


def render():
    hashes = {}
    for asset in SPECS["assets"]:
        img = new_canvas()
        layout = asset.get("layout") or asset.get("kind")
        if layout == "hook":
            draw_hook(img, asset)
        elif layout == "title":
            draw_title(img, asset)
        elif layout == "flatlay":
            draw_look_flatlay(img, asset)
        elif layout == "styled":
            draw_look_styled(img, asset)
        elif layout == "detail":
            draw_look_detail(img, asset)
        elif layout == "cta":
            draw_cta(img, asset)
        else:
            draw_hook(img, asset)
        out = img.convert("RGB").resize((W, H), Image.LANCZOS)
        path = ASSETS / asset["filename"]
        out.save(path, "PNG", optimize=True)
        data = path.read_bytes()
        hashes[asset["filename"]] = {
            "sha256": hashlib.sha256(data).hexdigest(),
            "bytes": len(data),
            "width": W,
            "height": H,
        }
    (OUT / "workflow_logs" / "asset_hashes.json").write_text(json.dumps(hashes, indent=2), encoding="utf-8")
    print(f"rendered {len(SPECS['assets'])} assets to {ASSETS}")


if __name__ == "__main__":
    render()
