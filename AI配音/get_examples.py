import urllib.request as u,hashlib,json
from pathlib import Path
root=Path('音色');root.mkdir(exist_ok=True)
o=json.load(u.urlopen('https://huggingface.co/api/spaces/IndexTeam/IndexTTS-2-Demo?blobs=true'))
for no in [7,8,11,3,4]:
 fn=f'examples/voice_{no:02d}.wav'
 info=next(p for p in o['siblings'] if p['rfilename']==fn)
 dest=root/Path(fn).name
 if dest.exists():continue
 data=u.urlopen('https://huggingface.co/spaces/IndexTeam/IndexTTS-2-Demo/resolve/main/'+fn,timeout=24).read()
 assert data[0:4]==b'RIFF' and len(data)==info['size']
 assert hashlib.sha256(data).hexdigest()==info['lfs']['sha256'] if info.get('lfs') else hashlib.sha1(b'blob '+str(len(data)).encode()+b'\x00'+data).hexdigest()==info['blobId']
 dest.write_bytes(data);print(fn,len(data))
