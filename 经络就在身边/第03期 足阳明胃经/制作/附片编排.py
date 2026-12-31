from 三期台本 import D,out,read,save,stamp,srt,flat,arts,fps
import re,json,zipfile,io,csv
source=read(13)
work=D/'附片工程'
work.mkdir(exist_ok=True)
dest=out/'附片 胃胀反酸那几天'
dest.mkdir(exist_ok=True)
video=dest/'附｜胃胀反酸那几天，手上能做的几件小事·无声字幕版.mp4'
script={int(i):s for i,s in re.findall(r'^\*\*F(\d+)\*\*　(.*)$',source,re.M)}
assert len(script)==14
T=[];segs={}
def ss(v):return int(v[:2])*60+float(v[3:])
for li in source.splitlines():
 if not li.startswith('| A1 |'):continue
 _,_,seg,j,_,tim,*_=li.split('|')
 j=int(j.strip()[-3:]);seg=seg.strip()
 a,b=map(ss,re.findall(r'\d\d:\d\d\.\d',tim))
 assert j==len(T)+1 and (j==1 or a==z)
 z=b;T.append(int(a));segs.setdefault(seg,[]).append(j)
T.append(int(z))
assert T==[0,7,11,22,32,43,56,63,69,75,81,87,90] and len(segs)==8
# Slash marks a change of screen. A vertical line is a line break within a cue.
data=[
 (1,0,7,'胃胀、反酸、嗳气那几天/肚子里像憋着一团气/有三个地方，可以试试'),
 (2,7,11,'先说清楚，谁不能按/比怎么按更要紧'),
 (3,11,20,'孕妇、小孩/皮肤破了或正在出血的/吃着抗凝药的/还有胃溃疡正在发作、|近期做过手术的/这几类别自己按'),
 (4,22,30,'呕血、黑便、疼得停不下来/体重突然掉、吞咽困难、发热/出现一样，就停下，去医院'),
 (5,32,37,'界线也说清楚/古书里写的是取穴/用的是针和灸'),
 (5,37,43,'按揉不是针，也不是灸/是后来的人在日子里用出来的'),
 (6,43,50,'第一个，足三里/外膝眼下三寸，胫骨外侧一横指/用拇指轻按'),
 (6,50,56,'一分钟以内，酸胀就够/不用按到痛'),
 (7,56,63,'第二个，梁丘/膝盖骨外上缘，往上两寸/突发胃痛，先别按，及时就医'),
 (8,63,69,'第三个，天枢/肚脐旁边两寸/只能轻轻贴着，不许往下压'),
 (9,69,75,'网上常说的中脘，不在胃经上/它在任脉，肚脐正上四寸'),
 (10,75,81,'腿上也可以从上往下轻推/不刮、不掐，每天几分钟'),
 (11,81,87,'每个人不一样/别把“按通了”当成经络通了的证据'),
 (12,87,89.75,'可以试试，不能替代诊疗')]
revisions={1:'胃胀、反酸、嗳气那几天，肚子里像憋着一团气。有三个地方，可以试试。',7:'第一个，足三里。外膝眼下三寸，胫骨外侧一横指，用拇指轻按。',9:'第二个，梁丘。膝盖骨外上缘，往上两寸。突发胃痛，先别按，及时就医。',14:'可以试试，不能替代诊疗。'}
breaks={1:[2.5,4.75],2:[9.33],3:[12.25,14.3,15.75,18.65],4:[24.58,27.33],5:[33.58,35.5],6:[39.63],7:[44.92,48.5],8:[53.33],9:[57.5,60],10:[64.5,66.33],11:[72.13],12:[78],13:[82.88]}
timed={};sub=[];byshot={}
for i,(j,a,b,cues) in enumerate(data,1):
 text=revisions.get(i,script[i])
 assert flat(text)==flat(cues),(i,text,cues)
 byshot.setdefault(j,[]).append(i)
 timed[i]=(a,b,text)
 pts=[a]+[round(v*24)/24 for v in breaks.get(i,[])]+[b]
 assert len(pts)==len(cues.split('/'))+1
 for k,cap in enumerate(cues.split('/')):sub.append((pts[k],pts[k+1],cap.replace('|','\n'),i))
assert all(a<b and b-a>=1.2 for a,b,s,i in sub)
assert not any((a<22 and b>20) or (a<32 and b>30) for a,b,s,i in sub)
if __name__=='__main__':
 print(T,len(sub),timed)
