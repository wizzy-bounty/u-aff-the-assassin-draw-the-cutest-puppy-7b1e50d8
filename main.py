#!/usr/bin/env python3
"""Draw the Cutest Puppy — one 1024x1024 PNG, drawn entirely with code.

A golden puppy fills the frame: huge round eyes, floppy ears, one paw
raised beside its cheek with pink toe-beans, tongue tip out, a heart
patch on its forehead and a small butterfly by one ear. Stdlib only.
"""
import os
import struct
import zlib

S = 2                      # supersampling factor for smooth edges
W = H = 1024 * S
buf = bytearray(W * H * 3)


def blend(x, y, color, alpha=1.0):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        if alpha >= 1.0:
            buf[i], buf[i + 1], buf[i + 2] = color
        elif alpha > 0.0:
            buf[i] = int(buf[i] * (1 - alpha) + color[0] * alpha)
            buf[i + 1] = int(buf[i + 1] * (1 - alpha) + color[1] * alpha)
            buf[i + 2] = int(buf[i + 2] * (1 - alpha) + color[2] * alpha)


def ellipse(cx, cy, rx, ry, color, alpha=1.0):
    cx, cy, rx, ry = cx * S, cy * S, rx * S, ry * S
    x0, x1 = int(cx - rx), int(cx + rx)
    y0, y1 = int(cy - ry), int(cy + ry)
    for y in range(max(0, y0), min(H, y1 + 1)):
        dy = (y - cy) / ry
        span = rx * (1 - dy * dy) ** 0.5 if abs(dy) < 1 else 0
        for x in range(max(0, int(cx - span)), min(W, int(cx + span) + 1)):
            blend(x, y, color, alpha)


def circle(cx, cy, r, color, alpha=1.0):
    ellipse(cx, cy, r, r, color, alpha)


def ring(cx, cy, rx, ry, thick, color, a0=0.0, a1=6.2832, alpha=1.0):
    import math
    cx, cy, rx, ry, thick = cx * S, cy * S, rx * S, ry * S, thick * S
    x0, x1 = int(cx - rx - thick), int(cx + rx + thick)
    y0, y1 = int(cy - ry - thick), int(cy + ry + thick)
    for y in range(max(0, y0), min(H, y1 + 1)):
        for x in range(max(0, x0), min(W, x1 + 1)):
            dx, dy = (x - cx) / rx, (y - cy) / ry
            d = (dx * dx + dy * dy) ** 0.5
            ang = math.atan2(dy, dx) % 6.2832
            if abs(d - 1.0) * min(rx, ry) <= thick and a0 <= ang <= a1:
                blend(x, y, color, alpha)


def polygon(points, color, alpha=1.0):
    pts = [(x * S, y * S) for x, y in points]
    ys = [p[1] for p in pts]
    for y in range(max(0, int(min(ys))), min(H, int(max(ys)) + 1)):
        xs = []
        for i in range(len(pts)):
            x1, y1 = pts[i]
            x2, y2 = pts[(i + 1) % len(pts)]
            if (y1 <= y < y2) or (y2 <= y < y1):
                xs.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            for x in range(max(0, int(xs[i])), min(W, int(xs[i + 1]) + 1)):
                blend(x, y, color, alpha)


def heart(cx, cy, size, color, alpha=1.0):
    circle(cx - size * 0.42, cy - size * 0.25, size * 0.42, color, alpha)
    circle(cx + size * 0.42, cy - size * 0.25, size * 0.42, color, alpha)
    polygon([(cx - size * 0.82, cy - size * 0.05), (cx + size * 0.82, cy - size * 0.05),
             (cx, cy + size * 0.95)], color, alpha)


def sparkle(cx, cy, r, color, alpha=0.9):
    polygon([(cx, cy - r), (cx + r * 0.22, cy - r * 0.22), (cx + r, cy),
             (cx + r * 0.22, cy + r * 0.22), (cx, cy + r),
             (cx - r * 0.22, cy + r * 0.22), (cx - r, cy),
             (cx - r * 0.22, cy - r * 0.22)], color, alpha)


def background():
    top, mid, bot = (255, 238, 214), (255, 224, 196), (252, 205, 178)
    for y in range(H):
        t = y / H
        if t < 0.55:
            c = tuple(int(top[i] + (mid[i] - top[i]) * t / 0.55) for i in range(3))
        else:
            c = tuple(int(mid[i] + (bot[i] - mid[i]) * (t - 0.55) / 0.45) for i in range(3))
        row = bytes(c) * W
        buf[y * W * 3:(y + 1) * W * 3] = row
    ellipse(512, 500, 430, 400, (255, 246, 226), 0.55)      # soft glow
    ellipse(512, 500, 340, 315, (255, 250, 236), 0.5)
    for cx, cy, r in [(120, 150, 16), (900, 120, 13), (850, 300, 10),
                      (150, 330, 11), (950, 520, 12), (80, 560, 10)]:
        circle(cx, cy, r, (255, 255, 255), 0.35)            # bokeh dots
    heart(150, 230, 26, (244, 160, 170), 0.55)
    heart(885, 215, 20, (244, 160, 170), 0.5)
    heart(905, 640, 16, (244, 160, 170), 0.45)
    sparkle(215, 120, 22, (255, 205, 90), 0.8)
    sparkle(800, 95, 18, (255, 205, 90), 0.75)
    sparkle(120, 470, 16, (255, 205, 90), 0.7)
    ellipse(512, 1010, 560, 130, (250, 190, 160), 0.8)      # blanket band
    ellipse(512, 990, 560, 120, (252, 202, 176), 0.8)


def puppy():
    fur = (246, 196, 128)
    fur_dark = (214, 150, 84)
    cream = (255, 238, 210)
    inner = (240, 168, 160)
    # body hint + chest fluff
    ellipse(512, 980, 300, 190, fur)
    ellipse(512, 930, 190, 130, cream)
    # floppy ears (behind head)
    ellipse(215, 500, 105, 235, fur_dark)
    ellipse(809, 500, 105, 235, fur_dark)
    ellipse(228, 510, 62, 175, inner, 0.85)
    ellipse(796, 510, 62, 175, inner, 0.85)
    ellipse(200, 700, 70, 60, fur_dark)
    ellipse(824, 700, 70, 60, fur_dark)
    # head
    ellipse(512, 520, 335, 305, fur)
    ellipse(512, 470, 300, 260, (250, 208, 148), 0.55)
    # cheek fluff tufts
    for tx, ty, tr in [(196, 620, 42), (210, 680, 36), (828, 620, 42), (814, 680, 36)]:
        circle(tx, ty, tr, fur)
    # soft fur shading strokes on the ears (kept inside the ear shapes)
    ring(200, 520, 70, 190, 5, (190, 124, 66), 2.8, 4.2, 0.45)
    ring(830, 520, 62, 190, 5, (190, 124, 66), 5.4, 6.2832, 0.45)
    ring(830, 520, 62, 190, 5, (190, 124, 66), 0.0, 0.9, 0.45)
    # head tuft
    ellipse(470, 215, 55, 42, fur)
    ellipse(530, 205, 48, 38, fur)
    ellipse(500, 225, 60, 34, fur)
    # heart patch on forehead
    heart(512, 320, 46, fur_dark, 0.9)
    # blush
    ellipse(300, 640, 62, 38, (246, 150, 150), 0.55)
    ellipse(724, 640, 62, 38, (246, 150, 150), 0.55)
    # muzzle
    ellipse(512, 655, 185, 125, cream)
    ellipse(512, 640, 150, 100, (255, 246, 224), 0.7)
    # eyes — huge and round
    for ex in (388, 636):
        circle(ex, 505, 66, (62, 38, 28))
        circle(ex, 505, 56, (84, 52, 36))
        circle(ex, 520, 40, (52, 32, 24))
        circle(ex - 18, 482, 17, (255, 255, 255))
        circle(ex + 16, 528, 9, (255, 255, 255), 0.9)
        circle(ex + 8, 472, 6, (255, 255, 255), 0.8)
    # lashes + brows
    ring(388, 505, 70, 70, 7, (62, 38, 28), 3.6, 5.6)
    ring(636, 505, 70, 70, 7, (62, 38, 28), 3.9, 5.9)
    ring(388, 425, 46, 26, 8, fur_dark, 3.3, 6.0, 0.8)
    ring(636, 425, 46, 26, 8, fur_dark, 3.3, 6.0, 0.8)
    # nose
    ellipse(512, 612, 58, 40, (70, 42, 36))
    ellipse(512, 600, 40, 24, (96, 60, 50))
    ellipse(492, 598, 15, 9, (255, 235, 225), 0.85)
    # mouth + tongue
    ring(480, 650, 34, 24, 5, (120, 74, 52), 0.3, 2.5)
    ring(544, 650, 34, 24, 5, (120, 74, 52), 0.6, 2.8)
    ellipse(512, 700, 34, 30, (244, 140, 155))
    ellipse(512, 692, 22, 18, (250, 165, 178))
    ring(512, 700, 10, 18, 4, (220, 105, 125), 1.2, 4.4, 0.8)
    # freckles
    for fx, fy in [(430, 640), (452, 656), (594, 640), (572, 656), (440, 620), (584, 620)]:
        circle(fx, fy, 5, (190, 130, 80), 0.7)
    # raised paw beside right cheek, toe-beans showing
    ellipse(820, 700, 88, 105, fur)
    ellipse(820, 700, 70, 88, (250, 208, 148))
    ellipse(820, 735, 34, 27, (240, 150, 160))
    for tx, ty in [(772, 672), (820, 655), (868, 672)]:
        circle(tx, ty, 17, (240, 150, 160))
    ring(820, 700, 88, 105, 5, fur_dark, 0.0, 6.2832, 0.35)
    # collar + heart tag
    ring(512, 880, 210, 90, 26, (216, 84, 92), 0.3, 2.85)
    heart(512, 955, 30, (240, 180, 70))
    heart(512, 953, 20, (250, 205, 100))


def butterfly():
    wing = (110, 200, 205)
    ellipse(150, 250, 42, 30, wing, 0.95)
    ellipse(225, 250, 42, 30, wing, 0.95)
    ellipse(158, 288, 32, 22, (150, 220, 220), 0.95)
    ellipse(217, 288, 32, 22, (150, 220, 220), 0.95)
    circle(150, 248, 8, (255, 255, 255), 0.8)
    circle(225, 248, 8, (255, 255, 255), 0.8)
    ellipse(187, 268, 9, 34, (70, 60, 80))
    circle(187, 232, 10, (70, 60, 80))
    ring(176, 222, 12, 12, 3, (70, 60, 80), 3.4, 5.8)
    ring(198, 222, 12, 12, 3, (70, 60, 80), 3.7, 6.1)


def write_png(path):
    out_w, out_h = 1024, 1024
    raw = bytearray()
    for y in range(out_h):
        raw.append(0)
        for x in range(out_w):
            r = g = b = 0
            for dy in range(S):
                base = ((y * S + dy) * W + x * S) * 3
                for dx in range(S):
                    i = base + dx * 3
                    r += buf[i]; g += buf[i + 1]; b += buf[i + 2]
            n = S * S
            raw += bytes((r // n, g // n, b // n))

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", out_w, out_h, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)


def main():
    background()
    puppy()
    butterfly()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_png(os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
