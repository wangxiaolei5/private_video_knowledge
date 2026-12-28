# 只重渲第 11 场（1-11 镜1 / 镜5 用到重绘后的 30_1-11_翻腕搭脉.png）
from 画台 import *
os.chdir(d)
for sh in shots[1:]:
    if sh['scene'] == 11:
        print('shot', sh['j'], sh['id'], round(sh['a'], 2), round(sh['b'], 2), flush=True)
movie(11)
print('done', d/'场11.mp4', (d/'场11.mp4').stat().st_size, flush=True)
