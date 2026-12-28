import bpy as b,sys,math
from pathlib import Path
from mathutils import Vector
D=Path(__file__).resolve().parent
s=b.context.scene;cam=s.camera
s.render.film_transparent=True
s.render.image_settings.color_mode='RGBA'
s.cycles.samples=12;s.cycles.use_denoising=True
try:
 pref=b.context.preferences.addons['cycles'].preferences;pref.compute_device_type='OPTIX';pref.refresh_devices()
 for de in pref.devices:de.use=de.type=='OPTIX'
 s.cycles.device='GPU' if any(de.use for de in pref.devices) else 'CPU'
except Exception:s.cycles.device='CPU'
for ob in s.objects:
 if ob.type=='MESH' and not ob.name.startswith(('BODY_','RED_','POINT_','GOLD_','BASE_')):ob.hide_render=True
def layers(on=False):
 for ob in s.objects:
  if ob.name.startswith(('RED_','GOLD_','POINT_','BASE_')):ob.hide_render=not on
def shot(name,x,y,deg,span,w,h):
 a=math.radians(deg)
 cam.location=(x+44*math.sin(a),-44*math.cos(a),y)
 cam.rotation_euler=(Vector((x,0,y))-cam.location).to_track_quat('-Z','Y').to_euler()
 cam.data.ortho_scale=span
 s.render.resolution_x=w;s.render.resolution_y=h
 s.render.resolution_percentage=100;s.render.filepath=str(D/(name+'.png'))
 b.ops.render.render(write_still=True)
layers(False)
shot('拇指背',-3.64,-.41,180,1.45,950,950)
shot('手掌',-3.34,-.73,0,2.48,880,1070)
shot('腕部',-2.93,.54,0,4.25,1100,1300)
shot('胸部',-1.39,3.74,0,4.5,1250,1250)
shot('单经',0,3.05,0,10.7,1380,1620)
layers(True)
shot('总览',0,-.37,0,17.55,950,1730)
shot('斜面',0,2.95,23,11.02,1200,1480)
