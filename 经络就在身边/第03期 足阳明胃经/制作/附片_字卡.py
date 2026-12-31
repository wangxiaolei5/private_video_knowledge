# -*- coding: utf-8 -*-
"""第03期附片 · 两张朱砂警示字卡（1152×2048，与正片字卡同一版式）"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(r"D:\wxl\视频分析\经络就在身边\第03期 足阳明胃经\制作")
PIC = BASE / "画面"
KAI = ImageFont.truetype(r"C:\Windows\Fonts\simkai.ttf", 40)
KAI_MID = ImageFont.truetype(r"C:\Windows\Fonts\simkai.ttf", 58)
KAI_EMP = ImageFont.truetype(r"C:\Windows\Fonts\simkai.ttf", 78)
FANG = ImageFont.truetype(r"C:\Windows\Fonts\simfang.ttf", 34)
FANG_S = ImageFont.truetype(r"C:\Windows\Fonts\simfang.ttf", 28)
PAPER = (252, 243, 218)
INK = (32, 40, 38)
ZHU = (150, 44, 22)


def txt(d, s, x, y, font, color=ZHU, halo=PAPER, anchor="la"):
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)):
        d.text((x + dx, y + dy), s, font=font, fill=halo, anchor=anchor)
    d.text((x, y), s, font=font, fill=color, anchor=anchor)


def card_warn(name, title, lines, last, sub=None, note=None, seal=None):
    im = Image.new("RGB", (1152, 2048), PAPER)
    d = ImageDraw.Draw(im)
    d.rectangle([64, 64, 1088, 1984], outline=(206, 158, 88), width=2)
    # 顶部小标题
    txt(d, title, 576, 560, KAI, (58, 92, 88), anchor="ma")
    d.line([(456, 636), (696, 636)], fill=(206, 158, 88), width=2)
    # 正文各行
    y = 730
    for s in lines:
        txt(d, s, 576, y, KAI_MID, INK, anchor="ma")
        y += 132
    # 加重末行
    if last:
        y += 60
        txt(d, last, 576, y, KAI_EMP, ZHU, anchor="ma")
        d.line([(396, y + 122), (756, y + 122)], fill=(180, 96, 60), width=3)
        y += 200
    if sub:
        txt(d, sub, 576, y, FANG, (58, 92, 88), anchor="ma")
    if note:
        yy = 1740
        for s in note:
            txt(d, s, 576, yy, FANG_S, (120, 110, 90), anchor="ma")
            yy += 56
    if seal:
        d.rectangle([940, 1800, 1040, 1900], fill=(160, 60, 40))
        txt(d, seal, 990, 1830, FANG, (252, 243, 218), halo=(160, 60, 40), anchor="ma")
    im.save(PIC / name)
    print("ok", name)


card_warn(
    "字卡_附_不能按的人.png",
    "先说什么人不能按",
    ["孕妇　儿童　皮肤破损",
     "正在出血　服抗凝药",
     "胃溃疡发作期　近期手术"],
    "以上不要自己按",
    sub="按揉只讲日常缓解，不替代诊疗",
    note=["以上人群请先问医生，不要自行按揉",
          "本片只讲日常缓解 · 不能代替诊断和治疗"],
    seal="附一",
)

card_warn(
    "字卡_附_立刻就医.png",
    "出现任何一样，就停下",
    ["呕血　黑便　剧痛不止",
     "体重骤降　吞咽困难　发热"],
    "停下来，去医院",
    sub="不要靠按穴位拖着观察",
    note=["以上是就医信号，不是按揉能处理的范围",
          "本片只讲日常缓解 · 不能代替诊断和治疗"],
    seal="附二",
)

print("done")
