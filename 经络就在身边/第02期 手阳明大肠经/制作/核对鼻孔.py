# -*- coding: utf-8 -*-
"""超近距核对：裁 (60,30)-(160,130)，放大 8 倍，10px 网格。"""
from PIL import Image, ImageDraw

SRC = r"D:\wxl\视频分析\经络就在身边\第02期 手阳明大肠经\素材\直版_屏二底.png"
OUT = r"D:\wxl\视频分析\经络就在身边\第02期 手阳明大肠经\制作\核对_鼻孔特写.png"

box = (60, 30, 160, 130)
im = Image.open(SRC).convert("RGB").crop(box)
s = 8
im = im.resize((im.width * s, im.height * s), Image.LANCZOS)
d = ImageDraw.Draw(im)
for gx in range(0, box[2] - box[0], 10):
    x = gx * s
    d.line([(x, 0), (x, im.height)], fill=(255, 0, 0), width=1)
    if gx % 20 == 0:
        d.text((x + 2, 2), str(box[0] + gx), fill=(200, 0, 0))
for gy in range(0, box[3] - box[1], 10):
    y = gy * s
    d.line([(0, y), (im.width, y)], fill=(255, 0, 0), width=1)
    if gy % 20 == 0:
        d.text((2, y + 2), str(box[1] + gy), fill=(200, 0, 0))
im.save(OUT)
print(OUT, im.size)
