# -*- coding: utf-8 -*-
import re, math, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/'xmfilm/deps'))
D=Path(__file__).resolve().parent
def han(s):return re.sub(r'[^\u4e00-\u9fff]','',s)
lines=[]
for r in Path('节奏.txt').read_text('utf8').splitlines():
    if not r.strip():continue
    if ' ' not in r:continue
    a,s=r.split(' ',1)
    lines.append((float(a),s))
starts=[a for a,_ in lines]
starts.append(125.25)
for i,(a,s) in enumerate(lines[:-1]):
    b=starts[i+1]
    n=len(han(s));dur=b-a
    print(f"{i+1:2d} {a:7.2f} {b:7.2f} dur={dur:5.2f} ch={n:3d} cps={n/dur:4.2f}  {s}")
