# -*- coding: utf-8 -*-
"""手阳明大肠经 · 两屏穴位拟景图：在底图上排线、点穴、楷体标名。"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE = r"D:\wxl\视频分析\经络就在身边\第02期 手阳明大肠经\素材"
OUT = r"D:\wxl\视频分析\经络就在身边\第02期 手阳明大肠经\制作"

KAI = r"C:\Windows\Fonts\simkai.ttf"
MSYH = r"C:\Windows\Fonts\msyhbd.ttc"

INK = (20, 61, 61)          # 黛青
NUM = (140, 122, 82)        # 暗金
SEP = (201, 169, 106)       # 浅金
FOUR = (85, 114, 106)       # 灰青
LINE = (110, 139, 130, 120)
GOLDLINE = (232, 200, 125, 210)
CINNABAR = (180, 65, 39, 130)
NOTE = (107, 124, 116)

F_NAME = ImageFont.truetype(KAI, 46)
F_FOUR = ImageFont.truetype(KAI, 32)
F_NUM = ImageFont.truetype(MSYH, 24)
F_TITLE = ImageFont.truetype(KAI, 72)
F_SUB = ImageFont.truetype(KAI, 30)
F_NOTE = ImageFont.truetype(MSYH, 24)


def smooth_path(pts, n=18):
    """Catmull-Rom 插值，让线走成柔和的曲线。"""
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
    """超采样画柔和的金色经络线 + 朱砂中轴。"""
    w, h = img.size
    layer = Image.new("RGBA", (w * ss, h * ss), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    sp = [(x * ss, y * ss) for x, y in smooth_path(pts)]
    d.line(sp, fill=GOLDLINE, width=9 * ss, joint="curve")
    d.line(sp, fill=CINNABAR, width=3 * ss, joint="curve")
    layer = layer.resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.6))
    img.alpha_composite(layer)


def draw_dot(img, xy):
    d = ImageDraw.Draw(img)
    x, y = xy
    d.ellipse([x - 15, y - 15, x + 15, y + 15], fill=(243, 201, 105, 70))
    d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(255, 226, 152, 235))
    d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(255, 252, 240, 255))


def draw_label(img, xy, lxy, num, name, four, align_right=False, backing=False):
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
    if align_right:
        px -= total
    if backing:
        d.rounded_rectangle([px - 14, py - 26, px + total + 10, py + 58],
                            radius=10, fill=(252, 243, 218, 205))
    # 引线：从穴位点到标签文字左端
    d.line([(xy[0], xy[1]), (px - 12, py + 16)], fill=LINE, width=2)
    cx = px
    for (txt, f, col), wd in zip(seg, widths):
        b = d.textbbox((0, 0), txt, font=f)
        d.text((cx, py + 18 - (b[3] - b[1]) / 2 - b[1]), txt, font=f, fill=col)
        cx += wd


# ---------------- 屏一：手与前臂 ----------------
S1 = [
    ("1", "商阳",   "指端初阳", (322, 1495), (700, 1450)),
    ("2", "二间",   "一隙微光", (295, 1380), (700, 1390)),
    ("3", "三间",   "隙后小坪", (270, 1235), (700, 1240)),
    ("4", "合谷",   "两山合谷", (255, 1180), (700, 1140)),
    ("5", "阳溪",   "腕上浅溪", (270, 1035), (700, 1010)),
    ("6", "偏历",   "旁出小径", (250, 755),  (700, 760)),
    ("7", "温溜",   "暖流急处", (245, 570),  (700, 570)),
    ("8", "下廉",   "下缘石棱", (250, 385),  (700, 385)),
    ("9", "上廉",   "上缘石棱", (255, 195),  (700, 200)),
    ("10", "手三里", "三里一程", (280, 85),   (700, 90)),
]

# ---------------- 屏二：肘至鼻旁 ----------------
S2 = [
    ("11", "曲池",  "曲处成池", (500, 1445), (60, 1520)),
    ("12", "肘髎",  "肘后石孔", (518, 1362), (60, 1385)),
    ("13", "手五里", "五里一关", (548, 1152), (60, 1150)),
    ("14", "臂臑",  "臂上高台", (606, 792),  (60, 800)),
    ("15", "肩髃",  "肩头石台", (832, 572),  (980, 790)),
    ("16", "巨骨",  "巨骨横梁", (942, 505),  (980, 690)),
    ("17", "天鼎",  "天边一鼎", (868, 380),  (1000, 372)),
    ("18", "扶突",  "扶摇突起", (845, 325),  (1000, 244)),
    ("19", "口禾髎", "禾间小孔", (656, 106),  (60, 190)),
    ("20", "迎香",  "香气来处", (650, 82),   (60, 72)),
]


def build(screen):
    if screen == 1:
        src = os.path.join(BASE, "屏一_底图.png")
        out = os.path.join(OUT, "屏一_手阳明大肠经·手与前臂.png")
        table, path = S1, [p[3] for p in S1] + [(292, 0)]
        title, subtitle = "手阳明大肠经", "其一　起于食指　上至前臂"
        note = "循行示意图 · 不作取穴与诊疗依据"
        title_xy, sub_xy, note_xy = (700, 1512), (706, 1596), (706, 1650)
        align = False
        backing = False
    else:
        src = os.path.join(BASE, "屏二_底图.png")
        out = os.path.join(OUT, "屏二_手阳明大肠经·肘至鼻旁.png")
        table, path = S2, [(650, 82), (656, 106), (672, 132), (720, 168), (780, 208), (828, 272),
                           (845, 325), (868, 380), (942, 505), (832, 572),
                           (606, 792), (548, 1152), (518, 1362), (500, 1445), (486, 1560)]
        title, subtitle = "手阳明大肠经", "其二　上肩入面　终于迎香"
        note = "循行示意图 · 不作取穴与诊疗依据"
        title_xy, sub_xy, note_xy = (818, 1520), (824, 1604), (824, 1660)
        backing = True
        align = False

    img = Image.open(src).convert("RGBA")
    draw_line(img, path)
    for _, _, _, p, _ in table:
        draw_dot(img, p)
    for num, name, four, p, l in table:
        draw_label(img, p, l, num, name, four, align, backing)

    d = ImageDraw.Draw(img)
    d.text(title_xy, title, font=F_TITLE, fill=INK)
    d.text(sub_xy, subtitle, font=F_SUB, fill=FOUR)
    d.text(note_xy, note, font=F_NOTE, fill=NOTE)

    img.convert("RGB").save(out, quality=95)
    print("saved", out, img.size)


build(1)
build(2)
