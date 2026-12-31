# -*- coding: utf-8 -*-
"""裁切并放大脸部区域，标出当前迎香/口禾髎点位，便于核对。"""
from PIL import Image, ImageDraw

SRC = r"D:\wxl\视频分析\经络就在身边\第02期 手阳明大肠经\素材\直版_屏二底.png"
OUT = r"D:\wxl\视频分析\经络就在身边\第02期 手阳明大肠经\制作\核对_面部.png"

box = (40, 0, 260, 300)
im = Image.open(SRC).convert("RGB").crop(box)
scale = 4
im = im.resize((im.width * scale, im.height * scale), Image.LANCZOS)

d = ImageDraw.Draw(im)
# 每 25px（原图）= 100px（放大后）画一格
for gx in range(0, box[2] - box[0], 25):
    x = gx * scale
    d.line([(x, 0), (x, im.height)], fill=(255, 0, 0), width=1)
    d.text((x + 2, 2), str(box[0] + gx), fill=(200, 0, 0))
for gy in range(0, box[3] - box[1], 25):
    y = gy * scale
    d.line([(0, y), (im.width, y)], fill=(255, 0, 0), width=1)
    d.text((2, y + 2), str(box[1] + gy), fill=(200, 0, 0))

# 当前点位
for name, (px, py) in [("迎香", (93, 64)), ("口禾髎", (100, 90))]:
    x, y = (px - box[0]) * scale, (py - box[1]) * scale
    d.ellipse([x - 10, y - 10, x + 10, y + 10], outline=(0, 90, 255), width=3)
    d.text((x + 14, y - 8), name, fill=(0, 90, 255))

im.save(OUT)
print(OUT, im.size)
