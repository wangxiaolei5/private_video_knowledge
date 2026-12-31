from layout import *
folder=D.parent/'04_封面'
def cover(h,ratio):
 # Keep the centre of the butterfly over the figure.
 pic=Image.open(art[7]).convert('RGB')
 bg=Image.open(art[9]).convert('RGB').crop((0,0,1152,450)).resize((1080,490))
 top=378 if h==1920 else 293
 im=np.empty((h,1080,3),'uint8')
 im[:490]=np.array(bg)
 w=1032 if h==1920 else 889
 y=round(w*2047/1152)
 img=np.array(pic.resize((w,y),Image.Resampling.LANCZOS))
 m=(1080-w)//2
 # Broaden the mist at the sides without duplicating branches.
 X=np.linspace(-1,1,1080)
 X=(w-1)*.5*(1+X*(1+(1080/w-1)*(1-X**2)))
 X=np.clip(X,0,w-1)
 img=cv2.remap(img,np.tile(X.astype('f'),(y,1)),np.broadcast_to(np.arange(y,dtype='f')[:,None],(y,1080)).copy(),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
 topedge=np.clip(np.linspace(0,1,104),0,1)[:,None,None]
 im[top:top+104]=im[top:top+104]*(1-topedge)+img[:104]*topedge
 im[top+104:]=img[104:h-top]
 y=116 if h==1920 else 75
 label(im,538,y,'一日一庄子  ·  第四集',37,6,'#854327',1,'serif')
 cv2.line(im,(156,y),(277,y),(165,121,73),2,cv2.LINE_AA)
 cv2.line(im,(800,y),(920,y),(165,121,73),2,cv2.LINE_AA)
 label(im,540,y+140,'庄周梦蝶',153,17)
 label(im,535,y+275,'你还记得自己是谁吗？',55,5,'#853b24',1,'serif')
 a=Image.fromarray(im)
 a.save(folder/(title+'_'+ratio+'.jpg'),quality=96,subsampling=0)
 return a.resize((270,h//4))
if __name__=='__main__':
 b=Image.new('RGB',(554,480),'#eee8db')
 b.paste(cover(1920,'9x16'));b.paste(cover(1440,'3x4'),(284,0))
 b.save('v03/封面校对.jpg',quality=93)
