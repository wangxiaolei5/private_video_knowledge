import os,sys,json
from pathlib import Path
dll=os.add_dll_directory('C:/Program Files/Blender Foundation/Blender 5.3/blender.crt')
sys.path[:0]=['审听/libs','../xmfilm/deps']
import kaldi_native_fbank as knf,numpy as np,onnxruntime as ort,soundfile as sf
from scipy.signal import resample_poly
opt=ort.SessionOptions()
opt.intra_op_num_threads=2;opt.inter_op_num_threads=1
opt.log_severity_level=3
session=ort.InferenceSession("审听/复审/model.int8.onnx",opt,providers=['CPUExecutionProvider'])
meta=session.get_modelmeta().custom_metadata_map
tok=[s.split()[0] for s in Path('审听/复审/tokens.txt').read_text('utf8').splitlines()]
mu,sig=[np.fromstring(meta[k],sep=',',dtype='float32') for k in ['neg_mean','inv_stddev']]
def recog(y,r,win='hamming'):
 y=resample_poly(y,16000,r)
 opts=knf.FbankOptions()
 opts.frame_opts.dither=0
 opts.frame_opts.window_type=win
 opts.frame_opts.snip_edges=False
 opts.mel_opts.num_bins=80
 b=knf.OnlineFbank(opts)
 b.accept_waveform(16000,(np.pad(y,(2400,4300))*32768).tolist());b.input_finished()
 X=np.stack([b.get_frame(i) for i in range(b.num_frames_ready)])
 X=np.stack([X[t:t+7].reshape(-1) for t in range(0,len(X)-6,6)])
 o,n=session.run(["logits","token_num"],{'speech':((X+mu)*sig)[None],'speech_lengths':np.array([len(X)],np.int32)})
 pieces=[]
 for v in o[0][:n[0]]:
  order=np.argsort(-v)
  top=tok[order[0]]
  if top in '刀篙高糕搞着道叨阿和柯哦鹅右又用有就喂得的逮盘牌掉':
   top+='('+''.join(tok[j] for j in order[1:8])+')'
  pieces.append(top)
 return ''.join(pieces)
root=Path('../空舟渡/工程/国漫')
base=(root/'重剪台词.txt').read_text('utf8').strip().splitlines()
txt=['']+[x.split()[-1].replace('/','') for x in base]+json.loads((root/'点题时间.json').read_text('utf8'))['narr']
sub=root/'情绪配音';out=sub/'定时复核.json'
res=json.loads(out.read_text('utf8')) if out.exists() else {}
for f in sorted((sub/'分句').glob('*.wav')):
 if int(f.stem[:2]) in [6,9,13,21,45,53,63,69]:
  y,r=sf.read(f)
  print(f.stem,recog(y,r),recog(y,r,'povey'))
