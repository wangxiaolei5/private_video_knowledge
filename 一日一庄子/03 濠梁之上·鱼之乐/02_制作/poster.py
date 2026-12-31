from layout import *
folder=D.parent/'04_封面'
def make():
 sheet=Image.new('RGB',(542,480))
 for i,h in enumerate([1920,1440]):
  a=np.array(Image.open(art[9]).convert('RGB').resize((1080,1920),Image.Resampling.LANCZOS))
  if i:a=a[143:143+h].copy()
  y=160 if i else 237
  label(a,540,y,'一日一庄子  ·  第三集',39,6,'#854327',1,'serif')
  cv2.line(a,(146,y),(273,y),(165,121,73),2,cv2.LINE_AA)
  cv2.line(a,(808,y),(935,y),(165,121,73),2,cv2.LINE_AA)
  label(a,540,y+147,'濠梁之上',158,16)
  label(a,540,y+292,'看鱼的人，照见的是自己',52,4,'#71331d',1,'serif')
  name=['9x16','3x4'][i]
  im=Image.fromarray(a)
  im.save(folder/(title+'_'+name+'.jpg'),quality=96,subsampling=0)
  sheet.paste(im.resize((270,h//4)),(i*272,0))
 sheet.save('封面校对.jpg',quality=93)
if __name__=='__main__':make()
