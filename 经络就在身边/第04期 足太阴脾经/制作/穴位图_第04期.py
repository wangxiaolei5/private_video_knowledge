# -*- coding: utf-8 -*-
"""第04期 足太阴脾经 · 穴位与结构图（10 张，1152×2048）

坐标依据（网格核对后实测）：
  足内侧底图：大趾甲内侧角(104,1128)、第1跖趾关节(≈250,1140)、
              跖骨头后(≈322,1078)、跖骨基底前(≈404,1046)、内踝前(≈470,1855)
  小腿内侧底图：膝眼(≈700)、内踝尖(≈470,1855)，1寸≈77px；胫骨后缘 x≈505
  大腿内侧底图：髌底(≈1290)、腿根(≈420)，1寸≈62px
  人偶图（1152×2047）：中线 x≈573，脐 y≈880，1寸≈19px
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(r"D:\wxl\视频分析\经络就在身边\第04期 足太阴脾经\制作")
PIC = BASE / "画面"
KAI = ImageFont.truetype(r"C:\Windows\Fonts\simkai.ttf", 40)
KI2 = ImageFont.truetype(r"C:\Windows\Fonts\simkai.ttf", 34)
FANG = ImageFont.truetype(r"C:\Windows\Fonts\simfang.ttf", 30)
PAPER = (252, 243, 218)
GOLD = (206, 158, 88)
DEEP = (150, 96, 40)
ZHU = (150, 44, 22)
GREEN = (58, 92, 88)
JADE = (33, 111, 102)
DIS = "循行示意图 · 不作取穴与诊疗依据"


def dot(d, x, y, r=9):
    d.ellipse([x - r - 5, y - r - 5, x + r + 5, y + r + 5], outline=(214, 168, 96), width=2)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(240, 196, 122), outline=DEEP, width=2)
    d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(255, 248, 226))


def dash(d, a, b, color=(206, 158, 88, 195), w=3, seg=15):
    (x1, y1), (x2, y2) = a, b
    n = max(2, int(((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5 / seg))
    for k in range(0, n, 2):
        t1, t2 = k / n, min(1.0, (k + 1) / n)
        d.line([(x1 + (x2 - x1) * t1, y1 + (y2 - y1) * t1),
                (x1 + (x2 - x1) * t2, y1 + (y2 - y1) * t2)], fill=color, width=w)


def solid(d, pts, color=(206, 158, 88, 220), w=4):
    d.line(pts, fill=color, width=w, joint="curve")


def txt(d, s, x, y, font, color=ZHU, halo=PAPER, anchor="la"):
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)):
        d.text((x + dx, y + dy), s, font=font, fill=halo, anchor=anchor)
    d.text((x, y), s, font=font, fill=color, anchor=anchor)


def dis(d):
    txt(d, DIS, 1110, 2000, FANG, (128, 118, 94), anchor="ra")


def glow_patch(im, cx, cy, r, alpha=120, color=(240, 196, 122)):
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    steps = 46
    for i in range(steps, 0, -1):
        k = i / steps
        a = int(alpha * (1 - k) ** 1.7)
        rr = r * k
        d.ellipse([cx - rr, cy - rr * 0.92, cx + rr, cy + rr * 0.92],
                  fill=color + (a,))
    return Image.alpha_composite(im.convert("RGBA"), lay)


# ---------- 1. 足内侧四穴（2.4 倍局部） ----------
def foot4():
    src = Image.open(PIC / "足内侧底图.png").convert("RGB")
    box = (60, 960, 520, 1300)
    crop = src.crop(box)
    z = 2.4
    crop = crop.resize((int(crop.width * z), int(crop.height * z)), Image.LANCZOS)
    canvas = Image.new("RGB", (1152, 2048), PAPER)
    ox, oy = (1152 - crop.width) // 2, 560
    canvas.paste(crop, (ox, oy))
    d = ImageDraw.Draw(canvas)
    d.rectangle([ox, oy, ox + crop.width, oy + crop.height], outline=GOLD, width=3)
    pts = {"隐白": (96, 1206), "大都": (233, 1225), "太白": (300, 1237), "公孙": (367, 1254)}
    px = {k: (ox + (v[0] - box[0]) * z, oy + (v[1] - box[1]) * z) for k, v in pts.items()}
    seq = ["隐白", "大都", "太白", "公孙"]
    for i in range(3):
        dash(d, px[seq[i]], px[seq[i + 1]], w=3)
    for n in seq:
        dot(d, *px[n], r=10)
    txt(d, "隐白", px["隐白"][0] + 4, px["隐白"][1] + 40, KAI)
    txt(d, "大都", px["大都"][0] - 18, px["大都"][1] - 66, KAI)
    txt(d, "太白", px["太白"][0] + 20, px["太白"][1] - 68, KAI)
    txt(d, "公孙", px["公孙"][0] + 26, px["公孙"][1] - 66, KAI)
    txt(d, "足内侧段　二点四倍局部", 84, 300, KAI, GREEN)
    txt(d, "隐白·大趾甲内侧角　大都·跖趾关节远端", 84, 1560, FANG, GREEN)
    txt(d, "太白·跖骨头后下方　公孙·跖骨基底前下方", 84, 1616, FANG, GREEN)
    txt(d, "二十一穴 · 一侧", 1068, 1650, KI2, (120, 110, 90), anchor="ra")
    dis(d)
    canvas.save(PIC / "足内侧_四穴.png")
    print("ok 足内侧_四穴")


# ---------- 2. 内踝段（三阴交、漏谷、地机、阴陵泉） ----------
def shank():
    src = Image.open(PIC / "小腿内侧底图.png").convert("RGBA")
    lay = Image.new("RGBA", src.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    pts = {"阴陵泉": (492, 735), "地机": (505, 966), "漏谷": (505, 1393), "三阴交": (505, 1624)}
    seq = ["阴陵泉", "地机", "漏谷", "三阴交"]
    for i in range(3):
        dash(d, pts[seq[i]], pts[seq[i + 1]], w=3)
    dash(d, pts["三阴交"], (472, 1800), color=(206, 158, 88, 140), w=2, seg=12)
    dash(d, (472, 1800), (470, 1855), color=(160, 150, 120, 150), w=2, seg=10)
    for n in seq:
        dot(d, *pts[n], r=10)
    txt(d, "阴陵泉", pts["阴陵泉"][0] + 30, pts["阴陵泉"][1] - 26, KAI)
    txt(d, "地机", pts["地机"][0] + 30, pts["地机"][1] - 26, KAI)
    txt(d, "漏谷", pts["漏谷"][0] + 30, pts["漏谷"][1] - 26, KAI)
    txt(d, "三阴交", pts["三阴交"][0] + 30, pts["三阴交"][1] - 24, KAI)
    txt(d, "内踝尖", 380, 1836, FANG, (120, 110, 90), anchor="ra")
    txt(d, "三寸", 528, 1690, FANG, GREEN)
    txt(d, "内踝段　胫骨后缘", 84, 300, KAI, GREEN)
    txt(d, "阴陵泉·胫骨内侧髁下凹陷　地机·阴陵泉下三寸", 84, 1890, FANG, GREEN)
    txt(d, "漏谷·内踝上六寸　三阴交·内踝尖上三寸", 84, 1944, FANG, GREEN)
    out = Image.alpha_composite(src, lay).convert("RGB")
    d2 = ImageDraw.Draw(out)
    dis(d2)
    out.save(PIC / "内踝_三阴交段.png")
    print("ok 内踝_三阴交段")


# ---------- 3. 膝股两穴 ----------
def thigh():
    src = Image.open(PIC / "大腿内侧底图.png").convert("RGBA")
    lay = Image.new("RGBA", src.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    pts = {"血海": (400, 1166), "箕门": (430, 794)}
    dash(d, pts["血海"], pts["箕门"], w=3)
    dash(d, pts["血海"], (392, 1286), color=(206, 158, 88, 150), w=2, seg=12)
    for n in pts:
        dot(d, *pts[n], r=10)
    txt(d, "血海", pts["血海"][0] + 28, pts["血海"][1] - 24, KAI)
    txt(d, "箕门", pts["箕门"][0] + 28, pts["箕门"][1] - 24, KAI)
    txt(d, "二寸", 500, 1210, FANG, GREEN)
    txt(d, "膝股段　大腿内侧", 84, 300, KAI, GREEN)
    txt(d, "血海·髌底内上二寸　箕门·髌底上八寸", 84, 1890, FANG, GREEN)
    txt(d, "阴陵泉在膝下胫骨内侧凹陷，见上一图", 84, 1944, FANG, GREEN)
    out = Image.alpha_composite(src, lay).convert("RGB")
    d2 = ImageDraw.Draw(out)
    dis(d2)
    out.save(PIC / "膝股_三穴.png")
    print("ok 膝股_三穴")


# ---------- 4. 双线交叉 八寸 ----------
def cross8():
    src = Image.open(PIC / "小腿内侧底图.png").convert("RGBA")
    lay = Image.new("RGBA", src.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    y8 = 1239
    # 脾：从后（右）走到前（左）
    solid(d, [(492, 1800), (508, 1500), (520, y8 + 60), (486, y8 - 55), (452, 1120)], (206, 158, 88, 230), 5)
    # 肝：从前（左）退到后（右）
    dash(d, (446, 1800), (452, 1500), color=(60, 130, 140, 210), w=4, seg=18)
    dash(d, (452, 1500), (486, y8 + 55), color=(60, 130, 140, 210), w=4, seg=18)
    dash(d, (486, y8 + 55), (530, y8 - 60), color=(60, 130, 140, 210), w=4, seg=18)
    dash(d, (530, y8 - 60), (556, 1120), color=(60, 130, 140, 210), w=4, seg=18)
    # 交叉弧
    d.arc([436, y8 - 78, 566, y8 + 78], 200, 340, fill=(170, 90, 60, 220), width=4)
    d.line([(404, y8), (368, y8)], fill=(170, 90, 60, 200), width=3)
    txt(d, "八寸", 300, y8 - 26, KAI, ZHU, anchor="ra")
    txt(d, "内踝尖上八寸", 300, y8 + 30, FANG, GREEN, anchor="ra")
    txt(d, "脾经 · 走到前", 596, 1148, KI2, DEEP)
    txt(d, "肝经 · 退到后", 596, 1196, KI2, (40, 110, 120))
    txt(d, "只标交叉一次，不画箭头", 84, 1930, FANG, (120, 110, 90))
    out = Image.alpha_composite(src, lay).convert("RGB")
    d2 = ImageDraw.Draw(out)
    txt(d2, "内踝上八寸　两线交叉", 84, 300, ImageFont.truetype(r"C:\Windows\Fonts\simkai.ttf", 40), GREEN)
    dis(d2)
    out.save(PIC / "双线交叉_八寸.png")
    print("ok 双线交叉_八寸")


# ---------- 5. 内外两线并置 ----------
def pair():
    src = Image.open(PIC / "小腿内侧底图.png").convert("RGBA")
    lay = Image.new("RGBA", src.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    # 胃经（外，实线）
    solid(d, [(430, 660), (418, 900), (404, 1200), (396, 1500), (392, 1720)], (176, 120, 60, 225), 5)
    # 脾经（里，虚线）
    dash(d, (520, 700), (516, 1000), color=(206, 158, 88, 230), w=4, seg=18)
    dash(d, (516, 1000), (508, 1300), color=(206, 158, 88, 230), w=4, seg=18)
    dash(d, (508, 1300), (500, 1600), color=(206, 158, 88, 230), w=4, seg=18)
    txt(d, "胃经 · 腿前面", 330, 880, KI2, (150, 96, 40), anchor="ra")
    txt(d, "脾经 · 腿里侧", 560, 1180, KI2, DEEP)
    txt(d, "中间隔着一段骨头", 576, 1300, FANG, GREEN)
    txt(d, "实线为胃经（前）　虚线为脾经（里）", 84, 1930, FANG, GREEN)
    out = Image.alpha_composite(src, lay).convert("RGB")
    d2 = ImageDraw.Draw(out)
    txt(d2, "一条在外，一条在里", 84, 300, KAI, GREEN)
    dis(d2)
    out.save(PIC / "内外两线并置.png")
    print("ok 内外两线并置")


# ---------- 6. 腹段五穴 ----------
def abdomen():
    src = Image.open(PIC / "复用_人偶_胸腹起墨.png").convert("RGBA")
    lay = Image.new("RGBA", src.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    pts = {"冲门": (640, 980), "府舍": (649, 937), "腹结": (649, 905), "大横": (649, 880), "腹哀": (649, 823)}
    seq = ["冲门", "府舍", "腹结", "大横", "腹哀"]
    for i in range(4):
        dash(d, pts[seq[i]], pts[seq[i + 1]], w=3)
    for n in seq:
        dot(d, *pts[n], r=9)
        dot(d, 1152 - pts[n][0], pts[n][1], r=9)
    for n, yy in (("腹哀", 786), ("大横", 868), ("腹结", 942), ("府舍", 1012), ("冲门", 1082)):
        x0, y0 = pts[n]
        d.line([(x0 + 14, y0), (660, yy + 22)], fill=(206, 158, 88, 170), width=2)
        txt(d, n, 668, yy, KI2)
    txt(d, "脐", 576, 786, KI2, GREEN, anchor="ma")
    d.line([(576, 812), (573, 872)], fill=(90, 120, 110, 170), width=2)
    txt(d, "旁开四寸", 84, 1010, FANG, GREEN)
    txt(d, "腹段五穴　冲门在腹股沟，大横在脐旁四寸", 84, 1890, FANG, GREEN)
    out = Image.alpha_composite(src, lay).convert("RGB")
    d2 = ImageDraw.Draw(out)
    txt(d2, "入腹　属脾络胃", 84, 300, KAI, GREEN)
    dis(d2)
    out.save(PIC / "腹段_五穴.png")
    print("ok 腹段_五穴")


# ---------- 7. 胸胁五穴 ----------
def chest():
    src = Image.open(PIC / "复用_人偶_胸腹起墨.png").convert("RGBA")
    lay = Image.new("RGBA", src.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    pts = {"周荣": (678, 564), "胸乡": (678, 596), "天溪": (678, 628), "食窦": (678, 660), "大包": (700, 682)}
    seq = ["周荣", "胸乡", "天溪", "食窦"]
    for i in range(3):
        dash(d, pts[seq[i]], pts[seq[i + 1]], w=3)
    dash(d, pts["食窦"], pts["大包"], w=3)
    for n in seq + ["大包"]:
        dot(d, *pts[n], r=9)
        dot(d, 1152 - pts[n][0], pts[n][1], r=9)
    for n, yy in (("周荣", 526), ("胸乡", 598), ("天溪", 670), ("食窦", 742), ("大包", 812)):
        x0, y0 = pts[n]
        d.line([(x0 + 14, y0), (716, yy + 24)], fill=(206, 158, 88, 170), width=2)
        txt(d, n, 724, yy, KI2)
    txt(d, "旁开六寸　第二至第五肋间", 84, 1890, FANG, GREEN)
    txt(d, "大包·腋中线上第六肋间（脾之大络）", 84, 1944, FANG, GREEN)
    out = Image.alpha_composite(src, lay).convert("RGB")
    d2 = ImageDraw.Draw(out)
    txt(d2, "胸胁段　五个穴", 84, 300, KAI, GREEN)
    dis(d2)
    out.save(PIC / "胸胁_五穴.png")
    print("ok 胸胁_五穴")


# ---------- 8. 胸胁一片（大包） ----------
def chest_field():
    src = Image.open(PIC / "复用_人偶_胸腹起墨.png").convert("RGBA")
    src = glow_patch(src, 700, 660, 150, 132)
    lay = Image.new("RGBA", src.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    dot(d, 700, 660, r=9)
    dot(d, 1152 - 700, 660, r=8)
    txt(d, "大包", 726, 676, KI2)
    txt(d, "腋下三寸", 566, 600, FANG, GREEN, anchor="ra")
    txt(d, "一片，不是一条", 556, 716, FANG, GREEN, anchor="ra")
    txt(d, "渊腋，穴名，在腋中线上", 84, 1930, FANG, (120, 110, 90))
    out = Image.alpha_composite(src, lay).convert("RGB")
    d2 = ImageDraw.Draw(out)
    txt(d2, "脾之大络　布胸胁", 84, 300, KAI, GREEN)
    dis(d2)
    out.save(PIC / "胸胁一片_大包.png")
    print("ok 胸胁一片_大包")


# ---------- 9. 体内 属脾络胃 ----------
def inside():
    src = Image.open(PIC / "复用_人偶_胸腹起墨.png").convert("RGBA")
    lay = Image.new("RGBA", src.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    line = [(649, 985), (646, 950), (650, 912), (654, 886)]
    dash(d, line[0], line[1], color=(214, 168, 96, 230), w=5)
    dash(d, line[1], line[2], color=(214, 168, 96, 230), w=5)
    dash(d, line[2], line[3], color=(214, 168, 96, 230), w=5)
    d.ellipse([616, 842, 688, 886], outline=(180, 96, 60), width=4)
    txt(d, "脾", 632, 848, KAI, ZHU)
    dash(d, (622, 846), (614, 830), color=(180, 96, 60, 215), w=4)
    d.ellipse([556, 782, 628, 834], outline=(190, 120, 60), width=4)
    txt(d, "胃", 576, 790, KAI, DEEP)
    txt(d, "入腹", 566, 946, FANG, GREEN, anchor="ra")
    txt(d, "属脾", 698, 850, FANG, GREEN)
    txt(d, "络胃", 540, 786, FANG, GREEN, anchor="ra")
    txt(d, "与胃经「属胃络脾」正好倒过来", 84, 1930, FANG, GREEN)
    out = Image.alpha_composite(src, lay).convert("RGB")
    d2 = ImageDraw.Draw(out)
    txt(d2, "入腹　属脾络胃", 84, 300, KAI, GREEN)
    dis(d2)
    out.save(PIC / "体内_属脾络胃.png")
    print("ok 体内_属脾络胃")


# ---------- 10. 支者注心中 ----------
def branch_heart():
    src = Image.open(PIC / "复用_人偶_胸腹起墨.png").convert("RGBA")
    lay = Image.new("RGBA", src.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.ellipse([556, 782, 628, 834], outline=(190, 120, 60), width=4)
    txt(d, "胃", 576, 790, KAI, DEEP)
    dash(d, (596, 776), (600, 748), color=(214, 168, 96, 230), w=5)
    dash(d, (600, 748), (610, 714), color=(214, 168, 96, 230), w=5)
    dash(d, (610, 714), (620, 690), color=(214, 168, 96, 230), w=5)
    dash(d, (546, 762), (700, 762), color=(120, 130, 120, 170), w=3, seg=12)
    d.ellipse([596, 636, 660, 690], outline=(170, 70, 60), width=4)
    txt(d, "心", 618, 646, KAI, (160, 60, 40))
    txt(d, "穿膈", 712, 748, FANG, GREEN)
    txt(d, "注心中", 672, 654, FANG, GREEN)
    txt(d, "支者：复从胃，别上膈，注心中", 84, 1890, FANG, GREEN)
    txt(d, "「心脾两虚」是后世证名，不是经穴定位", 84, 1944, FANG, GREEN)
    out = Image.alpha_composite(src, lay).convert("RGB")
    d2 = ImageDraw.Draw(out)
    txt(d2, "其支者　注心中", 84, 300, KAI, GREEN)
    dis(d2)
    out.save(PIC / "体内_支者注心中.png")
    print("ok 体内_支者注心中")


foot4()
shank()
thigh()
cross8()
pair()
abdomen()
chest()
chest_field()
inside()
branch_heart()
print("done")
