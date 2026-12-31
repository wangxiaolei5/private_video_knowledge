from pathlib import Path
import re,json,math
D=Path(__file__).resolve().parent
out=D.parent
lib=D.parents[2]/'创作知识库/05 项目/经络科普'
arts=D/'画面'
fps=24
work=D/'成片工程';work.mkdir(exist_ok=True)
voice=D/'旁白工程';voice.mkdir(exist_ok=True)
dest=out/'配音交接';dest.mkdir(exist_ok=True)
def read(n):return next(lib.glob(f'{n} *.md')).read_text('utf-8-sig')
def stamp(t):
 m=round(t*1000);return f'00:{m//60000:02}:{m//1000%60:02},{m%1000:03}'
def quant(t):return round(t*fps)/fps
def sec(s):return int(s[:2])*60+int(s[3:])
def flat(l):return re.sub('[^一-龥]','',l)
def srt(rows):return '\n\n'.join(f'{i}\n{stamp(a)} --> {stamp(b)}\n{s}' for i,(a,b,s,*_) in enumerate(rows,1))+'\n'
def save(path,s,bom=True):path.write_text(s,encoding='utf-8-sig' if bom else 'utf8')
raw=read(14);board=[None];T=[];sn={};mapdoc=read(16)
words={int(i):s for i,s in re.findall(r'^\*\*S(\d\d)\*\*　(.+)$',raw,re.M)}
for li in read(15).splitlines():
 if not li.startswith('| SH'):continue
 name,dur,dlg,im,mv,caption=[s.strip() for s in li.strip('|').split('|')]
 j=int(name[2:]);assert len(board)==j
 a,b=map(sec,dur.split('–'))
 assert not T or a==board[-1]['end']
 T.append(a);ids=[int(q) for q in re.findall(r'S(\d\d)',dlg)]
 for i in ids:sn[i]=j
 imgs=re.findall(r'([一-龥A-Za-z0-9_]+\.png)',im)
 assert all(n in mapdoc and (arts/n).exists() for n in imgs)
 board.append(dict(j=j,start=a,end=b,ids=ids,images=imgs,move=mv,overlay=caption))
T.append(b)
assert T[-1]==200 and len(board)==47 and list(words)==list(sn)==list(range(1,54))
# Resolve inconsistencies with the script's source notes. Keep 53 slots.
changes={4:'翻到脾经，写着“散舌下”。',5:'连到舌根，散在舌下。',6:'中医说，心开窍于舌，脾开窍于口。',16:'大脚趾根那块圆骨，古称核骨。',20:'三阴交属脾经，也是三条经的交会穴。',43:'出渊腋下三寸，布在胸胁——是一片，不是一条。',47:'这是后世的证名，不能只凭循行判断。'}
words.update(changes)
fix={'内踝':'内怀','上踝':'上怀','核骨':'核古','胫骨':'敬骨','厥阴':'决阴','箕门':'基门','府舍':'府社','大都':'大督','血海':'雪海','胸胁':'胸协','穿过膈':'穿过隔','渊腋':'渊夜','脾脏':'脾葬','太阴':'太阴','地机':'地机','脾经':'脾经','肝经':'肝经','散舌下':'散舌下'}
def say(i):
 line=words[i].replace('——','，').replace('“','').replace('”','').replace('"','').replace('：','，')
 for k,v in fix.items():line=line.replace(k,v)
 return line
if __name__=='__main__':
 print(T);print([(i,sn[i],s) for i,s in words.items()])
