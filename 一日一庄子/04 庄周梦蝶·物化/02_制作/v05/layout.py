from pathlib import Path
import re,os,math,sys,bisect,json,subprocess,time
from math import sin,cos,pi,exp
from functools import lru_cache
import cv2,numpy as np
from PIL import Image,ImageFont,ImageDraw,ImageFilter
V=Path(__file__).resolve().parent
D=V.parent
os.chdir(D)
cv2.setNumThreads(1)
out=D.parent/'03_成片'
fonts=D.parents[2]/'xmfilm/assets'
art=sorted((D/'分镜').glob('分镜*.png'))
title='04 庄周梦蝶_v05'
fps=30
T=270.5
def sat(x):return min(1,max(0,x))
def ease(x):
 x=sat(x);return x*x*(3-2*x)
def win(x,a,b,f):return ease((x-a)/f)*ease((b-x)/f)
def stamp(n):
 m=round(n*1000/fps)
 return f'00:{m//60000:02}:{m//1000%60:02},{m%1000:03}'
def actual(t):
 return t*.90 if t<=132 else (118.8+(t-132)*(.91) if t<=181.5 else 163.845+(t-181.5)*(103.155/105.5))
def logical(t):
 return t/.9 if t<=118.8 else (132+(t-118.8)/.91 if t<=163.845 else 181.5+(t-163.845)*(105.5/103.155))
lines=[r.split(' ',1) for r in (V/'节奏.txt').read_text('utf8').splitlines()]
lines=[[str(actual(float(a))),*b] for a,*b in lines]
subs=[];dur=[]
pauses={144.7:2,273:2,108.9:.67,129.2:.65,189.65:.82,198.7:1.2,202.5:.75,212.45:.9,223.05:.75,255:.72,262.8:.85,270.15:.56,278.65:.8}

def han(s):return re.sub('[^一-龥]','',s)
for i,((start,s),(stop,*_)) in enumerate(zip(lines,lines[1:])):
 a=round(float(start)*fps);b=round(float(stop)*fps)
 b-=round(fps*pauses.get(round(logical(float(start)),2),0))
 dur.append((a,b,s.replace('/','')))
 parts=s.split('/')
 weights=[len(han(x))**.67+(1.55 if '……' in x else 0) for x in parts]
 last=a
 for j,v in enumerate(parts):
  end=round(a+(b-a)*sum(weights[:j+1])/sum(weights))
  subs.append((last,end,v,'「' in s));last=end
script=next((D.parent/'01_脚本').glob('*v05.md')).read_text('utf8').split('## 口播正文')[1].split('***')[0].strip()
assert re.sub(r'\s','',script)==''.join(v for a,b,v,q in subs)
def write():
 (out/(title+'.srt')).write_text('\n\n'.join(f'{i+1}\n{stamp(a)} --> {stamp(b)}\n{v}' for i,(a,b,v,q) in enumerate(subs)),encoding='utf-8-sig')
 (out/(title+'·配音原文.txt')).write_text(script+'\n','utf-8-sig')
 (out/(title+'·配音时间表.txt')).write_text('正文约 4 分 27 秒。区间间隙为留白，请按需停顿，片尾题字不读。\n\n'+'\n'.join(f'{stamp(a)} – {stamp(b)}  {s}' for a,b,s in dur)+'\n00:04:27,000 – 00:04:30,500  【片尾题字，无口播】','utf-8-sig')
 print('subtitles',len(subs),'min',min((b-a)/fps for a,b,v,q in subs),'max',max(len(v) for a,b,v,q in subs))
@lru_cache(45)
def font(st,z):
 f=ImageFont.truetype(str(fonts/(st+'.ttf')),z)
 if st=='serif':f.set_variation_by_axes([650])
 return f
@lru_cache(96)
def words(s,z,sty='serif',gap=2,c='#fff9e8',shadow=False):
 f=font(sty,z)
 widths=[f.getlength(ch) if ch not in '，、。？！：；“”' else z*.7 for ch in s]
 w,h=round(sum(widths)+gap*(len(s)-1)+z),int(2*z)
 lay=Image.new('RGBA',(w,h));d=ImageDraw.Draw(lay)
 x=z/2
 for ch,l in zip(s,widths):
  a,b,g,r=f.getbbox(ch)
  y=z-(r+b)/2
  if ch in '，。、':y+=z*.29
  if ch in '「“':y-=z*.27
  if ch in '」':y+=z*.26
  if ch=='”':y-=z*.27
  d.text((x+(l-g-a)/2,y),ch,fill=c,font=f,stroke_width=2 if shadow else 0,stroke_fill='#142724d2' if shadow else None)
  x+=gap+l
 if shadow:
  sh=Image.new('RGBA',lay.size,(13,25,23,0));sh.putalpha(lay.getchannel('A').filter(ImageFilter.GaussianBlur(5)))
  sh.alpha_composite(lay,(0,-3));lay=sh
 return np.asarray(lay)
def over(im,a,x,y,op=1):
 if op<=.001:return
 h,w=a.shape[:2];left=round(x-w/2);top=round(y-h/2)
 i=max(0,left);j=max(0,top);r=min(im.shape[1],left+w);b=min(im.shape[0],top+h)
 if r<=i or b<=j:return
 u=im[j:b,i:r];v=a[j-top:b-top,i-left:r-left]
 mask=cv2.convertScaleAbs(v[:,:,3],alpha=op);mask=cv2.merge((mask,)*3)
 cv2.multiply(u,cv2.bitwise_not(mask),u,scale=1/255)
 cv2.add(u,cv2.multiply(cv2.cvtColor(v,cv2.COLOR_RGBA2RGB),mask,scale=1/255),u)
def label(im,x,y,s,z,gap=6,c='#203e3e',op=1,sty='brush'):
 over(im,words(s,z,sty,gap,c),x,y,op)
def endcard(im,a):
 label(im,454,531,'你们那里',111,14,'#f9eccb',a)
 label(im,573,701,'也会做梦吗？',103,7,'#ffd694',a)
def opening(im,a):
 h,w=527,922
 y,x=np.mgrid[-1:1:h*1j,-1:1:w*1j]
 m=np.uint8(212*np.clip((1-x*x-y*y)*1.62,0,1))
 over(im,np.dstack((np.full((h,w,3),(250,238,210),np.uint8),m)),539,318,a)
 label(im,537,235,'一日一庄子   ·   第四集',39,5,'#72402a',a,'serif')
 label(im,536,393,'庄周梦蝶',127,11,op=a)
@lru_cache(2)
def shade(y):
 yy,xx=np.mgrid[-213:213,0:1080]
 z=np.exp(-((yy/103)**2+((xx-498)/581)**6))
 return np.uint8(np.dstack([np.full(z.shape,k) for k in [18,31,29]]+[z*146]))
def typeframe(im,n):
 t=logical(n/fps)
 if 63.9<=t<68.47:opening(im,win(t,63.9,68.47,.51))
 if t>=286.94:endcard(im,ease((t-286.94)/.55))
 if 144.48<t<149.5:endcard(im,win(t,144.48,149.5,.63))
 for a,b,s,q in subs:
  if a<=n<b:
   txt=s.strip('「」').rstrip('，。；：')
   z=min(67,int(848/len(txt))-2)
   if s.startswith('“你们那里'):continue
   y=1440
   over(im,shade(y),540,y,.99)
   over(im,words(txt,z,'serif',2,'#ffedbc' if q or txt=='“不知周也。”' else '#fffced',True),506,y)
   break
if __name__=='__main__':write()
