# -*- coding: utf-8 -*-
"""在底图上叠加 100px 网格，用于人工核取穴位坐标。"""
from PIL import Image, ImageDraw, ImageFont
import os

BASE = r"D:\wxl\视频分析\经络就在身边\第02期 手阳明大肠经\素材"
OUT = r"D:\wxl\视频分析\经络就在身边\第02期 手阳明大肠经\制作"
FONT = ImageFont.truetype(r"C:\Windows\Fonts\msyhbd.ttc", 22)

def grid(src, dst, step=100):
    im = Image.open(src).convert("RGB")
    d = ImageDraw.Draw(im)
    w, h = im.size
    for x in range(0, w, step):
        d.line([(x, 0), (x, h)], fill=(255, 0, 0, 90), width=1)
        d.text((x + 3, 3), str(x), font=FONT, fill=(200, 0, 0))
    for y in range(0, h, step):
        d.line([(0, y), (w, y)], fill=(255, 0, 0, 90), width=1)
        d.text((3, y + 2), str(y), font=FONT, fill=(200, 0, 0))
    im.save(dst)
    print(dst, im.size)

os.makedirs(OUT, exist_ok=True)
grid(os.path.join(BASE, "屏一_底图.png"), os.path.join(OUT, "屏一_网格.png"))
grid(os.path.join(BASE, "屏二_底图.png"), os.path.join(OUT, "屏二_网格.png"))
