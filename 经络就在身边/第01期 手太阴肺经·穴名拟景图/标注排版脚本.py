# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont

D = r"D:\wxl\视频分析\经络就在身边\第01期 手太阴肺经·穴名拟景图"
BASE = D + r"\_base7.png"
OUT  = D + r"\_new_preview.png"
F = r"C:\Windows\Fonts\simkai.ttf"
f_name  = ImageFont.truetype(F, 46)
f_short = ImageFont.truetype(F, 32)
f_bar   = ImageFont.truetype(F, 38)
f_num   = ImageFont.truetype(F, 19)
f_title = ImageFont.truetype(F, 74)
f_sub   = ImageFont.truetype(F, 40)
f_note  = ImageFont.truetype(F, 25)
f_src   = ImageFont.truetype(F, 21)

INK, CIN, OCH = (20, 61, 61), (180, 65, 39), (92, 76, 58)
LEAD, GOLD, GOLD2, PAPER = (148, 118, 86), (203, 163, 92), (255, 228, 163), (252, 243, 218)

im = Image.open(BASE).convert("RGB")
d = ImageDraw.Draw(im)

def tw(t, f):
    b = d.textbbox((0, 0), t, font=f)
    return b[2] - b[0]

def halo(xy, t, f, fill, r=4):
    x, y = xy
    for dx in range(-r, r + 1):
        for dy in range(-r, r + 1):
            if dx * dx + dy * dy <= r * r:
                d.text((x + dx, y + dy), t, font=f, fill=PAPER)
    d.text((x, y), t, font=f, fill=fill)

ITEMS = [
    ("中府", "肺气老家", (212, 556), (590, 388)),
    ("云门", "出堂入云", (246, 444), (590, 300)),
    ("天府", "天上气府", (450, 665), (600, 588)),
    ("侠白", "干土峡谷", (430, 790), (600, 700)),
    ("尺泽", "小泽池塘", (415, 950), (600, 860)),
    ("孔最", "余水细孔", (395, 1055), (600, 968)),
    ("列缺", "闪电破雨", (545, 1235), (780, 1062)),
    ("经渠", "流水成渠", (650, 1310), (780, 1150)),
    ("太渊", "最深大渊", (925, 1450), (1000, 1228)),
    ("鱼际", "渊深生鱼", (985, 1505), (1000, 1302)),
    ("少商", "余气收尾", (1088, 1474), (1000, 1376)),
]

for i, (name, short, a, lab) in enumerate(ITEMS, 1):
    ax, ay = a
    lx, ly = lab
    total = 32 + tw(name, f_name) + 8 + tw("｜", f_bar) + 4 + tw(short, f_short)
    if i >= 9:
        lx = int(1298 - total - 4)
    cy = ly + 25
    d.line([(lx - 8, cy), (ax + 5, ay)], fill=LEAD, width=2)
    d.ellipse([ax - 6, ay - 6, ax + 6, ay + 6], outline=GOLD, width=3)
    d.ellipse([ax - 2, ay - 2, ax + 2, ay + 2], fill=GOLD2)
    bx = lx + 12
    d.ellipse([bx - 11, cy - 11, bx + 11, cy + 11], fill=PAPER, outline=CIN, width=2)
    n = str(i)
    d.text((bx - tw(n, f_num) / 2, cy - 12), n, font=f_num, fill=CIN)
    nx = bx + 31
    halo((nx, ly), name, f_name, INK)
    nx += tw(name, f_name) + 8
    halo((nx, ly + 3), "｜", f_bar, CIN)
    nx += tw("｜", f_bar) + 4
    halo((nx, ly + 7), short, f_short, OCH)

halo((1300 - tw("手太阴肺经", f_title), 44), "手太阴肺经", f_title, INK, 5)
halo((1300 - tw("第 01 期", f_sub), 140), "第 01 期", f_sub, CIN, 4)
d.line([(1006, 204), (1300, 204)], fill=CIN, width=2)
halo((1300 - tw("1 → 11　依经走向", f_src), 218), "1 → 11　依经走向", f_src, OCH, 3)

lines = [
    "肺经起于中焦，上出于中府、云门，",
    "过天府、侠白，沿臂内侧下行，",
    "经尺泽、孔最，至腕上列缺、经渠，",
    "汇于太渊、鱼际，出于少商。",
]
y = 1500
for ln in lines:
    halo((62, y), ln, f_note, OCH, 4)
    y += 42
halo((62, 1712), "依《灵枢·经脉》，示意绘制，非取穴标准图", f_src, CIN, 3)

im.save(OUT)
print("ok", im.size)






