import sys
from pathlib import Path
d=Path.cwd()
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'序章 补气与山河·淡彩成片'/'制作'))
import 绘卷 as m
m.tm=140;m.C=None
from PIL import Image,ImageOps,ImageDraw
import numpy as np,cv2
os=m.os;os.chdir(d)
from scipy.ndimage import distance_transform_edt,gaussian_filter
orig=Image.open('用户参考原图.png')
ref=np.array(orig.crop((820,110,1536,1440)),dtype=np.float32)
h,w=ref.shape[:2];Y,X=np.indices((h,w))
def mask(p):
 surf=m.sk.Surface(w*3,h*3);c=surf.getCanvas();c.clear(0);c.scale(3,3)
 c.drawPath(m.path(p),m.paint('FFFFFF'))
 return np.asarray(Image.fromarray(surf.makeImageSnapshot().toarray()[:,:,3]).resize((w,h),Image.Resampling.LANCZOS))/255.
def img(a):return Image.fromarray(a.clip(0,255).astype('uint8'))
def ramp(x):
 x=np.clip(x,0,1)
 return x*x*(3-2*x)
# follow the watercolor perimeter, preserving individual strands and near-white folds
sil=('M144 228 C198 163 293 110 411 145 Q392 126 423 111 L448 107 C444 69 488 61 504 61 '
 'C549 39 643 94 642 172 Q630 242 576 223 Q610 259 568 256 '
 'C603 319 632 430 596 489 C576 566 532 607 462 627 '
 'Q469 684 493 716 Q516 707 527 721 Q553 716 556 740 Q559 802 581 845 '
 'C602 853 678 971 716 1084 L722 1340 L35 1340 Q62 1286 62 1229 '
 'C65 1192 85 1164 103 1128 Q132 1057 155 989 C172 943 216 916 244 886 Q264 847 293 812 '
 'Q264 711 243 706 C213 705 145 755 125 701 L123 670 L108 644 L112 628 '
 'Q89 625 97 603 C102 565 34 581 77 524 Q133 446 97 463 Q107 439 90 417 '
 'Q96 362 107 322 Q121 264 144 228Z')
base=mask(sil)
sd=distance_transform_edt(base>.48)-distance_transform_edt(base<.48)
paper=np.array([249.5,246,237.5])
diff=(paper-ref)@[.44,.45,.11]
soft=ramp((diff-4.2)/13.5)
strand=(1-np.exp(-np.maximum(0,diff-3.0)/64))*soft
hairzone=(((X<194)&(Y<409))|((X>464)&(Y<727))|(Y<258))
outer=mask('M0 0 L716 0 L716 1329 L53 1329 L60 1210 L107 1125 L133 1045 L158 960 L206 912 L238 882 L265 829 L250 743 L0 781Z')
halo=np.where(hairzone,93,np.where(Y<810,16,6))
al=np.maximum(ramp((sd-1)/4.5),ramp((diff-3)/22)*ramp((sd+7)/5))
al=np.maximum(al,strand*ramp((halo+sd)/10)*outer)
al=np.maximum(al,base*ramp((Y-800)/75))
edge=mask('M-2 950 L151 1028 L119 1107 Q102 1147 81 1180 L55 1238 L-2 1243Z')
al*=1-edge*ramp((Y-1090)/34)
al=np.clip(al,0,1)
fg=paper+(ref-paper)/np.maximum(al[:,:,None],.028)
fg=np.clip(fg,0,255)
strandMask=hairzone*(1-ramp((sd+9)/5))*(1-ramp((diff-38)/50))
fg=fg*(1-strandMask[:,:,None])+np.array([67,50,43])*strandMask[:,:,None]
al=al*(1-strandMask)+strandMask*(diff.clip(0,200)/183)*soft*outer*ramp((halo+sd)/10)
al=al.clip(0,1)
# retain the ivory lapel. tint the top robe with mineral green
robe=mask('M292 811 Q309 854 296 897 Q356 782 491 716 Q512 704 529 718 L635 706 L718 1057 L721 1330 L29 1335 L79 1098 L165 910 L263 825Z')
gown=mask('M83 1335 C111 1198 251 939 392 832 Q489 741 563 712 L719 787 L720 1332Z')
def tint(amt):
 tone=fg.copy()
 hi=ramp((fg[:,:,0]-196)/48)
 tone=fg-((1-hi*.83)*amt*gaussian_filter(robe*(.24+.76*gown),1.65))[:,:,None]*[93,21,14]
 return tone.clip(0,255)
def layer(rgb):
 return img(np.dstack([rgb,255*al]))
layer(fg).save('../人物·素衣.png')
layer(tint(.62)).save('../人物·青衣.png')
texture=np.asarray(orig.crop((0,0,1536,132))).astype('f')
texture=texture-gaussian_filter(texture,(12,12,0))
tex=np.vstack([texture,texture[::-1]]*6)
def paperbase(W,H):return img((tex[:H,:W,:]*.88)+paper)
def portrait(pic):
 W,H=960,1200
 b=paperbase(W,H)
 bg=ImageOps.mirror(Image.open('山水.png').convert('RGB')).crop((54,0,1014,1200))
 sun=bg.crop((62,338,391,667)).resize((193,193),Image.Resampling.LANCZOS)
 y,x=np.mgrid[:H,:W]
 a=.24+.41*ramp((y-493)/477)
 a*=ramp((y-641)/72)
 a*=.88
 a*=1-.88*ramp((295-np.hypot(x-335,y-642))/192)
 a*=1-.85*ramp((y-1000)/157)
 back=img(np.array(b)*(1-a[:,:,None])+np.asarray(bg)*a[:,:,None])
 sm,tn=np.mgrid[:193,:193]
 back.paste(sun,(72,255),img(198*ramp((96-np.hypot(sm-96,tn-96))/7)))
 back.paste(pic,(244,42),pic)
 return back
portrait(layer(tint(.62))).save('../山水侧颜.png')
portrait(layer(tint(.62))).resize((720,900),Image.Resampling.LANCZOS).save('小样.jpg',quality=97,subsampling=0)
bb=Image.new('RGB',(w,h),'#215F60');bb.paste(layer(fg),(0,0),layer(fg));bb.resize((510,948)).save('边缘.png')

# Preserve the paper grain across the painted, lowered eyelid.
def closed():
 raw=tint(.62)
 light=np.array([252,222,190])
 shadow=np.array([231,176,140])
 t=ramp((X-117)/88)
 base=light*(1-t[:,:,None])+shadow*t[:,:,None]
 base+=tex[:h,:w]
 def haze(x,y,u,v,tone,op):
  a=op*np.exp(-((X-x)/u)**2-((Y-y)/v)**2)
  base[:]=base*(1-a[:,:,None])+np.array(tone)*a[:,:,None]
 haze(164,462,43,15,[203,121,91],.5)
 haze(147,473,29,10,[255,217,180],.83)
 haze(173,479,32,10,[195,104,71],.34)
 haze(134,445,7,22,[254,236,207],.87)
 haze(139,493,9,23,[251,224,189],.9)
 zone=mask('M116 451 Q126 432 162 434 L206 451 L199 490 L143 510 Q117 501 116 451')
 a=gaussian_filter(zone,3.21)[:,:,None]
 raw=raw*(1-a)+base*a
 alpha=al.copy()
 morph=ramp((Y-446)/10)*ramp((489-Y)/8)*ramp((127-X)/14);raw=raw*(1-morph[:,:,None])+(np.array([251,224,194])+tex[:h,:w])*morph[:,:,None]
 cut=mask('M132 440 L94 440 Q113 467 98 492 L132 494Z')
 alpha=alpha*(1-morph)+cut*morph
 def pen(p,clr,opacity=1,sigma=.42):
  a=gaussian_filter(mask(p)[427:505,70:225],sigma)[:,:,None]*opacity
  rgb=np.array([int(clr[j:j+2],16) for j in (0,2,4)])
  raw[427:505,70:225]=raw[427:505,70:225]*(1-a)+a*(rgb+tex[427:505,70:225])
  alpha[427:505,70:225]=np.maximum(a[:,:,0],alpha[427:505,70:225])
 pen('M97 446 Q113 466 99 491 Q109 467 97 446','8E503B',.83)
 pen('M88 471 Q95 476 104 472 L105 477 Q94 480 88 471','45271D')
 pen('M98 471 Q95 474 90 470 Q95 477 99 474','4C2D23')
 pen('M130 456 C144 451 164 466 182 462 Q174 483 144 478 L132 470Z','BE6454',.20,2)
 pen('M131 463 C145 465 158 475 178 465 Q159 474 131 463','9C533D',.61)
 pen('M126 475 C145 486 177 474 189 462 C174 478 155 491 126 475','8F483C',.77,1.1)
 pen('M121 475 C142 481 165 475 189 461 C173 477 141 489 121 475','42221D')
 for i in range(9):
  x=137+i*4.36;y=479-i*.15-.13*i*i
  pen(f'M{x+4} {y-1} Q{x-4} {y+3} {x-11} {y+1} Q{x-4} {y+5} {x+4} {y}','331F19',.88)
 pen('M133 487 Q152 493 171 483 Q155 494 133 487','A76852',.7)
 return img(np.dstack([raw,alpha*255]))
relax=closed()
relax.save('../人物·垂眸.png')
portrait(relax).save('../山水侧颜·闭眼.png')
portrait(layer(fg)).save('../山水侧颜·素衣.png')
def nose():
 m.rect(-255,-255,510,510,m.gradient(0,-240,0,220,'F5D7AC','FFF7E4','ECD3A3'))
 m.dot(-149,-98,44,'DC743F',.62)
 for x,y in [(-146,-88),(-159,-95),(-136,-109)]:m.line(x-47,y,x+49,y,m.white,2,.59)
 m.draw('M-255 43 Q-193 56 -107 106 Q-12 163 85 119 Q189 65 257 103 L257 265 L-260 261Z','9AB29B',0,.48)
 m.draw('M-255 101 Q-140 129 -37 139 Q39 170 255 95 L257 262 L-255 262Z','44847C',0,.38)
 a=m.sk.Image.MakeFromEncoded(m.sk.Data.MakeFromFileName('../人物·垂眸.png'))
 m.C.drawImageRect(a,m.sk.Rect.MakeXYWH(-111,-210,716*.446,1330*.446),m.sk.SamplingOptions(m.sk.FilterMode.kLinear))
 for k in range(3):
  m.push(-160,44+k*15,.91)
  m.draw('M-4 0 Q16 -8 36 -2 Q58 6 72 -6',m.muted,1.74,.48)
  m.pop()
m.nosepic=nose
frame=Image.fromarray(m.render(143.1,1.5)[:,:,[2,1,0]])
frame.save('../序章圆窗·静帧.png')
frame.resize((486,864)).save('圆窗小样.png')

def plain():
 b=paperbase(900,1200)
 pic=layer(fg)
 b.paste(pic,(184,25),pic)
 b.save('../素衣侧颜·白底.png')
plain()




