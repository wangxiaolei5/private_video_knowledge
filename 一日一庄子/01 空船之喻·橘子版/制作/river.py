from voice import *
import re,numpy as np,math
from scipy.signal import butter,sosfilt
from scipy.ndimage import uniform_filter1d
R=24000; out=D.parent/'成片';out.mkdir(exist_ok=True)
def stamp(t):
 n=round(t*1000);return f'00:{n//60000:02}:{n//1000%60:02},{n%1000:03}'
def only(s):return re.sub('[^一-龥]','',s)
def norm(a):return a/(np.sqrt(np.mean(a*a))+.000001)
def band(x,lo,hi):return sosfilt(butter(2,[lo,hi],fs=R,btype='bandpass',output='sos'),x).astype('f')
seq=[];sub=[];clips=[];st=.16;sync={};con=[]
for i,r,t,s,v,p,pitch in lines:
 x,sr=sf.read(p);assert sr==R
 marks=json.loads(p.with_suffix('.json').read_text('utf8'))
 assert only(''.join(w for w,o,d in marks))==only(s),i
 active=np.where(abs(x)>.0025)[0]
 begin=max(0,active[0]-int(.056*R));z=begin/R;x=x[begin:active[-1]+1584]
 x=band(x,76,10200);x=.64*np.tanh(norm(x)*.112/.64)
 x[:300]*=np.linspace(0,1,300);x[-600:]*=np.linspace(1,0,600)
 en=st+len(x)/R
 print(i, round(st,2),round(en,2),t)
 seq.append([st,en]);clips.append((st,x));sync[i]=st
 pts=[];e=0
 for w,o,d in marks:
  pts.extend(st+o+q*d/len(w)-z for q in range(len(w)))
 j=0;segments=t.split('/');beg=st-.058
 for n,part in enumerate(segments):
  j+=len(only(part))
  end=pts[j]-.06 if n<len(segments)-1 else en+.11
  sub.append([beg,end,part,i]);beg=end
 st=en+{1:.59,2:.26,3:.33,4:.44,5:.47,6:.55,7:.21,8:.17,9:.37,10:.18,11:.45,12:.31,13:.26,14:.48,15:.25,16:.44,17:.66,18:.69,19:.25,20:.52,21:.31,22:.51,23:.39}.get(i,.29)
 con.append(t.replace('/',''))
T=math.ceil(en+3.64)
for j,(s,e,txt,n) in enumerate(sub):
 assert e>s and (not j or s>=sub[j-1][1]-.001)
print('total',T,len(sub),'min',min(e-s for s,e,*_ in sub))
(D/'时轴.json').write_text(json.dumps([T,seq,sub],ensure_ascii=False),'utf8')
(out/'01 空船之喻.srt').write_text('\n\n'.join(f'{i+1}\n{stamp(a)} --> {stamp(b)}\n{t}' for i,(a,b,t,_) in enumerate(sub)),encoding='utf-8-sig')
(D.parent/'01 空船之喻·旁白.md').write_text('# 一日一庄子 · 空船之喻\n\n'+'\n\n'.join(('> '+x+'\n>\n> ——《庄子·山木》') if i==17 else x for i,x in enumerate(con))+'\n\n片尾题字　他没回头。他看不起我。中间，隔着一个猜测。\n\n---\n\n故事据[《庄子·山木》](https://zh.wikisource.org/wiki/莊子/山木)中“方舟而济于河”一段白话改写，保留原文反问。老周、橘子、耳机和朋友均为本集虚构，借《庄子·山木》的两个情形讲明虚己。片尾题字为本集解读。','utf8')
N=T*R;V=np.zeros(N,'f');B=np.zeros_like(V);W=np.zeros_like(V);F=np.zeros_like(V)
def add(y,st,clip):
 k=int(R*st);l=min(N-k,len(clip))
 if l>0:y[k:k+l]+=clip[:l]
for s,x in clips:
 add(V,s,x)
 for a,g in [(.058,.037),(.11,.019),(.167,.012)]:add(V,s+a,x*g)
rand=np.random.default_rng(22536);pi=np.pi
def clock(d):return np.arange(int(R*d),dtype='f')/R
def noise(t,l,h):return norm(band(rand.normal(size=len(t)),l,h))
def harp(t,m,g=.04,d=5.8,fl=False,slide=0):
 x=clock(d);f=440*2**((m-69)/12);ph=2*pi*f*(x-slide*.12*(1-np.exp(-x/.12)))+.11*np.sin(x*29)
 if fl:
  y=(np.sin(ph)+.15*np.sin(ph*2)+.058*np.sin(ph*3)+.028*noise(x,470,1800))*np.sin(pi*x/d)**1.5
 else:
  y=sum(c*np.sin(ph*k*(1+k*.00027))*np.exp(-(3.2+.65*k)*x/d) for k,c in [(1,.94),(2,.48),(3,.23),(4,.071),(5,.08),(7,.053)])
  y+=noise(x,760,4400)*np.exp(-x*54)*.07
  y*=np.minimum(1,x*93)*np.minimum(1,(d-x)*3)
 for delay,v in [(0,1),(.192,.155),(.348,.126),(.528,.07),(.71,.039)]:add(B,t+delay,g*v*y)
for i,m in [(1,38),(2,33),(4,38),(6,41),(8,36),(10,38),(12,33),(14,38),(15,29),(17,33),(19,38),(20,41),(21,36),(22,38),(23,33),(24,38)]:
 s=sync[i];harp(s,m,.018,8.5,True);harp(s+.42,m+7,.011,7.63,True)
for i,notes,step in [(1,[62,69,67,62],1.32),(2,[57,60,62],1.46),(4,[69,72,69,65],1.55),(6,[50,57,60],.92),(8,[57,60,57],1.69),(10,[50,62,69,67],1.3),(12,[62,57,53],1.62),(14,[65,69,72],1.49),(15,[57,62,65,60],1.63),(17,[53,57,60,62,67],1.36),(19,[69,67,62],1.5),(21,[57,62,65,69],1.42),(23,[67,65,60],1.33),(24,[57,60,62],1.2)]:
 for k,m in enumerate(notes):harp(sync[i]-.1+k*step+.16*(k%2),m,.035 if k else .046,5.3,False,.02 if k==1 else .0)
for n,m in [(2,69),(5,65),(10,62),(15,69),(18,65),(21,67),(23,69)]:harp(sync[n],m,.014,4.8,True)
for k,m in enumerate([50,57,62,69,74]):harp(en-.02+.29*k,m,.039)
def wave(st,d,g,h=3100):
 x=clock(d);p=x/d
 add(W,st,g*(.68*noise(x,89,445)+.49*noise(x,410,h)+.15*noise(x,2600,6100))*np.exp(-p*3.4)*np.minimum(p*9,1))
def bell(st,h,g):
 x=clock(.27);add(W,st,g*np.sin(2*pi*h*(x+3*x*x))*np.exp(-27*x)*np.minimum(1,x*460))
for st in np.arange(0,T,.77):
 wave(st,rand.uniform(1.5,4.2),rand.uniform(.003,.009)); 
 if rand.random()<.28:bell(st,rand.uniform(370,910),.009)
for n in [3,5,6,8,10,14,15,17,19,21,23,24]:wave(sync[n],2.57,.018)
hit=seq[0][1]+.09
for st,g in [(hit,1),(hit+.132,.35)]:
 x=clock(.7);add(F,st,g*(.147*np.sin(2*pi*x*122)*np.exp(-15*x)+.095*np.sin(2*pi*x*289)*np.exp(-21*x)+.096*noise(x,89,1100)*np.exp(-59*x))*np.minimum(1,x*1254))
wave(hit+.02,2,.058)
for j in range(6):bell(hit+.09*j+.12,400+79*j,.019)
for n in [5,8,11,18,20,22]:bell(sync[n]+.14,641,.026)
for i in [0,2,5,9,18,20,23]:
 st=seq[i][1]-.49;wave(st,2,.016)
for ch,base in [(1,1440),(4,1260),(21,1740)]:
 for j in range(2):
  x=clock(.4);add(W,sync[ch]+.49*j+.35,.009*np.sin(2*pi*base*(x+x*x*.42+.003*np.sin(x*23)))*np.sin(pi*x/.4)**2)
for j in range(15):
 at=hit+.3+j*.124
 x=clock(.21)
 add(F,at,np.sin(2*pi*x*(219+j*13))*np.exp(-40*x)*.049)
 bell(at+.47,385+j*30,.057)
 wave(at+.41,.35,.013)
i=sync[13]
for n in range(9):
 x=clock(.25)
 add(F,i+.45*n,.035*noise(x,190,590)*np.exp(-x*25)+.016*noise(x,920,3600)*np.exp(-x*35))
for st in (sync[15]+.07,sync[24]+.08):
 for n in range(2):
  x=clock(.3);add(F,st+n*.17,.036*noise(x,168,470)*np.exp(-x*19))
for start,end in [(sync[4]-.09,sync[5]),(sync[16]-.08,sync[16]+1.26),(sync[20]-.35,sync[21])]:
 a=int(R*start);b=int(R*end);B[a:b]*=.24
 B[a-4900:a]*=np.linspace(1,.24,4900);B[b:b+5100]*=np.linspace(.24,1,5100)
duck=1-.46*np.clip(uniform_filter1d(abs(V),int(R*.32))*17,0,1)
a=np.stack([V+F+W+B*duck,V+F+np.roll(W,478)+np.roll(B,166)*duck],axis=-1)
a=np.tanh(a*1.58)*.955
a[:1700]*=np.linspace(0,1,1700)[:,None];a[-int(R*1.37):]*=np.linspace(1,0,int(R*1.37))[:,None]
for nm,arr in [('人声',V),('配乐',B),('环境',W+F),('混音',a)]:sf.write(D/(nm+'.wav'),arr,R,subtype='PCM_24')

