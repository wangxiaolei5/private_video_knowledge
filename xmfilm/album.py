import sys,io,time
sys.path.insert(0,'pdfdeps')
from reportlab import rl_config
rl_config.useA85=0
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import ImageReader
from PIL import Image
from artframe import *
from guide import museum
from pathlib import Path
import pypdfium2 as pdfium
D=dest/'性命圭旨·一山房刻本影印.pdf'
heads={7:'题页',9:'序',13:'刻性命圭旨缘起',15:'题尹真人性命圭旨全书',17:'性命圭旨序',19:'元集',20:'三圣图 · 大道说',33:'性命说',40:'死生说',48:'邪正说',58:'普照、反照、时照、内照',63:'太极图',66:'中心图',68:'火龙水虎图',70:'日乌月兔图',72:'大小鼎炉图',74:'内外二药图',76:'顺逆三关图',78:'尽性了命图',80:'真土根心图',82:'魂魄图',84:'蟾光图',86:'降龙图',88:'伏虎图',90:'三家相见图',92:'和合四象图',94:'取坎填离图',96:'念观音咒图',98:'九鼎炼心图',100:'八识归元图',102:'五气朝元图',104:'待诏图',106:'飞升图',113:'亨集',114:'第一节　涵养本原　救护命宝',154:'第二节　安神祖窍　翕聚先天',184:'第三节　蛰藏气穴　众妙归根',229:'利集',230:'第四节　天人合发　采药归壶',266:'第五节　乾坤交媾　去矿留金',294:'第六节　灵丹入鼎　长养圣胎',315:'贞集',316:'第七节　婴儿现形　出离苦海',338:'第八节　移神内院　端拱冥心',360:'第九节　本体虚空　超出三界',377:'卷末图版'}
def build():
 pdf=Canvas(str(D),pagesize=(540,840),pageCompression=1)
 pdf.setTitle('性命圭旨 · 一山房刻本影印')
 pdf.setAuthor('柏林国家图书馆藏本 · Libri sin. 338')
 pdf.setSubject('性命双修万神圭旨 / PPN3303598630')
 def picture(a,sz,qual):
  stream=io.BytesIO();a.save(stream,'JPEG',quality=qual,subsampling=0)
  stream.seek(0)
  pdf.setPageSize(sz);pdf.drawImage(ImageReader(stream),0,0,*sz)
 def mark(name,label,lvl):
  pdf.bookmarkPage(str(name),fit='Fit');pdf.addOutlineEntry(label,str(name),level=lvl,closed=False)
 a=art(18,(1620,2520),night,pos=(.45,.51))
 a=Image.blend(a,Image.new('RGB',a.size,'#021918'),.34)
 dd=ImageDraw.Draw(a,'RGBA')
 for z in [66,78]:dd.rectangle((z,z,1620-z,2520-z),outline=(220,180,103,180),width=3 if z==66 else 1)
 astro(dd,810,1170,619,(245,205,130,101))
 words(dd,810,298,'一山房刻本',61,GOLD,'serif',32)
 words(dd,810,1140,'性命圭旨',293,WARM,'brush',33,True)
 seal(dd,560,1690,'影印',65)
 words(dd,810,2060,'柏林国家图书馆藏',51,WARM,'serif',16)
 dd.text((810,2200),'Libri sin. 338    ·    PPN3303598630',font=font(35),anchor='mm',fill=GOLD)
 mark('start','性命圭旨 · 一山房刻本',0);picture(a,(540,840),95);pdf.showPage()
 a=Image.new('RGB',(1620,2520),'#f5eedb');dd=ImageDraw.Draw(a)
 words(dd,810,215,'影印页导览',92,INK,'brush',13)
 dd.text((810,355),'点击篇名跳转。下列数字为馆藏影像编号。',font=font(39),anchor='mm',fill='#795939')
 toc=[(7,'题页与序文'),(19,'元集　目录与三圣图'),(33,'性命说'),(40,'死生说'),(48,'邪正说'),(58,'四照图'),(63,'太极图至飞升图'),(114,'亨集　第一节　涵养本原　救护命宝'),(154,'第二节　安神祖窍　翕聚先天'),(184,'第三节　蛰藏气穴　众妙归根'),(230,'利集　第四节　天人合发　采药归壶'),(266,'第五节　乾坤交媾　去矿留金'),(294,'第六节　灵丹入鼎　长养圣胎'),(316,'贞集　第七节　婴儿现形　出离苦海'),(338,'第八节　移神内院　端拱冥心'),(360,'第九节　本体虚空　超出三界')]
 mark('index','篇目导览',0)
 for j,(i,s) in enumerate(toc):
  y=505+j*100
  dd.text((195,y),s,font=font(47),fill=INK,anchor='lm')
  dd.text((1416,y),str(i).zfill(3),font=font(43),fill=RED,anchor='rm')
  dd.line((195,y+49,1416,y+49),'#c9ba97',2)
  pdf.linkRect('',str(i),(63,840-(y+49)/3,480,840-(y-48)/3),relative=0,thickness=0)
 for j,s in enumerate(['原藏影像第 7 至 378 帧，含空白页及分册书衣，依次缩印。','本页与前页为新增导览，卷中原字、印记和残损照录。','Staatsbibliothek zu Berlin  ·  Libri sin. 338   ↗'.replace('↗','')]):
  dd.text((810,2186+78*j),s,font=font(35),anchor='mm',fill='#725737')
 picture(a,(540,840),94);pdf.linkURL(museum+'0007',(87,26,452,90),relative=0,thickness=0);pdf.showPage()
 for i in range(7,379):
  f=Path(f'pages/{i:03d}.jpg')
  if not f.exists():
   print('waiting',i)
   for _ in range(90):
    time.sleep(3)
    if f.exists():break
  with Image.open(f) as im:
   im.thumbnail((1460,2460),Image.Resampling.LANCZOS)
   size=(round(im.width*840/im.height,3),840)
   if i in heads:mark(i,heads[i],0 if i in [7,19,113,229,315] else 1)
   picture(im.convert('RGB'),size,85);pdf.showPage()
  if i%50==0:print('page',i)
 pdf.showOutline();pdf.save()
 doc=pdfium.PdfDocument(str(D))
 assert len(doc)==374
 print('PDF',len(doc),D.stat().st_size)
 o=Image.new('RGB',(6*214,2*340),'#5c5042')
 for q,i in enumerate([1,2,3,16,36,59,110,180,226,290,312,373]):
  page=doc[i-1];a=page.render(scale=.4).to_pil().convert('RGB');a.thumbnail((214,340))
  o.paste(a,((q%6)*214,q//6*340))
  page.close()
 o.save('render/pdfqa.jpg',quality=94)
 doc.close()
if __name__=='__main__':build()
