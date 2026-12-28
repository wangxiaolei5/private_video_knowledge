from 译本 import *
import sys,difflib,bisect,itertools
root=p.parent
sys.path.insert(0,str(root/'.经络底本'/'转换'))
from opencc import OpenCC
cc=OpenCC('t2s')
def simple(s):return cc.convert(s).replace('爲','为').replace('於','于').replace('裏','里')
def cut(s):return re.sub(r'[^\u3400-\u9fff\U00020000-\U0002fa1f]','',simple(s))
def chapter(i):
 name=keys[i-1]
 data=ws(name);src=re.search(r'"wgRevisionId":(\d+)',str(data))[1]
 b=max(data.select('.mw-parser-output'),key=lambda e:len(e.get_text()))
 for t in b.select('style,link,.variant-tooltip,.mw-editsection,script'):t.decompose()
 ps=[e.get_text(strip=True) for e in b.select(':scope > p') if e.text.strip()]
 us=tr(i)
 pairs=[(a.strip(),t.strip()) for a,t in re.findall(r'古文：(.*?)\n现代文：(.*)',us)]
 assert len(pairs)==us.count('古文：')==us.count('现代文：'),(name,len(pairs))
 a1=[cut(x) for x in ps];b1=[cut(z[0]) for z in pairs]
 a,bx=map(''.join,[a1,b1])
 ma=difflib.SequenceMatcher(None,a,bx,autojunk=False)
 cuts=list(itertools.accumulate(map(len,a1)));locs=[0]+list(itertools.accumulate(map(len,b1)))
 aligns=[0]
 for end in cuts[:-1]:
  for tag,u,v,s,t in ma.get_opcodes():
   if u<=end<=v and v>u:
    q=s+(end-u)*(t-s)/(v-u);break
  j=min(range(len(locs)),key=lambda x:abs(locs[x]-q))
  aligns.append(j)
 aligns.append(len(pairs))
 pps=[]
 for j,(l,r) in enumerate(zip(aligns,aligns[1:])):
  x=a1[j];y=''.join(b1[l:r]);sc=difflib.SequenceMatcher(None,x,y,autojunk=False)
  pps.append(dict(original=ps[j],begin=l+1,end=r,translation=''.join(z[1] for z in pairs[l:r]),match=round(sc.ratio(),3),aligned=''.join(z[0] for z in pairs[l:r])))
 return dict(num=i,book=names[i-1],version=src,paragraphs=pps,count=len(pairs))
if __name__=='__main__':
 allc=[]
 for i in range(1,34):
  ch=chapter(i)
  allc.append(ch)
  print(i,ch['count'],len(ch['paragraphs']),[(j,pp['match'],pp['original'][:12])for j,pp in enumerate(ch['paragraphs'],1) if pp['match']<.94],flush=True)
 (p/'分段.json').write_text(json.dumps(allc,ensure_ascii=False,indent=1),'utf8')

