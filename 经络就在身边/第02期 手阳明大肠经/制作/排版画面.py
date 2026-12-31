# -*- coding: utf-8 -*-
"""
第 02 期 手阳明大肠经 · 纯排版画面
生成：两张朱砂字卡、十二段进度条、十二经环、三张题字、停手提示条
尺寸统一 1152 × 2047（与分镜画面同规格）
"""
import os
import math
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1152, 2047
OUT = r"D:\wxl\视频分析\经络就在身边\第02期 手阳明大肠经\制作\画面"
os.makedirs(OUT, exist_ok=True)

KAI = r"C:\Windows\Fonts\simkai.ttf"
HEI = r"C:\Windows\Fonts\msyhbd.ttc"

PAPER = (252, 243, 218)
DAI = (20, 61, 61)
ZHU = (180, 65, 39)
JIN = (255, 228, 163)
INK = (60, 70, 66)
GREY = (150, 148, 136)


def kai(size):
    return ImageFont.truetype(KAI, size)


def hei(size):
    return ImageFont.truetype(HEI, size)


def base():
    """米纸底：底色 + 极淡竖向纸纹 + 四角暗角"""
    img = Image.new("RGB", (W, H), PAPER)
    px = img.load()
    random.seed(20261228)
    # 纸纹：稀疏的浅色横竖纤维
    for _ in range(2600):
        x = random.randint(0, W - 1)
        y = random.randint(0, H - 1)
        a = random.randint(3, 9)
        if random.random() < 0.5:
            for dx in range(0, random.randint(20, 90)):
                if x + dx < W:
                    r, g, b = px[x + dx, y]
                    px[x + dx, y] = (max(0, r - a), max(0, g - a), max(0, b - a))
        else:
            for dy in range(0, random.randint(20, 90)):
                if y + dy < H:
                    r, g, b = px[x, y + dy]
                    px[x, y + dy] = (max(0, r - a), max(0, g - a), max(0, b - a))
    # 暗角
    vig = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(vig)
    d.ellipse([-W * 0.35, -H * 0.22, W * 1.35, H * 1.22], fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(180))
    shade = Image.new("RGB", (W, H), (232, 220, 192))
    img = Image.composite(img, shade, vig)
    return img


def center_text(draw, y, text, font, fill, tracking=0):
    """按字距绘制并水平居中"""
    if tracking == 0:
        box = draw.textbbox((0, 0), text, font=font)
        w = box[2] - box[0]
        draw.text(((W - w) / 2 - box[0], y), text, font=font, fill=fill)
        return w
    widths = [draw.textlength(ch, font=font) for ch in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = (W - total) / 2
    for ch, cw in zip(text, widths):
        draw.text((x, y), ch, font=font, fill=fill)
        x += cw + tracking
    return total


def hairline(draw, y, x0, x1, color, width=2):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


# ---------------------------------------------------------------- 字卡一
def card_one():
    img = base()
    d = ImageDraw.Draw(img)
    f1, f2 = kai(86), kai(104)
    fsmall = kai(40)

    center_text(d, 410, "这些情况，不要按", fsmall, GREY, tracking=6)
    hairline(d, 482, W / 2 - 120, W / 2 + 120, (200, 176, 130), 2)

    center_text(d, 580, "感冒发烧 · 咳黄痰", f1, ZHU, tracking=4)
    center_text(d, 740, "喘不上气 · 胸口疼", f1, ZHU, tracking=4)

    # 结论：加细框
    t = "先去医院"
    box = d.textbbox((0, 0), t, font=f2)
    tw = box[2] - box[0]
    cx = (W - tw) / 2 - box[0]
    d.rectangle([cx - 60, 990, cx + tw + 60, 1160], outline=ZHU, width=4)
    d.text((cx, 1015), t, font=f2, fill=ZHU)
    center_text(d, 1220, "不要自己按", kai(72), ZHU, tracking=8)

    d.text((90, 1850), "本片只讲日常缓解 · 不能代替诊疗", font=kai(34), fill=GREY)
    img.save(os.path.join(OUT, "字卡一_这些情况不要按.png"))
    return img


# ---------------------------------------------------------------- 字卡二
def card_two():
    img = base()
    d = ImageDraw.Draw(img)
    f = kai(80)
    fsmall = kai(40)

    center_text(d, 400, "这些人，不自己按", fsmall, GREY, tracking=4)
    hairline(d, 472, W / 2 - 120, W / 2 + 120, (200, 176, 130), 2)

    center_text(d, 560, "孕妇 · 儿童", f, ZHU, tracking=6)
    center_text(d, 720, "皮肤破损 · 正在出血", f, ZHU, tracking=2)
    center_text(d, 880, "服抗凝药者", f, ZHU, tracking=8)

    hairline(d, 1030, W / 2 - 260, W / 2 + 260, ZHU, 3)
    center_text(d, 1080, "以上不要自己按", kai(92), ZHU, tracking=6)

    d.text((90, 1850), "本片只讲日常缓解 · 不能代替诊疗", font=kai(34), fill=GREY)
    img.save(os.path.join(OUT, "字卡二_这些人不自己按.png"))
    return img


# ---------------------------------------------------------------- 进度条
NAMES = ["肺经", "大肠经", "胃经", "脾经", "心经", "小肠经",
         "膀胱经", "肾经", "心包经", "三焦经", "胆经", "肝经"]


def progress_bar():
    img = base()
    d = ImageDraw.Draw(img)
    center_text(d, 240, "十二经 · 已走过两段", kai(62), DAI, tracking=6)

    x0, bar_w = 300, 520
    y0, gap = 420, 108
    bar_h = 26
    for i, name in enumerate(NAMES):
        y = y0 + i * gap
        # 序号
        d.text((180, y - 14), "%02d" % (i + 1), font=hei(30) if i < 2 else kai(28),
               fill=(140, 122, 82) if i < 2 else GREY)
        # 槽
        d.rounded_rectangle([x0, y, x0 + bar_w, y + bar_h], radius=bar_h // 2,
                            outline=(206, 196, 172), width=2)
        if i < 2:
            col = (35, 110, 105) if i == 0 else ZHU
            d.rounded_rectangle([x0, y, x0 + bar_w, y + bar_h], radius=bar_h // 2, fill=col)
        # 名称
        d.text((x0 + bar_w + 44, y - 18), name, font=kai(44) if i < 2 else kai(40),
               fill=DAI if i < 2 else (168, 162, 146))

    # 指针
    py = y0 + 1 * gap + bar_h // 2
    d.polygon([(x0 - 60, py), (x0 - 8, py - 15), (x0 - 8, py + 15)], fill=ZHU)

    hairline(d, 1820, 180, W - 180, (206, 196, 172), 2)
    center_text(d, 1856, "上一期停在食指，这一期停在鼻旁", kai(40), INK, tracking=2)
    img.save(os.path.join(OUT, "进度条_十二经已走两段.png"))
    return img


# ---------------------------------------------------------------- 环
def ring():
    img = base()
    d = ImageDraw.Draw(img)
    cx, cy, R = W / 2, 980, 360
    thick = 22
    seg = 360 / 12
    gap_deg = 3.0

    center_text(d, 240, "首尾相接", kai(64), DAI, tracking=10)

    for i in range(12):
        a0 = -90 + i * seg + gap_deg / 2
        a1 = -90 + (i + 1) * seg - gap_deg / 2
        if i < 2:
            col = (35, 110, 105) if i == 0 else ZHU
            w = thick
        else:
            col = (198, 190, 168)
            w = 10
        d.arc([cx - R, cy - R, cx + R, cy + R], a0, a1, fill=col, width=w)

    # 段名（放在环外侧）
    for i, name in enumerate(NAMES):
        am = math.radians(-90 + (i + 0.5) * seg)
        tx = cx + (R + 62) * math.cos(am)
        ty = cy + (R + 62) * math.sin(am)
        f = kai(34 if i < 2 else 30)
        col = DAI if i < 2 else (172, 166, 150)
        box = d.textbbox((0, 0), name, font=f)
        d.text((tx - (box[2] - box[0]) / 2, ty - (box[3] - box[1]) / 2 - box[1]), name, font=f, fill=col)

    # 中心
    center_text(d, cy - 60, "十二经", kai(56), DAI, tracking=12)
    center_text(d, cy + 20, "一条环", kai(56), DAI, tracking=12)

    # 起止两点：食指（大肠经起）与鼻旁（大肠经止），标在环上
    for ang in (-60, -30):
        a = math.radians(ang)
        px_, py_ = cx + R * math.cos(a), cy + R * math.sin(a)
        d.ellipse([px_ - 9, py_ - 9, px_ + 9, py_ + 9], fill=ZHU)

    center_text(d, cy + R + 120, "食指 · 大肠经从这里起", kai(40), ZHU, tracking=2)
    center_text(d, cy + R + 190, "鼻旁 · 大肠经在这里止", kai(40), ZHU, tracking=2)

    hairline(d, 1840, 180, W - 180, (206, 196, 172), 2)
    center_text(d, 1872, "不是十二条并排的线", kai(40), INK, tracking=2)
    img.save(os.path.join(OUT, "环_十二经首尾相接.png"))
    return img


# ---------------------------------------------------------------- 题字：相表里
def title_biaoli():
    img = base()
    d = ImageDraw.Draw(img)
    center_text(d, 800, "肺与大肠", kai(128), DAI, tracking=16)
    center_text(d, 1000, "相表里", kai(128), ZHU, tracking=24)
    hairline(d, 1200, W / 2 - 200, W / 2 + 200, (200, 176, 130), 2)
    d.text((W / 2 - 200, 1240), "第 01 期接续", font=kai(38), fill=GREY)
    img.save(os.path.join(OUT, "题字_肺与大肠相表里.png"))
    return img


# ---------------------------------------------------------------- 题字：内与外
def title_inout():
    img = base()
    d = ImageDraw.Draw(img)
    # 左：内；右：外
    col_l, col_r = (35, 110, 105), ZHU
    d.text((258, 680), "内", font=kai(150), fill=col_l)
    d.text((258, 890), "肺经", font=kai(76), fill=col_l)
    d.text((258, 990), "（阴）", font=kai(52), fill=col_l)
    d.text((700, 680), "外", font=kai(150), fill=col_r)
    d.text((700, 890), "大肠经", font=kai(76), fill=col_r)
    d.text((700, 990), "（阳）", font=kai(52), fill=col_r)

    d.line([(576, 790), (576, 1080)], fill=(206, 196, 172), width=2)
    hairline(d, 1210, 180, W - 180, (200, 176, 130), 2)
    center_text(d, 1250, "同一手臂，一里一表", kai(46), INK, tracking=4)
    img.save(os.path.join(OUT, "题字_内肺经外大肠经.png"))
    return img


# ---------------------------------------------------------------- 题字：收尾
def title_end():
    img = base()
    d = ImageDraw.Draw(img)
    center_text(d, 780, "已走过", kai(56), GREY, tracking=8)
    center_text(d, 880, "肺经 · 大肠经", kai(96), DAI, tracking=8)

    hairline(d, 1090, 240, W - 240, (200, 176, 130), 2)

    center_text(d, 1150, "下期", kai(56), GREY, tracking=8)
    center_text(d, 1250, "足阳明胃经", kai(96), ZHU, tracking=8)
    center_text(d, 1390, "它管上牙", kai(62), ZHU, tracking=10)
    img.save(os.path.join(OUT, "题字_已走过与下期.png"))
    return img


# ---------------------------------------------------------------- 停手条
def stop_strip():
    """2-7 SHOT001 叠在桌面图上的小字条：宽 940 高 300，米纸底 + 朱砂细框"""
    w, h = 940, 300
    img = Image.new("RGB", (w, h), (252, 243, 218))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=24, outline=ZHU, width=3)
    d.text((54, 44), "出现这些情况，停下来", font=hei(34), fill=ZHU)
    d.line([(54, 100), (w - 54, 100)], fill=(214, 186, 140), width=2)
    lines = ["两三天不见好", "越按越堵 · 出血 · 脸胀发热"]
    for i, t in enumerate(lines):
        d.text((54, 122 + i * 56), t, font=kai(40), fill=INK)
    d.text((54, 236), "去医院，不要自己继续按", font=kai(38), fill=ZHU)
    img.save(os.path.join(OUT, "叠加条_停下来去医院.png"))
    return img


if __name__ == "__main__":
    for fn in (card_one, card_two, progress_bar, ring,
               title_biaoli, title_inout, title_end, stop_strip):
        im = fn()
        print("saved", fn.__name__, im.size)
