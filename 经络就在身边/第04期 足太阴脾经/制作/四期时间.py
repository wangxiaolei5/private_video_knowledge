from 四期台本 import *
# Fixed shot rhythm. An extra cue boundary only changes text, never the camera.
span={4:2.2083,13:3.79,19:3.46,24:4.16,30:3.96,35:4.12,40:3.58}
cuts={1:'刷牙的时候/我对着镜子伸了一下舌头',3:'不疼也不痒/可我一直不知道它是什么',6:'中医说，心开窍于舌/脾开窍于口',8:'这条经真正起的地方/在我的大脚趾上',10:'大脚趾内侧/指甲角旁边一点，隐白',13:'再往后，脚弓里/那块骨头下面，公孙',14:'四个穴，挤在脚内侧/这一小条边上',17:'贴着内踝前缘上去/走到胫骨后头',18:'内踝尖上三寸/胫骨后缘，三阴交',19:'名字里有个三/肝、脾、肾在这儿交会',20:'三阴交属脾经/也是三条经的交会穴',21:'上面还有漏谷、地机/也在胫骨后缘',22:'这一段，手指顺着骨头后头/就能摸到',23:'书上有一句，很容易被跳过/交出厥阴之前',24:'厥阴是肝经/它要在小腿上，绕到肝经前面去',26:'翻到肝经那一句/上踝八寸，交出太阴之后',27:'八寸这个数/是从肝经那边写下来的',28:'两条经，各写了一半/合起来才是一个位置',29:'到膝盖内侧/胫骨后面那个凹，阴陵泉',34:'一条在外，一条在里/中间隔着一段骨头',36:'再往上进肚子/冲门、府舍、腹结、大横',37:'冲门在腹股沟，大横在脐旁四寸/一路往外挪',39:'上一期胃经写的是属胃络脾/四个字正好倒过来',40:'一条从胃连到脾/一条从脾连回胃',42:'还有一句，只有脾经这么写/脾之大络，名曰大包',43:'出渊腋下三寸，布在胸胁/是一片，不是一条',45:'还有一支，从胃出来/穿过膈，注到心里',46:'后来的“心脾两虚”/讲这一支时会被提起',47:'这是后世的证名/不能只凭循行判断',49:'第一，中医说的脾/不是解剖学上那个脾脏',51:'第二，三阴交不是万能穴/怀孕的人不要自己按',52:'下一期讲心经/从心里出来，走到小手指',53:'你把脚放下来，再伸一下舌头/这条线，就在你身上'}
slots={};subs=[]
for row in board[1:]:
 j=row['j'];a,b=row['start'],row['end']
 times=[a]+([quant(a+span[j])] if j in span else [])+[b]
 for k,i in enumerate(row['ids']):
  x,y=times[k:k+2];slots[i]=(x,y,words[i])
  ls=cuts.get(i,words[i].rstrip('。')).split('/')
  assert flat(''.join(ls))==flat(words[i]),i
  div=[x]+([quant(x+min(y-x-1,max(1,(y-x)*len(ls[0])/sum(map(len,ls)))))] if len(ls)==2 else [])+[y]
  for r,l in enumerate(ls):subs.append((div[r],div[r+1],l,i))
assert len(slots)==53 and all(0<=x<y<=200 for x,y,s,i in subs)
if __name__=='__main__':
 print(len(subs),[(i,s) for x,y,s,i in subs if len(s)>15])
 save(work/'分镜.json',json.dumps(dict(shots=board[1:],audio=slots,subtitles=subs),ensure_ascii=False,indent=2))
