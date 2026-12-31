# -*- coding: utf-8 -*-
"""
第 02 期 · 透明叠加层（供剪辑时压在实景画面上）
1) 叠加_相表里_天头单行   —— 2-1 SHOT005，压书页天头留白
2) 叠加_内与外_右侧竖排   —— 2-2 SHOT006，右侧竖排两列
3) 叠加_下期钩子_透明     —— 2-8 SHOT003，压在合上的书封面上
输出：与画面同宽 1152，RGBA
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1152, 2047
OUT = r"D:\wxl\视频分析\经络就在身边\第02期 手阳明大肠经\制作\画面"
KAI = r"C:\Windows\Fonts\simkai.ttf"

DAI = (20, 61, 61, 255)
ZHU = (180, 65, 39, 255)
GREY = (120, 118, 106, 255)


def kai(size):
    return ImageFont.truetype(KAI, size)


def hline(d, y, x0, x1, color):
    d.line([(x0, y), (x1, y)], fill=color, width=2)


def row_text(d, y, items, tracking=4, center=True, x_left=0):
    """items = [(text, font, color)]，同一行依次排，可混色"""
    widths = []
    for t, f, c in items:
        w = sum(d.textlength(ch, font=f) for ch in t)
        widths.append(w)
    total = sum(widths) + tracking * (len(items) - 1)
    x = (W - total) / 2 if center else x_left
    for (t, f, c), w in zip(items, widths):
        d.text((x, y), t, font=f, fill=c)
        x += w + tracking
    return total


def vtext(d, x, y, text, font, fill, gap=8):
    """竖排：逐字向下"""
    for ch in text:
        d.text((x, y), ch, font=font, fill=fill)
        y += font.size + gap
    return y


# ---------------------------------------------------------------- 1 天头单行
def over_biaoli():
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f1, f2 = kai(78), kai(78)
    row_text(d, 150, [("肺与大肠，", f1, DAI), ("相表里", f2, ZHU)], tracking=2)
    hline(d, 270, W / 2 - 265, W / 2 + 265, (180, 160, 120, 170))
    img.save(os.path.join(OUT, "叠加_相表里_天头单行.png"))
    return img


# ---------------------------------------------------------------- 2 右侧竖排
def over_inout():
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = kai(52)
    # 右列：外＝大肠经（阳）    左列：内＝肺经（阴）
    vtext(d, 1010, 620, "外＝大肠经（阳）", f, ZHU, gap=10)
    vtext(d, 900, 620, "内＝肺经（阴）", f, (35, 110, 105, 255), gap=10)
    img.save(os.path.join(OUT, "叠加_内与外_右侧竖排.png"))
    return img


# ---------------------------------------------------------------- 3 下期钩子
def over_end():
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    row_text(d, 1280, [("已走过：", kai(44), (120, 118, 106, 235)),
                       ("肺经 · 大肠经", kai(52), DAI)], tracking=2)
    hline(d, 1380, W / 2 - 260, W / 2 + 260, (180, 160, 120, 190))
    row_text(d, 1420, [("下期：", kai(44), (120, 118, 106, 235)),
                       ("足阳明胃经", kai(58), ZHU)], tracking=2)
    row_text(d, 1520, [("它管上牙", kai(44), ZHU)], tracking=2)
    img.save(os.path.join(OUT, "叠加_下期钩子_透明.png"))
    return img


if __name__ == "__main__":
    for fn in (over_biaoli, over_inout, over_end):
        im = fn()
        print("saved", fn.__name__, im.size, im.mode)

