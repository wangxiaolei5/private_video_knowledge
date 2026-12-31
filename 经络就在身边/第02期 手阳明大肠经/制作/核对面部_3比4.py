# -*- coding: utf-8 -*-
"""核对 3:4 版屏二面部：裁切放大 + 网格 + 现值点位。"""
from PIL import Image, ImageDraw

SRC = r"D:\wxl\视频分析\经络就在身边\第02期 手阳明大肠经\素材\屏二_底图.png"
OUT = r"D:\wxl\视频分析\经络就在身边\第02期 手阳明大肠经\制作\核对_面部_3比4.png"

box = (600, 0, 950, 380)
im = Image.open(SRC).convert("RGB").crop(box)
scale = 3
im = im.resize((im.width * scale, im.height * scale), Image.LANCZOS)

d = ImageDraw.Draw(im)
for gx in range(0, box[2] - box[0], 25):
    x = gx * scale
    d.line([(x, 0), (x, im.height)], fill=(255, 0, 0), width=1)
    d.text((x + 2, 2), str(box[0] + gx), fill=(200, 0, 0))
for gy in range(0, box[3] - box[1], 25):
    y = gy * scale
    d.line([(0, y), (im.width, y)], fill=(255, 0, 0), width=1)
    d.text((2, y + 2), str(box[1] + gy), fill=(200, 0, 0))

for name, (px, py) in [("迎香", (655, 76)), ("口禾髎", (668, 112))]:
    x, y = (px - box[0]) * scale, (py - box[1]) * scale
    d.ellipse([x - 10, y - 10, x + 10, y + 10], outline=(0, 90, 255), width=3)
    d.text((x + 14, y - 8), name, fill=(0, 90, 255))

im.save(OUT)
print(OUT, im.size)
