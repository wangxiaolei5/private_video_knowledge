# -*- coding: utf-8 -*-
"""手阳明大肠经 · 9:16 直版（1152×2047）：排线、点穴、楷体标名。"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE = r"D:\wxl\视频分析\经络就在身边\第02期 手阳明大肠经\素材"
OUT = r"D:\wxl\视频分析\经络就在身边\第02期 手阳明大肠经\制作"

KAI = r"C:\Windows\Fonts\simkai.ttf"
MSYH = r"C:\Windows\Fonts\msyhbd.ttc"

INK = (20, 61, 61)
NUM = (140, 122, 82)
SEP = (201, 169, 106)
FOUR = (85, 114, 106)
LINE = (110, 139, 130, 120)
GOLDLINE = (232, 200, 125, 210)
CINNABAR = (180, 65, 39, 130)
NOTE = (107, 124, 116)

F_NAME = ImageFont.truetype(KAI, 44)
F_FOUR = ImageFont.truetype(KAI, 30)
F_NUM = ImageFont.truetype(MSYH, 22)
F_TITLE = ImageFont.truetype(KAI, 70)
F_SUB = ImageFont.truetype(KAI, 30)
F_NOTE = ImageFont.truetype(MSYH, 22)


def smooth_path(pts, n=18):
    p = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(len(p) - 3):
        p0, p1, p2, p3 = p[i], p[i + 1], p[i + 2], p[i + 3]
        for k in range(n):
            t = k / n
            t2, t3 = t * t, t * t * t
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t +
                       (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 +
                       (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t +
                       (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 +
                       (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)
            out.append((x, y))
    out.append(pts[-1])
    return out


def draw_line(img, pts, ss=2):
    w, h = img.size
    layer = Image.new("RGBA", (w * ss, h * ss), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    sp = [(x * ss, y * ss) for x, y in smooth_path(pts)]
    d.line(sp, fill=GOLDLINE, width=8 * ss, joint="curve")
    d.line(sp, fill=CINNABAR, width=3 * ss, joint="curve")
    layer = layer.resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.6))
    img.alpha_composite(layer)


def draw_dot(img, xy, r=13):
    d = ImageDraw.Draw(img)
    x, y = xy
    d.ellipse([x - r, y - r, x + r, y + r], fill=(243, 201, 105, 70))
    d.ellipse([x - r * 0.55, y - r * 0.55, x + r * 0.55, y + r * 0.55], fill=(255, 226, 152, 235))
    d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(255, 252, 240, 255))


def draw_label(img, xy, lxy, num, name, four, backing=False):
    d = ImageDraw.Draw(img)
    px, py = lxy
    seg = [
        (num, F_NUM, NUM),
        ("　", F_NUM, NUM),
        (name, F_NAME, INK),
        ("｜", F_NAME, SEP),
        (four, F_FOUR, FOUR),
    ]
    widths = []
    for txt, f, _ in seg:
        b = d.textbbox((0, 0), txt, font=f)
        widths.append(b[2] - b[0])
    total = sum(widths)
    if backing:
        d.rounded_rectangle([px - 12, py - 24, px + total + 8, py + 54],
                            radius=10, fill=(252, 243, 218, 200))
    d.line([(xy[0], xy[1]), (px - 12, py + 15)], fill=LINE, width=2)
    cx = px
    for (txt, f, col), wd in zip(seg, widths):
        b = d.textbbox((0, 0), txt, font=f)
        d.text((cx, py + 15 - (b[3] - b[1]) / 2 - b[1]), txt, font=f, fill=col)
        cx += wd


# ---------------- 屏一：手与前臂 ----------------
S1 = [
    ("1", "商阳",   "指端初阳", (368, 1872), (620, 1806)),
    ("2", "二间",   "一隙微光", (380, 1662), (620, 1666)),
    ("3", "三间",   "隙后小坪", (390, 1540), (620, 1524)),
    ("4", "合谷",   "两山合谷", (342, 1446), (620, 1450)),
    ("5", "阳溪",   "腕上浅溪", (300, 1335), (620, 1340)),
    ("6", "偏历",   "旁出小径", (285, 966),  (620, 966)),
    ("7", "温溜",   "暖流急处", (285, 720),  (620, 720)),
    ("8", "下廉",   "下缘石棱", (300, 346),  (620, 346)),
    ("9", "上廉",   "上缘石棱", (310, 223),  (620, 232)),
    ("10", "手三里", "三里一程", (320, 100),  (620, 108)),
]

# ---------------- 屏二：肘至鼻旁 ----------------
S2 = [
    ("11", "曲池",  "曲处成池", (340, 1465), (720, 1500)),
    ("12", "肘髎",  "肘后石孔", (350, 1355), (720, 1370)),
    ("13", "手五里", "五里一关", (365, 1120), (720, 1120)),
    ("14", "臂臑",  "臂上高台", (390, 660),  (720, 760)),
    ("15", "肩髃",  "肩头石台", (450, 425),  (720, 645)),
    ("16", "巨骨",  "巨骨横梁", (500, 355),  (720, 530)),
    ("17", "天鼎",  "天边一鼎", (340, 330),  (720, 415)),
    ("18", "扶突",  "扶摇突起", (330, 270),  (720, 300)),
    ("19", "口禾髎", "禾间小孔", (132, 94),   (720, 205)),
    ("20", "迎香",  "香气来处", (137, 72),   (720, 62)),
]


def soften(img, box, r=22, feather=10):
    """把一块区域高斯柔化，用来抹掉模型自带的杂散光点。"""
    region = img.crop(box).filter(ImageFilter.GaussianBlur(r))
    w, h = box[2] - box[0], box[3] - box[1]
    mask = Image.new("L", (w, h), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([10, 10, w - 10, h - 10], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(feather))
    img.paste(region, (box[0], box[1]), mask)


def build(screen):
    if screen == 1:
        src = os.path.join(BASE, "直版_屏一底.png")
        out = os.path.join(OUT, "直版_屏一_手阳明大肠经·手与前臂.png")
        table, path = S1, [p[3] for p in S1] + [(330, 0)]
        title, subtitle = "手阳明大肠经", "其一　起于食指　上至前臂"
        title_xy, sub_xy, note_xy = (620, 1880), (626, 1962), (626, 2008)
        backing = False
    else:
        src = os.path.join(BASE, "直版_屏二底.png")
        out = os.path.join(OUT, "直版_屏二_手阳明大肠经·肘至鼻旁.png")
        table, path = S2, [(137, 72), (132, 94), (142, 126), (176, 160),
                           (230, 204), (288, 246), (330, 272), (340, 330), (500, 355), (450, 425),
                           (390, 660), (365, 1120), (350, 1355), (340, 1465), (330, 1570)]
        title, subtitle = "手阳明大肠经", "其二　上肩入面　终于迎香"
        title_xy, sub_xy, note_xy = (720, 1680), (726, 1762), (726, 1808)
        backing = True

    img = Image.open(src).convert("RGBA")
    draw_line(img, path)
    small = {"迎香", "口禾髎"}
    for num, name, four, p, _ in table:
        draw_dot(img, p, 9 if name in small else 13)
    for num, name, four, p, l in table:
        draw_label(img, p, l, num, name, four, backing)

    d = ImageDraw.Draw(img)
    d.text(title_xy, title, font=F_TITLE, fill=INK)
    d.text(sub_xy, subtitle, font=F_SUB, fill=FOUR)
    d.text(note_xy, "循行示意图 · 不作取穴与诊疗依据", font=F_NOTE, fill=NOTE)

    img.convert("RGB").save(out, quality=95)
    print("saved", out, img.size)


build(1)
build(2)
