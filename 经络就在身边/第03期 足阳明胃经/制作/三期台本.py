from pathlib import Path
import re,json,math
D=Path(__file__).resolve().parent
out=D.parent
lib=D.parents[2]/'创作知识库/05 项目/经络科普'
arts=D/'画面'
fps=24
def read(n):return next(lib.glob(f'{n} *.md')).read_text('utf-8-sig')
def stamp(t):
 m=round(t*1000)
 return f'00:{m//60000:02}:{m//1000%60:02},{m%1000:03}'
def quant(t):return round(t*fps)/fps
def sec(s):return int(s[:2])*60+int(s[3:])
def flat(l):return re.sub('[^一-龥]','',l)
src=read(11)
table=read(12)
board=[None];words={};sn={}
for line in src.splitlines():
 if not line.startswith('| SH'):continue
 name,span,dialog,art,cam,overlay=[s.strip() for s in line.strip('|').split('|')]
 idx=int(name[2:]);assert idx==len(board)
 start,end=[sec(x) for x in span.split('–')]
 ids=[]
 for item in dialog.split('／'):
  i=int(item[1:3]);l=item[4:].strip()
  if i==10:l='四白，在眶下孔处'
  if i==4:l='网上说，这叫“胃经堵了”'
  if i==6:l='书上第一句，不是胃——胃足阳明之脉，起于鼻'
  words[i]=l+('？' if i in (4,16) else '。')
  ids.append(i);sn[i]=idx
 imgs=re.findall(r'([一-龥A-Za-z0-9_]+\.png)',art)
 for n in imgs:assert (arts/n).exists() and n in table,n
 board.append(dict(j=idx,name=name,start=start,end=end,ids=ids,images=imgs,cam=cam,overlay=overlay))
assert len(board)==38 and list(words)==list(range(1,53)) and end==204
assert all(board[i]['end']==board[i+1]['start'] for i in range(1,37))
cuts={3:[2.32],5:[3.34],7:[2.5],8:[4.04],10:[4.21],11:[2.42],13:[4.03],16:[3.83],23:[3.07],25:[3.83],28:[4.02],31:[2.46],33:[2.49],37:[1.12,3.62]}
# Deliberate phrase boundaries for a silent viewing and a later voice pass.
chunks={6:'书上第一句，不是胃/胃足阳明之脉，起于鼻',7:'眼睛下面那个点/才是它第一个穴',8:'四十五个穴，念不完/挑能摸到的说',11:'绕开鼻翼，进上齿/出来，环着嘴唇',13:'大迎在下颌角前/颊车，咬紧牙时腮上鼓起的那块',14:'下关在耳屏前面/最后一站头维，在额角发际里',17:'走脖子前面/人迎、水突、气舍',18:'再进缺盆/锁骨上窝那个坑',19:'到这里它才往里走/穿膈，属胃，络脾',20:'属胃、络脾，四个字/是它名字的来处',21:'前面那半圈脸，是它的路/胃，才是它的家',22:'从缺盆出来，贴着胸走一竖排/气户、库房、屋翳、膺窗、乳根',23:'过了乳根进肚子/不容、承满、梁门/关门、太乙、滑肉门',25:'天枢在脐旁两寸/气冲，在腹股沟',27:'古人还有一句/胃不和，则卧不安',30:'梁丘，在膝盖骨外上缘/再往上两寸',31:'犊鼻在膝眼/足三里在膝下三寸',33:'丰隆在小腿外侧最厚的那块肉上/解溪在脚腕横纹中间',34:'冲阳、陷谷、内庭/最后在第二趾外侧的厉兑收尾',37:'第一，中脘不在胃经上/它在任脉，肚脐正上四寸',38:'第二，经络不是管子/“堵”也不是解剖学里的东西',40:'第三，口苦、长痘、反酸、腿酸/都可能另有原因',41:'两三天不见好，或者越来越重/去医院查',44:'后世说得更重/有胃气则生，无胃气则死',46:'是因为你每天吃的饭/都要从这里过',47:'四十五个穴，一条线/为的是一件很朴素的事/把饭化成气'}
def cueText(s):return s.rstrip('。').replace('。','，').replace('——','，').replace('「','“').replace('」','”')
timed={};subs=[]
for b in board[1:]:
 j=b['j'];a=b['start'];z=b['end']
 starts=[a]+[quant(a+q) for q in cuts.get(j,[])]+[z]
 assert len(starts)==len(b['ids'])+1
 for k,i in enumerate(b['ids']):
  x=starts[k];y=starts[k+1]
  if i in [1,2,5,8,18,21,26,28,29,30,36,44,48]:x+=.25;y-=.25
  if i==52:y-=.08333333333
  timed[i]=(x,y,words[i])
  texts=chunks.get(i,cueText(words[i])).split('/')
  assert flat(''.join(texts))==flat(words[i]),i
  wt=[len(flat(l))+.65*(len(l)-len(flat(l)))+.8 for l in texts]
  div=[quant(x+(y-x)*sum(wt[:r])/sum(wt)) for r in range(len(texts)+1)]
  for r,l in enumerate(texts):subs.append((div[r],div[r+1],l,i))
assert all(0<=a<b<=204 and b-a>=.9 for a,b,s,i in subs)
def srt(rows):return '\n\n'.join(f'{i}\n{stamp(a)} --> {stamp(b)}\n{s}' for i,(a,b,s,*_) in enumerate(rows,1))+'\n'
def save(path,s,bom=True):path.write_text(s,encoding='utf-8-sig' if bom else 'utf8')
if __name__=='__main__':
 print(len(subs),max(map(lambda v:len(v[2]),subs)))
 print([(i,round(b-a,2),s) for a,b,s,i in subs if len(s)/(b-a)>5.5])
 print([(r['j'],r['images']) for r in board[1:]])
 (D/'编排.json').write_text(json.dumps(dict(board=board[1:],voice=timed,captions=subs),ensure_ascii=False,indent=2),'utf8')
