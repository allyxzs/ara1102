#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).

Mirrors the real UI: petrol-blue night notebook with spiral margin and ruled
lines, timeline of nights as mint/amber bars, crescent moon, KPI cards.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
MINT = (52, 211, 153)
TEAL = (94, 234, 212)
AMBER = (251, 191, 36)
HOURS = [5.67, 6.08, 6.42, 6.75, 6.92, 7.17, 7.33, 7.5, 7.58, 7.75, 7.92, 8.0, 8.17, 8.33]


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    path = f"/usr/share/fonts/truetype/dejavu/{name}"
    return ImageFont.truetype(path, size) if os.path.exists(path) else ImageFont.load_default()


def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (4, 34, 43))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):  # petrol gradient
        d.line([(0, y), (W, y)], fill=(4 + int(6 * y / H), 34 + int(22 * y / H), 43 + int(20 * y / H)))
    d.ellipse([-200, -240, 440, 300], fill=MINT + (42,))
    d.ellipse([840, 440, 1380, 920], fill=TEAL + (34,))
    # top bar pills
    d.rounded_rectangle([48, 36, 580, 92], 28, fill=(255, 255, 255, 18), outline=TEAL + (90,))
    d.text((72, 50), "ARA 1102 · Healthy Sleep Diary", font=font(25, True), fill=(230, 255, 246))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 36, x + 60, 92], 28, fill=MINT if i == 0 else (255, 255, 255, 20))
        d.text((x + 16, 52), lab, font=font(20, True), fill=(4, 34, 43) if i == 0 else (204, 251, 241))
    d.text((52, 116), "Timeline of nights", font=font(30, True), fill=(230, 255, 246))
    # notebook panel
    x0, y0, x1, y1 = 48, 172, 760, 692
    d.rounded_rectangle([x0, y0, x1, y1], 30, fill=(6, 48, 61, 210), outline=TEAL + (80,), width=2)
    for yy in range(y0 + 34, y1 - 10, 34):  # ruled lines
        d.line([(x0 + 58, yy), (x1 - 18, yy)], fill=TEAL + (26,), width=1)
    d.line([(x0 + 46, y0 + 8), (x0 + 46, y1 - 8)], fill=AMBER + (110,), width=2)  # margin
    for yy in range(y0 + 30, y1 - 20, 44):  # spiral holes
        d.ellipse([x0 + 14, yy, x0 + 30, yy + 16], fill=(4, 34, 43), outline=TEAL + (140,), width=2)
    # crescent moon drifting with t
    mx, my = 640 + int(26 * t), 216
    d.ellipse([mx - 34, my - 34, mx + 34, my + 34], fill=TEAL)
    d.ellipse([mx - 12, my - 40, mx + 48, my + 26], fill=(6, 48, 61))
    for i, (sx, sy) in enumerate([(150, 230), (300, 205), (470, 245), (560, 200)]):
        r = 3 + int(2 * abs(math.sin(t * 6 + i)))
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(230, 255, 246, 200))
    # timeline bars (grow with t), amber below 8 h goal, mint at/above
    base, top = 620, 300
    goal_y = base - 8.0 / 9.5 * (base - top)
    slot = (x1 - 96 - (x0 + 78)) / len(HOURS)
    for i, h in enumerate(HOURS):
        cx = x0 + 78 + slot * i + slot / 2
        grow = min(1.0, max(0.12, t * 1.6 - i * 0.045)) if t else 1.0
        bh = h / 9.5 * (base - top) * grow
        col = AMBER if h < 8 else MINT
        d.rounded_rectangle([cx - 13, base - bh, cx + 13, base], 7, fill=col + (235,))
        d.text((cx - 12, base + 10), f"{3 + i:02d}", font=font(15), fill=(153, 216, 207))
    for xx in range(x0 + 70, x1 - 30, 18):  # dashed goal line
        d.line([(xx, goal_y), (xx + 10, goal_y)], fill=TEAL, width=2)
    d.text((x1 - 168, goal_y - 28), "goal 8 h", font=font(18, True), fill=TEAL)
    d.line([(x0 + 66, base), (x1 - 24, base)], fill=(21, 94, 107), width=3)
    # KPI cards
    cards = [("AVG DURATION", "7.26 h"), ("REGULARITY", "77 / 100"),
             ("TREND", "+76 min"), ("BELOW GOAL", "11 / 14")]
    for i, (lab, val) in enumerate(cards):
        y = 172 + i * 132
        d.rounded_rectangle([792, y, 1152, y + 112], 28, fill=(255, 255, 255, 18), outline=TEAL + (60,))
        d.text((822, y + 18), lab, font=font(19, True), fill=TEAL)
        d.text((822, y + 48), val, font=font(38, True), fill=(255, 255, 255))
    return img


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(1.0).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")


if __name__ == "__main__":
    main()
