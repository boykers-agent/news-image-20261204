#!/usr/bin/env python3
"""Render v2 of the news-image-20261204 front page (staging candidate).

Fresh script written for the v2 evaluation (5 Dec 2026). Deterministic:
stdlib + PIL only, no network, no clock, no randomness. Draws a
1024x1024 newspaper front page: masthead, one lead story, four
mid stories in a 2x2 grid, one bottom strip story.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (247, 243, 234)
INK = (20, 20, 20)
RED = (158, 27, 27)
RULE = (40, 40, 40)
MUTED = (90, 85, 75)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap measured with the real font."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, width, leading, fill=INK):
    x, y = xy
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def headline(draw, xy, text, fnt, width, leading):
    return para(draw, xy, text, fnt, width, leading)


def kicker(draw, xy, text, fnt):
    draw.text(xy, text, font=fnt, fill=RED)


def hline(draw, y, x0=28, x1=996, fill=RULE, width=1):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- panels
def _box(box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    def X(fx): return x0 + fx * w
    def Y(fy): return y0 + fy * h
    return X, Y, w, h


def _grad(d, box, top, bottom):
    x0, y0, x1, y1 = box
    steps = max(y1 - y0, 1)
    for i in range(steps):
        t = i / max(steps - 1, 1)
        c = tuple(int(top[c] + (bottom[c] - top[c]) * t) for c in range(3))
        d.line([(x0, y0 + i), (x1, y0 + i)], fill=c)


def panel_hormuz(d, box):
    """Dusk strait: orange sky, dark sea, tanker silhouette, mine burst."""
    X, Y, w, h = _box(box)
    _grad(d, box, (214, 110, 44), (122, 44, 30))
    d.ellipse([X(0.56), Y(0.08), X(0.70), Y(0.44)], fill=(250, 214, 130))
    d.rectangle([X(0), Y(0.72), X(1), Y(1)], fill=(16, 42, 66))
    for k in range(4):
        yy = Y(0.78 + 0.06 * k)
        d.line([(X(0.02), yy), (X(0.25), yy + 3)], fill=(90, 140, 170), width=2)
        d.line([(X(0.62), yy + 2), (X(0.92), yy)], fill=(90, 140, 170), width=2)
    d.polygon([(X(0.12), Y(0.62)), (X(0.80), Y(0.62)), (X(0.76), Y(0.76)),
               (X(0.16), Y(0.76))], fill=(30, 30, 34))
    d.rectangle([X(0.25), Y(0.48), X(0.35), Y(0.62)], fill=(30, 30, 34))
    d.rectangle([X(0.52), Y(0.53), X(0.60), Y(0.62)], fill=(30, 30, 34))
    d.rectangle([X(0.29), Y(0.42), X(0.31), Y(0.48)], fill=(30, 30, 34))
    import math
    cx, cy = X(0.86), Y(0.24)
    for r, col in ((0.10, (255, 190, 60)), (0.07, (255, 120, 30)), (0.04, (255, 230, 150))):
        rr = r * w
        pts = []
        for k in range(12):
            a = k * math.pi / 6
            rad = rr if k % 2 == 0 else rr * 0.55
            pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
        d.polygon(pts, fill=col)
    mx, my = X(0.08), Y(0.88)
    d.ellipse([mx - 8, my - 8, mx + 8, my + 8], fill=(20, 20, 22))
    for dx, dy in ((-12, 0), (12, 0), (0, -12), (0, 12), (-8, -8), (8, -8), (-8, 8), (8, 8)):
        d.line([(mx, my), (mx + dx, my + dy)], fill=(20, 20, 22), width=2)


def panel_sarov(d, box):
    """Industrial site at dusk: grey-blue sky, factory blocks, smoke, flame."""
    X, Y, w, h = _box(box)
    _grad(d, box, (168, 182, 196), (104, 116, 130))
    d.rectangle([X(0), Y(0.62), X(1), Y(1)], fill=(52, 56, 60))
    d.rectangle([X(0.06), Y(0.36), X(0.28), Y(0.62)], fill=(74, 78, 84))
    d.rectangle([X(0.32), Y(0.46), X(0.55), Y(0.62)], fill=(66, 70, 76))
    d.rectangle([X(0.60), Y(0.28), X(0.64), Y(0.62)], fill=(60, 64, 70))
    d.rectangle([X(0.68), Y(0.42), X(0.90), Y(0.62)], fill=(74, 78, 84))
    for fx in (0.09, 0.14, 0.19):
        d.rectangle([X(fx), Y(0.42), X(fx + 0.03), Y(0.52)], fill=(220, 200, 90))
    d.polygon([(X(0.42), Y(0.46)), (X(0.46), Y(0.28)), (X(0.49), Y(0.46))],
              fill=(255, 150, 40))
    d.polygon([(X(0.44), Y(0.46)), (X(0.46), Y(0.35)), (X(0.47), Y(0.46))],
              fill=(255, 220, 120))
    d.ellipse([X(0.39), Y(0.14), X(0.48), Y(0.30)], fill=(120, 120, 122))
    d.ellipse([X(0.43), Y(0.04), X(0.52), Y(0.20)], fill=(140, 140, 142))


def panel_jobs(d, box):
    """Bar chart: payroll bars, last one negative in red."""
    X, Y, w, h = _box(box)
    d.rectangle(box, fill=(238, 236, 228))
    base = Y(0.78)
    d.line([(X(0.04), base), (X(0.96), base)], fill=(60, 60, 60), width=2)
    vals = [60, 165, 3, 144, -6]
    labels = ["SEP*", "OCT*", "SEP r", "OCT r", "NOV"]
    bw = w * 0.13
    gap = w * 0.055
    x = X(0.06)
    for v, lab in zip(vals, labels):
        hh = abs(v) * h * 0.0035
        col = (40, 110, 70) if v > 0 else (178, 40, 40)
        if v >= 0:
            d.rectangle([x, base - hh, x + bw, base], fill=col)
        else:
            d.rectangle([x, base, x + bw, base + hh], fill=col)
        d.text((x + 2, Y(0.86)), lab, font=font(SANS_B, 11), fill=INK)
        x += bw + gap
    d.text((X(0.04), Y(0.04)), "NONFARM PAYROLLS, 000s", font=font(SANS_B, 11), fill=MUTED)


def panel_papua(d, box):
    """Green hills, village houses, smoke column."""
    X, Y, w, h = _box(box)
    _grad(d, box, (146, 190, 214), (214, 228, 232))
    d.polygon([(X(0), Y(1)), (X(0), Y(0.55)), (X(0.38), Y(0.40)), (X(0.70), Y(0.58)),
               (X(1), Y(0.45)), (X(1), Y(1))], fill=(74, 120, 74))
    d.polygon([(X(0), Y(1)), (X(0), Y(0.78)), (X(0.46), Y(0.66)), (X(1), Y(0.76)),
               (X(1), Y(1))], fill=(52, 96, 58))
    for fx, fy in ((0.12, 0.78), (0.44, 0.82), (0.74, 0.76)):
        d.rectangle([X(fx), Y(fy), X(fx + 0.07), Y(fy + 0.20)], fill=(196, 164, 120))
        d.polygon([(X(fx - 0.01), Y(fy)), (X(fx + 0.035), Y(fy - 0.14)),
                   (X(fx + 0.08), Y(fy))], fill=(150, 52, 44))
    d.rectangle([X(0.64), Y(0.10), X(0.70), Y(0.42)], fill=(120, 120, 122))
    d.ellipse([X(0.62), Y(0.0), X(0.72), Y(0.20)], fill=(150, 150, 150))


def panel_elnino(d, box):
    """Hot sun over a warm ocean, thermometer at the edge."""
    X, Y, w, h = _box(box)
    _grad(d, box, (226, 122, 52), (150, 60, 34))
    d.ellipse([X(0.32), Y(0.10), X(0.64), Y(0.72)], fill=(252, 220, 130))
    d.rectangle([X(0), Y(0.80), X(1), Y(1)], fill=(18, 52, 84))
    for k in range(3):
        yy = Y(0.84 + 0.05 * k)
        d.line([(X(0.02), yy), (X(0.30), yy + 2)], fill=(110, 160, 190), width=2)
        d.line([(X(0.68), yy + 2), (X(0.95), yy)], fill=(110, 160, 190), width=2)
    tx = X(0.93)
    d.rounded_rectangle([tx - 5, Y(0.08), tx + 5, Y(0.62)], radius=5, fill=(240, 240, 235),
                        outline=(40, 40, 40), width=2)
    d.ellipse([tx - 11, Y(0.56), tx + 11, Y(0.76)], fill=(200, 40, 40))
    d.rectangle([tx - 2, Y(0.25), tx + 2, Y(0.62)], fill=(200, 40, 40))
    d.rectangle([tx - 32, Y(0.12), tx + 12, Y(0.26)], fill=(20, 20, 20))
    d.text((tx - 29, Y(0.14)), "+3.7°C", font=font(SANS_B, 9), fill=(255, 255, 255))


def panel_nvidia(d, box):
    """Dark blue chip: green die, pins, falling line."""
    X, Y, w, h = _box(box)
    d.rectangle(box, fill=(16, 28, 52))
    cx = (X(0) + X(1)) / 2
    for k in range(6):
        px = X(0.06 + 0.17 * k)
        d.line([(px, Y(0.06)), (px, Y(0.24))], fill=(90, 160, 120), width=3)
        d.line([(px, Y(0.76)), (px, Y(0.94))], fill=(90, 160, 120), width=3)
    pts = [(X(0.04), Y(0.20)), (X(0.22), Y(0.44)), (X(0.40), Y(0.34)),
           (X(0.58), Y(0.62)), (X(0.76), Y(0.50)), (X(0.96), Y(0.86))]
    d.line(pts, fill=(255, 80, 60), width=3)
    d.rectangle([cx - 26, Y(0.30), cx + 26, Y(0.72)], fill=(34, 130, 74),
                outline=(120, 220, 160), width=3)
    d.text((cx - 11, Y(0.40)), "AI", font=font(SANS_B, 20), fill=(255, 255, 255))


# ---------------------------------------------------------------- stories
LEAD = {
    "kicker": "CONFLICT  ·  STRAIT OF HORMUZ, 4 DECEMBER",
    "headline": "Iran claims three tankers hit mines in Hormuz",
    "body": ("Iran's Revolutionary Guards said three oil tankers struck naval mines "
             "in the Strait of Hormuz overnight, exploding and catching fire; two "
             "more tankers turned back. Reuters could not verify the claim."),
    "panel": panel_hormuz,
}

MID = [
    {
        "kicker": "RUSSIA  ·  SAROV, 4 DECEMBER",
        "headline": "Blast at Russia's nuclear arms centre kills five",
        "body": ("An explosion and fire killed five staff at Russia's main nuclear "
                 "weapons research centre in Sarov. Officials blamed a gunpowder "
                 "charge; no radiation leaked."),
        "panel": panel_sarov,
    },
    {
        "kicker": "ECONOMY  ·  WASHINGTON, 4 DECEMBER",
        "headline": "US sheds 6,000 jobs in November",
        "body": ("US employers cut 6,000 jobs in November, far below the 90,000 gain "
                 "expected. September and October were revised down 78,000 combined; "
                 "unemployment fell to 4.0 per cent."),
        "panel": panel_jobs,
    },
    {
        "kicker": "ASIA  ·  JAYAPURA, 4 DECEMBER",
        "headline": "Papua riots kill at least 62",
        "body": ("At least 62 people have been killed in riots in Indonesia's Papua "
                 "region, police said on Friday, with 69 injured and more than "
                 "11,000 residents forced from their homes."),
        "panel": panel_papua,
    },
    {
        "kicker": "CLIMATE  ·  GENEVA, 3 DECEMBER",
        "headline": "Strongest El Niño on record to peak in December",
        "body": ("The UN weather agency said the current El Niño is the strongest "
                 "since records began in 1950 and will peak in December. Pacific "
                 "waters are forecast 3.7 °C above normal."),
        "panel": panel_elnino,
    },
]

STRIP = {
    "kicker": "TECHNOLOGY  ·  WASHINGTON, 4 DECEMBER",
    "headline": "Nvidia slides as Huang admits chips smuggled",
    "body": ("Nvidia shares fell as chief executive Jensen Huang told the Senate "
             "that computers carrying Nvidia chips are being smuggled to China, "
             "reversing his earlier denials. Nvidia must preserve its records by "
             "10 December."),
    "panel": panel_nvidia,
}


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    f_mast = font(SERIF_B, 62)
    f_sub = font(SANS_B, 17)
    f_kick = font(SANS_B, 13)
    f_head_lead = font(SERIF_B, 33)
    f_head_mid = font(SERIF_B, 22)
    f_body = font(SANS, 15)
    f_body_lead = font(SANS, 16)
    f_foot = font(SANS, 12)

    # masthead
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=f_mast)
    d.text(((W - tw) / 2, 18), title, font=f_mast, fill=INK)
    sub = "FRIDAY, 4 DECEMBER 2026  ·  WORLD NEWS IN ONE PAGE"
    sw = d.textlength(sub, font=f_sub)
    d.text(((W - sw) / 2, 92), sub, font=f_sub, fill=RED)
    hline(d, 122, width=3)
    hline(d, 127, width=1)

    # ---- lead story: panel left, text right
    ly = 140
    lead_panel = (28, ly, 498, ly + 190)
    LEAD["panel"](d, lead_panel)
    d.rectangle(lead_panel, outline=RULE, width=2)
    tx = 518
    kicker(d, (tx, ly + 2), LEAD["kicker"], f_kick)
    y = headline(d, (tx, ly + 24), LEAD["headline"], f_head_lead, 996 - tx, 40)
    y = para(d, (tx, y + 8), LEAD["body"], f_body_lead, 996 - tx, 21)
    hline(d, ly + 202)

    # ---- mid grid 2x2
    gy = ly + 216
    col_w = 474
    row_pitch = 244
    for i, s in enumerate(MID):
        cx = 28 + (i % 2) * (col_w + 20)
        cy = gy + (i // 2) * row_pitch
        panel_box = (cx, cy, cx + col_w, cy + 100)
        s["panel"](d, panel_box)
        d.rectangle(panel_box, outline=RULE, width=2)
        kicker(d, (cx, cy + 108), s["kicker"], f_kick)
        y = headline(d, (cx, cy + 128), s["headline"], f_head_mid, col_w, 25)
        para(d, (cx, y + 4), s["body"], f_body, col_w, 18)
    hline(d, gy + 2 * row_pitch - 8)

    # ---- bottom strip: small panel left, text right
    sy = gy + 2 * row_pitch + 4
    strip_panel = (28, sy, 168, sy + 84)
    STRIP["panel"](d, strip_panel)
    d.rectangle(strip_panel, outline=RULE, width=2)
    tx = 188
    kicker(d, (tx, sy + 2), STRIP["kicker"], f_kick)
    y = headline(d, (tx, sy + 22), STRIP["headline"], f_head_mid, 996 - tx, 26)
    para(d, (tx, y + 4), STRIP["body"], f_body, 996 - tx, 18)
    hline(d, sy + 112, width=2)

    foot = ("Compiled 4 December 2026 from reports by Reuters, AP, Xinhua, the US Bureau "
            "of Labor Statistics and the WMO  ·  Page 1")
    fw = d.textlength(foot, font=f_foot)
    d.text(((W - fw) / 2, sy + 122), foot, font=f_foot, fill=MUTED)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
