# -*- coding: utf-8 -*-
"""第04期 足太阴脾经 · 竖封面 1080×1920"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE = Path(r"D:\wxl\视频分析\经络就在身边\第04期 足太阴脾经")
PIC = BASE / "制作" / "画面"
PAPER = (252, 243, 218)
INK = (32, 40, 38)
ZHU = (150, 44, 22)
TAN = (147, 106, 63)
BROWN = (120, 86, 58)

K = lambda s: ImageFont.truetype(r"C:\Windows\Fonts\simkai.ttf", s)
F = lambda s: ImageFont.truetype(r"C:\Windows\Fonts\simfang.ttf", s)
S = lambda s: ImageFont.truetype(r"C:\Windows\Fonts\simsun.ttc", s)

W, H = 1080, 1920
src = Image.open(PIC / "洗脚盆抬脚.png").convert("RGB")
# 1152x2048 -> 1080x1920 等比铺满
sc = max(W / src.width, H / src.height)
src = src.resize((int(src.width * sc + .5), int(src.height * sc + .5)), Image.Resampling.LANCZOS)
left = (src.width - W) // 2
top = (src.height - H) // 2
im = src.crop((left, top, left + W, top + H)).convert("RGBA")


def vgrad(y1, y2, a1, a2, color=PAPER):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for y in range(y1, y2):
        t = (y - y1) / max(1, y2 - y1 - 1)
        a = int(a1 + (a2 - a1) * t)
        d.line([(0, y), (W, y)], fill=color + (a,))
    return lay


im = Image.alpha_composite(im, vgrad(0, 470, 250, 206))
im = Image.alpha_composite(im, vgrad(470, 760, 206, 0))
im = Image.alpha_composite(im, vgrad(1380, 1920, 0, 236))

lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(lay)


def txt(s, x, y, font, color=INK, anchor="ma"):
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)):
        d.text((x + dx, y + dy), s, font=font, fill=PAPER + (205,), anchor=anchor)
    d.text((x, y), s, font=font, fill=color, anchor=anchor)


def seal(x, y, s, size=62, fs=27, vertical=False):
    d.rectangle([x, y, x + size, y + size], outline=ZHU, width=2)
    f = K(fs)
    if vertical:
        n = len(s)
        step = (size - fs * .55) / max(1, n - 1) if n > 1 else 0
        for i, ch in enumerate(s):
            d.text((x + size / 2, y + fs * .55 / 2 + i * step), ch, font=f, fill=ZHU, anchor="ma")
    else:
        d.text((x + size / 2, y + size / 2), s, font=f, fill=ZHU, anchor="mm")


seal(96, 116, "经络")
txt("经 络 就 在 身 边", 176, 120, K(27), INK, "la")
txt("第 04 期", 984, 122, K(27), INK, "ra")
d.line([(96, 202), (984, 202)], fill=TAN + (168,), width=2)

txt("足太阴脾经", 540, 336, K(104), INK)
txt("从大脚趾，走到舌头底下", 540, 470, F(44), ZHU)
d.line([(300, 536), (780, 536)], fill=TAN + (142,), width=2)

seal(902, 1690, "足太阴", 92, 28, vertical=True)
txt("循行示意图 · 不作取穴与诊疗依据", 540, 1842, S(24), BROWN)

im = Image.alpha_composite(im, lay).convert("RGB")
im.save(BASE / "第04期 足太阴脾经·竖封面.jpg", quality=96)
(BASE / "制作" / "核对").mkdir(parents=True, exist_ok=True)
im.resize((360, 640), Image.Resampling.LANCZOS).save(BASE / "制作" / "核对" / "竖封面.jpg", quality=92)
print("ok 竖封面")
