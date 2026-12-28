import * as T from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
const el=x=>document.getElementById(x),holder=el("stage"),scene=new T.Scene(),cam=new T.OrthographicCamera(-8,8,10,-10,.1,128);
const ren=new T.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});
holder.appendChild(ren.domElement);
ren.setPixelRatio(Math.min(devicePixelRatio,2));ren.toneMapping=T.ACESFilmicToneMapping;ren.toneMappingExposure=1.06;
const pm=new T.PMREMGenerator(ren);scene.environment=pm.fromScene(new RoomEnvironment(),.04).texture;scene.environmentIntensity=.48;
const sun=new T.DirectionalLight(0xfff2dc,2.2);sun.position.set(-7,7,4);scene.add(sun);
const rim=new T.DirectionalLight(0xfffaff,1.8);rim.position.set(5,5,-6);scene.add(rim);
const ctrl=new OrbitControls(cam,ren.domElement);ctrl.enableDamping=true;ctrl.minZoom=.8;ctrl.maxZoom=7.1;ctrl.autoRotateSpeed=1.15;ctrl.maxPolarAngle=Math.PI*.84;
function size(){const w=holder.clientWidth,h=holder.clientHeight,r=w/h,z=Math.max(9.55,4.55/r);cam.top=z;cam.bottom=-z;cam.left=-z*r;cam.right=z*r;cam.updateProjectionMatrix();ren.setSize(w,h)}
size();addEventListener('resize',size)
const views=[[.32,-.3,1],[0,-.3,1],[Math.PI*.5,-.3,1],[Math.PI,-.3,1],[.36,5.14,2.47],[.05,1.2,1.84],[.48,-5.25,2.18]];
function show(i){let [a,h,z]=views[i];cam.position.set(38*Math.sin(a),h+4.7,38*Math.cos(a));cam.zoom=z;cam.updateProjectionMatrix();ctrl.target.set(0,h,0);ctrl.update();document.querySelectorAll('[data-view]').forEach(x=>x.setAttribute('aria-pressed',x.dataset.view==i))}
function spin(v){ctrl.autoRotate=v;el('spin').setAttribute('aria-pressed',v);el('spin').textContent=v?'暂停旋转':'自动旋转'}
document.querySelectorAll('[data-view]').forEach(x=>x.onclick=()=>{spin(false);show(+x.dataset.view)})
ctrl.addEventListener('start',()=>{spin(false);document.querySelectorAll('[data-view]').forEach(x=>x.setAttribute('aria-pressed',false))})
el('spin').onclick=()=>spin(!ctrl.autoRotate);
const layers=['RED','GOLD','POINT','BASE'];
const data=Uint8Array.from(atob(el('asset').textContent.trim()),c=>c.charCodeAt(0));
new GLTFLoader().parse(data.buffer,'',({scene:model})=>{
 scene.add(model);
 let nodes=0
 for(let k of layers){
  let arr=[];model.traverse(o=>{if(o.isMesh&&o.name.startsWith(k+'_'))arr.push(o)})
  nodes+=arr.length;el(k).onclick=()=>{let state=el(k).getAttribute('aria-pressed')!=='true';el(k).setAttribute('aria-pressed',state);arr.forEach(o=>o.visible=state)}
 }
 const reset=()=>{spin(false);show(0);layers.forEach(k=>{if(el(k).getAttribute('aria-pressed')==='false')el(k).click()})}
 el('reset').onclick=reset;reset();
 ren.render(scene,cam);el('poster').style.display='none';document.body.dataset.layers=nodes;
 ren.setAnimationLoop(()=>{ctrl.update();ren.render(scene,cam)})
},e=>{el('hint').textContent='浏览器无法载入模型，当前为静帧预览。'})
