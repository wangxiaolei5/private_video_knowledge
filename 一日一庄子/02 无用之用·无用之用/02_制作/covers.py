from film import *
folder=D.parent/'04_封面'
def save(im,ratio):
 Image.fromarray(im).save(folder/f'02 无用之用_{ratio}.jpg',quality=96,subsampling=0)
def fill(im):
 p=cv2.resize(grain,(im.shape[1],im.shape[0]))
 cv2.addWeighted(im,1,p,.84,-107.52,im)
def vertical():
 a=view(3,899,516,.612)
 person(a,393,1511,.78,3,1,False,1,.78)
 person(a,497,1521,.84,3,0,True)
 motes(a,2)
 fadeShade(a,1400,.45);fill(a)
 row(a,'一日一庄子',332,44,x=510,style='serif',gap=13,c='7e321d')
 ln(a,220,332,328,332,'976d4a',2);ln(a,696,332,804,332,'976d4a',2)
 row(a,'无用之用',479,151,x=502)
 seal(a,880,480,'庄子',55)
 row(a,'你上次好好歇着，是什么时候？',608,48,x=524,style='serif',gap=1)
 save(a,'9x16')
 save(a[218:1658].copy(),'3x4')
 return a[218:1658]
def horizontal():
 im=cv2.resize(prop('valley3')[:1660],(1920,1080))
 motion(im,prop('oak'),1330,531,.652)
 person(im,1077,970,1.13,2,1,False,1,.78)
 person(im,1229,982,1.2,2,0,True)
 veil(im,405,464,653,527,'faf0d8',.84)
 fill(im)
 row(im,'一日一庄子',231,44,x=388,style='serif',gap=12,c='893822')
 row(im,'无用之用',400,147,x=387)
 seal(im,742,403,'庄子',50)
 row(im,'你上次好好歇着',577,56,x=399,style='serif',gap=4)
 row(im,'是什么时候？',664,61,x=399,style='serif',gap=4)
 save(im,'16x9')
 return im
if __name__=='__main__':
 v=vertical();h=horizontal()
 b=Image.new('RGB',(1010,480))
 b.paste(Image.fromarray(v).resize((360,480)))
 b.paste(Image.fromarray(h).resize((640,360)),(370,0))
 b.save('check-cover.jpg',quality=95)
