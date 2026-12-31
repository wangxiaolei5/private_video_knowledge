# -*- coding: utf-8 -*-
"""第03期 · 修正体内图 + 生成字卡/题字卡（1152×2048）"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(r"D:\wxl\视频分析\经络就在身边\第03期 足阳明胃经\制作")
PIC = BASE / "画面"
KAI = ImageFont.truetype(r"C:\Windows\Fonts\simkai.ttf", 40)
KAI_BIG = ImageFont.truetype(r"C:\Windows\Fonts\simkai.ttf", 96)
KAI_MID = ImageFont.truetype(r"C:\Windows\Fonts\simkai.ttf", 64)
FANG = ImageFont.truetype(r"C:\Windows\Fonts\simfang.ttf", 34)
FANG_S = ImageFont.truetype(r"C:\Windows\Fonts\simfang.ttf", 28)
PAPER = (252, 243, 218)
INK = (32, 40, 38)
JIN = (150, 96, 40)
ZHU = (150, 44, 22)


def dot(d, x, y, r=9):
    d.ellipse([x - r - 5, y - r - 5, x + r + 5, y + r + 5], outline=(214, 168, 96), width=2)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(240, 196, 122), outline=(150, 96, 40), width=2)
    d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(255, 248, 226))


def dash(d, a, b, color=(206, 158, 88, 195), w=3, seg=15):
    (x1, y1), (x2, y2) = a, b
    n = max(2, int(((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5 / seg))
    for k in range(0, n, 2):
        t1, t2 = k / n, min(1.0, (k + 1) / n)
        d.line([(x1 + (x2 - x1) * t1, y1 + (y2 - y1) * t1),
                (x1 + (x2 - x1) * t2, y1 + (y2 - y1) * t2)], fill=color, width=w)


def txt(d, s, x, y, font, color=ZHU, halo=PAPER, anchor="la"):
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)):
        d.text((x + dx, y + dy), s, font=font, fill=halo, anchor=anchor)
    d.text((x, y), s, font=font, fill=color, anchor=anchor)


# ---------- 体内图重画 ----------
def inside4():
    src = Image.open(PIC / "复用_人偶_胸腹起墨.png").convert("RGBA")
    lay = Image.new("RGBA", src.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    line = [(649, 468), (644, 560), (630, 660), (618, 728), (618, 760)]
    for i in range(len(line) - 1):
        dash(d, line[i], line[i + 1], color=(214, 168, 96, 230), w=5)
    # 膈：一条横虚线
    dash(d, (540, 762), (700, 762), color=(120, 130, 120, 180), w=3, seg=12)
    d.ellipse([600, 770, 692, 834], outline=(190, 120, 60), width=4)
    txt(d, "胃", 630, 782, KAI)
    dash(d, (640, 826), (706, 872), color=(180, 96, 60, 215), w=4)
    d.ellipse([702, 856, 764, 898], outline=(180, 96, 60), width=3)
    txt(d, "脾", 720, 862, KAI, (150, 60, 30))
    txt(d, "下膈", 512, 742, FANG, (58, 92, 88), anchor="ra")
    txt(d, "属胃", 706, 782, FANG, (58, 92, 88))
    txt(d, "络脾", 776, 872, FANG, (58, 92, 88))
    Image.alpha_composite(src, lay).convert("RGB").save(PIC / "体内_属胃络脾.png")


# ---------- 字卡 ----------
def card(name, lines, sub=None, note=None, seal=None, big=False):
    im = Image.new("RGB", (1152, 2048), PAPER)
    d = ImageDraw.Draw(im)
    d.rectangle([64, 64, 1088, 1984], outline=(206, 158, 88), width=2)
    y = 760
    f = KAI_BIG if big else KAI_MID
    step = 150 if big else 108
    for s in lines:
        txt(d, s, 576, y, f, INK, anchor="ma")
        y += step
    if sub:
        txt(d, sub, 576, y + 40, FANG, (58, 92, 88), anchor="ma")
    if note:
        yy = 1720
        for s in note:
            txt(d, s, 576, yy, FANG_S, (120, 110, 90), anchor="ma")
            yy += 56
    if seal:
        d.rectangle([940, 1800, 1040, 1900], fill=(160, 60, 40))
        txt(d, seal, 990, 1830, FANG, (252, 243, 218), halo=(160, 60, 40), anchor="ma")
    im.save(PIC / name)


inside4()

card("字卡_起于鼻之交頞中.png",
     ["起于鼻之交頞中"],
     sub="——《灵枢·经脉》",
     note=["頞，音è，指鼻根。", "循行示意图 · 不作取穴与诊疗依据"],
     seal="灵枢")

card("字卡_有胃气则生.png",
     ["有胃气则生", "无胃气则死"],
     sub="后世医家语 ·《景岳全书》",
     note=["非《黄帝内经》原文，转述时须说明出处", "循行示意图 · 不作取穴与诊疗依据"],
     seal="景岳", big=True)

card("字卡_旁开两寸.png",
     ["胸腹诸穴", "前正中线旁开：", "胸部四寸　腹部两寸"],
     sub="一寸约合三指宽（同身寸）",
     note=["以本人手指宽度为尺，因人而异", "循行示意图 · 不作取穴与诊疗依据"],
     seal="度量")

card("字卡_中脘属任脉.png",
     ["中脘，是任脉穴"],
     sub="不在足阳明胃经上",
     note=["常被并称“胃经要穴”，实为任脉经穴", "循行示意图 · 不作取穴与诊疗依据"],
     seal="纠一")

card("字卡_持续不适请就医.png",
     ["胀、酸、反酸、口臭", "都只是线索，不是诊断", "持续不适，请就医"],
     note=["经络不畅不是解剖学概念", "本片不作治疗依据"])

card("字卡_四十五穴.png",
     ["足阳明胃经　四十五穴"],
     sub="面颈八　颈三　胸七　腹十二　下肢十五",
     note=["头维、下关、颊车、承泣、四白、巨髎、地仓、大迎",
           "人迎、水突、气舍",
           "缺盆、气户、库房、屋翳、膺窗、乳中、乳根",
           "不容、承满、梁门、关门、太乙、滑肉门、天枢、外陵、大巨、水道、归来、气冲",
           "髀关、伏兔、阴市、梁丘、犊鼻、足三里、上巨虚、条口、下巨虚、丰隆、解溪、冲阳、陷谷、内庭、厉兑",
           "循行示意图 · 不作取穴与诊疗依据"],
     seal="四十五")

card("字卡_下一期脾经.png",
     ["下一期", "足太阴脾经"],
     sub="表里一对：胃经在表，脾经在里",
     note=["循行示意图 · 不作取穴与诊疗依据"],
     seal="续")

print("done")
