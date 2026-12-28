from 绘卷 import *
import io,base64,cv2
out=D.parent
vid=out/'序章 人活一口气，补的到底是什么·无声版.mp4'
m=json.loads(Path('镜头说明.json').read_text('utf8'))
m['stage']='淡彩成片 · 无声字幕版'
m['duration']=4264/25
for n,act in {
1:'水彩青瓷盏上飘起茶雾，题尾的“气”字用金色。',
2:'黄芪切片、人参片与晨练背影分别入画。晨练用两幅原图衔接。',
12:'沿回传的水彩河道勾出金线，区分主干和分支。',
19:'圆窗内由晨起拿手帕、掩鼻切至夜卧，反复鼻塞影响睡眠建议就医。',
6:'由江面小舟切入双圆窗，左边是河网，右边是象牙白人偶。',
7:'人体与河网并列，落下“经络”二字。人偶的红金线与金珠只作装饰。',
8:'全身象牙白人偶引入中医的气，随后回到人物端茶和补气需辨证的提醒。',
13:'从河流主支关系切到同一人偶的全身总览。',
20:'淡彩侧颜与《灵枢·脉度》分开呈现。切到象牙白人偶右侧胸肩特写，依序标出中府、云门、天府、侠白、尺泽。',
21:'前臂和手掌特写标出孔最、列缺、经渠、太渊、鱼际。切到拇指甲面标出少商。',
22:'左右圆窗分别为闭眼淡彩侧颜和人偶右掌，留下鼻子与大拇指的问题。'}.items():m['shots'][n-1]['act']=act
for n,shot in enumerate(m['shots'],1):
 shot['assets']=[r[0] for r in json.loads(Path('原画清单.json').read_text('utf8')) if f'{n:02}' in r[3].split()]
 if n==2:shot['assets'].remove('B01')
 if n==13:shot['assets'].remove('C02')
 shot['ivory']=n in (6,7,8,13,18,20,21,22)
m['sources']['脉度鼻']+=' 中府、云门、天府、侠白、尺泽。'
cap=cv2.VideoCapture(str(vid))
def still(t):
 cap.set(cv2.CAP_PROP_POS_FRAMES,round(t*25))
 ok,img=cap.read();assert ok,t
 return Image.fromarray(cv2.cvtColor(img,cv2.COLOR_BGR2RGB))
def jpeg(im):
 s=io.BytesIO();im.save(s,'JPEG',quality=90,subsampling=0)
 return 'data:image/jpeg;base64,'+base64.b64encode(s.getvalue()).decode()
def grid(times,cols,w,h,crop=None):
 im=Image.new('RGB',(cols*w,math.ceil(len(times)/cols)*h),'#F6F0DD')
 for j,t in enumerate(times):
  img=still(t)
  if crop:img=img.crop(crop)
  im.paste(img.resize((w,h),Image.Resampling.LANCZOS),((j%cols)*w,(j//cols)*h))
 return im
med=grid([125.3,151.65,156.7,159.8],2,810,1026,(0,174,1080,1542))
med.save(out/'肺经图解.jpg',quality=96,subsampling=0)
med.resize((810,1026),Image.Resampling.LANCZOS).save('图解小样.jpg',quality=96)
grid([35,125.3,151.65,159.8],4,405,720).save(out/'人偶入片.jpg',quality=95,subsampling=0)
grid([1,7.2,41,74.5,125.6,135,139.2,159.6],4,324,576).save(out/'成片预览.jpg',quality=95,subsampling=0)
hook=grid([1,4.7,9.8,16.1,19,22.8],3,324,576)
times=[1.2,7.67,11.3,16,20.98,23.6,30.7,41.81,51.42,57.41,64.35,74.21,79.23,88.04,94.4,108.75,117,125.14,134.6,143.42,156.7,166.43]
starts=[1,2,4,6,8,10,13,14,19,23,25,27,30,32,35,39,43,46,51,55,59,63]+[65]
html=Path('分镜模板.tpl').read_text('utf8').replace('序章 人活一口气，补的到底是什么.mp4',vid.name).replace('立体图解版','淡彩成片').replace('以青玉色绘制二维人物','以温暖肤色和柔和明暗绘制人物，五官用工笔风格重绘')
html=html.replace('用三维人体网格确定透视、体积和明暗，以温暖肤色和柔和明暗绘制人物，五官用工笔风格重绘。墨色描边，金线与朱砂点单独绘制。','象牙白人偶由 Blender 渲染。全身红金线仅作装饰，肺经特写另绘线与点。画面采用回传的淡彩原图。<a href="配音稿·纯文本.txt">纯口播稿</a>　<a href="配音稿·逐句定时.srt">逐句配音时间码</a>')
html=html.replace("片中配音为本地合成男声。","无声成片保留字幕，可另配旁白。")
pics=[];page=[];words=[];old=0
link='../../../经络就在身边/序章%20补气与山河·淡彩成片/'
url=link+vid.name.replace(' ','%20')
md=['# 序章｜人活一口气，补的到底是什么？','[播放新片]('+url+')　[点选分镜]('+link+'成片分镜.html)　[穴位与制作说明]('+link+'资料与审校说明.md)','本片是传统医学文化科普。JL00DC 为淡彩成片，按配音时间轴定位。古籍以本地《黄帝内经》电子本为据，文字转为简体。']
for j,s in enumerate(m['shots']):
 first,end=starts[j:j+2]
 b=round(T(first),3) if j else 0
 e=round(T(end),3) if end<65 else m['duration']
 assert b<=times[j]<e
 s['cues']=L[first:end]
 s.update(start=b,end=e,duration=round(e-b,2),text=''.join(r[3] for r in L[first:end]))
 if old!=s['part']:
  old=s['part'];page.append(f'<h3>{old:02}　'+m['chapters'][old-1][1]+'</h3>')
 page.append('<p>'+s['text']+'</p>');words.append(s['text'])
 pics.append(jpeg(still(times[j]).resize((540,960),Image.Resampling.LANCZOS)))
 md.extend([f"### JL00DC-{j+1:02}　"+s['title'],f"[视频定位]({url}#t={b:.2f})　{int(b//60):02}:{int(b%60):02}",'片中口播　'+s['text'],'画面　'+s['act'],m['sources'][s['src']]])
cap.release()
assert ''.join(words)==''.join(l[3] for l in L)
html=html.replace('__DATA__',json.dumps(m,ensure_ascii=False)).replace('__IMAGES__',json.dumps(pics)).replace('__HOOK__',jpeg(hook)).replace('__MED__',jpeg(med)).replace('__TEXT__',''.join(page))
mock="""const els={},elem=()=>({append(){},replaceChildren(){},style:{}}),document={getElementById(i){return els[i]??=elem()},createElement:elem};"""
test="""for(let j=0;j<22;j++){show(j);if(els.vo.textContent!==data.shots[j].text||!els.art.src.startsWith('data:image/')||!els.ref.textContent)throw Error('preview')} console.log('22 OK',els.tc.textContent,els.num.textContent,els.next.disabled)"""
r=sp.run(['node','-'],input=mock+html.split('<script>')[1].split('</script>')[0]+test,encoding='utf8',capture_output=True)
print(r.stdout,r.stderr[-500:]);assert r.returncode==0
(out/'成片分镜.html').write_text(html,'utf8')
(out/'成片口播.txt').write_text('\n\n'.join(words),'utf8')
(out/'成片分镜.json').write_text(json.dumps(m,ensure_ascii=False,indent=2),'utf8')
(D.parents[2]/'创作知识库/02 原文与出处/经络就在身边/序章 补气与山河·淡彩成片.md').write_text('\n\n'.join(md)+'\n','utf8')
