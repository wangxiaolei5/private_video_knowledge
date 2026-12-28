from PIL import Image,ImageDraw,ImageFilter
import numpy as np
from pathlib import Path
src=Path(__file__).resolve().parents[1]/'回传原图'
hand=Image.open(src/'A05.png')
m=Image.new('L',hand.size)
xy=[(156,156),(158,151),(164,148),(182,142),(205,139),(235,137),(269,138),(298,142),(315,148),(321,154),(321,160),(314,175),(329,176),(355,182),(380,190),(400,203),(409,209),(442,221),(453,214),(463,215),(495,221),(508,221),(537,232),(560,219),(574,221),(600,226),(600,400),(450,400),(436,380),(430,341),(431,301),(414,294),(385,285),(349,289),(314,288),(289,292),(273,287),(249,277),(213,263),(186,234),(171,218),(154,197),(156,190),(162,186),(170,187)]
ImageDraw.Draw(m).polygon([(x*hand.width/600,y*hand.width/600) for x,y in xy],fill=255)
hand.putalpha(m.filter(ImageFilter.GaussianBlur(2)));hand.save('托杯.png')
boat=Image.open(src/'C06.png')
b=np.array(boat).astype(float)
a=np.clip((238-b.min(2))/58,0,1)
a[:450]=0;a[920:]=0
boat.putalpha(Image.fromarray(np.uint8(a*255)));boat.save('行舟.png')
book=Image.open(src/'C04.png');m=Image.new('L',book.size)
xy=[(48,88),(61,84),(61,73),(88,73),(92,58),(188,64),(471,60),(480,66),(508,65),(512,675),(500,683),(472,685),(301,681),(92,695),(80,685),(53,685),(50,666),(34,664),(53,376)]
ImageDraw.Draw(m).polygon([(x*book.height/750,y*book.height/750) for x,y in xy],fill=255)
book.putalpha(m.filter(ImageFilter.GaussianBlur(1.65)));book.save('书页.png')
