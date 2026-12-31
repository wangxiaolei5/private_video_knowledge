# -*- coding: utf-8 -*-
"""第04期 · 底图坐标网格（每 100px 一线，500px 加重并标数）"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

PIC = Path(r"D:\wxl\视频分析\经络就在身边\第04期 足太阴脾经\制作\画面")
OUT = Path(r"D:\wxl\视频分析\经络就在身边\第04期 足太阴脾经\制作\核对")
OUT.mkdir(parents=True, exist_ok=True)
F = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 22)

for n in ["足内侧底图.png", "小腿内侧底图.png", "大腿内侧底图.png", "复用_人偶_胸腹起墨.png"]:
    im = Image.open(PIC / n).convert("RGB")
    W, H = im.size
    d = ImageDraw.Draw(im)
    for x in range(0, W, 100):
        d.line([(x, 0), (x, H)], fill=(110, 150, 110) if x % 500 == 0 else (185, 205, 185),
               width=2 if x % 500 == 0 else 1)
        d.text((x + 3, 4), str(x), font=F, fill=(150, 40, 20))
    for y in range(0, H, 100):
        d.line([(0, y), (W, y)], fill=(110, 150, 110) if y % 500 == 0 else (185, 205, 185),
               width=2 if y % 500 == 0 else 1)
        d.text((4, y + 2), str(y), font=F, fill=(150, 40, 20))
    im.save(OUT / f"网格_{n}")
    print(n, W, H)
print("done")
