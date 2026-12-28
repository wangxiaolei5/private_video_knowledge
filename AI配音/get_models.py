import urllib.request as req,hashlib,json,time,concurrent.futures as cf
from pathlib import Path
base=Path('models')
repo={'IndexTeam/IndexTTS-2':('','gpt.pth s2mel.pth bpe.model config.yaml feat1.pt feat2.pt wav2vec2bert_stats.pt LICENSE_ZH.txt LICENSE.txt README.md'),'facebook/w2v-bert-2.0':('bert','model.safetensors config.json preprocessor_config.json'),'nvidia/bigvgan_v2_22khz_80band_256x':('vocoder','bigvgan_generator.pt config.json'),'amphion/MaskGCT':('codec','semantic_codec/model.safetensors'),'funasr/campplus':('camp','campplus_cn_common.bin')}
def gather(r):
 for k in range(4):
  try:
   z=json.load(req.urlopen('https://huggingface.co/api/models/'+r+'?blobs=true',timeout=22))
   targets={p['rfilename']:p for p in z['siblings']}
   return [(r,f,targets[f]) for f in repo[r][1].split()]
  except Exception as ex:print(r,ex);time.sleep(2)
 raise RuntimeError(r)
def fetch(item):
 r,f,o=item
 path=base/repo[r][0]/Path(f).name;path.parent.mkdir(parents=True,exist_ok=True)
 def good(p):
  if not p.exists() or p.stat().st_size!=o['size']:return False
  if 'lfs' in o:
   with p.open('rb') as fl:return hashlib.file_digest(fl,'sha256').hexdigest()==o['lfs']['sha256']
  return hashlib.sha1(b'blob '+str(o['size']).encode()+b'\0'+p.read_bytes()).hexdigest()==o['blobId']
 if good(path):return
 assert not path.exists()
 urls=['https://huggingface.co/'+r+'/resolve/main/'+f]
 if r=='IndexTeam/IndexTTS-2':urls.insert(0,'https://modelscope.cn/models/'+r+'/resolve/master/'+f)
 tmp=path.with_suffix(path.suffix+'.part')
 for i in range(6):
  try:
   u=urls[i%len(urls)]
   off=tmp.stat().st_size if tmp.exists() else 0
   if off>=o['size']:off=0
   with req.urlopen(req.Request(u,headers={'Range':'bytes=%d-'%off} if off else {}),timeout=90) as a:
    if a.status!=206:off=0
    with tmp.open('ab' if off else 'wb') as out:
     while block:=a.read(1024*1024):out.write(block)
   if not good(tmp):raise ValueError(('bad size or hash',tmp.stat().st_size,o['size']))
   tmp.rename(path);print('verified',path,o['size'],flush=True);return
  except Exception as e:print('retry',r,f,str(e)[:130],flush=True);time.sleep(2+i)
 raise RuntimeError(f)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(5) as pool:
  items=sum(list(pool.map(gather,repo)),[])
  Path('models.json').write_text(json.dumps(items,indent=1))
  list(pool.map(fetch,sorted(items,key=lambda x:-x[2]['size'])))

