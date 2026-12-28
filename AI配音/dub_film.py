from engine import *
import json,sys,shutil,soundfile as sf
from pathlib import Path
import traceback
source=ROOT.parent/'空舟渡/工程/国漫'
work=source/'情绪配音'
voices=work/'分句'
voices.mkdir(exist_ok=True,parents=True)
base=(source/'重剪台词.txt').read_text('utf8').strip().splitlines()
coda=json.loads((source/'点题时间.json').read_text('utf8'))['narr']
cast=['']+[x.split()[0] for x in base]+['女']*6
txt=['']+[x.split()[-1].replace('/','') for x in base]+coda
# Each selected cut from the same reference is bounded by a breath or silence.
if not (work/'沈灯.wav').exists():
 y,h=sf.read('音色/voice_11.wav');sf.write(work/'沈灯.wav',y[:int(h*3.43)],h)
style={1:'低落69',2:'恐惧34',3:'焦急82',4:'焦急66',5:'焦急92',6:'愤怒56',7:'惊讶38',8:'低落54',9:'愤怒63',10:'愤怒75',11:'愤怒44',12:'惊讶60',13:'欢喜25',14:'欢喜30',15:'平静52',16:'惊讶40',17:'平静42',18:'惊讶42',19:'惊讶68',20:'焦急38',21:'平静37',22:'平静55',23:'平静55',24:'恐惧34',25:'低落38',26:'低落42',27:'平静36',28:'低落57',29:'惊讶38',30:'平静33',31:'惊讶35',32:'焦急80',33:'焦急72',34:'惊讶43',35:'焦急63',36:'平静54',37:'焦急46',38:'平静78',39:'恐惧41',40:'焦急83',41:'焦急66',42:'低落22',43:'惊讶56',44:'平静30',45:'平静34',46:'低落35',47:'焦急53',48:'平静44',49:'低落54',50:'平静35',51:'惊讶53',52:'低落34',53:'平静41',54:'惊讶74',55:'低落55',56:'焦急42',57:'悲伤39',58:'悲伤68',59:'惊讶36',60:'低落44',61:'低落29',62:'焦急44',63:'悲伤49',64:'低落45',65:'悲伤54',66:'平静50',67:'悲伤84',68:'平静50',69:'平静28',70:'欢喜27',71:'平静39',72:'欢喜29',73:'低落35',74:'低落48',75:'平静51',76:'低落39',77:'平静56',78:'平静57'}
special={1:'01_低落',5:'02_焦急',10:'03_愤怒',54:'04_惊讶',67:'05_悲伤'}
for i,n in special.items():
 if not (voices/f'{i:02}.wav').exists():shutil.copyfile(ROOT/'试听'/(n+'.wav'),voices/f'{i:02}.wav')
def utter(i):
 s=txt[i].replace('篙','高').replace('蓑衣','梭衣').replace('长庚','常庚').replace('一绷紧','一崩紧').replace('绞盘','脚盘').replace('没捞着','没捞着').replace('一角','一角')
 return {15:'嘘，我在听。',37:'谁写的？',58:'他……没上来。',65:'我等了七年，就想再听他叫我一声。',66:'阿灯，爹在外头。',69:'用！'}.get(i,s)
def do():
 jobs=json.loads((work/'补录.json').read_text('utf8')) if 'fix' in sys.argv else {}
 indices=([int(s) for s in jobs] if jobs else [i for r in '女男父芦' for i in range(1,79) if cast[i]==r])
 m=engine()
 for i in indices:
  if (work/'暂停').is_file():break
  q=jobs.get(str(i),{})
  f=voices/(f'{i:02}'+q.get('suffix','')+'.wav')
  if f.exists():continue
  role=cast[i]
  prompts={'女':work/'沈灯.wav','男':'音色/voice_07.wav','父':'音色/voice_05.wav','芦':'音色/voice_04.wav'}
  if (work/'角色.json').is_file():prompts.update(json.loads((work/'角色.json').read_text('utf8')))
  msg=q.get('text',utter(i));st=q.get('style',style[i]);pr=q.get('prompt',prompts[role])
  print('开始',i,msg,st,pr,flush=True)
  try:
   t=time.time()
   r,y=say(m,pr,msg,st[:-2],int(st[-2:])/100,q.get('seed',3042+i*17),steps=q.get('steps',14))
   sf.write(f,y,r,subtype='PCM_24')
   print('DONE',f.stem,round(len(y)/r,2),round(time.time()-t,1),flush=True)
  except Exception as ex:
   traceback.print_exc()
if __name__=='__main__':do()
