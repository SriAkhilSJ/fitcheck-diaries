"""Prepare Stage 2 Iteration 3 fashion assets.

- Bright, airy Gen Z editorial grade (lifted shadows/midtones, clean whites, gentle warmth)
- Faceless neck-down / chin-down hero framing (no blank oval face mask)
- Tight detail crops below the chin (garment texture, no face)
Source: FitCheck-owned v0.2 AI concept images (external ChatGPT/PC export per package note;
file mtimes 23-24 Dec 2026; no prompt/export log preserved). Not real photos/try-ons/exact products.
"""
from __future__ import annotations
import hashlib, json
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw, ImageEnhance

OUT = Path(__file__).resolve().parents[1]
BOSS = OUT.parents[2]
SRC = BOSS / "runs" / "lookbook" / "20261223-v2-formatA" / "images"
ASSETS = OUT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)
W, H = 1080, 1920

LOOKS = {
    1: {"name": "College", "file": "look-01.png", "hero_y0": 300, "detail_y0": 285},
    2: {"name": "Evening", "file": "look-02.png", "hero_y0": 300, "detail_y0": 295},
    3: {"name": "Smart Casual", "file": "look-03.png", "hero_y0": 290, "detail_y0": 275},
    4: {"name": "Cozy", "file": "look-04.png", "hero_y0": 300, "detail_y0": 290},
    5: {"name": "Statement", "file": "look-05.png", "hero_y0": 290, "detail_y0": 275},
}

def bright_genz_grade(im: Image.Image) -> Image.Image:
    """Bright, airy editorial grade: lift shadows/midtones, clean whites, gentle warmth."""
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

def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

meta = {"source_dir": str(SRC.relative_to(BOSS)), "output_dir": "assets", "canvas": [W, H],
        "grade": "bright airy Gen Z editorial grade (gamma 0.90, brightness 1.05, contrast 0.97, color 1.03)",
        "framing": "faceless neck-down/chin-down crops from FitCheck-owned v0.2 AI concept images; no blank oval face mask in Reel assets",
        "derivatives": []}

# Flat-lay normalized + graded
flat_src = SRC / "flatlay-base.png"
flat = ImageOps.fit(Image.open(flat_src).convert("RGB"), (W, H), method=Image.LANCZOS, centering=(0.5, 0.5))
flat = bright_genz_grade(flat)
flat.save(ASSETS / "flatlay.jpg", quality=92, optimize=True)
meta["derivatives"].append({
    "asset": "assets/flatlay.jpg", "kind": "flatlay_hero", "source": str(flat_src.relative_to(BOSS)),
    "source_sha256": sha(flat_src), "output_sha256": sha(ASSETS / "flatlay.jpg"), "size": [W, H],
    "ai_generated": True, "notes": "Bright-graded AI concept flat-lay, not real photo; garments are styling concepts, not exact selected SKUs."
})

for n, info in LOOKS.items():
    src = SRC / info["file"]
    im = Image.open(src).convert("RGB")
    # Hero: chin/neck-down full outfit, head-to-toe; no face/blank mask.
    y0 = info["hero_y0"]; y1 = im.height - 4
    h = y1 - y0; w = int(round(h * 9 / 16)); x0 = (im.width - w) // 2
    crop = im.crop((x0, y0, x0 + w, y1))
    # Add ~4.5% cream breathing room so gentle zoom/pan never clips chin/neck or shoes.
    bg = im.getpixel((10, 10))
    pad_x = int(round(crop.width * 0.045)); pad_y = int(round(crop.height * 0.045))
    padded = ImageOps.expand(crop, border=(pad_x, pad_y, pad_x, pad_y), fill=bg)
    hero = padded.resize((W, H), Image.LANCZOS)
    hero = bright_genz_grade(hero)
    hero_path = ASSETS / f"look-{n:02d}-hero.jpg"
    hero.save(hero_path, quality=93, optimize=True)
    meta["derivatives"].append({
        "asset": f"assets/look-{n:02d}-hero.jpg", "kind": "hero_neckdown_full_look", "look": n, "look_name": info["name"],
        "source": str(src.relative_to(BOSS)), "source_sha256": sha(src), "output_sha256": sha(hero_path),
        "size": [W, H], "crop_box_in_source": [x0, y0, x0 + w, y1], "ai_generated": True,
        "notes": "Bright-graded neck-down/ch chin-down full outfit crop; no face shown; AI concept, not real photo/try-on/exact product."
    })
    # Detail: tight chin-down torso/garment crop (no face)
    dy0 = info["detail_y0"]; dh = 1024; dw = int(round(dh * 9 / 16)); dx0 = (im.width - dw) // 2
    dy1 = min(im.height - 4, dy0 + dh)
    crop = im.crop((dx0, dy0, dx0 + dw, dy1))
    detail = crop.resize((W, H), Image.LANCZOS)
    detail = bright_genz_grade(detail)
    detail_path = ASSETS / f"look-{n:02d}-detail.jpg"
    detail.save(detail_path, quality=93, optimize=True)
    meta["derivatives"].append({
        "asset": f"assets/look-{n:02d}-detail.jpg", "kind": "detail_crop_chin_down", "look": n, "look_name": info["name"],
        "source": str(src.relative_to(BOSS)), "source_sha256": sha(src), "output_sha256": sha(detail_path),
        "size": [W, H], "crop_box_in_source": [dx0, dy0, dx0 + dw, dy1], "ai_generated": True,
        "notes": "Original bright-graded chin-down detail crop of FitCheck-owned AI concept image; garment texture/drape; no face; not exact product photo."
    })

(OUT / "workflow_logs" / "asset_sources.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")

# Contact sheet for inspection
thumbs = []
for name in ["flatlay.jpg"] + [f"look-{n:02d}-hero.jpg" for n in range(1, 6)] + [f"look-{n:02d}-detail.jpg" for n in range(1, 6)]:
    p = ASSETS / name
    im = Image.open(p).convert("RGB")
    im.thumbnail((220, 390))
    thumbs.append((name, im.copy()))
cols = 6
rows = (len(thumbs) + cols - 1) // cols
sheet = Image.new("RGB", (cols * 230, rows * 430), "white")
d = ImageDraw.Draw(sheet)
for i, (name, im) in enumerate(thumbs):
    x = (i % cols) * 230 + 5
    y = (i // cols) * 430 + 24
    sheet.paste(im, (x, y))
    d.text((x, y - 16), name, fill="black")
sheet.save(OUT / "workflow_logs" / "assets_contact_sheet.jpg", quality=88)
print("assets prepared:", len(meta["derivatives"]), "derivatives (bright Gen Z grade, neck-down framing)")
