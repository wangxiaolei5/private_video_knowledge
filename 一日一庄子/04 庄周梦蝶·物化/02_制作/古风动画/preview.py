from produce import *
def sheet(v,sub,times,name):
 b=Image.new('RGB',(5*207-9,2*361-9),'#19282d')
 cap=cv2.VideoCapture(str(v),cv2.CAP_FFMPEG,[cv2.CAP_PROP_N_THREADS,2])
 for i,t in enumerate(times):
  cap.set(1,round(t*fps));ok,a=cap.read();assert ok
  b.paste(Image.fromarray(cv2.resize(a,(198,352),interpolation=cv2.INTER_AREA)[:,:,::-1]),(207*(i%5),361*(i//5)))
 cap.release()
 b.save(V/name,quality=97,subsampling=0)
if __name__=='__main__':
 sheet(saves[1],True,[1.92,8.65,13.1,31.95,65,86,132,180,226,244],'新版预览.jpg')
 sheet(saves[0],False,[1.92,9.25,23.25,54,79,156.65,184.5,212,233,262.35],'人物动态.jpg')
 # Take a continuous sequence from the body-awareness scene, with no additional cuts.
 subprocess.run([ff,'-y','-v','error','-ss','164.4','-i',str(saves[0]),'-t','22.5','-an','-vf','scale=720:1280:flags=lanczos','-c:v','libx264','-crf','17','-threads','4','-preset','veryfast','-movflags','+faststart',str(V/'人物动作试看.mp4')],check=True)

