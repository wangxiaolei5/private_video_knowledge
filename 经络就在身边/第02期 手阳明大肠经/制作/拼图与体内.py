# -*- coding: utf-8 -*-
"""
第 02 期 · 复用第 01 期素材与拼图
1) 双线并置（2-2 SHOT006）—— 复制 25_1-9_双色同臂
2) 体内段三张（2-3 / 2-5 SHOT004）—— 基于 09_1-3_人偶中焦
3) 前臂三点（2-6 SHOT005）—— 裁 13_1-4_十一穴 的臂部
4) 两屏并排（2-4 SHOT011）
5) 局部并排（2-6 SHOT006）
6) 桌面地图线（2-7 SHOT002）
"""
import os
import shutil
from PIL import Image, ImageDraw, ImageFont, ImageFilter

P1 = r"D:\wxl\视频分析\经络就在身边\第01期 手太阴肺经·分镜画面"
OUT = r"D:\wxl\视频分析\经络就在身边\第02期 手阳明大肠经\制作\画面"
PROJ = r"D:\wxl\视频分析\经络就在身边\第02期 手阳明大肠经\制作"
W, H = 1152, 2047

KAI = r"C:\Windows\Fonts\simkai.ttf"
PAPER = (252, 243, 218, 255)
DAI = (20, 61, 61, 255)
ZHU = (180, 65, 39, 255)
GREY = (150, 148, 136, 255)
WARM = (255, 216, 158)
INK = (108, 132, 122)


def kai(s):
    return ImageFont.truetype(KAI, s)


def blob(size, center, radii, color, alpha, blur=46):
    lay = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    cx, cy = center
    rx, ry = radii
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=color + (alpha,))
    return lay.filter(ImageFilter.GaussianBlur(blur))


def sl(size, pts, color, width, alpha, blur=7):
    lay = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.line(pts, fill=color + (alpha,), width=width, joint="curve")
    return lay.filter(ImageFilter.GaussianBlur(blur))


# ------------------------------------------------ 1 双线并置
def dup_two_line():
    src = os.path.join(P1, "25_1-9_双色同臂.png")
    dst = os.path.join(OUT, "双线并置_同臂两色.png")
    shutil.copyfile(src, dst)
    return Image.open(dst)


# ------------------------------------------------ 2 体内段
def body_base():
    return Image.open(os.path.join(P1, "09_1-3_人偶中焦.png")).convert("RGBA")


def body_ink():
    im = body_base()
    im = Image.alpha_composite(im, blob(im.size, (578, 596), (112, 76), INK, 44))
    im = Image.alpha_composite(im, blob(im.size, (574, 792), (104, 86), INK, 40))
    im.convert("RGB").save(os.path.join(OUT, "人偶_胸腹起墨.png"))
    return im


def body_lines():
    im = body_base()
    a = [(596, 656), (606, 726), (622, 786), (638, 828), (620, 862)]
    b = [(522, 862), (508, 800), (494, 750), (488, 700), (498, 658)]
    im = Image.alpha_composite(im, sl(im.size, a, (40, 112, 108), 3, 105, blur=4))
    im = Image.alpha_composite(im, sl(im.size, b, (40, 112, 108), 3, 105, blur=4))
    im.convert("RGB").save(os.path.join(OUT, "人偶_上下两线.png"))
    return im


def body_glow():
    im = body_base()
    im = Image.alpha_composite(im, blob(im.size, (578, 596), (108, 74), WARM, 82))
    im = Image.alpha_composite(im, blob(im.size, (574, 792), (100, 84), WARM, 74))
    im = Image.alpha_composite(im, sl(im.size, [(576, 662), (576, 748)], WARM, 7, 118, blur=4))
    im.convert("RGB").save(os.path.join(OUT, "人偶_上下微亮.png"))
    return im


# ------------------------------------------------ 3 前臂三点
def arm_points():
    src = Image.open(os.path.join(P1, "13_1-4_十一穴.png")).convert("RGB")
    box = (170, 360, 620, 1130)          # 肩前到手腕
    c = src.crop(box)
    c = c.resize((W, H), Image.LANCZOS)
    c.save(os.path.join(OUT, "前臂三点_肺经.png"))
    return c


# ------------------------------------------------ 4 两屏并排
def two_screens():
    im = Image.new("RGB", (W, H), (252, 243, 218))
    a = Image.open(os.path.join(PROJ, "直版_屏一_手阳明大肠经·手与前臂.png")).convert("RGB")
    b = Image.open(os.path.join(PROJ, "直版_屏二_手阳明大肠经·肘至鼻旁.png")).convert("RGB")
    tw, th = 440, 782
    a = a.resize((tw, th), Image.LANCZOS)
    b = b.resize((tw, th), Image.LANCZOS)
    im.paste(a, (44, 470))
    im.paste(b, (520, 470))
    d = ImageDraw.Draw(im)
    # 竖排"一侧二十穴"
    f = kai(56)
    y = 560
    for ch in "一侧二十穴":
        d.text((1004, y), ch, font=f, fill=ZHU)
        y += 70
    d.line([(60, 1360), (1092, 1360)], fill=(200, 176, 130), width=2)
    f2 = kai(46)
    t = "起于商阳　终于迎香"
    wd = sum(d.textlength(ch, font=f2) for ch in t)
    d.text(((W - wd) / 2, 1410), t, font=f2, fill=DAI)
    # 图注
    f3 = kai(32)
    for tx, x in (("屏一　商阳 — 手三里", 60), ("屏二　曲池 — 迎香", 600)):
        d.text((x, 1290), tx, font=f3, fill=GREY)
    d.text((80, 1930), "循行示意图 · 不作取穴与诊疗依据", font=kai(30), fill=GREY)
    im.save(os.path.join(OUT, "两屏并排_一侧二十穴.png"))
    return im


# ------------------------------------------------ 5 局部并排
def radial_dim(img, center, r1, r2, dark_alpha=112):
    """目标点周围保持原亮度，向外渐暗"""
    w, h = img.size
    mask = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(mask)
    cx, cy = center
    step = 4
    r = r2
    while r > r1:
        v = int(255 * (r - r1) / max(1, (r2 - r1)))
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=255 - v)
        r -= step
    d.ellipse([cx - r1, cy - r1, cx + r1, cy + r1], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(10))
    dark = Image.new("RGBA", (w, h), (26, 32, 30, dark_alpha))
    return Image.composite(img, dark, mask)


def local_crops():
    im = Image.new("RGB", (W, H), (252, 243, 218))
    a = Image.open(os.path.join(PROJ, "直版_屏一_手阳明大肠经·手与前臂.png")).convert("RGB")
    b = Image.open(os.path.join(PROJ, "直版_屏二_手阳明大肠经·肘至鼻旁.png")).convert("RGB")
    # 合谷 (342,1446) / 迎香 (137,72)
    ca = a.crop((242, 1316, 442, 1576)).resize((480, 620), Image.LANCZOS)
    cb = b.crop((0, 0, 300, 340)).resize((480, 620), Image.LANCZOS)
    ca = radial_dim(ca.convert("RGBA"), (240, 312), 130, 620, 62)
    cb = radial_dim(cb.convert("RGBA"), (219, 118), 120, 600, 62)
    im.paste(ca.convert("RGB"), (80, 700))
    im.paste(cb.convert("RGB"), (592, 700))
    d = ImageDraw.Draw(im)
    d.line([(568, 1010), (592, 1010)], fill=(206, 196, 172), width=3)
    f = kai(44)
    for tx, x in (("合谷", 80 + 240), ("迎香", 592 + 240)):
        wd = d.textlength(tx, font=f)
        d.text((x - wd / 2, 1350), tx, font=f, fill=ZHU)
    d.text((80, 1930), "循行示意图 · 不作取穴与诊疗依据", font=kai(30), fill=GREY)
    im.save(os.path.join(OUT, "局部并排_合谷迎香.png"))
    return im


# ------------------------------------------------ 6 桌面地图线
def desk_map_line():
    im = Image.open(os.path.join(OUT, "桌面全景_淡彩.png")).convert("RGBA")
    pts = [(176, 430), (272, 486), (392, 604), (432, 742), (356, 862), (292, 946)]
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.line(pts, fill=(255, 206, 128, 150), width=7, joint="curve")
    lay = lay.filter(ImageFilter.GaussianBlur(5))
    glow = lay.filter(ImageFilter.GaussianBlur(12))
    out = Image.alpha_composite(im, glow)
    out = Image.alpha_composite(out, lay)
    out.convert("RGB").save(os.path.join(OUT, "桌面_地图线.png"))
    return out


if __name__ == "__main__":
    for fn in (dup_two_line, body_ink, body_lines, body_glow,
               arm_points, two_screens, local_crops, desk_map_line):
        im = fn()
        print("saved", fn.__name__, im.size)


