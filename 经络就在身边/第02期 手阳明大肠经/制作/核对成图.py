# -*- coding: utf-8 -*-
"""裁切直版屏二面部（含成品图上的点位）放大，确认落点。"""
from PIL import Image

SRC = r"D:\wxl\视频分析\经络就在身边\第02期 手阳明大肠经\制作\直版_屏二_手阳明大肠经·肘至鼻旁.png"
OUT = r"D:\wxl\视频分析\经络就在身边\第02期 手阳明大肠经\制作\核对_面部_成图.png"

box = (55, 20, 205, 170)
im = Image.open(SRC).convert("RGB").crop(box)
im = im.resize((im.width * 5, im.height * 5), Image.LANCZOS)
im.save(OUT)
print(OUT, im.size)
