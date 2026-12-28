import sys
sys.path.insert(0,'encoder')
import imageio_ffmpeg as im, subprocess as sp, time,numpy as np,cv2
cv2.setNumThreads(3)
f=im.get_ffmpeg_exe()
W,H=1920,1080
src=np.random.randint(50,150,(H+50,W+60,3),np.uint8);src=cv2.GaussianBlur(src,(21,21),3)
for mode in range(3):
 p=sp.Popen([f,'-hide_banner','-v','error','-f','rawvideo','-s','1920x1080','-pix_fmt','yuv420p' if mode!=1 else 'bgr24','-r','15','-i','-','-an','-c:v','h264_nvenc','-preset','p3','-rc','vbr','-cq','21','-b:v','0','-pix_fmt','yuv420p','-f','null','-'],stdin=sp.PIPE)
 t=time.time()
 for i in range(280):
  if mode==2:frame=cv2.warpAffine(src,np.float32([[1+i*.0002,0,-i*.1],[0,1+i*.0002,-i*.1]]),(W,H))
  else:frame=cv2.getRectSubPix(src,(W,H),(W//2+i*.2,H//2+5))
  if mode!=1:frame=cv2.cvtColor(frame,cv2.COLOR_BGR2YUV_I420)
  p.stdin.write(memoryview(frame))
 p.stdin.close();p.wait();print(mode,280/(time.time()-t))
