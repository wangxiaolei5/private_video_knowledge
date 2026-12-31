# -*- coding: utf-8 -*-
"""第03期 · 胸腹、体内、颈、下肢穴位图

底图：复用_人偶_胸腹起墨.png（1152×2047 正面全身）
      颈前底图_三穴.png（1152×2048）
      大腿段底图.png / 小腿足背底图.png（1152×2048）

比例依据：人偶肩半宽≈113px≈6寸 → 1寸≈19px，脐 y≈880；
          大腿图 1寸≈64px（髋 300 → 膝 1450 ≈18寸）；
          小腿图 1寸≈63px（膝下 420 → 内踝 1560 ≈18寸）。
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(r"D:\wxl\视频分析\经络就在身边\第03期 足阳明胃经\制作")
PIC = BASE / "画面"
KAI = ImageFont.truetype(r"C:\Windows\Fonts\simkai.ttf", 40)
FANG = ImageFont.truetype(r"C:\Windows\Fonts\simfang.ttf", 30)
PAPER = (252, 243, 218)


def dot(d, x, y, r=9):
    d.ellipse([x - r - 5, y - r - 5, x + r + 5, y + r + 5], outline=(214, 168, 96), width=2)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(240, 196, 122), outline=(150, 96, 40), width=2)
    d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(255, 248, 226))


def dash(d, a, b, color=(206, 158, 88, 195), w=3, seg=15):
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


# ---------- 胸段 / 腹段 ----------
CHEST_X = 649
CHEST = [468, 500, 532, 564, 596, 628, 660]          # 缺盆→乳根
ABDO_X = 611
ABDO = [766, 785, 804, 823, 842, 861, 880, 899, 918, 937, 956, 975]  # 不容→气冲


def chest_abdomen():
    src = Image.open(PIC / "复用_人偶_胸腹起墨.png").convert("RGBA")
    lay = Image.new("RGBA", src.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for y in CHEST:
        dot(d, CHEST_X, y, 8)
        dot(d, 1152 - CHEST_X, y, 8)
    for y in ABDO:
        dot(d, ABDO_X, y, 8)
        dot(d, 1152 - ABDO_X, y, 8)
    dash(d, (CHEST_X, 468), (CHEST_X, 660), w=3)
    dash(d, (ABDO_X, 766), (ABDO_X, 975), w=3)
    txt(d, "气户", CHEST_X + 24, 470, KAI)
    txt(d, "乳根", CHEST_X + 24, 640, KAI)
    txt(d, "不容", ABDO_X + 24, 748, KAI)
    txt(d, "天枢", ABDO_X + 24, 862, KAI)
    txt(d, "气冲", ABDO_X + 24, 957, KAI)
    txt(d, "胸段七穴　间隔一寸六", 60, 1900, FANG, (58, 92, 88))
    txt(d, "腹段十二穴　旁开两寸", 60, 1950, FANG, (58, 92, 88))
    Image.alpha_composite(src, lay).convert("RGB").save(PIC / "胸腹_竖排_点位.png")


# ---------- 体内：属胃络脾 ----------
def inside():
    src = Image.open(PIC / "复用_人偶_胸腹起墨.png").convert("RGBA")
    lay = Image.new("RGBA", src.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    line = [(649, 468), (640, 560), (620, 660), (600, 720), (595, 770)]
    for i in range(len(line) - 1):
        dash(d, line[i], line[i + 1], color=(214, 168, 96, 225), w=5)
    # 胃（她的左，画面右）
    d.ellipse([610, 762, 720, 830], outline=(190, 120, 60), width=4)
    txt(d, "胃", 654, 782, KAI)
    # 络脾分支
    dash(d, (600, 790), (520, 810), color=(180, 96, 60, 210), w=4)
    d.ellipse([470, 792, 540, 832], outline=(180, 96, 60), width=3)
    txt(d, "脾", 492, 796, KAI, (150, 60, 30))
    txt(d, "下膈", 660, 700, FANG, (58, 92, 88))
    txt(d, "属胃", 740, 790, FANG, (58, 92, 88))
    txt(d, "络脾", 420, 812, FANG, (58, 92, 88))
    Image.alpha_composite(src, lay).convert("RGB").save(PIC / "体内_属胃络脾.png")


# ---------- 颈段 ----------
def neck():
    src = Image.open(PIC / "颈前底图_三穴.png").convert("RGBA")
    pts = {"人迎": (560, 1030), "水突": (556, 1120), "气舍": (548, 1230)}
    lay = Image.new("RGBA", src.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    seq = ["人迎", "水突", "气舍"]
    for n in seq:
        dot(d, *pts[n], r=10)
    for i in range(2):
        dash(d, pts[seq[i]], pts[seq[i + 1]], w=3)
    for n in seq:
        x, y = pts[n]
        txt(d, n, x + 34, y - 22, KAI)
    txt(d, "人迎·喉结旁一寸半　水突·其下　气舍·锁骨上", 56, 1900, FANG, (58, 92, 88))
    Image.alpha_composite(src, lay).convert("RGB").save(PIC / "颈段_三穴.png")


# ---------- 大腿段 ----------
def thigh():
    src = Image.open(PIC / "大腿段底图.png").convert("RGBA")
    pts = {"伏兔": (566, 1066), "阴市": (566, 1258), "梁丘": (622, 1322), "犊鼻": (636, 1580)}
    lay = Image.new("RGBA", src.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    seq = ["伏兔", "阴市", "梁丘", "犊鼻"]
    for n in seq:
        dot(d, *pts[n], r=10)
    for i in range(3):
        dash(d, pts[seq[i]], pts[seq[i + 1]], w=3)
    for n in seq:
        x, y = pts[n]
        txt(d, n, x + 32, y - 22, KAI)
    txt(d, "髀关在髀前上棘下（衣下，本图不标）", 56, 1880, FANG, (58, 92, 88))
    txt(d, "伏兔·髌底上六寸　梁丘·髌底外上二寸　犊鼻·膝眼", 56, 1930, FANG, (58, 92, 88))
    Image.alpha_composite(src, lay).convert("RGB").save(PIC / "大腿_四穴.png")


# ---------- 小腿段 ----------
def shank():
    src = Image.open(PIC / "小腿足背底图.png").convert("RGBA")
    pts = {"足三里": (540, 610), "上巨虚": (536, 800), "条口": (532, 930),
           "下巨虚": (528, 990), "丰隆": (620, 1056), "解溪": (520, 1560)}
    lay = Image.new("RGBA", src.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    seq = ["足三里", "上巨虚", "条口", "下巨虚", "解溪"]
    for n in seq:
        dot(d, *pts[n], r=10)
    dot(d, *pts["丰隆"], r=10)
    for i in range(len(seq) - 1):
        dash(d, pts[seq[i]], pts[seq[i + 1]], w=3)
    dash(d, pts["下巨虚"], pts["丰隆"], w=3)
    dash(d, pts["丰隆"], pts["解溪"], w=3)
    for n, (x, y) in pts.items():
        txt(d, n, x + 30, y - 24, KAI)
    txt(d, "足三里·膝下三寸，胫骨外侧一横指", 56, 1870, FANG, (58, 92, 88))
    txt(d, "丰隆·外踝上八寸，胫骨外二横指", 56, 1920, FANG, (58, 92, 88))
    Image.alpha_composite(src, lay).convert("RGB").save(PIC / "小腿_六穴.png")


# ---------- 足背段 ----------
def foot():
    src = Image.open(PIC / "小腿足背底图.png").convert("RGBA")
    pts = {"冲阳": (436, 1650), "陷谷": (330, 1702), "内庭": (268, 1772), "厉兑": (196, 1792)}
    lay = Image.new("RGBA", src.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    seq = ["冲阳", "陷谷", "内庭", "厉兑"]
    for n in seq:
        dot(d, *pts[n], r=10)
    for i in range(3):
        dash(d, pts[seq[i]], pts[seq[i + 1]], w=3)
    for n in seq:
        x, y = pts[n]
        txt(d, n, x, y - 46, KAI)
    txt(d, "冲阳·足背最高处　陷谷·内庭后二寸", 56, 1870, FANG, (58, 92, 88))
    txt(d, "内庭·二三趾间　厉兑·二趾外侧甲角", 56, 1920, FANG, (58, 92, 88))
    Image.alpha_composite(src, lay).convert("RGB").save(PIC / "足背_四穴.png")


chest_abdomen()
inside()
neck()
thigh()
shank()
foot()
print("done")
