#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page (1024x1024 JPEG).

All artwork is drawn with Pillow primitives; all headlines are real stories
first reported on Saturday 5 December 2026, cross-checked against Reuters,
AP, BBC and The Guardian (see SOURCES.md).

Layout budget (1024 tall): masthead 0-180, lead 190-372, lead graphic
380-532, story row 1 544-748, story row 2 760-964, bottom strip 972-1024.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (18, 18, 18)
RED = (178, 34, 34)
NAVY = (23, 42, 74)
GREY = (90, 88, 82)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, color=INK):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def kicker(draw, x, y, text, color=RED):
    f = font(SANS_B, 19)
    draw.text((x, y), text, font=f, fill=color)
    return y + 26


def rule(draw, x0, y, x1, width=2, color=INK):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def chip(draw, cx, cy, s):
    draw.rectangle([cx - s, cy - s, cx + s, cy + s], fill=(30, 32, 38),
                   outline=(212, 175, 55), width=4)
    for i in range(-2, 3):
        off = i * s // 2
        draw.line([(cx + off, cy - s - 18), (cx + off, cy - s)], fill=(212, 175, 55), width=6)
        draw.line([(cx + off, cy + s), (cx + off, cy + s + 18)], fill=(212, 175, 55), width=6)
        draw.line([(cx - s - 20, cy + off), (cx - s, cy + off)], fill=(212, 175, 55), width=6)
        draw.line([(cx + s, cy + off), (cx + s + 20, cy + off)], fill=(212, 175, 55), width=6)
    inner = s * 3 // 5
    draw.rectangle([cx - inner, cy - inner, cx + inner, cy + inner],
                   fill=(58, 110, 165), outline=(160, 210, 235), width=3)
    draw.text((cx, cy), "AI", font=font(SANS_B, 40), fill=(255, 255, 255), anchor="mm")


def chart_fall(draw, x0, y0, x1, y1):
    pts = []
    n = 7
    for i in range(n):
        px = x0 + (x1 - x0) * i / (n - 1)
        py = y0 + (y1 - y0) * (i / (n - 1)) ** 1.4 + (5 if i % 2 else -5)
        pts.append((px, py))
    draw.line(pts, fill=(220, 60, 50), width=6, joint="curve")
    draw.polygon([(pts[-1][0], pts[-1][1]), (pts[-1][0] - 15, pts[-1][1] - 4),
                  (pts[-1][0] - 4, pts[-1][1] + 15)], fill=(220, 60, 50))


def jet(draw, cx, cy, scale):
    body = [(cx - 70 * scale, cy), (cx - 20 * scale, cy - 10 * scale),
            (cx + 55 * scale, cy - 4 * scale), (cx + 78 * scale, cy),
            (cx + 55 * scale, cy + 4 * scale), (cx - 20 * scale, cy + 10 * scale)]
    draw.polygon(body, fill=(40, 44, 52))
    draw.polygon([(cx - 30 * scale, cy - 8 * scale), (cx + 5 * scale, cy - 30 * scale),
                  (cx + 18 * scale, cy - 8 * scale)], fill=(40, 44, 52))
    draw.polygon([(cx - 30 * scale, cy + 8 * scale), (cx + 5 * scale, cy + 30 * scale),
                  (cx + 18 * scale, cy + 8 * scale)], fill=(40, 44, 52))
    draw.polygon([(cx - 68 * scale, cy - 4 * scale), (cx - 48 * scale, cy - 22 * scale),
                  (cx - 38 * scale, cy - 4 * scale)], fill=(40, 44, 52))
    draw.ellipse([cx + 30 * scale, cy - 5 * scale, cx + 58 * scale, cy + 5 * scale],
                 fill=(150, 200, 230))


def burst(draw, cx, cy, r, color):
    pts = []
    for i in range(24):
        ang = math.pi * i / 12
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=color)
    draw.ellipse([cx - r * 0.28, cy - r * 0.28, cx + r * 0.28, cy + r * 0.28],
                 fill=(255, 220, 120))


def story_block(draw, x, y, w, kick, head, deck, head_size=25):
    y = kicker(draw, x, y, kick)
    y = para(draw, x, y, head, font(SERIF_B, head_size), w, head_size + 7)
    y = para(draw, x, y + 2, deck, font(SERIF, 19), w, 24)
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 44

    # ---- Masthead (0-180) ----
    d.text((W // 2, 22), "WORLD NEWS", font=font(SERIF_B, 88), fill=INK, anchor="ma")
    rule(d, M, 122, W - M, 4)
    d.text((M, 132), "SATURDAY 5 DECEMBER 2026", font=font(SANS_B, 25), fill=RED)
    d.text((W - M, 134), "ONE DAY  •  ONE PAGE  •  THE WORLD IN BRIEF",
           font=font(SANS_B, 18), fill=GREY, anchor="ra")
    rule(d, M, 170, W - M, 2)

    # ---- Lead story (190-372) ----
    y = 182
    y = kicker(d, M, y, "UNITED STATES  —  TECHNOLOGY & DEFENCE")
    y = para(d, M, y, "TRUMP BACKS NVIDIA CHIEF AFTER SENATE GRILLING",
             font(SERIF_B, 50), W - 2 * M, 58)
    y = para(d, M, y + 2,
             "President defends Jensen Huang and pitches a $1.5 trillion defence "
             "budget at the Reagan forum, as AI-chip shares slide.",
             font(SERIF, 24), W - 2 * M, 30, color=(50, 48, 44))

    # ---- Lead graphic (394-534) ----
    gy0, gy1 = 394, 534
    d.rectangle([M, gy0, W - M, gy1], fill=NAVY)
    d.rectangle([M, gy0, W - M, gy1], outline=INK, width=3)
    chip(d, 268, 464, 52)
    d.text((440, 404), "NVIDIA SHARES FALL", font=font(SANS_B, 21),
           fill=(255, 255, 255))
    chart_fall(d, 450, 428, 920, 500)
    d.text((430, gy1 - 24), "Trump at the Reagan Defense Forum, California.",
           font=font(SANS, 17), fill=(190, 200, 220))

    # ---- Row 1: Hormuz + Sarov (544-748) ----
    rule(d, M, 544, W - M, 2)
    col_w = (W - 2 * M - 28) // 2
    x2 = M + col_w + 28
    y = 556
    y1 = story_block(d, M, y, col_w, "MIDDLE EAST",
                     "F-16 DOWN OVER STRAIT OF HORMUZ; PILOT RESCUED",
                     "US jet crashes in the Gulf; a drone boat pulls the pilot from the sea.")
    y2 = story_block(d, x2, y, col_w, "RUSSIA",
                     "BLAST AT SAROV NUCLEAR CENTRE KILLS FIVE",
                     "Explosion at Russia's main nuclear arms site; officials say no radiation leaked.")
    gy = 698
    d.rectangle([M, gy, M + col_w, gy + 50], fill=(158, 196, 222))
    d.rectangle([M, gy, M + col_w, gy + 50], outline=INK, width=2)
    jet(d, M + col_w // 2 - 10, gy + 20, 0.42)
    for x in range(M + 8, M + col_w - 8, 40):
        d.arc([x, gy + 36, x + 40, gy + 54], 180, 360, fill=(23, 42, 74), width=3)
    d.rectangle([x2, gy, x2 + col_w, gy + 50], fill=(32, 30, 28))
    d.rectangle([x2, gy, x2 + col_w, gy + 50], outline=INK, width=2)
    burst(d, x2 + col_w // 2, gy + 25, 20, (240, 120, 30))
    d.text((x2 + 10, gy + 5), "NO RADIATION LEAK", font=font(SANS_B, 15),
           fill=(255, 220, 120))

    # ---- Row 2: Gaza + Papua (760-964) ----
    rule(d, M, 760, W - M, 2)
    y = 772
    y1 = story_block(d, M, y, col_w, "GAZA",
                     "GAZA FORCE 'COULD ENTER WITHIN A MONTH'",
                     "Plan for 500 international troops as winter floods swamp tents.")
    y2 = story_block(d, x2, y, col_w, "INDONESIA",
                     "PAPUA RIOTS LEAVE AT LEAST 62 DEAD",
                     "Thousands flee homes after two days of unrest in the Papua region.")
    gy = 916
    # Gaza strip: tents + rain
    d.rectangle([M, gy, M + col_w, gy + 48], fill=(196, 190, 172))
    d.rectangle([M, gy, M + col_w, gy + 48], outline=INK, width=2)
    for i, tx in enumerate([M + 30, M + 150, M + 270, M + 370]):
        d.polygon([(tx, gy + 44), (tx + 42, gy + 10), (tx + 84, gy + 44)],
                  fill=(120, 110, 88) if i % 2 else (90, 84, 66))
    for rx in range(M + 14, M + col_w - 6, 34):
        d.line([(rx, gy + 3), (rx - 6, gy + 15)], fill=(90, 110, 140), width=2)
    # Papua strip: smoke over rooftops
    d.rectangle([x2, gy, x2 + col_w, gy + 48], fill=(58, 74, 52))
    d.rectangle([x2, gy, x2 + col_w, gy + 48], outline=INK, width=2)
    for bx in [x2 + 20, x2 + 130, x2 + 240, x2 + 340]:
        d.rectangle([bx, gy + 30, bx + 80, gy + 48], fill=(40, 38, 34))
    for sx, sr in [(x2 + 70, 10), (x2 + 190, 13), (x2 + 310, 9)]:
        d.ellipse([sx - sr, gy + 3, sx + sr, gy + 3 + 2 * sr], fill=(200, 200, 200))
    d.ellipse([x2 + col_w - 56, gy + 6, x2 + col_w - 30, gy + 30], fill=(240, 120, 30))

    # ---- Bottom strip (972-1024) ----
    rule(d, M, 976, W - M, 2)
    d.text((M, 984), "FORT HOOD: Court clears first US military firing-squad "
                     "execution since WWII — set for Saturday.",
           font=font(SANS_B, 17), fill=INK)
    d.text((M, 1006), "ALSO: Bolton jailed six months  •  US jobs fall 6,000  •  "
                      "Sources: Reuters, AP, BBC, Guardian",
           font=font(SANS, 15), fill=GREY)

    img.save("/home/hatch/workspace/makefun/news-image-1205/entry/entry.png",
             "JPEG", quality=88)
    print("saved")


if __name__ == "__main__":
    main()
