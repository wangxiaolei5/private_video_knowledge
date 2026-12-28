from motion import *
selected={}
for n in range(1,9):
 d=json.loads(Path('render/%02d.json'%n).read_bytes())
 for sc in scenes(n,d):
  if sc[3] not in selected:selected[sc[3]]=(n,d,sc)
items=list(selected.values())
out=Image.new('RGB',(1440,270*math.ceil(len(items)/3)))
for idx,(n,d,sc) in enumerate(items):
 im=layout(n,d,sc);decorate(im,sc,4,.4)
 if sc[3]!='end':addtext(im,subtitle(next((v for a,b,j,v in d['cues'] if j==sc[2]),'金华即光也')))
 out.paste(Image.fromarray(im).resize((480,270)),(480*(idx%3),270*(idx//3)))
out.save('look.jpg',quality=96)

