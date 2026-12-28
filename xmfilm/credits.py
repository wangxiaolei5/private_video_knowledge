from guide import *
from artframe import arts,heroart
data=json.loads(Path('cma.json').read_bytes())['data']
table=['《性命圭旨》全书白话讲读','元亨利贞四集　共十二讲','',
'打开“性命圭旨·全书讲读.html”即可边看边读。也可以直接用播放器打开任一 MP4。全部视频已带简体中文字幕。独立 SRT 用于剪辑或检索，无须再加载。移动播放页时请连同视频和封面一起移动，保留文件名。','',
'篇目与时长','']
play=['#EXTM3U']
seconds=0
for n in range(1,13):
 d=read(n);seconds+=d['dur']
 table.append(f"{d['media']}　{d['total']}　{len(d['passages'])-1} 段")
 play.extend([f"#EXTINF:{round(d['dur'])},{d['media']}",d['media']+'.mp4'])
table+=['','合计 '+str(timedelta(seconds=round(seconds)))+'　各集单独显示的时长按秒四舍五入。','',
 '文字与版次','',
 '正文按《性命双修万神圭旨》元、亨、利、贞四集编排，从《大道说》至第九节末偈。未收入卷首序跋。书中传统说法沿用原书的叙述视角，涉及生死、胎息、丹药、周天和神异变化等内容，供文献阅读。请勿照做危险动作或以此替代诊疗。','',
 '白话依段意译，合并了部分同义引文、重复段落与连续列举，部分长段拆开讲述。各集引子和短标题是新写的。对照稿采用殆知阁简体电子底本，保留底本用字，个别讹脱和异文需参考影像。第二讲《死生说》有重文。原书对后世典籍的称引和人物故事不等于已经核实的史实。',source,'',
 '书页为柏林国家图书馆藏《性命圭旨》一山房刻本，馆藏号 Libri sin. 338，数字标识 PPN3303598630。影片中选取部分插图和书页，做了裁切、提亮和调色，作为图版参照。图版与电子底本属于不同版本，未逐字校勘。',museum+'0007','https://content.staatsbibliothek-berlin.de/dc/3303598630/manifest','',
 '声音与画面','',
 '中文普通话男声由 Microsoft Edge 语音 Yunxi 合成，按词边界制作字幕。片中乐曲按五声音阶创作，以程序合成拨弦、箫与磬的音色，未使用现成歌曲、古曲录音或真人演奏。','题字使用马善政毛笔楷书，正文使用思源宋体系列的 Noto Serif SC 与微软雅黑。', '全片为 1920 × 1080 横屏，H.264 视频、AAC 立体声。包含山水镜头、书页、图说和动态文字，画作经过裁切与调色。','',
 '山水画来源','',
 'The Cleveland Museum of Art, Open Access, CC0','https://www.clevelandart.org/open-access','']
for i in sorted(set(arts+heroart[1:])):
 a=data[i];assert a['share_license_status']=='CC0'
 c='，'.join(x['description'] for x in a['creators'] if x.get('description'))
 table.extend([(a.get('title_in_original_language') or '')+'　'+a['title'],c+'　'+a['accession_number'],a['url'],''])
(dest/'图版与制作说明.txt').write_text('\n'.join(table),encoding='utf-8-sig')
(dest/'按序播放.m3u8').write_text('\n'.join(play)+'\n',encoding='utf-8')
print('assets',len(set(arts+heroart[1:])),seconds)
