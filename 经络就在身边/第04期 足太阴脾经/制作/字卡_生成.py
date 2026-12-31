# -*- coding: utf-8 -*-
"""第04期 足太阴脾经 · 字卡 / 提示条（1152×2048 与竖条）"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(r"D:\wxl\视频分析\经络就在身边\第04期 足太阴脾经\制作")
PIC = BASE / "画面"
KAI = ImageFont.truetype(r"C:\Windows\Fonts\simkai.ttf", 40)
KAI_BIG = ImageFont.truetype(r"C:\Windows\Fonts\simkai.ttf", 96)
KAI_MID = ImageFont.truetype(r"C:\Windows\Fonts\simkai.ttf", 64)
KAI_S = ImageFont.truetype(r"C:\Windows\Fonts\simkai.ttf", 48)
FANG = ImageFont.truetype(r"C:\Windows\Fonts\simfang.ttf", 34)
FANG_S = ImageFont.truetype(r"C:\Windows\Fonts\simfang.ttf", 26)
PAPER = (252, 243, 218)
INK = (32, 40, 38)
JIN = (150, 96, 40)
ZHU = (150, 44, 22)
GREEN = (58, 92, 88)


def txt(d, s, x, y, font, color=ZHU, halo=PAPER, anchor="la"):
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)):
        d.text((x + dx, y + dy), s, font=font, fill=halo, anchor=anchor)
    d.text((x, y), s, font=font, fill=color, anchor=anchor)


def card(name, lines, sub=None, note=None, seal=None, big=False, f=None, step=None):
    im = Image.new("RGB", (1152, 2048), PAPER)
    d = ImageDraw.Draw(im)
    d.rectangle([64, 64, 1088, 1984], outline=(206, 158, 88), width=2)
    ff = f or (KAI_BIG if big else KAI_MID)
    st = step or (150 if big else 108)
    y = 720
    for s in lines:
        txt(d, s, 576, y, ff, INK, anchor="ma")
        y += st
    if sub:
        txt(d, sub, 576, y + 30, FANG, GREEN, anchor="ma")
    if note:
        yy = 1600
        for s in note:
            txt(d, s, 576, yy, FANG_S, (110, 100, 82), anchor="ma")
            yy += 50
    if seal:
        d.rectangle([940, 1800, 1044, 1904], fill=(160, 60, 40))
        txt(d, seal, 992, 1830, FANG, (252, 243, 218), halo=(160, 60, 40), anchor="ma")
    im.save(PIC / name)
    print("ok", name)


def strip(name):
    W, H = 132, 780
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([1, 1, W - 2, H - 2], 18, fill=(252, 243, 218, 235),
                        outline=(150, 44, 22, 205), width=3)
    for i, ch in enumerate("怀孕的人不要自己按"):
        txt(d, ch, W // 2, 46 + i * 74, KAI_S, ZHU, PAPER, anchor="ma")
    im.save(PIC / name)
    print("ok", name)


DIS = "循行示意图 · 不作取穴与诊疗依据"

card("字卡_连舌本散舌下.png",
     ["连舌本，散舌下"],
     sub="——《灵枢·经脉》",
     note=["连到舌根，散在舌下；说的是路，不是家", DIS],
     seal="灵枢")

card("字卡_心在窍为舌.png",
     ["心在窍为舌", "脾在窍为口"],
     sub="——《素问·阴阳应象大论》",
     note=["舌之窍属心，口之窍属脾",
           "「散舌下」说的是这条路，不等于脾管舌头",
           DIS],
     seal="素问", big=True)

card("字卡_二十一穴.png",
     ["足太阴脾经　二十一穴"],
     sub="足五　小腿四　膝股二　腹五　胸胁五",
     note=["隐白、大都、太白、公孙、商丘",
           "三阴交、漏谷、地机、阴陵泉",
           "血海、箕门",
           "冲门、府舍、腹结、大横、腹哀",
           "食窦、天溪、胸乡、周荣、大包",
           "穴名与归经定型于《针灸甲乙经》",
           DIS],
     seal="廿一")

card("字卡_三阴交足三阴之会.png",
     ["三阴交", "足三阴之会"],
     sub="内踝尖上三寸，胫骨后缘",
     note=["肝、脾、肾三条经在此交会",
           "怀孕的人不要自己按",
           DIS],
     seal="三阴")

card("字卡_各写一半.png",
     ["脾经：交出厥阴之前",
      "肝经：上踝八寸，交出太阴之后"],
     sub="——《灵枢·经脉》两处原文",
     note=["「八寸」出自肝经那一句，不是脾经自带",
           "两句合起来，才是一个能摸到的位置",
           DIS],
     seal="两半", f=KAI_S, step=110)

card("字卡_属脾络胃.png",
     ["属胃络脾　（胃经）",
      "倒过来",
      "属脾络胃　（脾经）"],
     sub="四个字，正好倒过来",
     note=["一条从胃连到脾，一条从脾连回胃",
           DIS],
     seal="表里", f=KAI_S, step=120)

card("字卡_脾之大络名曰大包.png",
     ["脾之大络，名曰大包"],
     sub="出渊腋下三寸，布胸胁",
     note=["渊腋，穴名，在腋中线上；不是「腋窝深处」",
           "别处都写线，这里写的是一个面",
           DIS],
     seal="大络", f=KAI_S)

card("字卡_怀孕不要自己按.png",
     ["三阴交", "怀孕的人不要自己按"],
     sub="传统针灸文献与现行教材列为孕妇慎用",
     note=["本片不给操作剂量，也不示范手法",
           "自己拿不准，就去问医生",
           DIS],
     seal="慎用", f=KAI_S, step=130)

card("字卡_下一期心经.png",
     ["下一期", "手少阴心经"],
     sub="从心中，到小指",
     note=["脾经「注心中」这一支，把线交到了心",
           DIS],
     seal="续")

strip("提示条_怀孕不要自己按.png")

print("done")
