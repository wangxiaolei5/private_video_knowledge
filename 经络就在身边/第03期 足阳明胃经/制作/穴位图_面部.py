# -*- coding: utf-8 -*-
"""第03期 · 面部四图（按 25px 网格实测坐标版）

实测依据（原图 1152×2048，四分之三正面，她的左脸在画面右侧）：
她的左眼瞳孔 (523,925)、眶下缘 (523,995)、鼻翼下缘 y≈1180、左嘴角 (500,1292)、
下颌角 (795,1415)、耳屏中心 (895,1060)、眉弓外端/额角发际 ≈(710,620)。

1 面部_全段_点位.png   8 点 + 循行虚线，无文字
2 面部_承泣四白.png    眼眶区：承泣、四白、巨髎
3 面部_口角三点.png    地仓、大迎、颊车
4 面部_耳前额角.png    下关、头维
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(r"D:\wxl\视频分析\经络就在身边\第03期 足阳明胃经\制作")
PIC = BASE / "画面"
KAI = ImageFont.truetype(r"C:\Windows\Fonts\simkai.ttf", 46)
FANG = ImageFont.truetype(r"C:\Windows\Fonts\simfang.ttf", 29)
PAPER = (252, 243, 218)

PTS = {
    "承泣": (626, 1004), "四白": (626, 1048), "巨髎": (626, 1184), "地仓": (538, 1286),
    "大迎": (730, 1440), "颊车": (762, 1368), "下关": (855, 1048), "头维": (700, 666),
}
PATH = [(626, 1004), (626, 1048), (626, 1184), (538, 1286), (560, 1350), (730, 1440),
        (762, 1368), (810, 1230), (855, 1048), (895, 840), (826, 726), (700, 666)]

SRC = Image.open(PIC / "面部点位底图.png").convert("RGBA")


def dot(d, x, y, r=10):
    d.ellipse([x - r - 6, y - r - 6, x + r + 6, y + r + 6], outline=(214, 168, 96), width=2)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(240, 196, 122), outline=(150, 96, 40), width=2)
    d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(255, 248, 226))


def dash(d, a, b, color=(206, 158, 88, 200), w=3, seg=16):
    (x1, y1), (x2, y2) = a, b
    n = max(2, int(((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5 / seg))
    for k in range(0, n, 2):
        t1, t2 = k / n, min(1.0, (k + 1) / n)
        d.line([(x1 + (x2 - x1) * t1, y1 + (y2 - y1) * t1),
                (x1 + (x2 - x1) * t2, y1 + (y2 - y1) * t2)], fill=color, width=w)


def txt(d, s, x, y, font, color=(150, 44, 22), halo=PAPER):
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)):
        d.text((x + dx, y + dy), s, font=font, fill=halo)
    d.text((x, y), s, font=font, fill=color)


def full():
    lay = Image.new("RGBA", SRC.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for i in range(len(PATH) - 1):
        dash(d, PATH[i], PATH[i + 1])
    for _, (x, y) in PTS.items():
        dot(d, x, y, 8)
    Image.alpha_composite(SRC, lay).convert("RGB").save(PIC / "面部_全段_点位.png")


def zoom(box, pts, caption, out, scale=3.2, labels=None):
    x1, y1, x2, y2 = box
    crop = SRC.crop(box).resize((int((x2 - x1) * scale), int((y2 - y1) * scale)), Image.LANCZOS)
    w, h = crop.size
    canvas = Image.new("RGBA", (1152, 2048), PAPER + (255,))
    ox, oy = (1152 - w) // 2, max(70, (2048 - h) // 2 - 80)
    canvas.alpha_composite(crop, (ox, oy))
    d = ImageDraw.Draw(canvas)
    pp = [(n, int((PTS[n][0] - x1) * scale + ox), int((PTS[n][1] - y1) * scale + oy)) for n in pts]
    for i in range(len(pp) - 1):
        dash(d, pp[i][1:], pp[i + 1][1:], w=4)
    for n, px, py in pp:
        dot(d, px, py, 13)
        dx, dy = (labels or {}).get(n, (30, -26))
        txt(d, n, px + dx, py + dy, KAI)
    txt(d, caption, 56, min(2048 - 70, oy + h + 46), FANG, (58, 92, 88))
    canvas.convert("RGB").save(PIC / out)


full()
zoom((430, 900, 700, 1250), ["承泣", "四白", "巨髎"],
     "承泣·瞳孔直下，眶骨下缘　四白·再下一寸，眶下孔　巨髎·平鼻翼下缘",
     "面部_承泣四白.png", labels={"承泣": (34, -20), "四白": (34, -18), "巨髎": (34, -18)})
zoom((460, 1230, 820, 1510), ["地仓", "大迎", "颊车"],
     "地仓·嘴角旁开四分　大迎·下颌角前下方　颊车·咬牙时咬肌隆起处",
     "面部_口角三点.png", labels={"地仓": (34, -30), "大迎": (-140, 20), "颊车": (34, -34)})
zoom((640, 520, 950, 1120), ["下关", "头维"],
     "下关·耳屏前一横指，颧弓下　头维·额角发际上五分",
     "面部_耳前额角.png", scale=3.0, labels={"下关": (36, 10), "头维": (-120, -46)})
print("done")


