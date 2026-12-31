from 附片镜头 import *
def still():
 ar=np.empty((1920,1080,4),np.uint8)
 s=sk.Surface(ar,sk.ColorType.kBGRA_8888_ColorType,sk.AlphaType.kPremul_AlphaType)
 g.C=s.getCanvas();g.C.scale(3,3);g.C.clear(col(paper))
 intro(.43,True)
 box(0,0,360,107,grad(0,37,0,107,paper,1,0))
 seal(30,36,'经络',10.6)
 txt(51,36,'经 络 就 在 身 边',12,ink,'r',align=-1)
 txt(337,36,'第 03 期  ·  附片',12,ink,'r',align=1)
 ln(22,58,338,58,brown,.62,.61)
 box(0,410,360,230,grad(0,410,0,541,paper,0,1))
 txt(180,510,'先看哪些情况不能按',22,ink,b=.64)
 txt(180,554,'足三里   ·   梁丘   ·   天枢',17,rust,b=.46)
 ln(86,579,274,579,tan,.57,.72)
 txt(180,603,'本片只讲日常缓解，不能代替诊疗',12,rust,'r')
 cover=Image.fromarray(cv2.cvtColor(ar,cv2.COLOR_BGRA2RGB))
 cover.save(dest/'附片·竖封面.jpg',quality=96)
 cover.resize((360,640)).save(work/'封面核对.jpg',quality=95)
def export():
 folder=dest/'配音交接'
 split=folder/'分段纯文本'
 split.mkdir(exist_ok=True,parents=True)
 doc='\n'.join(r[2] for r in timed.values())+'\n'
 save(folder/'配音稿·纯文本.txt',doc,False)
 save(folder/'配音稿·14句定时.srt',srt(timed.values()))
 save(folder/'剪辑参考·画面字幕36条.srt',srt(sub))
 note=['第 03 期附片  /  胃胀反酸那几天，手上能做的几件小事',
 '90 秒   1080 × 1920   24 帧/秒   单人普通话科普旁白\n',
 '配音软件支持时间码时，导入「配音稿·14句定时.srt」。如只支持纯文本，按以下 8 段生成，分别对齐片段起点。请勿朗读文件名和括号内提示。成片已有字幕，36 条字幕仅供对照。',
 '00:20–00:22、00:30–00:32 请留白。两张警示卡各停两秒，不能用整轨匀速拉伸覆盖这两处停顿。末句请在 01:29.750 前读完。',
 '开头用聊天语气。特殊人群一条条说清楚，就医提醒坚定平稳。说到穴位时先读名称，稍停再讲位置。最后放轻，不拖尾。',
 '嗳气 ài qì，胀 zhàng，抗凝 kàng níng，胃溃疡 wèi kuì yáng，呕血 ǒu xuè，黑便 hēi biàn，吞咽 tūn yàn，灸 jiǔ，胫骨 jìng gǔ，梁丘 liáng qiū，天枢 tiān shū，脐 qí，中脘 zhōng wǎn，任脉 rèn mài。\n']
 names=['开场与提醒','谁不要自己按','就医信号','古籍与日常按揉','足三里','梁丘天枢与中脘','轻推大腿','收束']
 audio=io.StringIO(newline='');writer=csv.writer(audio)
 writer.writerow(['段落','镜号','句号','入点','出点','可用秒数','朗读内容'])
 for m,(seg,js) in enumerate(segs.items()):
  ids=[i for j in js for i in byshot[j]]
  name=f'{m+1:02d}_{names[m]}'
  save(split/(name+'.txt'),'\n'.join(timed[i][2] for i in ids)+'\n',False)
  note.append(f'{name}    {stamp(T[js[0]-1])[3:8]} — {stamp(T[js[-1]])[3:8]}')
  for i in ids:
   a,b,words=timed[i]
   note.append(f'F{i:02}  {stamp(a)[3:]} — {stamp(b)[3:]}  {words}')
   writer.writerow([seg,f'A1-SHOT{data[i-1][0]:03}',f'F{i:02}',stamp(a),stamp(b),b-a,words])
  note.append('')
 note.extend(['与第 13 号原稿的差异（不朗读）',
 'F01 省去“手上”，避免误解三处都在手部。F07 沿用正片的外膝眼下三寸，并明确轻按。F09 沿用正片梁丘上两寸的表述，突发胃痛时提示及时就医。F14 为配合末镜三秒缩短，画面保留完整提示。原文档未改动。',
 '所有时码按画面预排，尚未进行配音试听。穴位图用于科普示意，发布前请由针灸专业人员复核。'])
 save(folder/'配音说明及读音.txt','\n'.join(note))
 save(folder/'逐句对照.csv',audio.getvalue())
 assert ''.join(p.read_text('utf8') for p in sorted(split.glob('*.txt')))==doc
 for p,values in [(folder/'配音稿·14句定时.srt',timed.values()),(folder/'剪辑参考·画面字幕36条.srt',sub)]:
  blocks=p.read_text('utf-8-sig').strip().split('\n\n')
  assert len(blocks)==len(values)
  end=0
  for n,(v,(a,b,t,*_)) in enumerate(zip(blocks,values),1):
   assert v==f'{n}\n{stamp(a)} --> {stamp(b)}\n{t}' and a>=end and 90>=b>a
   end=b
 pack=dest/'附片·配音交接.zip'
 with zipfile.ZipFile(pack,'w',zipfile.ZIP_DEFLATED) as z:
  for p in sorted(folder.rglob('*')):
   if p.is_file():z.write(p,p.relative_to(folder))
 with zipfile.ZipFile(pack) as z:assert z.testzip()==None and len(z.namelist())==13
 save(work/'时间线.json',json.dumps(dict(segments=segs,shots=T,voice=timed,captions=sub),ensure_ascii=False,indent=2))
 print(dest)
if __name__=='__main__':still();export()
