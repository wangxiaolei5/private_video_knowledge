# -*- coding: utf-8 -*-
"""第03期 · 第二轮修正：下肢(对齐腿中线)、体内(去重叠)、足背(趾位重定)、面部(扩框)"""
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


def leg_mannequin():
    src = Image.open(PIC / "复用_人偶_胸腹起墨.png").convert("RGBA")
    lay = Image.new("RGBA", src.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    pts = {"髀关": (688, 404), "伏兔": (688, 996), "阴市": (688, 1188),
           "梁丘": (724, 1256), "犊鼻": (692, 1416)}
    seq = ["髀关", "伏兔", "阴市", "梁丘", "犊鼻"]
    for n in seq:
        dot(d, *pts[n], r=9)
    for i in range(len(seq) - 1):
        dash(d, pts[seq[i]], pts[seq[i + 1]], w=3)
    dash(d, pts["阴市"], pts["梁丘"], w=3)
    off = {"髀关": (26, -18), "伏兔": (26, -18), "阴市": (26, -18),
           "梁丘": (30, -16), "犊鼻": (28, -18)}
    for n in seq:
        x, y = pts[n]
        txt(d, n, x + off[n][0], y + off[n][1], KI2)
    txt(d, "髀关·髀前上棘下　伏兔·髌底上六寸", 56, 1880, FANG, (58, 92, 88))
    txt(d, "梁丘·髌底外上二寸　犊鼻·膝眼", 56, 1930, FANG, (58, 92, 88))
    Image.alpha_composite(src, lay).convert("RGB").save(PIC / "下肢_五穴.png")


def inside3():
    src = Image.open(PIC / "复用_人偶_胸腹起墨.png").convert("RGBA")
    lay = Image.new("RGBA", src.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    line = [(649, 468), (642, 560), (626, 660), (614, 722), (614, 762)]
    for i in range(len(line) - 1):
        dash(d, line[i], line[i + 1], color=(214, 168, 96, 230), w=5)
    d.ellipse([596, 756, 686, 820], outline=(190, 120, 60), width=4)
    txt(d, "胃", 622, 764, KAI)
    dash(d, (628, 812), (700, 862), color=(180, 96, 60, 215), w=4)
    d.ellipse([702, 856, 762, 896], outline=(180, 96, 60), width=3)
    txt(d, "脾", 720, 854, KI2, (150, 60, 30))
    txt(d, "下膈", 596, 668, FANG, (58, 92, 88), anchor="ra")
    txt(d, "属胃", 700, 744, FANG, (58, 92, 88))
    txt(d, "络脾", 772, 866, FANG, (58, 92, 88))
    Image.alpha_composite(src, lay).convert("RGB").save(PIC / "体内_属胃络脾.png")


def foot_zoom3():
    src = Image.open(PIC / "小腿足背底图.png").convert("RGB")
    box = (120, 1540, 620, 1880)
    crop = src.crop(box)
    z = 2.25
    crop = crop.resize((int(crop.width * z), int(crop.height * z)), Image.LANCZOS)
    canvas = Image.new("RGB", (1152, 2048), PAPER)
    ox, oy = (1152 - crop.width) // 2, 560
    canvas.paste(crop, (ox, oy))
    d = ImageDraw.Draw(canvas)
    d.rectangle([ox, oy, ox + crop.width, oy + crop.height], outline=(206, 158, 88), width=3)
    pts = {"冲阳": (436, 1652), "陷谷": (338, 1704), "内庭": (252, 1794), "厉兑": (200, 1828)}
    px = {k: (ox + (x - box[0]) * z, oy + (y - box[1]) * z) for k, (x, y) in pts.items()}
    for k, (x, y) in px.items():
        dot(d, x, y, r=10)
    dash(d, px["冲阳"], px["陷谷"], w=3)
    dash(d, px["陷谷"], px["内庭"], w=3)
    dash(d, px["内庭"], px["厉兑"], w=3)
    txt(d, "冲阳", px["冲阳"][0] + 26, px["冲阳"][1] - 46, KAI)
    txt(d, "陷谷", px["陷谷"][0] - 10, px["陷谷"][1] - 92, KAI)
    txt(d, "内庭", px["内庭"][0] + 34, px["内庭"][1] - 96, KAI)
    txt(d, "厉兑", px["厉兑"][0] + 34, px["厉兑"][1] + 16, KAI)
    txt(d, "足背段　按揉示意取点", 96, 300, KAI, (58, 92, 88))
    txt(d, "冲阳·足背最高处　陷谷·内庭后二寸", 96, 1560, FANG, (58, 92, 88))
    txt(d, "内庭·二三趾之间　厉兑·二趾外侧甲角", 96, 1616, FANG, (58, 92, 88))
    canvas.save(PIC / "足背_四穴.png")


def face_fix2():
    src = Image.open(PIC / "面部点位底图.png").convert("RGBA")
    PTS = {"地仓": (536, 1300), "大迎": (730, 1444), "颊车": (762, 1382)}
    lay = Image.new("RGBA", src.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for k, (x, y) in PTS.items():
        dot(d, x, y, r=8)
    dash(d, (536, 1300), (730, 1444), w=2, seg=12)
    dash(d, (730, 1444), (762, 1382), w=2, seg=12)
    full = Image.alpha_composite(src, lay).convert("RGB")
    box, z = (436, 1230, 862, 1512), 2.35
    crop = full.crop(box).resize((int((box[2] - box[0]) * z), int((box[3] - box[1]) * z)), Image.LANCZOS)
    canvas = Image.new("RGB", (1152, 2048), PAPER)
    ox, oy = (1152 - crop.width) // 2, 500
    canvas.paste(crop, (ox, oy))
    dd = ImageDraw.Draw(canvas)
    dd.rectangle([ox, oy, ox + crop.width, oy + crop.height], outline=(206, 158, 88), width=3)
    off = {"地仓": (-30, 40), "大迎": (26, 30), "颊车": (24, -46)}
    for k, (x, y) in PTS.items():
        nx, ny = ox + (x - box[0]) * z, oy + (y - box[1]) * z
        dot(dd, nx, ny, r=10)
        txt(dd, k, nx + off[k][0], ny + off[k][1], KAI)
    txt(dd, "地仓·嘴角旁　大迎·下颌角前下方", 86, 1560, FANG, (58, 92, 88))
    txt(dd, "颊车·咬肌隆起处　（开口时隆起更明显）", 86, 1612, FANG, (58, 92, 88))
    canvas.save(PIC / "面部_口角三点.png")


leg_mannequin()
inside3()
foot_zoom3()
face_fix2()
print("done")

