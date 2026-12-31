# -*- coding: utf-8 -*-
"""补画三张：
1 人偶_上下微亮（两条路各带一点亮）
2 前臂三点_肺经（云门-尺泽-太渊，三点一线）
3 缺盆过路口（屏二上加朱砂虚线圈）
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1152, 2047
OUT = r"D:\wxl\视频分析\经络就在身边\第02期 手阳明大肠经\制作\画面"
PROJ = r"D:\wxl\视频分析\经络就在身边\第02期 手阳明大肠经\制作"
EP1 = r"D:\wxl\视频分析\经络就在身边\第01期 手太阴肺经·分镜画面"
KAI = "C:/Windows/Fonts/simkai.ttf"

ZHU = (180, 65, 39)
DAI = (20, 61, 61)
GOLD = (255, 200, 120)
QING = (40, 112, 108)


def kai(s):
    return ImageFont.truetype(KAI, s)


def glow(base, pts, color, width=5, alpha=150, blur=9):
    lay = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.line(pts, fill=color + (alpha,), width=width, joint="curve")
    lay = lay.filter(ImageFilter.GaussianBlur(blur))
    out = Image.alpha_composite(base.convert("RGBA"), lay)
    hard = Image.new("RGBA", base.size, (0, 0, 0, 0))
    dh = ImageDraw.Draw(hard)
    dh.line(pts, fill=color + (min(255, alpha + 70),), width=max(2, width - 2), joint="curve")
    out = Image.alpha_composite(out, hard)
    return out


def dot(base, xy, r=13, color=GOLD):
    lay = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    x, y = xy
    for rr, a in ((r * 3, 46), (r * 2, 80), (r * 1.35, 120)):
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=color + (a,))
    lay = lay.filter(ImageFilter.GaussianBlur(6))
    out = Image.alpha_composite(base.convert("RGBA"), lay)
    d2 = ImageDraw.Draw(out)
    d2.ellipse([x - r, y - r, x + r, y + r], fill=(255, 246, 226, 255), outline=color + (255,), width=3)
    return out


# ---------------------------------------------------------- 1 上下微亮
def body_glow():
    im = Image.open(os.path.join(OUT, "人偶_上下两线.png")).convert("RGBA")
    down_path = [(586, 892), (584, 830), (590, 770), (600, 716), (612, 668)]
    up_path = [(548, 905), (552, 846), (556, 792), (562, 744), (568, 700)]
    im = glow(im, down_path, GOLD, width=7, alpha=175, blur=11)
    im = glow(im, up_path, QING, width=7, alpha=175, blur=11)
    d = ImageDraw.Draw(im)
    f = kai(30)
    d.text((128, 600), "下行", font=f, fill=(168, 120, 62))
    d.text((128, 690), "上行", font=f, fill=(34, 104, 100))
    d.text((110, 1930), "循行示意图 · 不作取穴与诊疗依据", font=kai(30), fill=(150, 148, 136))
    im.convert("RGB").save(os.path.join(OUT, "人偶_上下微亮.png"))
    return im


# ---------------------------------------------------------- 2 前臂三点
def arm_three():
    src = Image.open(os.path.join(EP1, "09_1-3_人偶中焦.png")).convert("RGB")
    im = src.resize((W, H), Image.LANCZOS).convert("RGBA")
    # 它右臂（画面左）内侧三点：云门-尺泽-太渊
    pts = [(330, 700), (302, 796), (292, 848), (280, 906)]
    im = glow(im, pts, QING, width=5, alpha=150, blur=10)
    for p in ((302, 796), (292, 848), (280, 906)):
        im = dot(im, p, r=12)
    d = ImageDraw.Draw(im)
    f = kai(34)
    fs = kai(30)
    d.text((188, 762), "尺泽", font=f, fill=DAI)
    d.text((150, 838), "列缺", font=f, fill=DAI)
    d.text((150, 916), "太渊", font=f, fill=DAI)
    d.text((112, 1400), "一条线，从胸走到手", font=fs, fill=(96, 94, 86))
    d.text((700, 316), "循行示意图 · 不作取穴与诊疗依据", font=kai(26), fill=(150, 148, 136))
    im.convert("RGB").save(os.path.join(OUT, "前臂三点_肺经.png"))
    return im


# ---------------------------------------------------------- 3 缺盆过路口
def que_pen():
    import math
    src = Image.open(os.path.join(PROJ, "直版_屏二_手阳明大肠经·肘至鼻旁.png")).convert("RGB")
    im = Image.new("RGB", (W, H), (252, 243, 218))
    part = src.crop((280, 160, 640, 560)).resize((1080, 1200), Image.LANCZOS)
    im.paste(part, (36, 430))
    im = im.convert("RGBA")
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    # 放大倍率 x=1080/360=3, y=1200/400=3；原图缺盆约 (430,362)
    cx, cy, r = 36 + (430 - 280) * 3, 430 + (362 - 160) * 3, 118
    for a in range(0, 360, 12):
        x1 = cx + r * math.cos(math.radians(a))
        y1 = cy + r * math.sin(math.radians(a))
        x2 = cx + r * math.cos(math.radians(a + 7))
        y2 = cy + r * math.sin(math.radians(a + 7))
        d.line([(x1, y1), (x2, y2)], fill=ZHU + (245,), width=6)
    im = Image.alpha_composite(im, lay)
    d2 = ImageDraw.Draw(im)
    d2.text((92, 250), "缺盆", font=kai(60), fill=ZHU)
    d2.text((92, 336), "大肠从这里过，但它不是大肠的穴", font=kai(30), fill=ZHU)
    d2.text((92, 1860), "循行示意图 · 不作取穴与诊疗依据", font=kai(30), fill=(150, 148, 136))
    im.convert("RGB").save(os.path.join(OUT, "缺盆_过路口.png"))
    return im


# ---------------------------------------------------------- 4 钥匙：各在对方家里留一把
def keys():
    im = Image.open(os.path.join(OUT, "人偶_胸腹起墨.png")).convert("RGBA")
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    col = (196, 150, 74)

    def key(x, y, s):
        d.ellipse([x - s * .34, y - s * 1.05, x + s * .34, y - s * .33], outline=col + (255,), width=5)
        d.line([(x, y - s * .33), (x, y + s * .92)], fill=col + (255,), width=5)
        d.line([(x, y + s * .52), (x + s * .42, y + s * .52)], fill=col + (255,), width=5)
        d.line([(x, y + s * .82), (x + s * .32, y + s * .82)], fill=col + (255,), width=5)

    key(452, 604, 96)
    key(706, 806, 96)
    soft = lay.filter(ImageFilter.GaussianBlur(7))
    im = Image.alpha_composite(im, soft)
    im = Image.alpha_composite(im, lay)
    d2 = ImageDraw.Draw(im)
    # 米纸色衬块，避免字压在腿上
    blk = Image.new("RGBA", im.size, (0, 0, 0, 0))
    db = ImageDraw.Draw(blk)
    db.rounded_rectangle([296, 1286, 856, 1536], radius=18, fill=(252, 243, 218, 236))
    im = Image.alpha_composite(im, blk)
    d2 = ImageDraw.Draw(im)
    t = "相表里"
    f = kai(76)
    wd = d2.textlength(t, font=f)
    d2.text(((W - wd) / 2, 1304), t, font=f, fill=ZHU)
    f2 = kai(30)
    s2 = "各在对方家里，留了一把钥匙"
    wd2 = d2.textlength(s2, font=f2)
    d2.text(((W - wd2) / 2, 1432), s2, font=f2, fill=(110, 108, 98))
    d2.text((92, 1672), "循行示意图 · 不作取穴与诊疗依据", font=kai(28), fill=(150, 148, 136))
    im.convert("RGB").save(os.path.join(OUT, "钥匙_各留一把.png"))
    return im


if __name__ == "__main__":
    body_glow()
    arm_three()
    que_pen()
    keys()
    print("ok")




