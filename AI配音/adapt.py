from pathlib import Path
import subprocess
def source(path):
 return subprocess.check_output(['git','-C','core','show','HEAD:indextts/'+path]).decode('utf8')
def write(path,s):
 (Path('core/indextts')/path).write_text(s,encoding='utf8')
def patch(path,reps):
 s=source(path)
 for a,b in reps:
  assert a in s,a
  s=s.replace(a,b)
 write(path,s)
patch('s2mel/modules/audio.py',[('from librosa.filters import mel as librosa_mel_fn','''def librosa_mel_fn(sr,n_fft,n_mels,fmin,fmax):
    return torchaudio.functional.melscale_fbanks(n_fft//2+1,fmin,fmax or sr/2,n_mels,sr,norm="slaney",mel_scale="slaney").T.contiguous().numpy()
import torchaudio''')])
patch('s2mel/modules/bigvgan/utils.py',[('import matplotlib\n',''),('matplotlib.use("Agg")\nimport matplotlib.pylab as plt\nfrom .meldataset import MAX_WAV_VALUE','MAX_WAV_VALUE = 32767.0'),('    fig, ax = plt.subplots','    import matplotlib.pyplot as plt\n    fig, ax = plt.subplots')])
patch('gpt/model_v2.py',[('from indextts.utils.tokenizer import LANGUAGE_DICT','from indextts.gpt.local_languages import LANGUAGE_DICT')])
lang=source('utils/tokenizer.py')
write('gpt/local_languages.py',lang[lang.index('LANGUAGES = {'):lang.index('}',lang.index('LANGUAGES = {'))+1]+'\nLANGUAGE_DICT={v:k for k,v in enumerate(LANGUAGES)}\n')
patch('utils/checkpoint.py',[("torch.load(model_pth, map_location='cpu')","torch.load(model_pth, map_location='cpu', mmap=True, weights_only=True)")])
patch('s2mel/modules/commons.py',[('torch.load(path, map_location="cpu")','torch.load(path, map_location="cpu", mmap=True, weights_only=True)')])
s=source('infer_v2.py')
s=s.replace('import librosa','import soundfile as sf').replace('from modelscope import AutoModelForCausalLM','from transformers import AutoModelForCausalLM')
s=s.replace('self.gpt = self.gpt.to(self.device)','if self.use_fp16: self.gpt.half()\n        self.gpt = self.gpt.to(self.device)')
s=s.replace('self.semantic_model = self.semantic_model.to(self.device)','''# Only hidden state 17 is used. Keep the speech encoder off the 4 GB card.
        self.semantic_model.encoder.layers = self.semantic_model.encoder.layers[:18]''')
s=s.replace('input_features=input_features,','input_features=input_features.cpu(),').replace('attention_mask=attention_mask,','attention_mask=attention_mask.cpu(),')
s=s.replace('feat = vq_emb.hidden_states[17]','feat = vq_emb.hidden_states[17].to(self.device)')
s=s.replace('self.s2mel = s2mel.to(self.device)','''self.s2mel = s2mel
        for name, module in s2mel.models.items():
            if name != "cfm": module.to(self.device)''').replace('max_seq_length=8192','max_seq_length=3072')
s=s.replace('self.bigvgan = self.bigvgan.to(self.device)','self._stage = "gpt"')
s=s[:s.index('        if not sr:')]+'''        sr = sr or 22050
        with sf.SoundFile(audio_path) as f:
            x=f.read(int(max_audio_length_seconds*f.samplerate),dtype="float32",always_2d=True).mean(1)
            audio=torch.from_numpy(x).unsqueeze(0)
            if sr != f.samplerate: audio=torchaudio.functional.resample(audio, f.samplerate,sr)
        if audio.shape[1]<sr*.5 or audio.abs().max()<.001:
            raise ValueError("参考音频过短或没有声音，请换成清晰的人声录音。")
        return audio, sr

    def _activate(self, stage):
        if self.device=="cpu" or self._stage==stage: return
        cfm=self.s2mel.models["cfm"]
        tr=cfm.estimator.transformer
        if stage=="gpt":
            self.bigvgan.cpu()
            cfm.cpu()
            tr.freqs_cis=tr.freqs_cis.cpu()
            tr.causal_mask=tr.causal_mask.cpu()
            torch.cuda.empty_cache()
            self.gpt.to(self.device)
        else:
            self.gpt.cpu()
            torch.cuda.empty_cache()
            cfm.to(self.device)
            tr.freqs_cis=tr.freqs_cis.to(self.device)
            tr.causal_mask=tr.causal_mask.to(self.device)
            self.bigvgan.to(self.device)
        self._stage=stage

'''+s[s.index('    def normalize_emo_vec'):]
s=s.replace('            emo_audio, _ = self._load_and_cut_audio','            emo_audio, _ = self._load_and_cut_audio')
s=s.replace('if self.cache_emo_cond is None or self.cache_emo_audio_prompt != emo_audio_prompt:', '''if emo_audio_prompt == spk_audio_prompt:
            emo_cond_emb = spk_cond_emb
        elif self.cache_emo_cond is None or self.cache_emo_audio_prompt != emo_audio_prompt:''')
s=s.replace('            text_tokens = self.tokenizer.convert_tokens_to_ids(sent)','            self._activate("gpt")\n            text_tokens = self.tokenizer.convert_tokens_to_ids(sent)')
s=s.replace('                dtype = None','                self._activate("decode")\n                dtype = None')
s=s.replace('diffusion_steps = 25','diffusion_steps = getattr(self,"steps",25)')
write('infer_v2.py',s)
patch('s2mel/modules/length_regulator.py',[("from indextts.s2mel.dac.nn.quantize import VectorQuantize",""),("                self.vq = VectorQuantize","                from indextts.s2mel.dac.nn.quantize import VectorQuantize\n                self.vq = VectorQuantize")])

