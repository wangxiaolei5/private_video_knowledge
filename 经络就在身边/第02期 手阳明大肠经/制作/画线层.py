# -*- coding: utf-8 -*-
"""
在第 02 期手部图上叠经络线（AI 画不稳的部分交给脚本）
- 掌心向上：内侧肺经淡金线，沿掌缘靠拇指一侧上行
- 手背向上：外侧大肠经朱砂线已有，补一条虚淡金线贴在下方轮廓，作“里”
输出 *_线.png
"""
import os
import math
from PIL import Image, ImageDraw, ImageFilter

OUT = r"D:\wxl\视频分析\经络就在身边\第02期 手阳明大肠经\制作\画面"


def catmull(pts, samples=18):
    """Catmull-Rom 样条采样"""
    if len(pts) < 3:
        return pts
    p = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(len(p) - 3):
        p0, p1, p2, p3 = p[i], p[i + 1], p[i + 2], p[i + 3]
        for s in range(samples):
            t = s / samples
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


def draw_glow_layer(size, path, color, width, alpha_head, dash=False, blur=5):
    """返回 RGBA 光晕层：细线 + 外发光"""
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    n = len(path)
    for i, (x, y) in enumerate(path):
        t = i / max(1, n - 1)
        a = int(alpha_head * (0.35 + 0.65 * t))     # 往远端更亮一点
        if dash and (i // 10) % 2 == 1:
            continue
        r = width / 2
        d.ellipse([x - r, y - r, x + r, y + r], fill=color + (a,))
    soft = layer.filter(ImageFilter.GaussianBlur(blur))
    out = Image.new("RGBA", size, (0, 0, 0, 0))
    out = Image.alpha_composite(out, soft)
    out = Image.alpha_composite(out, soft)
    out = Image.alpha_composite(out, layer)
    return out


GOLD = (255, 200, 120)

# ---------------------------------------------------------------- 掌心向上
def line_palm():
    src = os.path.join(OUT, "手_掌心向上.png")
    im = Image.open(src).convert("RGBA")
    # 太渊（腕横纹桡侧）-> 大鱼际 -> 鱼际 -> 拇指根 -> 少商（指尖桡侧）
    ctrl = [(297, 1478), (306, 1428), (311, 1350), (306, 1282),
            (316, 1214), (331, 1150), (346, 1090), (356, 1040),
            (386, 984), (426, 934), (466, 894), (490, 846),
            (514, 782), (532, 720)]
    path = catmull(ctrl, 22)
    lay = draw_glow_layer(im.size, path, GOLD, 4.4, 150, blur=7)
    out = Image.alpha_composite(im, lay)
    out.convert("RGB").save(os.path.join(OUT, "手_掌心向上_线.png"))
    return out


# ---------------------------------------------------------------- 手背向上（保留原朱砂线）
def line_back():
    src = os.path.join(OUT, "手_手背向上.png")
    im = Image.open(src).convert("RGB")
    im.save(os.path.join(OUT, "手_手背向上_朱砂线.png"))
    return im


if __name__ == "__main__":
    for fn in (line_palm, line_back):
        im = fn()
        print("saved", fn.__name__, im.size)
