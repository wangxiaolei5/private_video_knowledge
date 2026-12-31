# -*- coding: utf-8 -*-
"""极近距核对：裁 (75,45)-(145,125)，放大 12 倍，10px 细网格。"""
from PIL import Image, ImageDraw

SRC = r"D:\wxl\视频分析\经络就在身边\第02期 手阳明大肠经\素材\直版_屏二底.png"
OUT = r"D:\wxl\视频分析\经络就在身边\第02期 手阳明大肠经\制作\核对_鼻翼特写.png"

box = (75, 45, 145, 125)
im = Image.open(SRC).convert("RGB").crop(box)
s = 12
im = im.resize((im.width * s, im.height * s), Image.LANCZOS)
d = ImageDraw.Draw(im)
for gx in range(0, box[2] - box[0], 5):
    x = gx * s
    col = (255, 0, 0) if gx % 10 == 0 else (255, 170, 170)
    d.line([(x, 0), (x, im.height)], fill=col, width=1)
    if gx % 10 == 0:
        d.text((x + 2, 2), str(box[0] + gx), fill=(180, 0, 0))
for gy in range(0, box[3] - box[1], 5):
    y = gy * s
    col = (255, 0, 0) if gy % 10 == 0 else (255, 170, 170)
    d.line([(0, y), (im.width, y)], fill=col, width=1)
    if gy % 10 == 0:
        d.text((2, y + 2), str(box[1] + gy), fill=(180, 0, 0))
im.save(OUT)
print(OUT, im.size)
