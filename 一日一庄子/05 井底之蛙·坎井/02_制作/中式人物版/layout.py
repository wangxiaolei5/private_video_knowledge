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
A=V
title='05 井底之蛙_中式人物版'
fps=30
T=324
def sat(x):return min(1,max(0,x))
def ease(x):
 x=sat(x);return x*x*(3-2*x)
def win(x,a,b,f):return ease((x-a)/f)*ease((b-x)/f)
def stamp(n):
 m=round(n*1000/fps)
 return f'00:{m//60000:02}:{m//1000%60:02},{m%1000:03}'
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
@lru_cache(2)
def shade(y):
 yy,xx=np.mgrid[-213:213,0:1080]
 z=np.exp(-((yy/103)**2+((xx-498)/581)**6))
 return np.uint8(np.dstack([np.full(z.shape,k) for k in [18,31,29]]+[z*146]))
