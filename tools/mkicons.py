#!/usr/bin/env python3
"""우체통 회의실 PWA 아이콘 생성. assets/ 의 통통이 스프라이트를 합성한다."""
import os
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ASSETS = os.path.join(ROOT, 'assets')
ICONS = os.path.join(ROOT, 'icons')

BASE = 1024
SS = 2


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def load_sprite(name):
    img = Image.open(os.path.join(ASSETS, name)).convert('RGBA')
    return img.crop(img.split()[3].getbbox())


def make(size, scale, out):
    W = BASE * SS
    bg = Image.new('RGB', (W, W), (255, 255, 255))
    d = ImageDraw.Draw(bg)
    top, bot = (255, 243, 247), (255, 196, 213)
    for y in range(W):
        d.line([(0, y), (W, y)], fill=lerp(top, bot, y / W))

    # 아래쪽 살짝 진한 그림자 띠
    for i in range(int(W * 0.18)):
        y = W - 1 - i
        t = i / (W * 0.18)
        d.line([(0, y), (W, y)], fill=lerp((255, 208, 222), (255, 196, 213), t))

    dang = load_sprite('daengtongi.png')
    bbyong = load_sprite('bbyongtongi.png')

    # 댕통이 (오른쪽·크게)
    dh = int(W * 0.72)
    dw = int(dh * dang.width / dang.height)
    dang = dang.resize((dw, dh), Image.LANCZOS)
    canvas = bg.convert('RGBA')
    canvas.alpha_composite(dang, (int(W * 0.60) - dw // 2, int(W * 0.52) - dh // 2))

    # 뿅통이 (왼쪽 아래·작게)
    bh = int(W * 0.42)
    bw = int(bh * bbyong.width / bbyong.height)
    bbyong = bbyong.resize((bw, bh), Image.LANCZOS)
    canvas.alpha_composite(bbyong, (int(W * 0.26) - bw // 2, int(W * 0.70) - bh // 2))

    # 캐릭터 뒤 부드러운 원
    if scale != 1.0:
        inner = canvas.resize((int(W * scale), int(W * scale)), Image.LANCZOS)
        canvas = Image.new('RGBA', (W, W), (0, 0, 0, 0))
        canvas.alpha_composite(inner, ((W - inner.width) // 2, (W - inner.height) // 2))
        canvas_bg = bg.convert('RGBA')
        canvas_bg.alpha_composite(canvas)
        canvas = canvas_bg

    canvas.convert('RGB').resize((size, size), Image.LANCZOS).save(out, optimize=True)
    print(out, size)


if __name__ == '__main__':
    os.makedirs(ICONS, exist_ok=True)
    make(192, 1.0, os.path.join(ICONS, 'icon-192.png'))
    make(512, 1.0, os.path.join(ICONS, 'icon-512.png'))
    make(512, 0.78, os.path.join(ICONS, 'icon-maskable-512.png'))
    make(180, 1.0, os.path.join(ICONS, 'apple-touch-icon.png'))
