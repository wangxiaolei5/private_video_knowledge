from artframe import *
from PIL import ImageCms
from zipfile import ZipFile,ZIP_STORED
import hashlib
out=dest/'分集竖封面 3比4'
out.mkdir(exist_ok=True)
def originals():
    return [hashlib.sha256((dest/(fn(i)+'.jpg')).read_bytes()).digest() for i in range(1,13)]
before=originals()
srgb=ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
positions=[None,(.86,.84,1.12),(.37,.75,1.06),(.31,.62,1.025),(.21,.64,1.025),(.67,.67,1.02),(.31,.62,1.05),(.61,.66,1.025),(.78,.52,1.03),(.48,.56,1.025),(.21,.61,1.04),(.51,.5,1.03),(.43,.85,1.16)]
def build(n):
    size=(2160,2880)
    x,y,z=positions[n]
    assert Path('assets/%03d.jpg'%heroart[n]).exists()
    im=art(heroart[n],size,night,(x,y),z)
    im=Image.blend(im,Image.new('RGB',size,'#031819'),.155)
    vertical=np.linspace(0,1,2880)
    amt=.34*np.exp(-((vertical-.466)/.222)**4)+.19*np.exp(-vertical*13)+.74*(np.clip((vertical-.76)/.24,0,1)**1.5)
    im.paste((4,22,26),(0,0,*size),Image.fromarray(np.uint8(255*amt[:,None])).resize(size))
    d=ImageDraw.Draw(im,'RGBA')
    astro(d,1080,1332,855,(249,211,144,145))
    ring(d,1080,1332,733,(244,217,161,77),2)
    words(d,1080,881,'全书白话讲读',81,GOLD,'serif',43)
    for xx in (487,1673):line(d,xx,881,155,GOLD,3)
    words(d,1036,1286,'性命圭旨',396,WARM,'brush',23)
    seal(d,1922,1360,vol[n],80)
    ep='第'+nums[n]+'集'
    h=titles[n]; width1=110*len(ep)-12; width2=157*len(h)-21
    div=1080+(width1-width2)//2
    words(d,div-74-width1//2,1723,ep,99,GOLD,'serif',11)
    d.polygon([(div-11,1722),(div,1711),(div+11,1722),(div,1733)],fill=GOLD)
    words(d,div+74+width2//2,1719,h,136,GOLD,'serif',21)
    return im.resize((1080,1440),Image.Resampling.LANCZOS)
sheet=Image.new('RGB',(4*270+5*9,3*360+4*9),'#f0e6d2')
files=[]
for n in range(1,13):
    p=out/(fn(n)+'.jpg')
    im=build(n)
    im.save(p,quality=96,optimize=True,subsampling=0,icc_profile=srgb)
    with Image.open(p) as check:
        assert check.size==(1080,1440) and check.format=='JPEG' and check.mode=='RGB'
        sheet.paste(check.resize((270,360),Image.Resampling.LANCZOS),(9+(n-1)%4*279,9+(n-1)//4*369))
    files.append(p)
sheet.save(dest/'十二集竖封面预览.jpg',quality=94,subsampling=0,optimize=True,icc_profile=srgb)
bundle=dest/'性命圭旨·12集竖封面-1080x1440.zip'
with ZipFile(bundle,'w',ZIP_STORED) as pack:
    for f in files:pack.write(f,f.name)
with ZipFile(bundle) as pack:assert len(pack.namelist())==12 and pack.testzip() is None
assert originals()==before
print(len(files),bundle.stat().st_size, max(f.stat().st_size for f in files))
