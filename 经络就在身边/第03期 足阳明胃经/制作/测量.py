# -*- coding: utf-8 -*-
"""精确测量：裁局部 + 25px 细网格 + 原图坐标标注，用于定面部关键解剖点。"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(r"D:\wxl\视频分析\经络就在身边\第03期 足阳明胃经\制作")
PIC = BASE / "画面"
OUT = BASE / "核对"
F = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 22)
SRC = Image.open(PIC / "面部点位底图.png").convert("RGB")

# name, x1,y1,x2,y2, scale
JOBS = [
    ("嘴与下颌", 380, 1140, 720, 1400, 3.0),
    ("下颌角与耳下", 620, 1140, 1000, 1460, 2.6),
    ("眼眶与鼻", 420, 860, 780, 1160, 3.0),
    ("耳前与颧弓", 720, 900, 1000, 1200, 3.0),
]

for name, x1, y1, x2, y2, sc in JOBS:
    crop = SRC.crop((x1, y1, x2, y2))
    w, h = int((x2 - x1) * sc), int((y2 - y1) * sc)
    crop = crop.resize((w, h), Image.LANCZOS)
    d = ImageDraw.Draw(crop)
    for x in range(x1 - x1 % 25, x2, 25):
        px = (x - x1) * sc
        c = (200, 60, 60) if x % 100 == 0 else (150, 170, 170)
        d.line([(px, 0), (px, h)], fill=c, width=1)
    for y in range(y1 - y1 % 25, y2, 25):
        py = (y - y1) * sc
        c = (200, 60, 60) if y % 100 == 0 else (150, 170, 170)
        d.line([(0, py), (w, py)], fill=c, width=1)
    for x in range(x1 - x1 % 100, x2, 100):
        for y in range(y1 - y1 % 100, y2, 100):
            d.text(((x - x1) * sc + 3, (y - y1) * sc + 1), f"{x},{y}", font=F, fill=(190, 40, 40))
    crop.save(OUT / f"_测_{name}.png")
    print(OUT / f"_测_{name}.png")
