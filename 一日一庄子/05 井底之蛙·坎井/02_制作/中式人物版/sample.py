from check import *
def sample():
 f=dest/'人物试看.txt'
 ids=[2,9,10,11,14,18,74,87]
 f.write_text(''.join(f"file '{i:02}_0.mp4'\nduration {(pos[i+1]-pos[i])/fps:.6f}\n" for i in ids))
 trial=V/'人物与布鞋·动态试看.mp4'
 start=0;cuts=[]
 for i in ids:
  cuts.append(f'between(n,{start},{start+17})')
  start+=pos[i+1]-pos[i]
 vf="select='not("+"+".join(cuts)+")',setpts=N/(30*TB),scale=720:1280:flags=lanczos"
 subprocess.run([ff,'-v','error','-xerror','-y','-f','concat','-safe','0','-i',str(f),'-vf',vf,'-an','-c:v','libx264','-crf','18','-preset','veryfast','-threads','3','-movflags','+faststart',str(trial)],check=True)
 c=cv2.VideoCapture(str(trial))
 print(c.get(7),c.get(7)/fps,trial.stat().st_size);c.release()
 frames(trial,[1,5.1,8,12.4,13.9,16,19.9,23.8],'片段抽帧.jpg',180,320,4)
if __name__=='__main__':sample()
