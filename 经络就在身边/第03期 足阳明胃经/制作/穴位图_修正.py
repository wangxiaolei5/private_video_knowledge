# -*- coding: utf-8 -*-
"""第03期 · 修正版：下肢(人偶)、体内、颈段、足背局部放大、面部微调"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(r"D:\wxl\视频分析\经络就在身边\第03期 足阳明胃经\制作")
PIC = BASE / "画面"
KAI = ImageFont.truetype(r"C:\Windows\Fonts\simkai.ttf", 40)
KI2 = ImageFont.truetype(r"C:\Windows\Fonts\simkai.ttf", 34)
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


def txt(d, s, x, y, font, color=(150, 44, 22), halo=PAPER, anchor="la"):
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)):
        d.text((x + dx, y + dy), s, font=font, fill=halo, anchor=anchor)
    d.text((x, y), s, font=font, fill=color, anchor=anchor)


# ---- 下肢：人偶（皮肤裸露，避免落点压在衣料上）----
def leg_mannequin():
    src = Image.open(PIC / "复用_人偶_胸腹起墨.png").convert("RGBA")
    lay = Image.new("RGBA", src.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    pts = {"髀关": (622, 402), "伏兔": (620, 990), "阴市": (620, 1182),
           "梁丘": (646, 1246), "犊鼻": (620, 1420)}
    seq = ["髀关", "伏兔", "阴市", "梁丘", "犊鼻"]
    for n in seq:
        dot(d, *pts[n], r=9)
    for i in range(len(seq) - 1):
        dash(d, pts[seq[i]], pts[seq[i + 1]], w=3)
    dash(d, pts["阴市"], pts["梁丘"], w=3)
    for n in seq:
        x, y = pts[n]
        txt(d, n, x - 26, y - 20, KI2, anchor="ra")
    txt(d, "髀关·髀前上棘下　伏兔·髌底上六寸", 56, 1880, FANG, (58, 92, 88))
    txt(d, "梁丘·髌底外上二寸　犊鼻·膝眼", 56, 1930, FANG, (58, 92, 88))
    Image.alpha_composite(src, lay).convert("RGB").save(PIC / "下肢_五穴.png")


# ---- 体内：胃在她的左（画面右），脾在其左下方 ----
def inside2():
    src = Image.open(PIC / "复用_人偶_胸腹起墨.png").convert("RGBA")
    lay = Image.new("RGBA", src.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    line = [(649, 468), (642, 560), (626, 660), (612, 720), (612, 768)]
    for i in range(len(line) - 1):
        dash(d, line[i], line[i + 1], color=(214, 168, 96, 230), w=5)
    d.ellipse([596, 762, 700, 830], outline=(190, 120, 60), width=4)
    txt(d, "胃", 648, 778, KAI)
    dash(d, (620, 806), (700, 856), color=(180, 96, 60, 215), w=4)
    d.ellipse([692, 840, 756, 882], outline=(180, 96, 60), width=3)
    txt(d, "脾", 706, 846, KI2, (150, 60, 30))
    txt(d, "下膈", 636, 690, FANG, (58, 92, 88))
    txt(d, "属胃", 706, 790, FANG, (58, 92, 88))
    txt(d, "络脾", 766, 852, FANG, (58, 92, 88))
    Image.alpha_composite(src, lay).convert("RGB").save(PIC / "体内_属胃络脾.png")


# ---- 颈段：人迎上移至喉结旁 ----
def neck2():
    src = Image.open(PIC / "颈前底图_三穴.png").convert("RGBA")
    pts = {"人迎": (556, 960), "水突": (552, 1064), "气舍": (544, 1188)}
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


# ---- 足背：局部放大 + 标注错列 ----
def foot_zoom():
    src = Image.open(PIC / "小腿足背底图.png").convert("RGB")
    box = (120, 1540, 620, 1880)
    crop = src.crop(box)
    z = 2.25
    crop = crop.resize((int(crop.width * z), int(crop.height * z)), Image.LANCZOS)
    canvas = Image.new("RGB", (1152, 2048), PAPER)
    ox = (1152 - crop.width) // 2
    oy = 560
    canvas.paste(crop, (ox, oy))
    d = ImageDraw.Draw(canvas)
    d.rectangle([ox, oy, ox + crop.width, oy + crop.height], outline=(206, 158, 88), width=3)
    pts = {"冲阳": (436, 1650), "陷谷": (330, 1702), "内庭": (250, 1774), "厉兑": (198, 1802)}
    px = {k: (ox + (x - box[0]) * z, oy + (y - box[1]) * z) for k, (x, y) in pts.items()}
    for k, (x, y) in px.items():
        dot(d, x, y, r=10)
    dash(d, px["冲阳"], px["陷谷"], w=3)
    dash(d, px["陷谷"], px["内庭"], w=3)
    dash(d, px["内庭"], px["厉兑"], w=3)
    txt(d, "冲阳", px["冲阳"][0] + 26, px["冲阳"][1] - 40, KAI)
    txt(d, "陷谷", px["陷谷"][0] - 20, px["陷谷"][1] - 96, KAI)
    txt(d, "内庭", px["内庭"][0] - 10, px["内庭"][1] + 34, KAI)
    txt(d, "厉兑", px["厉兑"][0] - 96, px["厉兑"][1] - 70, KAI)
    txt(d, "足背段　按揉示意取点", 96, 300, KAI, (58, 92, 88))
    txt(d, "冲阳·足背最高处　陷谷·内庭后二寸", 96, 1560, FANG, (58, 92, 88))
    txt(d, "内庭·二三趾之间　厉兑·二趾外侧甲角", 96, 1616, FANG, (58, 92, 88))
    canvas.save(PIC / "足背_四穴.png")


# ---- 面部口角三点微调 ----
def face_fix():
    src = Image.open(PIC / "面部点位底图.png").convert("RGBA")
    spec = [((420, 1210, 720, 1460), "面部_口角三点.png", 3.0)]
    PTS = {"地仓": (538, 1292), "大迎": (730, 1440), "颊车": (762, 1380)}
    box = spec[0][0]
    z = spec[0][2]
    lay = Image.new("RGBA", src.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for k, (x, y) in PTS.items():
        dot(d, x, y, r=8)
    dash(d, (538, 1292), (730, 1440), w=2, seg=12)
    dash(d, (730, 1440), (762, 1380), w=2, seg=12)
    full = Image.alpha_composite(src, lay).convert("RGB")
    crop = full.crop(box).resize((int((box[2] - box[0]) * z), int((box[3] - box[1]) * z)), Image.LANCZOS)
    canvas = Image.new("RGB", (1152, 2048), PAPER)
    ox, oy = (1152 - crop.width) // 2, 480
    canvas.paste(crop, (ox, oy))
    dd = ImageDraw.Draw(canvas)
    dd.rectangle([ox, oy, ox + crop.width, oy + crop.height], outline=(206, 158, 88), width=3)
    for k, (x, y) in PTS.items():
        nx, ny = ox + (x - box[0]) * z, oy + (y - box[1]) * z
        dot(dd, nx, ny, r=10)
        off = {"地仓": (-24, 44), "大迎": (30, 26), "颊车": (28, -44)}[k]
        txt(dd, k, nx + off[0], ny + off[1], KAI)
    txt(dd, "地仓·嘴角旁　大迎·下颌角前下方　颊车·咬肌隆起", 86, 1560, FANG, (58, 92, 88))
    canvas.save(PIC / "面部_口角三点.png")


leg_mannequin()
inside2()
neck2()
foot_zoom()
face_fix()
print("done")
