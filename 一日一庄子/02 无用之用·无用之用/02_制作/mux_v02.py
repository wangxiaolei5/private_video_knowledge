from revise import *
if __name__=="__main__":
 clips=[D/("分段新"+x+".mp4") for x in ("开头","开头二","收尾","片尾")]
 parts=clips[:2]+[D/f'分段{i}.mp4' for i in range(2,9)]+clips[2:]
 build.Path('代入版/list.txt').write_text(''.join("file \'../"+x.name+"\'\n" for x in parts),'utf8')
 sp.run([ff,'-y','-loglevel','error','-f','concat','-safe','0','-i','代入版/list.txt','-i','代入版/旁白.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-15:TP=-2:LRA=9','-ac','2','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-metadata','title=一日一庄子 · 无用之用','-shortest',str(hd)],check=True)
 print('HD ready',flush=True)
 sp.run([ff,'-y','-loglevel','error','-xerror','-i',str(hd),'-vf','scale=540:960:flags=lanczos','-c:v','libx264','-threads','6','-preset','veryfast','-crf','21','-c:a','aac','-b:a','112k','-movflags','+faststart',str(sm)],check=True)
