from artframe import *
import hashlib
paths = [dest / (fn(n)+'.jpg') for n in range(1,13)]
def hashes(): return [hashlib.sha256(p.read_bytes()).hexdigest() for p in paths]
original=hashes()
variants=dest/'合集封面备选'
variants.mkdir(exist_ok=True)
sheet=Image.new('RGB',(1120,840))
for n in range(1,13):
    size=(2160,2160)
    pos={1:(.88,.75),2:(.38,.72),3:(.35,.55),4:(.23,.64),5:(.67,.67),6:(.32,.61),7:(.57,.66),8:(.75,.52),9:(.58,.56),10:(.24,.68),11:(.55,.5),12:(.64,.63)}[n]
    im=art(heroart[n],size,night,pos,1.17 if n==1 else 1.03)
    im=Image.blend(im,Image.new('RGB',size,'#031819'),.235)
    im.paste((5,19,23),(0,0,*size),grad(756,1140,cap=.85).resize(size))
    d=ImageDraw.Draw(im,'RGBA')
    astro(d,1080,1030,735,(245,208,137,131))
    ring(d,1080,1030,630,(251,220,167,52),2)
    words(d,1080,678,'全书白话讲读',72,GOLD,'serif',43)
    for x in (540,1620):line(d,x,678,147,GOLD,3)
    words(d,1030,1078,'性命圭旨',397,WARM,'brush',24)
    seal(d,1932,1148,'合集',75)
    im=im.resize((1080,1080),Image.Resampling.LANCZOS)
    p=variants/f'{n:02d}.jpg'
    im.save(p,quality=97,subsampling=0,optimize=True)
    with Image.open(p) as test:
        assert test.size==(1080,1080)
        sheet.paste(test.resize((280,280),Image.Resampling.LANCZOS),(((n-1)%4)*280,((n-1)//4)*280))
    if n==1:
        (dest/'性命圭旨·合集封面.jpg').write_bytes(p.read_bytes())
        im.save(dest/'性命圭旨·合集封面.png',optimize=True)
assert original==hashes()
sheet.save('render/square12.jpg',quality=94)
print('Verified 12 originals, 12 squares and master.')
