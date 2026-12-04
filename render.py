#!/usr/bin/env python3
"""Render the news-image-20261204 front page (1024x1024 PNG) with PIL.

All facts were verified against sources read on 4 Dec 2026 (see README.md).
No network, no clock, no randomness: the output is fully deterministic.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 26  # side margin
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"

def f_serif_b(size):
    return ImageFont.truetype(FONT_DIR + "DejaVuSerif-Bold.ttf", size)

def f_sans(size):
    return ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", size)

def f_sans_b(size):
    return ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", size)

def f_serif(size):
    return ImageFont.truetype(FONT_DIR + "DejaVuSerif.ttf", size)

INK = (18, 18, 18)
GREY = (90, 90, 90)
RULE = (40, 40, 40)
ACCENT = (150, 30, 30)  # dark red kicker / masthead rule

def wrap(draw, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

def vgrad(img, box, top, bottom):
    x0, y0, x1, y1 = box
    h = max(1, y1 - y0)
    for y in range(y0, y1):
        c = lerp(top, bottom, (y - y0) / h)
        img.paste(c, (x0, y, x1, y + 1))

# ---------------------------------------------------------------- panels
def panel_elnino(img, box):
    x0, y0, x1, y1 = box
    vgrad(img, box, (214, 92, 44), (122, 32, 22))
    d = ImageDraw.Draw(img, "RGBA")
    # sun
    cx, cy, r = (x0 + x1) // 2, y0 + int((y1 - y0) * 0.34), 52
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 214, 120, 255),
              outline=(255, 236, 180, 255), width=3)
    # heat shimmer lines
    for i, yy in enumerate(range(y0 + 18, y0 + 90, 18)):
        d.line([(x0 + 20, yy), (x1 - 20, yy)], fill=(255, 200, 140, 90), width=2)
    # ocean
    sea_y = y0 + int((y1 - y0) * 0.58)
    vgrad(img, (x0, sea_y, x1, y1), (16, 74, 110), (6, 38, 66))
    for k in range(4):
        yy = sea_y + 14 + k * 22
        for x in range(x0, x1, 4):
            yv = yy + int(7 * math.sin((x - x0) / 46.0 + k * 1.3))
            d.point((x, yv), fill=(150, 205, 235, 255))
            d.point((x, yv + 1), fill=(150, 205, 235, 255))
    # thermometer at right
    tx = x1 - 34
    d.rounded_rectangle([tx, y0 + 22, tx + 16, y1 - 46], radius=8,
                        fill=(240, 240, 235, 255), outline=(60, 60, 60), width=2)
    d.rounded_rectangle([tx + 3, y0 + 60, tx + 13, y1 - 49], radius=5,
                        fill=(196, 40, 28, 255))
    d.ellipse([tx - 4, y1 - 58, tx + 20, y1 - 34], fill=(196, 40, 28, 255),
              outline=(60, 60, 60), width=2)
    d.rectangle([tx - 56, y0 + 24, tx - 2, y0 + 46], fill=(30, 30, 30))
    d.text((tx - 52, y0 + 27), "+3.7\u00b0C", font=f_sans_b(15),
           fill=(255, 255, 255))
    d.rectangle([x0, y0, x1 - 1, y1 - 1], outline=(30, 30, 30), width=2)

def panel_parliament(img, box):
    x0, y0, x1, y1 = box
    vgrad(img, box, (168, 205, 228), (226, 238, 244))
    d = ImageDraw.Draw(img, "RGBA")
    gy = y1 - 14  # ground
    d.rectangle([x0, gy, x1, y1], fill=(96, 128, 84))
    cx = (x0 + x1) // 2
    # building base
    d.rectangle([x0 + 34, gy - 30, x1 - 34, gy], fill=(232, 222, 200),
                outline=(120, 100, 70), width=2)
    # columns
    for i in range(7):
        px = x0 + 54 + i * 52
        d.rectangle([px, gy - 26, px + 15, gy], fill=(250, 244, 226),
                    outline=(120, 100, 70), width=1)
    # dome (top stays inside the box)
    d.pieslice([cx - 34, gy - 58, cx + 34, gy - 4], 180, 360,
               fill=(186, 142, 74), outline=(110, 84, 44), width=2)
    d.rectangle([cx - 38, gy - 36, cx + 38, gy - 30], fill=(186, 142, 74))
    d.rectangle([cx - 3, gy - 68, cx + 3, gy - 58], fill=(110, 84, 44))
    # flag pole + Indian flag
    fx = x1 - 56
    d.line([(fx, y0 + 10), (fx, gy - 8)], fill=(60, 60, 60), width=3)
    d.rectangle([fx, y0 + 10, fx + 40, y0 + 20], fill=(255, 153, 51))
    d.rectangle([fx, y0 + 20, fx + 40, y0 + 30], fill=(255, 255, 255))
    d.rectangle([fx, y0 + 30, fx + 40, y0 + 40], fill=(19, 136, 8))
    d.ellipse([fx + 16, y0 + 22, fx + 24, y0 + 30], outline=(0, 0, 128), width=1)
    # steps
    d.rectangle([x0 + 80, gy, x1 - 80, gy + 7], fill=(200, 188, 160))
    d.rectangle([x0, y0, x1 - 1, y1 - 1], outline=(30, 30, 30), width=2)

def panel_chip(img, box):
    x0, y0, x1, y1 = box
    vgrad(img, box, (10, 26, 48), (16, 44, 78))
    d = ImageDraw.Draw(img, "RGBA")
    # circuit traces
    for i in range(9):
        yy = y0 + 16 + i * 13
        d.line([(x0 + 10, yy), (x0 + 120, yy)], fill=(46, 160, 110, 160), width=2)
        d.ellipse([x0 + 116, yy - 3, x0 + 124, yy + 3], fill=(46, 160, 110, 255))
    for i in range(6):
        xx = x1 - 30 - i * 22
        d.line([(xx, y0 + 10), (xx, y0 + 60)], fill=(46, 160, 110, 140), width=2)
    # chip
    cx, cy = (x0 + x1) // 2 + 40, (y0 + y1) // 2 + 8
    s = 74
    for k in range(5):
        d.line([(cx - s // 2 - 14, cy - s // 2 + 10 + k * 14),
                (cx - s // 2, cy - s // 2 + 10 + k * 14)],
               fill=(190, 200, 210), width=3)
        d.line([(cx + s // 2, cy - s // 2 + 10 + k * 14),
                (cx + s // 2 + 14, cy - s // 2 + 10 + k * 14)],
               fill=(190, 200, 210), width=3)
        d.line([(cx - s // 2 + 10 + k * 14, cy - s // 2 - 14),
                (cx - s // 2 + 10 + k * 14, cy - s // 2)],
               fill=(190, 200, 210), width=3)
        d.line([(cx - s // 2 + 10 + k * 14, cy + s // 2),
                (cx - s // 2 + 10 + k * 14, cy + s // 2 + 14)],
               fill=(190, 200, 210), width=3)
    d.rectangle([cx - s // 2, cy - s // 2, cx + s // 2, cy + s // 2],
                fill=(18, 120, 70), outline=(210, 220, 225), width=3)
    d.rectangle([cx - s // 2 + 10, cy - s // 2 + 10, cx + s // 2 - 10, cy + s // 2 - 10],
                outline=(140, 220, 170), width=2)
    d.text((cx - 17, cy - 15), "AI", font=f_sans_b(30), fill=(235, 255, 240))
    d.rectangle([x0, y0, x1 - 1, y1 - 1], outline=(30, 30, 30), width=2)

def panel_nepal(img, box):
    x0, y0, x1, y1 = box
    vgrad(img, box, (150, 178, 205), (214, 226, 232))
    d = ImageDraw.Draw(img, "RGBA")
    # mountains (base y0+66, peaks y0+16 / y0+28)
    d.polygon([(x0, y0 + 66), (x0 + 120, y0 + 16), (x0 + 250, y0 + 66)],
              fill=(96, 110, 130))
    d.polygon([(x0 + 120, y0 + 16), (x0 + 142, y0 + 36), (x0 + 100, y0 + 36)],
              fill=(245, 248, 250))
    d.polygon([(x0 + 180, y0 + 66), (x0 + 320, y0 + 28), (x1, y0 + 66)],
              fill=(74, 88, 108))
    d.polygon([(x0 + 320, y0 + 28), (x0 + 340, y0 + 46), (x0 + 300, y0 + 46)],
              fill=(245, 248, 250))
    # valley + flood river
    d.polygon([(x0, y0 + 66), (x1, y0 + 66), (x1, y1), (x0, y1)],
              fill=(88, 104, 72))
    d.polygon([(x0, y1 - 20), (x1, y1 - 24), (x1, y1 - 6), (x0, y1 - 2)],
              fill=(122, 88, 52))
    for k in range(3):
        yy = y1 - 18 + k * 6
        for x in range(x0 + 10, x1 - 10, 6):
            yv = yy + int(2 * math.sin((x - x0) / 30.0 + k))
            d.point((x, yv), fill=(235, 228, 210, 255))
    # houses on the slope
    for hx, hy in [(x0 + 36, y0 + 44), (x0 + 130, y0 + 48), (x1 - 120, y0 + 40)]:
        d.rectangle([hx, hy, hx + 32, hy + 20], fill=(214, 190, 150),
                    outline=(80, 60, 40), width=1)
        d.polygon([(hx - 4, hy), (hx + 16, hy - 12), (hx + 36, hy)],
                  fill=(150, 60, 50))
    d.rectangle([x0, y0, x1 - 1, y1 - 1], outline=(30, 30, 30), width=2)

def panel_uae(img, box):
    x0, y0, x1, y1 = box
    vgrad(img, box, (240, 196, 120), (214, 140, 60))
    d = ImageDraw.Draw(img, "RGBA")
    # sun
    d.ellipse([x0 + 24, y0 + 8, x0 + 62, y0 + 46], fill=(255, 244, 200),
              outline=(255, 220, 140), width=2)
    # dunes, fully inside the box
    d.pieslice([x0, y0 + 44, x0 + 250, y0 + 108], 180, 360, fill=(196, 138, 66))
    d.pieslice([x0 + 220, y0 + 56, x1, y0 + 112], 180, 360, fill=(172, 112, 52))
    d.rectangle([x0, y1 - 12, x1, y1], fill=(150, 96, 46))
    # two flag poles
    for fx, flag in [(x0 + 130, "uae"), (x0 + 280, "sdn")]:
        d.line([(fx, y0 + 30), (fx, y1 - 16)], fill=(50, 50, 50), width=3)
        if flag == "uae":
            d.rectangle([fx, y0 + 30, fx + 13, y0 + 60], fill=(200, 16, 46))
            d.rectangle([fx + 13, y0 + 30, fx + 52, y0 + 40], fill=(0, 122, 61))
            d.rectangle([fx + 13, y0 + 40, fx + 52, y0 + 50], fill=(255, 255, 255))
            d.rectangle([fx + 13, y0 + 50, fx + 52, y0 + 60], fill=(0, 0, 0))
        else:
            d.polygon([(fx, y0 + 30), (fx, y0 + 60), (fx + 24, y0 + 45)],
                      fill=(0, 122, 61))
            d.rectangle([fx + 24, y0 + 30, fx + 52, y0 + 40], fill=(200, 16, 46))
            d.rectangle([fx + 24, y0 + 40, fx + 52, y0 + 50], fill=(255, 255, 255))
            d.rectangle([fx + 24, y0 + 50, fx + 52, y0 + 60], fill=(0, 0, 0))
    d.rectangle([x0, y0, x1 - 1, y1 - 1], outline=(30, 30, 30), width=2)

def panel_chess(img, box):
    x0, y0, x1, y1 = box
    d = ImageDraw.Draw(img, "RGBA")
    sq = (y1 - y0) // 8
    bx = x0 + ((x1 - x0) - sq * 8) // 2
    for r in range(8):
        for c in range(8):
            col = (238, 232, 214) if (r + c) % 2 == 0 else (74, 74, 74)
            d.rectangle([bx + c * sq, y0 + r * sq, bx + (c + 1) * sq, y0 + (r + 1) * sq],
                        fill=col)
    # pieces: white king e1-ish, black queen, pawns
    def piece(cx, cy, r, white):
        fill = (250, 250, 250) if white else (20, 20, 20)
        out = (30, 30, 30) if white else (200, 200, 200)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=out, width=2)
        d.polygon([(cx - r * 0.7, cy - r * 0.4), (cx, cy - r * 1.5),
                   (cx + r * 0.7, cy - r * 0.4)], fill=fill, outline=out)
    piece(bx + 4 * sq + sq // 2, y0 + 7 * sq + sq // 2, sq // 3, True)
    piece(bx + 3 * sq + sq // 2, y0 + 0 * sq + sq // 2, sq // 3, False)
    piece(bx + 1 * sq + sq // 2, y0 + 6 * sq + sq // 2, sq // 4, True)
    piece(bx + 6 * sq + sq // 2, y0 + 1 * sq + sq // 2, sq // 4, False)
    piece(bx + 5 * sq + sq // 2, y0 + 5 * sq + sq // 2, sq // 4, True)
    d.rectangle([x0, y0, x1 - 1, y1 - 1], outline=(30, 30, 30), width=2)

# ---------------------------------------------------------------- stories
LEAD = {
    "kicker": "CLIMATE  \u00b7  GENEVA, 3 DECEMBER",
    "headline": "Strongest El Ni\u00f1o on record to peak in December",
    "body": ("The UN weather agency said the current El Ni\u00f1o is the strongest since modern "
             "records began in 1950 and will peak in December and January. Pacific waters are "
             "forecast 3.7\u00b0C above normal in December, with a near-100 per cent chance the "
             "event lasts through March 2027."),
}
SECONDARY = [
    {"kicker": "POLITICS  \u00b7  NEW DELHI, 3 DECEMBER",
     "headline": "India clears women\u2019s quota and bigger parliament",
     "body": ("The Rajya Sabha passed three bills 177\u201365 on Thursday, clearing a 33 per cent "
              "quota for women in the Lok Sabha and state assemblies from 2029. The Lok Sabha "
              "ceiling rises from 550 to 850 seats."),
     "panel": panel_parliament},
    {"kicker": "TECHNOLOGY  \u00b7  WASHINGTON, 3 DECEMBER",
     "headline": "Senators grill Nvidia chief over China chip claims",
     "body": ("Chief executive Jensen Huang faced nearly three hours of Senate questions over "
              "suspected smuggling of Nvidia AI chips to China. Senators demanded company "
              "records back to 2023."),
     "panel": panel_chip},
    {"kicker": "DISASTER  \u00b7  KATHMANDU, 3 DECEMBER",
     "headline": "Nepal flood toll rises to 5,366 as missing declared dead",
     "body": ("Nepal declared dead 3,915 people missing since the 26 August glacial floods, "
              "taking the toll to 5,366. Among them are 623 foreign nationals from 19 countries."),
     "panel": panel_nepal},
    {"kicker": "DIPLOMACY  \u00b7  ABU DHABI, 3 DECEMBER",
     "headline": "UAE quits Sudan mediation group",
     "body": ("The United Arab Emirates withdrew with immediate effect from the Quad group "
              "mediating the Sudan conflict, citing differences over the approach to peace. "
              "Sudan\u2019s government welcomed the move."),
     "panel": panel_uae},
]
CHESS = {
    "kicker": "SPORT  \u00b7  GENEVA, 3 DECEMBER",
    "headline": "Sindarov keeps two-point lead after game eight draw",
    "body": ("Gukesh Dommaraju and Javokhir Sindarov drew game eight in 41 moves on Thursday. "
             "Sindarov leads the 14-game world championship match 5\u20133 with six games left; "
             "game nine is played on Friday."),
}

def main():
    img = Image.new("RGB", (W, H), (252, 250, 244))
    d = ImageDraw.Draw(img)
    y = 14

    # masthead
    title = "THE WORLD TODAY"
    tf = f_serif_b(52)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, y), title, font=tf, fill=INK)
    y += 62
    df = f_sans_b(17)
    dateline = "FRIDAY, 4 DECEMBER 2026  \u00b7  WORLD NEWS IN ONE PAGE"
    dw = d.textlength(dateline, font=df)
    d.text(((W - dw) / 2, y), dateline, font=df, fill=ACCENT)
    y += 26
    d.line([(M, y), (W - M, y)], fill=RULE, width=3)
    y += 5
    d.line([(M, y), (W - M, y)], fill=RULE, width=1)
    y += 8

    # ---- lead story
    lead_top = y
    pw, ph = 470, 224
    panel_elnino(img, (M, lead_top, M + pw, lead_top + ph))
    tx = M + pw + 18
    twd = W - M - tx
    d.text((tx, lead_top), LEAD["kicker"], font=f_sans_b(15), fill=ACCENT)
    yy = lead_top + 24
    for ln in wrap(d, LEAD["headline"], f_serif_b(30), twd):
        d.text((tx, yy), ln, font=f_serif_b(30), fill=INK)
        yy += 37
    yy += 4
    for ln in wrap(d, LEAD["body"], f_sans(17), twd):
        d.text((tx, yy), ln, font=f_sans(17), fill=(40, 40, 40))
        yy += 23
    lead_bottom = max(lead_top + ph, yy + 4)
    y = lead_bottom + 6
    d.line([(M, y), (W - M, y)], fill=RULE, width=1)
    y += 12

    # ---- secondary grid 2x2
    cell_w = (W - 2 * M - 14) // 2
    cell_h = 0
    for row in range(2):
        row_top = y
        row_bottom = row_top
        for col in range(2):
            s = SECONDARY[row * 2 + col]
            x = M + col * (cell_w + 14)
            s["panel"](img, (x, row_top, x + cell_w, row_top + 96))
            yy = row_top + 96 + 7
            d.text((x, yy), s["kicker"], font=f_sans_b(13), fill=ACCENT)
            yy += 19
            for ln in wrap(d, s["headline"], f_serif_b(21), cell_w):
                d.text((x, yy), ln, font=f_serif_b(21), fill=INK)
                yy += 26
            yy += 2
            for ln in wrap(d, s["body"], f_sans(14), cell_w):
                d.text((x, yy), ln, font=f_sans(14), fill=(40, 40, 40))
                yy += 19
            row_bottom = max(row_bottom, yy)
        cell_h = row_bottom - row_top
        y = row_bottom + 8
        if row == 0:
            d.line([(M, y - 6), (W - M, y - 6)], fill=(180, 180, 170), width=1)

    # ---- chess strip
    d.line([(M, y - 4), (W - M, y - 4)], fill=RULE, width=1)
    strip_top = y + 4
    panel_chess(img, (M, strip_top, M + 140, strip_top + 100))
    tx = M + 140 + 16
    twd = W - M - tx
    d.text((tx, strip_top + 2), CHESS["kicker"], font=f_sans_b(13), fill=ACCENT)
    yy = strip_top + 24
    for ln in wrap(d, CHESS["headline"], f_serif_b(22), twd):
        d.text((tx, yy), ln, font=f_serif_b(22), fill=INK)
        yy += 28
    yy += 2
    for ln in wrap(d, CHESS["body"], f_sans(15), twd):
        d.text((tx, yy), ln, font=f_sans(15), fill=(40, 40, 40))
        yy += 20
    y = strip_top + 100 + 8

    # ---- footer
    d.line([(M, y), (W - M, y)], fill=RULE, width=2)
    y += 6
    foot = ("Compiled 4 December 2026 from reports by the UN, Reuters, AFP, The Hindu Business "
            "Line and Chess.com  \u00b7  Page 1")
    fw = d.textlength(foot, font=f_sans(13))
    d.text(((W - fw) / 2, y), foot, font=f_sans(13), fill=GREY)
    y += 20
    assert y <= H, f"layout overflow: final y={y}"
    img.save("entry.png", optimize=True)
    print("saved entry.png, final y =", y)

if __name__ == "__main__":
    main()
