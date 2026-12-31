from world import *
script=next((D.parent/'01_脚本').glob('*v01.md')).read_text('utf8').split('## 口播正文')[1].split('***')[0].strip()
paras=script.split('\n\n')
# shot cues keyed to actual wording; a comma starts a new scene inside a paragraph
plan="""hook
woman
market
blade
carve,鱼鳞:scale
weigh,看眼:eye
market
cobbler
heel,就知道:street
cobbler
sew
mason,小锤:hammer,他就:tile
wire,他知道:street
market
man
woman
read,对方:talk
inward
title
meet
sing
sing
leap,入休:recess,赴水:float,蹶泥:mud,還虷:pond
leap,钻进:recess,跳进:float,踩进:mud,回头:pond,没有:smile
king,夫子:invite
float,你怎么:invite
sage
edge,而右:jam
jam
edge,千里:ocean,千仞:deep,禹的:rain,汤的:sunset
shock
child
inward,是那个:market
read
reflect
happy
edge
meet
king,也不是:above
listen,你在:near
sage,河伯:ocean
log,騏驥:horse,捕鼠:cat
log,一天:horse,抓老鼠:cat
sage
woman
man
inward
market,他说:cobbler,他选:street
child
reflect
read
smile
sew,你做:cook,你记:family,你半夜:window
king
last""".splitlines()
assert len(plan)==len(paras)
rests={0:.24,1:.77,6:.34,10:.4,14:.61,17:.46,18:.4,20:.21,21:.36,22:.41,24:.39,26:.52,27:.42,29:.48,30:1.05,31:.31,32:.56,33:.39,34:.94,35:1.19,37:.47,39:2,40:.38,41:.5,43:.65,46:.61,48:.71,49:.61,50:.54,51:.75,53:.55,54:.8}
def split(s):
 if s=='对方回你一句"哦，就是那个嘛"。':return ['对方回你一句','"哦，就是那个嘛"。']
 if s.startswith("这些人"):return ['这些人，','我们平时叫他们"师傅"。']
 if s.startswith('回头看看'):return ['回头看看那些小虫、','小蟹、蝌蚪，']
 if s.startswith('今天你一定'):return ['今天你一定也遇到过这样的人：','他做的事你看不上，']
 if s.startswith("我们给的"):return ['我们给的客气，','也就两个字：','哦，那个啊。']
 if s.startswith("你会修"):return ['你会修一个别人','怎么也修不好的东西。']
 for q in ['他就知道哪块砖','就知道是今天到的','他知道这条街的管子','你有多久','你记得这条街上','你半夜能听出','你上一次在心里说']:
  s=s.replace(q,q+'|')
 s=re.sub(r'([，；：。！？、][」"]?)',r'\1|',s)
 s=s.replace('|"，','"，').replace('|"。','"。')
 ls=[]
 for a in s.split('|'):
  if not a:continue
  if ls and (len(ls[-1])<=5 or len(a)<=4 or a[0] in '，。？"」' and len(a)<=2) and len(a+ls[-1])<=13 and ls[-1][-1] not in '。！？':ls[-1]+=a
  elif ls and a[0] in '，。！？」':ls[-1]+=a
  else:ls.append(a)
 return ls
data=[];marker=[]
for i,(s,desc) in enumerate(zip(paras,plan)):
 items=desc.split(',');a=0;mode=items[0]
 for item in items[1:]+[':stop']:
  part,new=item.split(':');b=s.index(part,a) if part else len(s)
  marker.append((len(data),mode,i))
  for ch in split(s[a:b]):
   h=len(re.findall('[一-鿿]',ch))
   val=h+(.65 if ch[-1] in '。！？；」' else .32)
   if i in [20,22,24,27,30,41]:val*=1.18
   if i in [35,39,48,51,52,53,54]:val*=1.14
   if i==20:val+=2.6
   data.append([i,ch,max(4.2,val),0])
  a=b;mode=new
 data[-1][-1]=rests.get(i,.18)
rate=(320-sum(q[-1] for q in data))/sum(q[2] for q in data)
subs=[];cur=0
for i,s,n,g in data:
 end=cur+rate*n
 subs.append((round(cur*fps),round(end*fps),s,i in [20,22,24,27,30,41,53]))
 cur=end+g
assert ''.join(x[2] for x in subs)==re.sub(r'\s','',script)
shots=[(subs[j][0],m,k) for j,m,k in marker]+[(320*fps,'end',55),(324*fps,'done',56)]
pos=[a for a,b,c in shots]
def write():
 (out/(title+'.srt')).write_text('\n\n'.join(f'{i+1}\n{stamp(a)} --> {stamp(b)}\n{v}' for i,(a,b,v,q) in enumerate(subs)),encoding='utf-8-sig')
 (out/(title+'·配音原文.txt')).write_text(script+'\n','utf-8-sig')
 rows=['配音预排，原稿全文。按时间段读，间隙留白。']
 for i,s in enumerate(paras):
  rows1=[row for row,d in zip(subs,data) if d[0]==i]
  rows.append(stamp(rows1[0][0])+' – '+stamp(rows1[-1][1])+'  '+s)
 (out/(title+'·配音时间表.txt')).write_text('\n\n'.join(rows)+'\n\n00:05:20,000 – 00:05:24,000  片尾题字不读。','utf-8-sig')
 (V/'分镜时间表.tsv').write_text('开始\t结束\t场景\t台词\n'+'\n'.join(stamp(a)+'\t'+stamp(b)+'\t'+m+'\t'+''.join(x[2] for x in subs if a<=x[0]<b) for (a,m,k),b in zip(shots,pos[1:])),'utf-8-sig')
def typeframe(im,n):
 t=n/fps
 sidx=bisect.bisect_right(pos,n)-1
 a,m,k=shots[sidx]
 if m=='hook':
  op=1-ease((t-4.55)/.58)
  label(im,440,286,'这活儿',132,9,'#fff3c5',op)
  label(im,567,472,'谁不会啊？',151,8,'#ffd88d',op)
 if m=='title' or m=='end':
  op=win(t,a/fps,pos[sidx+1]/fps,.46)
  label(im,540,262,'一日一庄子   ·   第五集',39,6,'#ffdea4',op,'serif')
  if m=='title':label(im,540,433,'井底之蛙',148,11,'#fff6cc',op)
  else:
   label(im,438,411,'你那口井，',109,4,'#fff4d2',op)
   label(im,572,556,'也值得被看见。',104,4,'#ffe399',op)
 for a,b,s,q in subs:
  if a<=n<b:
   v=s.strip('「」').rstrip('，。；：')
   v=re.sub(r'"([^"]+)"',r'“\1”',v)
   z=min(69,int(855/len(v))-2)
   y=1430
   over(im,shade(y),540,y,1)
   over(im,words(v,z,'serif',2,'#ffe2a0' if q else '#fffced',True),510,y)
   break
if __name__=='__main__':
 write()
 print(len(subs),len(shots)-1)
 for i,r in enumerate(paras):print(i,'/'.join(d[1] for d in data if d[0]==i))
 print([(m,round(a/30,1),round((b-a)/30,1)) for (a,m,k),b in zip(shots,pos[1:]) if b-a<60])
