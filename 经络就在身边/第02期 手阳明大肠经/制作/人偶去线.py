# -*- coding: utf-8 -*-
"""
2-3 / 2-5 场内段底图：
从象牙白经络人偶上去掉体表经络线与金点，只留素体轮廓
"""
import os
from PIL import Image, ImageFilter, ImageDraw

SRC = r"D:\wxl\视频分析\经络就在身边\象牙白·全身经络人偶\象牙白·全身.png"
OUT = r"D:\wxl\视频分析\经络就在身边\第02期 手阳明大肠经\制作\画面"


def build_mask(im):
    w, h = im.size
    px = im.load()
    mask = Image.new("L", (w, h), 0)
    mp = mask.load()
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            red = (r > 110 and (r - g) > 45 and (r - b) > 45 and g < 120)
            gold = (r > 165 and g > 120 and b < 110 and (r - b) > 55)
            if red or gold:
                mp[x, y] = 255
    mask = mask.filter(ImageFilter.MaxFilter(7))
    mask = mask.filter(ImageFilter.GaussianBlur(1.2))
    return mask


def main():
    im = Image.open(SRC).convert("RGB")
    mask = build_mask(im)
    smooth = im.filter(ImageFilter.MedianFilter(13))
    smooth = smooth.filter(ImageFilter.GaussianBlur(2))
    out = Image.composite(smooth, im, mask)
    out.save(os.path.join(OUT, "人偶_素体.png"))
    # 掩膜自检图
    chk = im.copy()
    d = ImageDraw.Draw(chk)
    print("mask boxes:", mask.getbbox())
    out.save(os.path.join(OUT, "人偶_素体.png"))
    return out


if __name__ == "__main__":
    im = main()
    print("saved 人偶_素体.png", im.size)
