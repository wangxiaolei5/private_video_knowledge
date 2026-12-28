from pathlib import Path as P
import re,json,os
d=P(__file__).resolve().parent
out=d.parent
base=out.parents[1]/'创作知识库/05 项目/经络科普'
art=P(str(out)+'·分镜画面')
def read(n):return next(base.glob(n+' *.md')).read_text('utf-8-sig')
raw=read('03')
board=read('04')
lines={int(n):t.strip() for n,t in re.findall(r'^\*\*S(\d+)\*\*\s+(.+)$',raw,re.M)}
def seconds(t):
 m,s=t.split(':');return int(m)*60+float(s)
def clock(t):
 t=round(t*1000)
 return f'00:{t//60000:02}:{t//1000%60:02},{t%1000:03}'
def count(s):return len(re.findall('[一-鿿]',s))+.65*len(re.findall('[，。！？、：]',s))
shots=[None]
for j,row in enumerate([l for l in board.splitlines() if l.startswith('| E01')],1):
 r=[x.strip() for x in row.strip('|').split('|')]
 ns=list(map(int,re.findall(r'S(\d+)',r[9])));nums=list(range(min(ns),max(ns)+1))
 assert ''.join(re.findall('{(.*?)}',r[9]))==''.join(lines[i] for i in nums)
 a,b=map(seconds,re.findall(r'\d\d:\d\d\.\d',r[4]))
 assert a==(shots[-1]['b'] if j>1 else 0)
 shots.append(dict(j=j,scene=int(r[0][-2:]),seg=r[1],id=r[2],a=a,b=b,nums=nums,goal=r[3],act=r[5],cam=r[11],vo=''.join(lines[i] for i in nums)))
assert len(shots)==84 and b==358.5 and [n for s in shots[1:] for n in s['nums']]==list(range(1,126))
def wrap(n,s):
 if n==6:return '在胸口，在上臂，在肘窝，\n在前臂，在手腕，\n在大拇指。'
 if n==34:return s.replace('“臑”','\n“臑”')
 if n==108:return s.replace('或者','\n或者')
 if len(s)<=16:return s
 candidates=[i for i in range(4,len(s)-3) if s[i] not in '，。？！、：“”》' and s[i-1] not in '《“']
 i=min(candidates,key=lambda i:abs(i-len(s)/2)-(4 if s[i-1] in '，、。：？！》' else 0))
 return s[:i]+'\n'+s[i:]
cues={}
for sh in shots[1:]:
 b=sh['b'];a=sh['a'];ns=sh['nums']
 weights=[count(lines[n])+.8 for n in ns]
 for i,n in enumerate(ns):
  f=lambda k:round(a+(b-a)*sum(weights[:k])/sum(weights),3)
  cues[n]=(f(i),f(i+1),lines[n])
if __name__=='__main__':
 def save(name,text):(out/name).write_text(text+'\n',encoding='utf-8-sig')
 def srt(vo):return '\n\n'.join(f'{n}\n{clock(a)} --> {clock(b)}\n'+(s if vo else wrap(n,s)) for n,(a,b,s) in cues.items())
 save('01 手太阴肺经.srt',srt(False))
 save('配音稿·逐句定时.srt',srt(True))
 save('配音稿·纯文本.txt','\n\n'.join(''.join(s['vo'] for s in shots[1:] if s['scene']==i) for i in range(1,13)))
 save('配音稿·分镜与读音.txt','按分镜表固定镜头起止，多句镜头按字数和标点分配时长。实际录音后请按停顿对齐。朗读时 S34 的 nào 读作臑。\n'+raw.split('**读音**')[1].split('**字幕')[0].strip()+'\n\n'+'\n\n'.join(f"{s['id']}   {clock(s['a'])[3:]} — {clock(s['b'])[3:]}\n"+'\n'.join(f'S{n:02}　{lines[n]}' for n in s['nums']) for s in shots[1:]))
 (d/'分镜.json').write_text(json.dumps(dict(shots=shots[1:],cues=cues),ensure_ascii=False,indent=2),'utf8')
 pure=raw.split('## 配音稿·纯文本')[1].split('## 时长分配')[0]
 p=[s.strip() for s in pure.splitlines() if '／' in s]
 print('Text differences',[(i,lines[i],s) for i,s in enumerate('／'.join(p).split('／'),1) if s!=lines[i]][:8])
 print('OK',len(lines),shots[-1]['b'])
