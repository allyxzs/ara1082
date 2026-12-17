#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).

Mirrors the real UI: dark premium dashboard, blue accent #4da3ff, neighborhood
tiles whose skyline bars encode floors (height) and condition (color).
"""
import os

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = (77, 163, 255)
COND = {1: (255, 90, 90), 2: (255, 159, 67), 3: (255, 209, 102),
        4: (56, 217, 169), 5: (77, 163, 255)}
# (neighborhood, [(floors, condition), ...]) — the fictional demo registry.
TILES = [
    ("Centro", [(14, 3), (6, 2), (4, 3), (28, 5)]),
    ("Jardim Azul", [(5, 3), (3, 4), (12, 5)]),
    ("Porto Velho", [(3, 1), (18, 2), (2, 2)]),
    ("Alto da Serra", [(2, 2), (9, 4), (32, 5)]),
]


def font(size, bold=False):
    path = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
            else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    if os.path.exists(path):
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def frame(t=0.0):
    w, h = 1200, 750
    img = Image.new("RGB", (w, h), (5, 13, 26))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(h):
        d.line([(0, y), (w, y)],
               fill=(5 + int(8 * y / h), 13 + int(16 * y / h), 26 + int(30 * y / h)))
    d.ellipse([-200, -240, 440, 300], fill=ACCENT + (52,))
    d.ellipse([840, 430, 1380, 920], fill=(47, 127, 224, 42))
    # Top bar: brand pill + language pills (EN active).
    d.rounded_rectangle([48, 36, 520, 92], 28, fill=(255, 255, 255, 18),
                        outline=(255, 255, 255, 45))
    d.text((72, 50), "ARA 1082 · Building Atlas", font=font(26, True),
           fill=(234, 243, 255))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 36, x + 60, 92], 28,
                            fill=ACCENT if i == 0 else (255, 255, 255, 20))
        d.text((x + 16, 52), lab, font=font(20, True),
               fill=(4, 24, 46) if i == 0 else (207, 229, 255))
    d.text((52, 118), "Neighborhood map · age, use & condition",
           font=font(30, True), fill=(234, 243, 255))
    # Hero: 2x2 neighborhood tiles with skylines.
    pulse = 0.92 + 0.08 * t
    for idx, (name, buildings) in enumerate(TILES):
        x0 = 48 + (idx % 2) * 336
        y0 = 180 + (idx // 2) * 258
        x1, y1 = x0 + 320, y0 + 242
        d.rounded_rectangle([x0, y0, x1, y1], 24, fill=(255, 255, 255, 15),
                            outline=(125, 190, 255, 90), width=2)
        d.text((x0 + 20, y0 + 16), name, font=font(23, True),
               fill=(234, 243, 255))
        base = y1 - 26
        slot = (x1 - x0 - 40) / max(len(buildings), 1)
        for j, (floors, cond) in enumerate(buildings):
            bh = min(150, 26 + floors * 3.9) * pulse
            bx0 = x0 + 20 + j * slot + 4
            bx1 = x0 + 20 + (j + 1) * slot - 4
            col = COND[cond]
            d.rounded_rectangle([bx0, base - bh, bx1, base], 6,
                                fill=col + (225,), outline=(255, 255, 255, 120))
            # Lit windows.
            wy = base - bh + 10
            while wy < base - 10:
                d.line([(bx0 + 6, wy), (bx1 - 6, wy)],
                       fill=(255, 255, 255, 90), width=3)
                wy += 13
        d.line([(x0 + 14, base), (x1 - 14, base)], fill=(125, 190, 255, 160),
               width=3)
    # Side KPI cards (real demo numbers).
    cards = [("BUILDINGS", "13"), ("MEAN AGE", "55.1 yrs"),
             ("MEAN CONDITION", "3.15 / 5")]
    for i, (lab, val) in enumerate(cards):
        y = 180 + i * 132
        d.rounded_rectangle([732, y, 1152, y + 112], 28,
                            fill=(255, 255, 255, 18), outline=(255, 255, 255, 45))
        d.text((762, y + 18), lab, font=font(19, True), fill=ACCENT)
        d.text((762, y + 48), val, font=font(38, True), fill=(255, 255, 255))
    d.rounded_rectangle([732, 576, 1152, 688], 28, fill=(77, 163, 255, 36),
                        outline=(125, 190, 255, 110), width=2)
    d.text((762, 594), "OLDEST", font=font(19, True), fill=ACCENT)
    d.text((762, 624), "Casa de Pedra · 1910", font=font(27, True),
           fill=(255, 255, 255))
    return img


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.35).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")


if __name__ == "__main__":
    main()
