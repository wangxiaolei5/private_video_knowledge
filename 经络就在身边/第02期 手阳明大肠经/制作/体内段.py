# -*- coding: utf-8 -*-
"""
第 02 期 · 体内段人偶图（2-3 场 / 2-5 SHOT004）
在瓷白人偶上叠：胸腹淡墨团、体内细线、上下微亮
"""
import os
from PIL import Image, ImageDraw, ImageFilter

OUT = r"D:\wxl\视频分析\经络就在身边\第02期 手阳明大肠经\制作\画面"
SRC = os.path.join(OUT, "人偶_瓷白.png")

INK = (108, 132, 122)
WARM = (255, 216, 158)


def soft_blob(size, center, radii, color, alpha, blur=46):
    lay = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    cx, cy = center
    rx, ry = radii
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=color + (alpha,))
    return lay.filter(ImageFilter.GaussianBlur(blur))


def soft_line(size, pts, color, width, alpha, blur=7):
    lay = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.line(pts, fill=color + (alpha,), width=width, joint="curve")
    return lay.filter(ImageFilter.GaussianBlur(blur))


def base():
    return Image.open(SRC).convert("RGBA")


# ---------------------------------------------------------------- 2-3 SHOT001
def chest_belly_ink():
    im = base()
    im = Image.alpha_composite(im, soft_blob(im.size, (576, 520), (124, 92), INK, 48))
    im = Image.alpha_composite(im, soft_blob(im.size, (572, 880), (108, 100), INK, 42))
    im.convert("RGB").save(os.path.join(OUT, "人偶_胸腹起墨.png"))
    return im


# ---------------------------------------------------------------- 2-3 SHOT002-004
def two_lines():
    im = base()
    # 属肺，下络大肠：胸下缘往下，绕腹停住
    a = [(580, 604), (582, 700), (596, 792), (612, 872), (600, 926)]
    # 属大肠，络肺：腹往上，回胸停住
    b = [(538, 938), (528, 860), (514, 782), (506, 700), (520, 612)]
    im = Image.alpha_composite(im, soft_line(im.size, a, (44, 106, 104), 6, 112))
    im = Image.alpha_composite(im, soft_line(im.size, b, (44, 106, 104), 6, 112))
    im.convert("RGB").save(os.path.join(OUT, "人偶_上下两线.png"))
    return im


# ---------------------------------------------------------------- 2-5 SHOT004
def both_glow():
    im = base()
    im = Image.alpha_composite(im, soft_blob(im.size, (576, 520), (116, 86), WARM, 80))
    im = Image.alpha_composite(im, soft_blob(im.size, (572, 876), (104, 94), WARM, 72))
    im = Image.alpha_composite(im, soft_line(im.size, [(576, 606), (576, 812)], WARM, 7, 120, blur=4))
    im.convert("RGB").save(os.path.join(OUT, "人偶_上下微亮.png"))
    return im


if __name__ == "__main__":
    for fn in (chest_belly_ink, two_lines, both_glow):
        im = fn()
        print("saved", fn.__name__, im.size)


