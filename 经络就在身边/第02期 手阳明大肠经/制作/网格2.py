# -*- coding: utf-8 -*-
"""给指定底图叠加 100px 网格。"""
import sys
from PIL import Image, ImageDraw, ImageFont

FONT = ImageFont.truetype(r"C:\Windows\Fonts\msyhbd.ttc", 22)

src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
d = ImageDraw.Draw(im)
w, h = im.size
for x in range(0, w, 100):
    d.line([(x, 0), (x, h)], fill=(255, 0, 0), width=1)
    d.text((x + 3, 3), str(x), font=FONT, fill=(200, 0, 0))
for y in range(0, h, 100):
    d.line([(0, y), (w, y)], fill=(255, 0, 0), width=1)
    d.text((3, y + 2), str(y), font=FONT, fill=(200, 0, 0))
im.save(dst)
print(dst, im.size)
