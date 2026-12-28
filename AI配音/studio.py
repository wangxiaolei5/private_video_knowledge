# -*- coding: utf-8 -*-
from pathlib import Path
import os,sys,time,threading,queue,traceback,random,json,winsound,ctypes
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
rootdir=Path(__file__).resolve().parent
os.chdir(rootdir)
out=rootdir/'我的配音'
out.mkdir(exist_ok=True)
log=open('配音运行.log','a',encoding='utf8',buffering=1)
sys.stdout=sys.stderr=log
print('\n',time.strftime('%F %T'),'启动')
try:ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:pass
bg='#f5f3ec';green='#17483d';accent='#c18c3a';muted='#546a63'
examples={'低落':'七年前，我爹死在这条江上。','焦急':'让开！快让开！','愤怒':'别碰！','惊讶':'你见过他？他在哪儿？','悲伤':'爹……我听见了。'}
voices={'示例 11 · 试音所用':'voice_11.wav','示例 07':'voice_07.wav','示例 08':'voice_08.wav','示例 03':'voice_03.wav','示例 04':'voice_04.wav'}
styles=['自然','焦急','惊讶','愤怒','恐惧','悲伤','低落','平静','欢喜','厌恶']
class Desk:
 def __init__(self,w):
  self.w=w;w.title('空舟 · 本地配音   |   IndexTTS2')
  w.configure(bg=bg)
  self.events=queue.Queue();self.busy=False;self.last=None;self.model=None
  def section(parent,**opts):
   f=tk.Frame(parent,bg=bg);f.pack(fill='x',**opts);return f
  def label(parent,s,sz=10,color=green,weight='normal',**opts):
   t=tk.Label(parent,text=s,font=('Microsoft YaHei UI',sz,weight),fg=color,bg=bg,anchor='w')
   t.pack(**opts);return t
  def btn(p,s,cmd,main=False):
   b=tk.Button(p,text=s,relief='flat',bg=green if main else '#e3e9e1',fg='white' if main else green,font=('Microsoft YaHei UI',10,'bold' if main else 'normal'),command=cmd,cursor='hand2',bd=0,padx=13,pady=6)
   b.pack(side='left',padx=(0,8));return b
  def combo(p,vs,width):
   b=ttk.Combobox(p,values=list(vs),width=width,font=('Microsoft YaHei UI',10),state='readonly')
   b.current(0);b.pack(side='left',padx=(0,10),ipady=3);return b
  head=tk.Frame(w,bg=green);head.pack(fill='x')
  tk.Label(head,text='空舟   /   本地配音',font=('Microsoft YaHei UI',16,'bold'),bg=green,fg='#ffe4b5').pack(side='left',padx=22,pady=9)
  tk.Label(head,text='IndexTTS2     ·     CPU 离线模式',font=('Microsoft YaHei UI',10),bg=green,fg='white').pack(side='right',padx=22)
  card=section(w,padx=24,pady=8)
  label(card,'01    选择参考音色',11,green,'bold',anchor='w',pady=4)
  row=section(card)
  self.voice=combo(row,voices,22)
  btn(row,'试听原声',lambda:self.play(self.voice_path()))
  btn(row,'选择自己的录音',self.pick)
  label(card,'建议使用 3–8 秒清晰、无配乐的单人录音。示例仅供试音，发布前请换成获授权音色。',9,muted,anchor='w',pady=3)
  row=section(card,pady=(6,5))
  label(row,'02    输入台词',11,green,'bold',side='left')
  self.count=label(row,'',9,muted,side='right')
  self.txt=tk.Text(card,height=3,width=51,wrap='char',relief='flat',font=('Microsoft YaHei UI',12),padx=12,pady=9,fg='#182d25',insertbackground=green,undo=True)
  self.txt.pack(fill='both',expand=True)
  self.txt.bind('<<Modified>>',self.length)
  row=section(card,pady=(6,5));label(row,'试一句',9,muted,side='left',padx=(0,8))
  for k in examples:btn(row,k,lambda k=k:self.settext(k))
  label(card,'03    调整情绪',11,green,'bold',anchor='w',pady=(7,3))
  row=section(card)
  self.style=combo(row,styles,8)
  label(row,'强度',10,muted,side='left')
  self.level=tk.IntVar(value=78)
  self.slider=tk.Scale(row,from_=0,to=100,variable=self.level,showvalue=False,orient='horizontal',length=143,bg=bg,highlightthickness=0,troughcolor='#d0ded6',activebackground=accent)
  self.slider.pack(side='left',padx=4)
  self.val=label(row,'',10,muted,side='left',padx=(0,15));self.val.configure(textvariable=self.level,width=3)
  self.quality=combo(row,['标准 · 16 步','精细 · 25 步','快速 · 10 步'],14)
  self.emo=label(card,'',9,muted,anchor='w',pady=4)
  self.style.bind('<<ComboboxSelected>>',self.hint)
  self.settext('焦急')
  row=section(card,pady=(6,4))
  self.go=btn(row,'生成配音',self.submit,True)
  self.hear=btn(row,'播放结果',lambda:self.play(self.last))
  self.hear.configure(state='disabled')
  btn(row,'停止试听',lambda:winsound.PlaySound(None,0))
  btn(row,'打开输出目录',lambda:os.startfile(out))
  self.status=label(card,'首次生成需要加载模型。合成期间可以继续编辑下一句。',9,muted,anchor='w',pady=4)
  self.progress=ttk.Progressbar(card,mode='indeterminate');self.progress.pack(fill='x',pady=(1,5))
  w.protocol('WM_DELETE_WINDOW',self.close)
  w.after(200,self.tick)
  w.update_idletasks()
  print('screen',w.winfo_screenwidth(),w.winfo_screenheight())
  w.minsize(w.winfo_reqwidth(),w.winfo_reqheight())
 def length(self,*_):
  self.count.config(text=str(len(self.txt.get('1.0','end-1c').strip()))+' / 120 字')
  self.txt.edit_modified(False)
 def settext(self,k):
  self.txt.delete('1.0','end');self.txt.insert('1.0',examples[k]);self.style.set(k);self.hint()
 def hint(self,*_):
  natural=self.style.get()=='自然'
  self.slider.configure(state='disabled' if natural else 'normal')
  self.emo.configure(text='自然模式沿用录音中的情绪。' if natural else '低强度更接近原声。台词较长时建议分句生成，便于调整停顿。')
 def pick(self):
  f=filedialog.askopenfilename(title='选择自己有权使用的参考录音',filetypes=[('音频','*.wav *.flac *.mp3')])
  if f:
   title='自选 · '+Path(f).name
   voices[title]=str(Path(f).resolve());self.voice['values']=list(voices);self.voice.set(title)
 def voice_path(self):
  return rootdir/'音色'/voices[self.voice.get()]
 def play(self,path):
  try:
   if not path or not Path(path).is_file():raise ValueError('找不到音频文件')
   if Path(path).suffix.lower()=='.wav':winsound.PlaySound(str(path),winsound.SND_FILENAME|winsound.SND_ASYNC|winsound.SND_NODEFAULT)
   else:os.startfile(path)
  except Exception as ex:messagebox.showerror('播放失败',str(ex))
 def submit(self):
  if self.busy:return
  text=self.txt.get('1.0','end-1c').strip()
  if not 1<=len(text)<=120 or not any(c.isalnum() for c in text):messagebox.showwarning('台词','请输入 1 到 120 字的有效台词。');return
  args=(self.voice_path(),text,self.style.get(),self.level.get()/100,[16,25,10][self.quality.current()])
  self.busy=True;self.go.configure(state='disabled');self.start=time.time()
  self.note='首次加载模型' if self.model is None else '准备语音'
  self.progress.start(12)
  threading.Thread(target=self.make,args=args,daemon=True).start()
 def make(self,voice,txt,style,level,steps):
  try:
   import engine,soundfile as sf,numpy as np
   if self.model is None:self.model=engine.engine()
   seed=random.randrange(1,2000000000)
   def status(p,desc):
    self.events.put(('msg','提取音色' if p<.1 else '处理台词' if p<.2 else '保存文件' if p>=.9 else '生成语音 '+desc.split()[-1].strip('.')))
   sr,x=engine.say(self.model,voice,txt,style,level,seed,progress=status,steps=steps)
   loc=out/(time.strftime('%Y%m%d_%H%M%S')+'_'+style+'_'+str(seed))
   floor=np.flatnonzero(abs(x)>.006)
   if floor.size:x=x[max(0,floor[0]-int(sr*.11)):floor[-1]+int(sr*.24)]
   n=min(160,len(x)//2)
   x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n)
   x*=min(.92/max(abs(x)),.112/max(.001,np.sqrt(np.mean(x*x))))
   sf.write(loc.with_suffix('.wav'),x,sr)
   loc.with_suffix('.txt').write_text(f'{txt}\n\n音色文件　{voice.name}\n情绪　{style}\n强度　{level}\n步数　{steps}\n随机种子　{seed}\nIndexTTS2 本地合成',encoding='utf-8-sig')
   self.events.put(('ok',loc.with_suffix('.wav')))
  except Exception as ex:
   traceback.print_exc();self.events.put(('err',str(ex)[:220]))
 def tick(self):
  while not self.events.empty():
   code,data=self.events.get()
   if code=='msg':self.note=data;continue
   self.progress.stop();self.busy=False;self.go.configure(state='normal')
   if code=='ok':
    self.last=data;self.hear.configure(state='normal')
    self.status.configure(text=f'已保存  {data.name}    ·    用时 {int(time.time()-self.start)} 秒')
   else:
    self.status.configure(text='生成未完成，详情见“配音运行.log”。')
    messagebox.showerror('生成未完成',data+'\n请尝试更短的台词或清晰的 WAV 录音。')
  if self.busy:self.status.configure(text=f'{self.note}    ·    已用 {int(time.time()-self.start)} 秒，请稍候')
  self.w.after(250,self.tick)
 def close(self):
  if self.busy and not messagebox.askyesno('仍在合成','关闭会中断当前这一句。确定退出吗？'):return
  winsound.PlaySound(None,0);self.w.destroy()
  if self.busy:os._exit(0)
if __name__=='__main__':
 w=tk.Tk()
 if '--test' in sys.argv or '--smoke' in sys.argv:w.withdraw()
 else:
  kernel=ctypes.WinDLL('kernel32',use_last_error=True)
  kernel.CreateMutexW.restype=ctypes.c_void_p
  lock=kernel.CreateMutexW(None,False,'Local\\KongzhouIndexTTSDesktop2026')
  if lock and ctypes.get_last_error()==183:
   w.withdraw();messagebox.showinfo('本地配音','配音工具已经在运行。请在任务栏切换到原窗口。')
   w.destroy();sys.exit(0)
 desk=Desk(w)
 if '--test' in sys.argv:
  w.update()
  assert desk.voice_path().exists()
  print('window test',w.winfo_reqwidth(),w.winfo_reqheight(),desk.style.get(),desk.txt.get('1.0','end-1c'))
  w.destroy()
 elif '--smoke' in sys.argv:
  def fail(title,msg):
   print('Smoke error',msg);w.destroy()
  messagebox.showerror=fail
  desk.settext('惊讶')
  desk.voice.set('示例 07')
  desk.txt.delete('1.0','end')
  desk.txt.insert('1.0','沈姑娘，当心！船撞过来了！')
  desk.quality.current(2)
  def done():
   if desk.busy:w.after(300,done)
   else:
    print('Smoke result',desk.last);w.destroy()
  desk.go.invoke();w.after(500,done);w.mainloop()
 else:w.mainloop()
