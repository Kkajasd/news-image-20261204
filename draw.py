#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news front page, 1024x1024 PNG.
Flat vector-style panels, PIL only, fully deterministic (no network, no time)."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
NAVY = (18, 48, 79)
GOLD = (212, 160, 23)
INK = (24, 24, 28)
PAPER = (250, 247, 240)
GREY = (90, 90, 96)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- header band ----
d.rectangle([0, 0, W, 168], fill=NAVY)
d.rectangle([0, 168, W, 174], fill=GOLD)
d.text((512, 34), "THE WORLD IN ONE DAY", font=font(SERIF_B, 56),
       fill=(255, 255, 255), anchor="ma")
d.text((512, 108), "FRIDAY  ·  4 DECEMBER 2026", font=font(SANS_B, 42),
       fill=GOLD, anchor="ma")

# ---- sub strip ----
d.text((512, 196), "Six stories from around the world, reported today",
       font=font(SANS, 24), fill=GREY, anchor="ma")

# ---- panels: 2 cols x 3 rows ----
GX, GY, PW, PH, GAP = 16, 232, 496, 236, 12
stories = [
    ("ASIA", (176, 44, 44), "KIM GOES HOME",
     "Kim Jong Un returns home after his first state visit to China",
     "train"),
    ("INDIA", (34, 110, 70), "WOMEN WIN SEATS",
     "Parliament passes women's reservation bills into law",
     "dome"),
    ("AFRICA", (196, 120, 20), "HUNGER APPEAL",
     "UN seeks $2.8bn to fight famine in the Horn of Africa",
     "wheat"),
    ("CLIMATE", (210, 90, 10), "RECORD EL NINO",
     "Strongest El Niño on record to peak in December-January",
     "sun"),
    ("TURKEY", (90, 70, 130), "QUAKE SHAKES TURKEY",
     "Magnitude 5.5 quake hits Çorum, tremors felt in Ankara",
     "crack"),
    ("SPORT", (40, 90, 140), "CHESS: GAME 7 DRAWN",
     "Gukesh draws Game 7 of the World Chess Championship",
     "chess"),
]

def icon_train(x, y, c):
    d.rounded_rectangle([x + 8, y + 62, x + 132, y + 118], 10, fill=c)
    d.rectangle([x + 8, y + 118, x + 132, y + 126], fill=(60, 60, 66))
    for i, wx in enumerate((x + 22, x + 62, x + 102)):
        d.rectangle([wx, y + 76, wx + 22, y + 98], fill=(255, 255, 255))
    d.ellipse([x + 28, y + 126, x + 48, y + 146], fill=(40, 40, 46))
    d.ellipse([x + 92, y + 126, x + 112, y + 146], fill=(40, 40, 46))
    d.line([x + 20, y + 40, x + 120, y + 40], fill=c, width=6)
    d.line([x + 30, y + 52, x + 110, y + 52], fill=c, width=6)

def icon_dome(x, y, c):
    d.polygon([(x + 70, y + 30), (x + 20, y + 86), (x + 120, y + 86)], fill=c)
    d.rectangle([x + 66, y + 18, x + 74, y + 34], fill=c)
    d.rectangle([x + 22, y + 86, x + 118, y + 150], fill=c)
    for cx in (x + 36, x + 62, x + 88):
        d.rectangle([cx, y + 100, cx + 14, y + 136], fill=(255, 255, 255))
    d.rectangle([x + 14, y + 150, x + 126, y + 158], fill=(60, 60, 66))

def icon_wheat(x, y, c):
    d.line([x + 70, y + 40, x + 70, y + 158], fill=c, width=6)
    for k in range(4):
        yy = y + 52 + k * 24
        d.polygon([(x + 70, yy), (x + 42, yy + 10), (x + 70, yy + 22)], fill=c)
        d.polygon([(x + 70, yy), (x + 98, yy + 10), (x + 70, yy + 22)], fill=c)
    d.ellipse([x + 58, y + 28, x + 82, y + 52], fill=c)

def icon_sun(x, y, c):
    d.ellipse([x + 40, y + 52, x + 100, y + 112], fill=c)
    for a in range(0, 360, 45):
        import math
        r1, r2 = 62, 74
        cx, cy = x + 70, y + 82
        x1 = cx + r1 * math.cos(math.radians(a)); y1 = cy + r1 * math.sin(math.radians(a))
        x2 = cx + r2 * math.cos(math.radians(a)); y2 = cy + r2 * math.sin(math.radians(a))
        d.line([x1, y1, x2, y2], fill=c, width=7)
    d.arc([x + 18, y + 118, x + 122, y + 168], 180, 360, fill=(40, 90, 140), width=6)
    d.arc([x + 30, y + 128, x + 110, y + 168], 180, 360, fill=(40, 90, 140), width=6)

def icon_crack(x, y, c):
    d.rectangle([x + 26, y + 46, x + 66, y + 150], fill=c)
    d.rectangle([x + 78, y + 66, x + 114, y + 150], fill=c)
    d.rectangle([x + 18, y + 150, x + 122, y + 158], fill=(60, 60, 66))
    d.line([x + 30, y + 46, x + 52, y + 82, x + 38, y + 110, x + 60, y + 150],
           fill=(255, 255, 255), width=5)
    d.line([x + 84, y + 66, x + 100, y + 96, x + 90, y + 124],
           fill=(255, 255, 255), width=5)
    for wx, wy in ((x + 34, y + 60), (x + 88, y + 80)):
        d.rectangle([wx, wy, wx + 14, wy + 14], fill=(255, 255, 255))

def icon_chess(x, y, c):
    s = 26
    x0, y0 = x + 18, y + 34
    for r in range(4):
        for col in range(4):
            fill = (40, 40, 46) if (r + col) % 2 == 0 else (255, 255, 255)
            d.rectangle([x0 + col * s, y0 + r * s, x0 + (col + 1) * s, y0 + (r + 1) * s],
                        fill=fill, outline=(120, 120, 126))
    d.ellipse([x + 44, y + 108, x + 96, y + 156], fill=c)
    d.rectangle([x + 52, y + 92, x + 88, y + 112], fill=c)

ICONS = {"train": icon_train, "dome": icon_dome, "wheat": icon_wheat,
         "sun": icon_sun, "crack": icon_crack, "chess": icon_chess}

for i, (tag, color, head, cap, icon) in enumerate(stories):
    px = GX + (i % 2) * (PW + GAP)
    py = GY + (i // 2) * (PH + GAP)
    d.rounded_rectangle([px, py, px + PW, py + PH], 8, fill=(255, 255, 255),
                        outline=(200, 196, 188), width=2)
    d.rectangle([px, py, px + PW, py + 6], fill=color)
    # icon square
    ix, iy = px + 12, py + 22
    d.rounded_rectangle([ix, iy, ix + 140, iy + 180], 8, fill=(242, 240, 235))
    ICONS[icon](ix, iy + 12, color)
    # text
    tx = px + 166
    d.text((tx, py + 24), tag, font=font(SANS_B, 20), fill=color)
    hl = wrap(d, head, font(SANS_B, 29), PW - 186)
    yy = py + 52
    for line in hl:
        d.text((tx, yy), line, font=font(SANS_B, 29), fill=INK)
        yy += 34
    cl = wrap(d, cap, font(SANS, 21), PW - 186)
    yy += 6
    for line in cl:
        d.text((tx, yy), line, font=font(SANS, 21), fill=(60, 60, 66))
        yy += 26

# ---- footer ----
fy = GY + 3 * PH + 2 * GAP + 8
d.rectangle([0, fy, W, H], fill=NAVY)
d.text((512, fy + 18), "4 DECEMBER 2026  —  THE DAY IN SIX PICTURES",
       font=font(SANS_B, 26), fill=(255, 255, 255), anchor="ma")

img.save("/home/hatch/workspace/makefun/news-image-20261204/entry.png",
         optimize=True)
print("saved")
