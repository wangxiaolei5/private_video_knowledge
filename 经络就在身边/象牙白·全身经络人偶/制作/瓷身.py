import numpy as np
from pathlib import Path
V=[];groups={}
for l in Path('base.obj').read_text().splitlines():
 if l.startswith('v '):V.append([float(k) for k in l.split()[1:4]])
 if l.startswith('g '):g=l[2:].strip();groups[g]=[]
 if l.startswith('f '):groups[g].append([int(k.split('/')[0])-1 for k in l.split()[1:]])
V=np.array(V)

ref=V.copy()
delta=np.loadtxt('asian-male-young.target')
ref[delta[:,0].astype(int)]+=delta[:,1:]
V=ref.copy()
delta=np.loadtxt('universal-male-young-maxmuscle-averageweight.target')
V[delta[:,0].astype(int)]+=.50*delta[:,1:]
def j(n):return V[np.unique(groups['joint-r-'+n])].mean(0)

from scipy.spatial.transform import Rotation as Rot
def norm(v):return v/np.linalg.norm(v)
def smooth(a):
 a=np.clip(a,0,1);return a*a*(3-2*a)
def turn(pts,o,axis,phi):
 a=np.array(phi);shape=(a.size,1)
 si=np.sin(a).reshape(shape);co=np.cos(a).reshape(shape)
 U=pts-o;ax=norm(np.array(axis,float))
 return o+co*U+si*np.cross(ax,U)+(1-co)*(U@ax)[:,None]*ax
def rig():
 global V
 S,E,H=j('shoulder'),j('elbow'),j('hand')
 u=norm(E-S);z=norm(H-E)
 P=V.copy();orig=V.copy()
 for f in [-1,1]:
  V=orig.copy()*[-f,1,1]
  rot=norm(np.cross(z,u));phi=np.arccos(z@u)
  w=smooth(((V-E)@norm(u+z)+.47)/.94)
  V=turn(V,E,rot,w*phi)
  ua=u
  a=(j('finger-2-1')-j('finger-5-1'))*(-f)
  a=norm(a-ua*(a@ua))
  b=norm(np.cross(ua,[0,0,1]))
  angle=np.arctan2(np.cross(a,b)@ua,a@b)

  if f==-1:stored=angle
  angle=stored
  amt=smooth(((V-E)@ua+.49)/2.46)
  V=turn(V,E,ua,amt*angle)
  # soften A-pose
  ang=.444*smooth(((V-S)@ua+.31)/1.12)*smooth((-V[:,0]-1.18)/.72)
  V=turn(V,S,[0,0,1],ang)
  mask=(f*orig[:,0]>1.15)&((orig[:,1]>3.1)|((abs(orig[:,0])>2.61)&(orig[:,1]>.10)))
  P[mask]=V[mask]*[-f,1,1]
 V=P
rig()
eyes=np.array([j('eye'),j('eye')*[-1,1,1]])
F=np.array(groups['body'])
V=V[:F.max()+1].copy()
import moderngl as gl,cv2
from PIL import Image,ImageDraw
from scipy import sparse
def refine(P,F):
 n=len(P)
 a=F.flatten();b=np.roll(F,-1,axis=1).flatten()
 E,idx=np.unique(np.sort(np.column_stack([a,b]),1),return_inverse=True,axis=0)
 idx=idx.ravel()
 face=P[F].mean(1)
 def avg(k,v,n):return np.column_stack([np.bincount(k,x,minlength=n) for x in v.T])/np.bincount(k,minlength=n).clip(1)[:,None]
 e=(P[E].mean(1)+avg(idx,np.repeat(face,4,axis=0),len(E)))/2
 nodes=P+(avg(a,np.repeat(face,4,axis=0),n)+avg(a,P[b],n)-2*P)/np.bincount(a,minlength=n).clip(1)[:,None]
 return np.vstack([nodes,e,face]),np.column_stack([a,idx+n,np.repeat(np.arange(len(F))+n+len(E),4),np.roll(idx.reshape(-1,4),1,axis=1).flatten()+n])

x,y,z=V.T
low=smooth((.8-y)/2.05)
shift=np.maximum(0,.34-y)*.136+low*.065
x-=np.sign(x)*np.minimum(shift,abs(x)*.64)*smooth((.84-y)/1.8)
x-=.062*x*np.exp(-((y+.35)/2)**2)*smooth((2.12-abs(x))/.32)
# gently angle toes out
theta=.065*np.sign(x)*smooth((-y-6)/1.55)
x+=theta*(z-.08)
z-=.34*smooth((-y-.05)/1.5)*smooth((abs(x)-2.2)/.45)
x+=np.sign(x)*.18*smooth((-y-.05)/1.5)*smooth((abs(x)-2.2)/.45)
# smooth mannequin surface around sternum, hips and lower abdomen
def relax(V,F,mask,steps):
 a=F.ravel();b=np.roll(F,-1,1).ravel()
 L=sparse.csr_matrix((np.ones(len(a)),(a,b)),shape=(len(V),len(V)))
 L=sparse.diags(1/np.maximum(1,L.sum(1).A1))@L
 for i in range(steps):V+=mask[:,None]*(L@V-V)
relax(V,F,smooth((.78-abs(x))/.42)*smooth((1.28-abs(y+.16))/.55)*smooth((z-.15)/.44)*.82,16)
relax(V,F,smooth((1.64-abs(x))/.25)*smooth((.58-abs(y-3.8))/.24)*smooth((z-.57)/.26)*.75,8)
# reduce overly sharp creases and keep silhouette
relax(V,F,np.full(len(V),.14),1)
P,F=refine(V,F);P,F=refine(P,F)
tri=F[:,[0,1,2,2,3,0]].reshape(-1,3)
def normals(pts,tri):
 a,b,c=pts[tri].transpose(1,0,2);n=np.cross(b-a,c-a);out=np.zeros_like(pts)
 for i in range(3):np.add.at(out,tri[:,i],n)
 return out/np.linalg.norm(out,axis=1).clip(.000000001)[:,None]
N=normals(P,tri)
ids,F=np.unique(F,return_inverse=True)
P=P[ids];N=N[ids];F=F.reshape(-1,4);tri=F[:,[0,1,2,2,3,0]].reshape(-1,3)
print(P.min(0),P.max(0))

np.savez('瓷身.npz',P=P,F=F,N=N,eyes=eyes)
ctx=gl.create_standalone_context()
prog=ctx.program(vertex_shader="""#version 330
in vec3 p;in vec3 n;out float l;uniform float a;
void main(){float x=p.x*cos(a)+p.z*sin(a);float z=-p.x*sin(a)+p.z*cos(a);
gl_Position=vec4(x/5.,p.y/9.,-z/8.,1.);l=max(.0,dot(vec3(-.57,.36,.68),vec3(n.x*cos(a)+n.z*sin(a),n.y,-n.x*sin(a)+n.z*cos(a))));}""",fragment_shader="""#version 330
in float l;out vec4 c;void main(){c=vec4(vec3(.5+.48*l)*vec3(1.,.94,.86),1.);}""")
vao=ctx.vertex_array(prog,[(ctx.buffer(np.column_stack([P,N]).astype('f')),'3f 3f','p','n')],ctx.buffer(tri.astype('i')))
ctx.enable(gl.DEPTH_TEST)
fb=ctx.simple_framebuffer((1000,1800));fb.use()
for a in [0,90,180]:
 prog['a'].value=np.deg2rad(a);fb.clear(.22,.28,.29);vao.render()
 im=Image.frombytes('RGB',fb.size,fb.read()).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
 im.save(f'校验{a}.png')
 draw=ImageDraw.Draw(im,'RGBA')
 for k in range(0,1000,50):draw.line((k,0,k,1800),(0,0,0,65))
 for k in range(0,1800,50):
  draw.line((0,k,1000,k),(0,0,0,75));draw.text((8,k+1),str(9-k/100))
 im.resize((590,1062)).save(f'坐标{a}.jpg',quality=94)


