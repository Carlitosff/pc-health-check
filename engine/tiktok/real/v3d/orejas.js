// Mito '¿tus orejas dejan de crecer cuando eres adulto?' (3703). Fuentes en mito_orejas.py (Heathcote, BMJ 1995).
// Reutilizable: SALÓN con sofá y ventana, ABUELA y NIETO con orejas (ears/nieto de bloques.js), CONSULTA con cola de pacientes y regla de pared,
// FILA DE EDADES (5 personas de 20 a 80 años con el pelo que encanece y la oreja que crece) y PRIMER PLANO DE OREJA con regla milimetrada.
import {THREE,J,mk,ss,V3,clamp,stage,sun,box,glow,pixTex,capataz,abuela,rig,ears,nieto,crowd,segAt,mouthAt,sofa,ruler} from './bloques.js';
const TL=J.tl;const{r,scene,cam}=stage({bg:0xf0e2cc,exposure:1.12});const R=mk(3703);
const hemi=new THREE.HemisphereLight(0xfff4e4,0x8a7060,1.1);scene.add(hemi);const S=sun(scene,{pos:[8,22,16],span:22,power:2.0});
const lerp=(a,b,x)=>a+(b-a)*x;
const AGE_K=a=>1+(a-20)*.0045;   // 20 años = 1; 80 años ≈ 1,27 (oreja ~65 mm + 13 mm, algo exagerado para que se vea)
function room(G,{floor='#b88452',stripe='#a8743f',wall='#e6c79a',wall2='#dcb886'}={}){
 const wood=pixTex(64,64,(g,w,h)=>{g.fillStyle=floor;g.fillRect(0,0,w,h);g.fillStyle=stripe;for(let y=0;y<h;y+=8)g.fillRect(0,y,w,2)},[14,14]);
 const fl=new THREE.Mesh(new THREE.PlaneGeometry(120,120),new THREE.MeshStandardMaterial({map:wood,roughness:.75}));fl.rotation.x=-Math.PI/2;fl.receiveShadow=true;G.add(fl);
 const wp=pixTex(64,64,(g,w,h)=>{g.fillStyle=wall;g.fillRect(0,0,w,h);g.fillStyle=wall2;for(let x=0;x<w;x+=16)g.fillRect(x,0,6,h)},[12,5]);
 const wl=new THREE.Mesh(new THREE.PlaneGeometry(90,34),new THREE.MeshStandardMaterial({map:wp,roughness:.9}));wl.position.set(0,17,-7);wl.receiveShadow=true;G.add(wl)}
// ---------- SALÓN (origen)
const HOME=new THREE.Group();scene.add(HOME);room(HOME);
const win=new THREE.Mesh(new THREE.PlaneGeometry(5,4.4),new THREE.MeshBasicMaterial({color:0x9fd8ff,toneMapped:false}));win.position.set(5.5,8.4,-6.95);HOME.add(win);
[[5.5,10.7,5.6,.3],[5.5,6.1,5.6,.3],[2.8,8.4,.3,4.9],[8.2,8.4,.3,4.9],[5.5,8.4,.2,4.4]].forEach(([x,y,w,h])=>{const f=box(w,h,.25,0xf4efe6,.03);f.position.set(x,y,-6.85);HOME.add(f)});
const SF=sofa(0x6a4a8a);SF.position.set(-5,0,-4.5);HOME.add(SF);
const AB=abuela();ears(AB,0xe3b48c,{rim:0xc9906a});AB.setEars(AGE_K(80));AB.g.position.set(-1.5,0,0);HOME.add(AB.g);
const NI=nieto();NI.setEars(1);NI.g.position.set(1.5,0,.3);HOME.add(NI.g);
const CP=capataz();ears(CP);CP.setEars(AGE_K(40));CP.g.position.set(4.5,0,1.0);HOME.add(CP.g);
const halo=[0,1].map(()=>{const m=new THREE.Mesh(new THREE.TorusGeometry(.6,.05,8,40),new THREE.MeshBasicMaterial({color:0xffc23a,transparent:true,opacity:.9,toneMapped:false}));scene.add(m);return m});
// regla entre las dos cabezas (s4): mide la oreja de cada uno
const RU=ruler(2.4,{step:.2,every:5,unit:10,label:'mm',col:0xffd23a});RU.position?.set?.(0,0,0);
const RUg=new THREE.Group();RUg.add(RU.group||RU.g||RU);HOME.add(RUg);
// ---------- CONSULTA (x=300)
const CL=new THREE.Group();CL.position.set(300,0,0);scene.add(CL);room(CL,{floor:'#d8dee8',stripe:'#c8d0dc',wall:'#eef3f8',wall2:'#e2e9f1'});
const desk=box(4.5,2.6,2.2,0xf4f6fa,.06);desk.position.set(-4.5,1.3,-2);CL.add(desk);const scr=box(1.8,1.3,.15,0x20242e,.04);scr.position.set(-4.5,3.4,-2.4);CL.add(scr);
const scrL=new THREE.Mesh(new THREE.PlaneGeometry(1.6,1.1),new THREE.MeshBasicMaterial({color:0x6fd0ff,toneMapped:false}));scrL.position.set(-4.5,3.4,-2.3);CL.add(scrL);
const cross=[box(1.6,.5,.12,0xe5343f,.02),box(.5,1.6,.12,0xe5343f,.02)];cross.forEach(b=>{b.position.set(3.5,9.5,-6.9);CL.add(b)});
const DOC=capataz();ears(DOC);DOC.setEars(AGE_K(40));DOC.g.position.set(-1.6,0,.4);DOC.g.rotation.y=.9;CL.add(DOC.g);
const coat=box(1.56,1.2,1.0,0xffffff,.1);coat.position.y=1.5;DOC.g.add(coat);
const PAT=rig({skin:0xa8724a,body:0xe5343f,legC:0x39424e,shoe:0x20161c});ears(PAT,0xa8724a,{rim:0x8a5a36});PAT.setEars(AGE_K(55));PAT.g.position.set(.6,0,.4);PAT.g.rotation.y=-.5;CL.add(PAT.g);
const PH=box(1.56,.3,1.36,0x2a2420,.06);PH.position.y=.62;PAT.head.add(PH);
const pr=box(.08,1.2,.04,0xffd23a,.02);pr.position.set(.5,-.1,.7);DOC.armR.add(pr);
const Q=crowd(scene,40,{s:1,seed:31});const qpos=[...Array(40)].map((_,i)=>[300+2.6+(i%2)*1.4+Math.floor(i/2)*.15,0,-1-Math.floor(i/2)*2.1]);
// ---------- FILA DE EDADES (x=600)
const AG=new THREE.Group();AG.position.set(600,0,0);scene.add(AG);room(AG,{floor:'#c9b08a',stripe:'#b89c74',wall:'#f2e8d8',wall2:'#e8dcc8'});
const AGES=[20,35,50,65,80];const HAIR=[0x2a1a10,0x4a3020,0x7a6a5a,0xb0aaa8,0xe2e2e8];const BODY=[0x2a7de1,0x34b56a,0xff7a2e,0x8a5cd6,0xb0487f];
const row=AGES.map((a,i)=>{const o=rig({skin:[0xf0cba8,0xd9a06a,0xe3b48c,0xa8724a,0xe3b48c][i],body:BODY[i],legC:0x39424e,shoe:0x20161c});ears(o,0xe3b48c);o.setEars(1);
 const hr=box(1.56,.36,1.36,HAIR[i],.08);hr.position.y=.58;o.head.add(hr);o.g.position.set((i-2)*3.2,0,0);AG.add(o.g);
 const plate=box(2.0,.9,.12,0x10131f,.05);plate.position.set((i-2)*3.2,.55,1.0);AG.add(plate);
 const c=document.createElement('canvas');c.width=256;c.height=116;const g=c.getContext('2d');g.fillStyle='#10131f';g.fillRect(0,0,256,116);g.fillStyle=i===4?'#ffc23a':'#ffffff';g.font='900 72px sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText(a+'',128,60);
 const tx=new THREE.CanvasTexture(c);tx.colorSpace=THREE.SRGBColorSpace;const lb=new THREE.Mesh(new THREE.PlaneGeometry(1.9,.86),new THREE.MeshBasicMaterial({map:tx,toneMapped:false}));lb.position.set((i-2)*3.2,.55,1.07);AG.add(lb);
 return o});
// ---------- PRIMER PLANO DE OREJA (x=900): cabeza grande de perfil + regla milimetrada vertical
const CU=new THREE.Group();CU.position.set(900,0,0);scene.add(CU);
const bgC=new THREE.Mesh(new THREE.PlaneGeometry(200,120),new THREE.MeshBasicMaterial({color:0x22304a}));bgC.position.set(0,10,-30);CU.add(bgC);
const BIG=abuela();ears(BIG,0xe3b48c,{rim:0xc9906a});BIG.setEars(1);BIG.g.scale.setScalar(3.2);BIG.g.position.set(0,-6.5,0);CU.add(BIG.g);
const RB=new THREE.Group();CU.add(RB);const rbody=box(.9,7.2,.2,0xffd23a,.04);RB.add(rbody);
for(let i=0;i<=30;i++){const mk1=box(i%5?.25:.5,.05,.05,0x10131f,.01);mk1.position.set(-.45+(i%5?.12:.25),-3.4+i*.227,.12);RB.add(mk1)}
RB.position.set(1.7,4.6,1.6);RB.rotation.y=.25;
const top=box(.9,.06,.06,0xe5343f,.01);RB.add(top);
const BG_HOME=new THREE.Color(0xf0e2cc),BG_CL=new THREE.Color(0xeef3f8),BG_AG=new THREE.Color(0xf2e8d8);
const D=[...Array(40)].map(()=>R());
window.renderAt=t=>{const s=segAt(TL,t),lt=t-TL[s][0],d=TL[s][1]-TL[s][0],k=ss(0,d,lt),m=mouthAt(t);let p,q;
 const home=(s==='h'||s==='s4'||s==='cta');HOME.visible=home;CL.visible=s==='s1';AG.visible=s==='s2';CU.visible=s==='s3';halo.forEach(h=>h.visible=false);RUg.visible=false;
 for(let i=0;i<40;i++)Q.set(i,0,-99,0,.01);
 S.intensity=2.0;hemi.intensity=1.1;
 if(home){scene.background=BG_HOME;
  AB.pose(t,0,{look:-.45});NI.pose(t+1.3,0,{look:-.35});CP.g.visible=s==='cta';CP.pose(t,m,{wave:s==='cta'?ss(0,.6,lt):0,look:-.3});
  if(s==='h'){p=V3(6.2-k*.8,4.5,14.5-k*1.2);q=V3(.2,3.3,0)}
  else if(s==='s4'){p=V3(6.6-k*1.0,4.4,15.5);q=V3(.2,3.2,0)}
  else{p=V3(5.0,4.8,22);q=V3(2.3,2.9,0)}
  if(s==='h'||s==='s4'){// las orejas se marcan con un halo que late y mira a cámara
   halo.forEach((h,i)=>{h.visible=true;const o=i?NI:AB;const e=o.ears[1];const w=new THREE.Vector3();e.getWorldPosition(w);h.position.copy(w).add(V3(0,-.3*(i?.72:1)*(i?1:1.27),0));h.lookAt(p);const sc=(i?.72:1)*(1.0+.08*Math.sin(t*6+i));h.scale.set(sc,sc*(i?1.1:1.4),sc)})}}
 else if(s==='s1'){scene.background=BG_CL;
  DOC.pose(t,0,{point:ss(.5,1.2,lt)*.6,look:.2});PAT.pose(t+.7,0,{look:.3});
  const step=ss(0,d,lt)*2.1;qpos.forEach(([x,y,z],i)=>Q.set(i,x-300+300,0,z+step*(i<2?0:1),1,Math.PI*.95+(D[i]-.5)*.4));
  p=V3(300+4.5-k*2.5,5.2,18.5-k*2);q=V3(300+.4,3.4,-2)}
 else if(s==='s2'){scene.background=BG_AG;
  const grow=ss(.3,d*.75,lt);row.forEach((o,i)=>{o.setEars(1+(AGE_K(AGES[i])-1)*grow*1.0);o.pose(t+i,0,{look:Math.sin(t*.6+i)*.2})});
  p=V3(600-3+k*8,4.2,18.5);q=V3(600-5+k*10,2.3,0)}
 else{scene.background=new THREE.Color(0x22304a);hemi.intensity=1.25;
  const g=ss(.6,d*.8,lt);BIG.setEars(1+.2*g);BIG.pose(t,0,{look:0});BIG.head.rotation.y=0;
  // tope rojo de la regla sigue la punta del lóbulo
  const e=BIG.ears[1];e.updateWorldMatrix(true,true);const w=new THREE.Vector3();e.getWorldPosition(w);
  const lo=new THREE.Vector3(0,-.78,0);e.userData.inner.localToWorld(lo);
  RB.rotation.set(0,Math.PI/2,0);RB.position.set(w.x-900+.9,w.y-1.6,w.z+1.7);top.position.y=lo.y-RB.position.y;
  p=V3(w.x+21-g*3,w.y+.8,w.z+4.0);q=V3(w.x,w.y-1.6,w.z+.4)}
 Q.done();
 cam.position.copy(p);cam.lookAt(q);r.render(scene,cam)};
window.ready=true;
