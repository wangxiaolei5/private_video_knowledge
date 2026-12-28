from local_setup import *
import random,numpy as np,torch,torchaudio,time
from indextts.infer_v2 import IndexTTS2
torch.set_num_threads(5)
torch.set_num_interop_threads(1)
run_device='cuda:0' if torch.cuda.is_available() else 'cpu'
print('运行设备',run_device,torch.__version__,torch.cuda.get_device_name() if run_device!='cpu' else '',flush=True)
def engine():
 aux={'w2v_bert':'models/bert','semantic_codec':'models/codec/model.safetensors','campplus':'models/camp/campplus_cn_common.bin','bigvgan':'models/vocoder'}
 return IndexTTS2(cfg_path='models/config.yaml',model_dir='models',use_fp16=True,device=run_device,use_cuda_kernel=False,use_qwen_emo=False,aux_paths=aux)
presets={'自然':None,'焦急':[0,.18,0,.48,0,0,.11,0],'惊讶':[0,0,0,.15,0,0,.64,0],'愤怒':[0,.75,0,.05,0,0,0,0],'恐惧':[0,0,.05,.69,0,0,0,0],'悲伤':[0,0,.6,0,0,.13,0,0],'低落':[0,0,.19,0,0,.49,0,0],'平静':[0,0,0,0,0,0,0,.74],'欢喜':[.67,0,0,0,0,0,.07,0],'厌恶':[0,.11,0,0,.57,0,0,0]}
def say(model,prompt,text,style,level,seed,ref=None,progress=None,steps=16):
 if not text.strip():raise ValueError("请填写台词")
 model.gr_progress=progress
 model.steps=steps
 random.seed(seed);torch.manual_seed(seed);np.random.seed(seed)
 with torch.no_grad():
  sr,pcm=model.infer(spk_audio_prompt=str(prompt),text=text,output_path=None,emo_audio_prompt=str(ref) if ref else None,emo_vector=None if ref else presets[style],emo_alpha=level,interval_silence=165,num_beams=2 if run_device!='cpu' else 1,temperature=.78,top_p=.83,top_k=30,max_mel_tokens=640,max_text_tokens_per_segment=54)
 pcm=pcm.flatten().astype(np.float32)/32768
 if len(pcm)<.25*sr or not np.isfinite(pcm).all() or max(abs(pcm))<.003:raise ValueError("这次没有生成有效语音，请更换参考音频后重试。")
 print('结果',len(pcm)/sr,'秒','显存峰值',torch.cuda.max_memory_allocated()/2**20 if run_device!='cpu' else 0,flush=True)
 return sr,pcm
if __name__=='__main__':
 import soundfile as sf
 m=engine()
 for j,(msg,emo) in enumerate([('快松手！岸上在收绳！','焦急'),('爹……我听见了。','悲伤')]):
  hz,y=say(m,'音色/voice_11.wav',msg,emo,.84,777+j)
  sf.write(f'test{j}.wav',y,hz)

