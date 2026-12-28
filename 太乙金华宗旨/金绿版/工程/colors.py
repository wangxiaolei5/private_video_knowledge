from motion import *
import collections
for n in range(1,9):
 while not Path(f'render/{n:02d}.done').exists():time.sleep(5)
 video=dest/(fn(n)+'.mp4')
 d=json.loads(Path(f'render/{n:02d}.json').read_bytes())
 seq=scenes(n,d)
 pix=sp.check_output([ff,'-v','error','-skip_frame','nokey','-threads','2','-i',str(video),'-vf','scale=160:90','-vsync','0','-an','-f','rawvideo','-pix_fmt','rgb24','-'])
 frames=np.frombuffer(pix,'uint8').reshape(-1,90,160,3)[1:-1]
 hsv=cv2.cvtColor(frames.reshape(-1,160,3),cv2.COLOR_RGB2HSV).reshape(frames.shape)
 h,s,v=hsv.transpose(3,0,1,2)
 gold=((h>=13)&(h<=34)&(s>44)&(v>96)).mean((1,2))
 green=((h>34)&(h<92)&(s>40)).mean((1,2))
 print(n,len(seq),len(frames),round(gold.mean(),3),round(green.mean(),3),round(gold.min(),3),flush=True)
 assert gold.mean()>.48 and green.mean()>.07

