import bpy as b,numpy as np,math,sys,json
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
from math import pi,sin,cos
D=Path(__file__).resolve().parent
b.ops.wm.read_factory_settings(use_empty=True)
b.context.preferences.filepaths.save_version=0
s=b.context.scene
def group(name):
 a=b.data.collections.new(name);s.collection.children.link(a);return a
body=group('01 象牙白瓷身')
red=group('02 朱红线')
gold=group('03 金色线')
points=group('04 金色节点')
base=group('05 圆台')
studio=group('06 柔光影棚')
def mat(name,col,metal,rough,grain=0):
 m=b.data.materials.new(name);m.use_nodes=True
 nt=m.node_tree;p=nt.nodes.get('Principled BSDF')
 rgb=(*col,1)
 m.diffuse_color=rgb;m.metallic=metal;m.roughness=rough
 p.inputs['Base Color'].default_value=rgb;p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough
 if grain:
  n=nt.nodes.new('ShaderNodeTexNoise');n.location=(-620,0);n.inputs['Scale'].default_value=grain;n.inputs['Detail'].default_value=3.0
  v=nt.nodes.new('ShaderNodeTexCoord');v.location=(-840,0);nt.links.new(v.outputs['Object'],n.inputs['Vector'])
  bu=nt.nodes.new('ShaderNodeBump');bu.location=(-250,-100);bu.inputs['Strength'].default_value=.13;bu.inputs['Distance'].default_value=.007
  nt.links.new(n.outputs['Fac'],bu.inputs['Height']);nt.links.new(bu.outputs['Normal'],p.inputs['Normal'])
 return m
iv=mat('温润象牙瓷',(.70,.603,.506),.045,.54,45)
rd=mat('朱砂釉',(.32,.006,.009),.32,.35)
au=mat('鎏金',(.92,.49,.154),.78,.315)
brass=mat('浅金嵌丝',(.71,.314,.088),.64,.35)
limestone=mat('浅米洞石',(.675,.55,.431),.09,.51,18)
paper=mat('云白背景',(.76,.719,.68),0,.89)
def obj(name,mesh,group):
 o=b.data.objects.new(name,mesh);group.objects.link(o)
 return o
def geom(name,P,F,material,group):
 me=b.data.meshes.new(name)
 xyz=np.asarray(P)[:,[0,2,1]]*[1,-1,1]
 me.from_pydata(xyz.tolist(),[],np.asarray(F).tolist());me.update()
 me.materials.append(material);me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool))
 return obj(name,me,group)
A=np.load(D/'瓷身.npz');P=A['P'];F=A['F']
torso=geom('立像 · 全身体表',P,F,iv,body)
tree=BVHTree.FromPolygons(P.tolist(),F.tolist())
def place(o,material,group):
 o.data.materials.append(material);group.objects.link(o)
 for c in list(o.users_collection):
  if c!=group:c.objects.unlink(o)
 for face in o.data.polygons:face.use_smooth=True
 return o
for x,y,z in A['eyes']:
 b.ops.mesh.primitive_uv_sphere_add(segments=56,ring_count=32,radius=.149,location=(x,-z,y))
 o=place(b.context.object,iv,body);o.name='眼部瓷面'
def cylinder(name,radius,z,depth,ma,bevel):
 b.ops.mesh.primitive_cylinder_add(vertices=160,radius=radius,depth=depth,location=(0,-.42,z))
 o=place(b.context.object,ma,base);o.name=name
 md=o.modifiers.new('台沿圆角','BEVEL');md.width=bevel;md.segments=5
 o.modifiers.new('平滑台面','WEIGHTED_NORMAL')
floor=P[:,1].min()+.032
cylinder('素瓷台座',3.56,floor-.31,.62,limestone,.055)
cylinder('嵌金细边',3.567,floor-.544,.025,au,.005)
cylinder('底托',3.45,floor-.639,.05,limestone,.016)
# project curves along the requested view onto the nearest external surface
def normalize(v):return v/max(np.linalg.norm(v),1e-9)
records=[];bad=[];count=0
def point(x,y,view):
 if view=='f': origin=(x,y,4);direc=(0,0,-1)
 if view=='b': origin=(x,y,-4);direc=(0,0,1)
 if view=='top':origin=(x,10,y);direc=(0,-1,0)
 if view=='feet':origin=(x,-6.96,y);direc=(0,-1,0)
 if view=='side':origin=(3 if x>0 else -3,y,abs(x)-1.0);direc=(-1 if x>0 else 1,0,0)
 q,n,i,t=tree.ray_cast(origin,direc)
 if q is None:return None
 return np.array(q),np.array(n)
def tube(path,r):
 # rotation-minimizing cross sections
 n=10;L=len(path)
 tang=np.gradient(path,axis=0);tang/=np.linalg.norm(tang,axis=1)[:,None].clip(1e-9)
 z=np.eye(3)[np.argmin(abs(tang[0]))]
 frame=[]
 for a in tang:
  z=normalize(z-np.dot(a,z)*a);frame.append(z)
 one=np.array(frame);two=np.cross(tang,one)
 ang=np.arange(n)*2*pi/n
 v=path[:,None,:]+r*(np.cos(ang)[None,:,None]*one[:,None,:]+np.sin(ang)[None,:,None]*two[:,None,:])
 i,j=np.mgrid[:L-1,:n];p=(i*n+j).ravel();q=(i*n+(j+1)%n).ravel()
 return v.reshape(-1,3),np.stack([p,q,q+n,p+n],axis=1)
def beads(coords):
 n=14;m=10;w=np.tile(np.arange(n)*2*pi/n,m+1);t=np.repeat(np.linspace(.001,pi-.001,m+1),n)
 v=np.stack([np.cos(w)*np.sin(t),np.sin(w)*np.sin(t),np.cos(t)],axis=1)
 i,j=np.mgrid[:m,:n];p=(i*n+j).ravel();q=(i*n+(j+1)%n).ravel()
 f=np.stack([p,p+n,q+n,q],axis=1)
 return np.concatenate([v*r+xyz for xyz,r in coords]),np.concatenate([f+k*len(v) for k in range(len(coords))])
def route(name,kind,controls,nodes='all',view='f',sym=True,rad=None):
 global count
 for sign in ([1,-1] if sym else [1]):
  tag=name+(' · 左' if sign==1 else ' · 右') if sym else name
  arr=np.array(controls,float);arr[:,0]*=sign
  r=rad or (.0195 if kind=='r' else .013)
  trail=[];dot=[];ix=0
  for j,(a0,b0) in enumerate(zip(arr[:-1],arr[1:])):
   L=max(3,int(np.linalg.norm(a0-b0)/.021))
   t0=(b0-arr[max(0,j-1)])*.345;t1=(arr[min(j+2,len(arr)-1)]-a0)*.345
   for k in range(L+(j==len(arr)-2)):
    t=k/L
    pt=(2*t**3-3*t*t+1)*a0+(t**3-2*t*t+t)*t0+(-2*t**3+3*t*t)*b0+(t**3-t*t)*t1
    h=point(*pt,view)
    if h is None:
     if sign==1:bad.append((tag,pt.tolist()))
     continue
    q,n=h
    if trail and np.linalg.norm(q-trail[-1])>.047:
     start=trail[-1].copy()
     for f1 in np.linspace(0,1,math.ceil(np.linalg.norm(q-start)/.018)+1)[1:-1]:
      tmp=start+(q-start)*f1
      hit,normal,_,_=tree.find_nearest(tmp)
      trail.append(np.array(hit)+np.array(normal)*r*.5)
    if trail and np.linalg.norm(q-trail[-1])>.118:
     if sign==1:print('gap',tag,np.round(pt,3),np.round(q,3),np.round(trail[-1],3))
    pos=q+n*r*.52
    if not trail or np.linalg.norm(pos-trail[-1])>.0002:trail.append(pos)
    node=j if k==0 else j+1 if k==L else -1
    if node>=0 and (nodes=='all' or node in nodes):
     radius=(.048 if kind=='r' else .040) if rad==None else rad*2.64
     if view in ['side','top'] or pos[1]>5.68:radius*=.76
     dot.append((q+n*r*.78,radius))
  if len(trail)<2:continue
  path=np.array(trail)
  # smooth and reproject isolated samples so even tight curves hug the sculpture
  for _ in range(7):
   path[1:-1]=.25*path[:-2]+.50*path[1:-1]+.25*path[2:]
  for i,p0 in enumerate(path):
   q,n,_,dist=tree.find_nearest(p0)
   path[i]=np.array(q)+np.array(n)*r*.50
  v,f=tube(path,r)
  mo=geom(tag,v,f,rd if kind=='r' else brass,red if kind=='r' else gold)
  mo['用途']='体表走向艺术示意，未经专业取穴定位'
  if dot:
   geom('金珠 · '+tag,*beads(dot),au,points);count+=len(dot)
  records.append((tag,len(dot),len(path)))
# Decorative plan derived from reference. No clinical point IDs.
route('胸腹中线','g',[(0,5.33),(0,5.08),(0,4.76),(0,4.42),(0,4.1),(0,3.76),(0,3.34),(0,3.03),(0,2.76),(0,2.5),(0,2.22),(0,1.94),(0,1.65),(0,1.31),(0,1.02),(0,.7),(0,.36)],sym=False)
route('胸腹内列','r',[(.35,5.04),(.35,4.78),(.35,4.49),(.35,4.17),(.35,3.85),(.35,3.53),(.16,3.06),(.16,2.77),(.16,2.45),(.16,2.16),(.16,1.86),(.16,1.57),(.16,1.27),(.16,.95),(.16,.64),(.16,.37)])
route('胸腹中列','g',[(.78,5.13),(.78,4.84),(.78,4.54),(.78,4.24),(.78,3.88),(.76,3.51),(.46,3.07),(.46,2.77),(.46,2.45),(.46,2.12),(.46,1.82),(.46,1.52),(.46,1.17),(.46,.83),(.46,.47)])
route('胸腹外列','g',[(1.18,4.77),(1.17,4.44),(1.14,4.03),(1.12,3.71),(1.08,3.44),(.96,3.02),(.87,2.65),(.87,2.1),(.87,1.68),(.87,1.26),(.87,.84),(.87,.43)])
route('胁肋','r',[(1.21,3.5),(1.16,3.05),(.9,2.6),(.72,2.19),(.71,1.8),(.71,1.48),(.71,1.14),(.71,.8),(.71,.42),(.78,.17)])
route('胁肋横支','g',[(.71,2.93),(.97,2.78),(1.15,2.52)],nodes=[0],rad=.008)
route('颈侧至锁骨','g',[(.32,5.87),(.32,5.61),(.38,5.39),(.77,5.26),(1.21,5.19),(1.56,5.12)],nodes=[1,2,3,4],rad=.011)
route('肩臂外列','r',[(.47,6.33),(.48,6.09),(.45,5.75),(.57,5.49),(1.04,5.28),(1.58,5.14),(2.02,4.86),(2.16,4.45),(2.18,4.05),(2.28,3.67),(2.39,3.25),(2.51,2.8),(2.6,2.45),(2.78,2.04),(2.87,1.62),(2.96,1.14),(3.07,.69),(3.16,.23),(3.21,.04)],nodes=[1,3,5,6,8,10,12,14,16,18])
route('胸肩至拇指','g',[(1.24,4.63),(1.27,4.9),(1.65,4.82),(1.91,4.14),(1.96,3.85),(2.32,2.44),(2.57,1.61),(2.93,.49),(2.97,.32),(3.05,.09),(3.47,-.29),(3.91,-.58)],nodes=[0,1,3,4,5,6,7,8,9,10,11],rad=.014)
route('臂内至掌心','g',[(1.7,4.28),(1.74,3.9),(1.9,3.28),(2.12,2.57),(2.35,1.88),(2.6,1.17),(2.82,.41),(2.94,.05),(3.09,-.4),(3.13,-.78),(3.12,-1.58)],nodes=[0,2,3,5,7,8],rad=.009)
route('腕横纹','g',[(2.89,.09),(3.05,.09),(3.2,.09)],nodes=[],rad=.007)
route('髋至胫前','r',[(.78,.17),(.76,.04),(.77,-.44),(.84,-1.18),(.88,-1.88),(.87,-2.61),(.86,-3.23),(.89,-3.64),(.93,-3.98),(.98,-4.67),(.95,-5.26),(.9,-5.89),(.85,-6.42),(.83,-7.0),(.84,-7.48),(.84,-7.59)],nodes=[2,4,6,8,10,12,14])
route('大腿前内','g',[(.49,.32),(.43,-.09),(.46,-.75),(.51,-1.49),(.53,-2.18),(.55,-2.92),(.55,-3.55),(.57,-4.07),(.62,-4.68),(.67,-5.39),(.68,-6.08),(.68,-6.87),(.66,-7.42),(.67,-7.61)])
route('髋腿外列','g',[(1.24,1.05),(1.19,.65),(1.07,.3),(1.12,-.25),(1.21,-.91),(1.22,-1.65),(1.16,-2.43),(1.09,-3.14),(1.14,-3.79),(1.18,-4.37),(1.18,-4.87),(1.08,-5.64),(.98,-6.34),(.935,-7.14),(.95,-7.61)])
route('足背内列','g',[(.67,.87),(.661,1.14),(.66,1.28),(.66,1.365)],nodes=[1,3],view='feet',rad=.009)
route('足背中列','r',[(.84,.78),(.828,1.22),(.831,1.63)],nodes=[1],view='feet',rad=.011)
route('足背外列','g',[(.95,.63),(.985,1.12),(.965,1.48)],nodes=[1],view='feet',rad=.010)
route('额正中','r',[(0,7.13),(0,7.41),(0,7.69),(0,7.91),(0,8.05)],nodes=[1,2,3],sym=False,rad=.011)
route('额侧','g',[(.17,7.29),(.17,7.54),(.18,7.79),(.18,7.99)],rad=.01)
route('额角','r',[(.36,7.35),(.38,7.61),(.39,7.81),(.36,7.94)],rad=.011)
route('颞前','g',[(.55,7.22),(.575,7.42),(.57,7.65),(.49,7.79)],rad=.009)
route('颧颊','g',[(.15,6.87),(.34,6.85),(.51,6.81),(.56,6.57),(.47,6.33),(.42,6.18)],nodes=[0,2,4],rad=.009)
route('颊下','r',[(.28,6.84),(.3,6.62),(.34,6.38),(.31,6.17),(.284,5.88),(.21,5.51),(.16,5.27)],nodes=[0,1,2,4,6],rad=.010)
route('耳前','g',[(2.12,7.22),(1.92,7.21),(1.79,7.04),(1.74,6.79),(1.74,6.55)],view='side',rad=.009)
route('脊柱中线','r',[(0,7.98),(0,7.69),(0,7.38),(0,7.02),(0,6.65),(0,6.22),(0,5.83),(0,5.52)]+[(0,h) for h in np.arange(5.14,.23,-.32)],view='b',sym=False)
route('背侧内列','g',[(.245,7.95),(.25,7.52),(.24,6.99),(.24,6.51),(.25,5.98),(.30,5.48)]+[(.31,h) for h in np.arange(5.14,.23,-.32)],view='b')
route('背侧外列','g',[(.71,h) for h in np.arange(5.33,.31,-.39)]+[(.75,.1),(.84,-.46),(.86,-1.25),(.84,-1.9),(.82,-2.71),(.78,-3.65),(.86,-4.44),(.91,-5.13),(.88,-5.71),(.83,-6.55),(.81,-7.3),(.83,-7.86)],view='b')
route('背肩至手','r',[(.43,5.87),(.67,5.56),(1.06,5.32),(1.62,5.12),(1.98,4.66),(2,4.05),(2.2,3.32),(2.42,2.52),(2.61,1.76),(2.79,.97),(3,.13),(3.18,-.46)],view='b',rad=.012)
route('肩胛','g',[(.84,5.22),(1.11,4.93),(1.39,4.6),(1.28,4.19),(1.08,3.74)],view='b',rad=.011)
route('头顶部','r',[(0,.94),(0,.64),(0,.31),(0,-.13)],nodes=[1,2],view='top',sym=False,rad=.011)
route('头顶两侧','g',[(.18,.94),(.19,.64),(.23,.31),(.245,-.13)],nodes=[1,2],view='top',rad=.01)
print('missed',len(bad),bad[::max(1,len(bad)//10)])
print('objects, node count',len(records),count)
(D/'线路清单.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),'utf8')
def aim(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
b.ops.mesh.primitive_plane_add(size=2000,location=(0,0,floor-.66));place(b.context.object,paper,studio).name='无缝背景'
def light(n,loc,pow,size,color):
 data=b.data.lights.new(n,'AREA');data.energy=pow;data.shape='DISK';data.size=size;data.color=color
 l=obj(n,data,studio);l.location=loc;aim(l,(0,0,.1))
light('暖白主光',(-9,-4,8),2850,5.2,(1,.894,.795))
light('轮廓光',(4.2,4,8),1370,6,(.79,.865,1))
light('柔和填光',(2,-8,3),114,6,(1,.96,.93))
light('高光',(-5,2,10),1850,4.5,(1,.90,.78))
s.world=b.data.worlds.new('柔白');s.world.use_nodes=True
bg=s.world.node_tree.nodes.get('Background');bg.inputs['Color'].default_value=(.91,.875,.83,1);bg.inputs['Strength'].default_value=.19
cam=obj('成像机',b.data.cameras.new('长焦'),studio);s.camera=cam
def shot(angle,h,wide,n,x=0,y=-.32):
 cam.location=(math.sin(angle)*44,-math.cos(angle)*44,h);aim(cam,(x,0,y))
 cam.data.type='ORTHO';cam.data.ortho_scale=wide;s.render.filepath=str(D/n)
def go():b.ops.render.render(write_still=True)
shot(.31,5.3,19.6,'初样.png')
s.render.resolution_x=780;s.render.resolution_y=1040;s.render.resolution_percentage=100
s.render.engine='CYCLES';s.cycles.samples=24;s.cycles.use_denoising=True;s.cycles.max_bounces=4
try:
 pref=b.context.preferences.addons['cycles'].preferences;pref.compute_device_type='OPTIX';pref.refresh_devices()
 for device in pref.devices:
  device.use=device.type=='OPTIX'
 if any(d.use for d in pref.devices):s.cycles.device='GPU'
except Exception as e:print(e)
print('engine',s.cycles.device)
s.view_settings.view_transform='AgX'
s.view_settings.look='AgX - Medium High Contrast'
s.render.image_settings.file_format='PNG'
# ivory cyclorama
p=paper.node_tree.nodes.get('Principled BSDF')
p.inputs['Emission Color'].default_value=(.99,.94,.88,1)
p.inputs['Emission Strength'].default_value=1.55

b.context.object.visible_diffuse=False;b.context.object.visible_glossy=False
if bad:raise ValueError('projection check failed')
s.render.resolution_x=1200;s.render.resolution_y=1600
s['用途']='按所给人偶图制作的装饰性经络示意。图中金色节点不是标准穴位，不能用于取穴。'
s['线组']=len(records);s['金珠总数']=count
s.render.filepath=str(D.parent/'象牙白·全身.png')
s.render.image_settings.color_mode='RGB'
b.ops.object.select_all(action='DESELECT')
for co in [body,red,gold,points,base]:
 for ob in co.objects:
  ob.select_set(True)
  ob.name={body:'BODY',red:'RED',gold:'GOLD',points:'POINT',base:'BASE'}[co]+'_'+ob.name
b.context.view_layer.objects.active=torso
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':
  space=area.spaces.active;space.overlay.show_overlays=False
  space.shading.color_type='MATERIAL'
  space.region_3d.view_perspective='CAMERA'
b.ops.export_scene.gltf(filepath=str(D.parent/'象牙白·经络人偶.glb'),export_format='GLB',use_selection=True,export_apply=True,export_materials='EXPORT',export_yup=True)
b.ops.object.select_all(action='DESELECT')
b.ops.wm.save_as_mainfile(filepath=str(D.parent/'象牙白·经络人偶.blend'),compress=True)
go()
s.render.resolution_x=1008;s.render.resolution_y=1344;s.cycles.samples=16
for angle,h,wide,n,target in [(3.43,6,19.65,'背面',-.33),(.53,8.5,7.32,'胸肩',4.98),(.07,5.8,19.65,'正面',-.33)]:
 shot(angle,h,wide,n+'.png',0,target);go()



