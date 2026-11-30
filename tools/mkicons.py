#!/usr/bin/env python3
"""피클 회의실 PWA 아이콘 생성 (PIL). 프로젝트 폴더에서 python3 tools/mkicons.py 로 실행."""
import random
from PIL import Image, ImageDraw

D = 1024          # design space
SS = 3            # supersample factor
S = D * SS


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def ear_layer(color, w, h, angle):
    lay = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.ellipse([0, 0, w - 1, h - 1], fill=color)
    return lay.rotate(angle, expand=True, resample=Image.BICUBIC)


def make(size, scale, out):
    bg = Image.new('RGB', (S, S), (255, 255, 255))
    d = ImageDraw.Draw(bg)
    top, bot = (255, 242, 246), (255, 190, 210)
    for y in range(S):
        d.line([(0, y), (S, y)], fill=lerp(top, bot, y / S))
    random.seed(7)
    for _ in range(26):
        x = random.uniform(0.03, 0.97) * S
        y = random.uniform(0.03, 0.97) * S
        r = random.uniform(4, 9) * SS
        col = random.choice([(255, 255, 255), (255, 224, 235), (255, 205, 220)])
        d.ellipse([x - r, y - r, x + r, y + r], fill=col)

    layer = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    ctx = ImageDraw.Draw(layer)
    k = SS

    def E(cx, cy, rx, ry, fill, outline=None, width=0):
        ctx.ellipse([(cx - rx) * k, (cy - ry) * k, (cx + rx) * k, (cy + ry) * k],
                    fill=fill, outline=outline, width=int(width * k))

    def R(box, r, fill, outline=None, width=0):
        ctx.rounded_rectangle([box[0] * k, box[1] * k, box[2] * k, box[3] * k],
                              radius=int(r * k), fill=fill, outline=outline, width=int(width * k))

    ink = (45, 38, 38)
    WHITE = (255, 255, 255)

    E(512, 892, 250, 34, (243, 168, 193))

    for cx, ang in ((300, 20), (724, -20)):
        ear = ear_layer(ink, int(150 * SS), int(410 * SS), ang)
        layer.alpha_composite(ear, (int(cx * SS - ear.width / 2), int(440 * SS - ear.height / 2)))

    R((372, 620, 652, 890), 92, (255, 88, 88), ink, 9)
    E(512, 628, 46, 18, WHITE, ink, 5)

    E(512, 470, 268, 250, WHITE, ink, 10)
    ctx.line([(494, 224), (512, 196), (530, 224)], fill=ink, width=int(9 * k), joint='curve')

    E(424, 452, 31, 36, ink)
    E(600, 452, 31, 36, ink)
    E(436, 438, 12, 14, WHITE)
    E(612, 438, 12, 14, WHITE)

    E(340, 528, 44, 26, (255, 150, 170))
    E(684, 528, 44, 26, (255, 150, 170))

    E(512, 520, 28, 20, ink)
    ctx.arc([(512 - 72) * k, 512 * k, (512 + 72) * k, (512 + 150) * k],
            start=25, end=155, fill=ink, width=int(11 * k))

    ctx.ellipse([694 * k, 214 * k, 806 * k, 318 * k], fill=(255, 59, 92), outline=(170, 25, 50), width=int(6 * k))
    ctx.ellipse([812 * k, 214 * k, 924 * k, 318 * k], fill=(255, 59, 92), outline=(170, 25, 50), width=int(6 * k))
    ctx.ellipse([784 * k, 246 * k, 842 * k, 304 * k], fill=(255, 59, 92), outline=(170, 25, 50), width=int(6 * k))

    R((196, 792, 316, 916), 60, (166, 208, 96), (79, 107, 42), 7)
    E(240, 842, 13, 15, ink)
    E(274, 842, 13, 15, ink)
    E(256, 876, 20, 9, (79, 107, 42))
    ctx.line([(256 * k, 792 * k), (256 * k, 762 * k)], fill=(93, 138, 53), width=int(7 * k))
    E(236, 758, 22, 12, (124, 179, 66))
    E(278, 754, 22, 12, (124, 179, 66))

    if scale != 1.0:
        new = layer.resize((int(S * scale), int(S * scale)), Image.LANCZOS)
        canvas = Image.new('RGBA', (S, S), (0, 0, 0, 0))
        canvas.alpha_composite(new, ((S - new.width) // 2, (S - new.height) // 2))
        layer = canvas

    bg = bg.convert('RGBA')
    bg.alpha_composite(layer)
    bg.convert('RGB').resize((size, size), Image.LANCZOS).save(out, optimize=True)
    print(out, size)


if __name__ == '__main__':
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    icons = os.path.join(here, '..', 'icons')
    os.makedirs(icons, exist_ok=True)
    make(192, 1.08, os.path.join(icons, 'icon-192.png'))
    make(512, 1.08, os.path.join(icons, 'icon-512.png'))
    make(512, 0.76, os.path.join(icons, 'icon-maskable-512.png'))
    make(180, 1.08, os.path.join(icons, 'apple-touch-icon.png'))
