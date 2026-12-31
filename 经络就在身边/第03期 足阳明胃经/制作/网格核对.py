# -*- coding: utf-8 -*-
"""第03期 · 网格核对图：给底图打 50px 网格与坐标标注，便于人工/模型读点。"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(r"D:\wxl\视频分析\经络就在身边\第03期 足阳明胃经\制作")
PIC = BASE / "画面"
OUT = BASE / "核对"
OUT.mkdir(parents=True, exist_ok=True)
F = r"C:\Windows\Fonts\msyh.ttc"

for name in sys.argv[1:]:
    im = Image.open(PIC / name).convert("RGB")
    W, H = im.size
    ov = im.copy()
    d = ImageDraw.Draw(ov)
    f = ImageFont.truetype(F, 26)
    for x in range(0, W, 50):
        c = (200, 60, 60) if x % 200 == 0 else (150, 150, 150)
        d.line([(x, 0), (x, H)], fill=c, width=1)
    for y in range(0, H, 50):
        c = (200, 60, 60) if y % 200 == 0 else (150, 150, 150)
        d.line([(0, y), (W, y)], fill=c, width=1)
    for x in range(0, W, 200):
        for y in range(0, H, 200):
            d.text((x + 4, y + 2), f"{x},{y}", font=f, fill=(180, 40, 40))
    ov = ov.resize((int(W * 0.55), int(H * 0.55)))
    p = OUT / f"_网格_{Path(name).stem}.png"
    ov.save(p)
    print(p)
