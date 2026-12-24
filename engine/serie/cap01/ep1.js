import * as THREE from 'three';
import {RoundedBoxGeometry} from '/node_modules/three/examples/jsm/geometries/RoundedBoxGeometry.js';
const J=await(await fetch('/tl.json')).json(),T=J.tl,TOTAL=J.total,W=1080,H=1920;
const r=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setPixelRatio(1);r.setSize(W,H,false);
r.toneMapping=THREE.ACESFilmicToneMapping;r.toneMappingExposure=1.25;r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFShadowMap;
const S=new THREE.Scene();S.background=new THREE.Color(0x101b4a);S.fog=new THREE.Fog(0x1a2a63,45,190);
const cam=new THREE.PerspectiveCamera(50,W/H,.1,420);
const V=(x,y,z)=>new THREE.Vector3(x,y,z),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,t)=>{t=cl((t-a)/(b-a));return t*t*(3-2*t)},lin=(a,b,t)=>cl((t-a)/(b-a)),mix=(a,b,k)=>a+(b-a)*k;
let sd=7;const R=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
const back=(k)=>{k=cl(k);const c=1.9;return 1+(c+1)*Math.pow(k-1,3)+c*Math.pow(k-1,2)};
const mat=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.75,...o});
const M=(g,m,sh=1)=>{const x=new THREE.Mesh(g,m);x.castShadow=x.receiveShadow=!!sh;return x};
const box=(w,h,d,c,rad=.06,o={})=>M(new RoundedBoxGeometry(w,h,d,3,Math.min(rad,w/2.01,h/2.01,d/2.01)),c.isMaterial?c:mat(c,o));
const at=(m,x,y,z,p)=>{m.position.set(x,y,z);p&&p.add(m);return m};
const glowT=(()=>{const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d'),d=g.createRadialGradient(64,64,0,64,64,64);d.addColorStop(0,'rgba(255,255,255,1)');d.addColorStop(.25,'rgba(255,255,255,.4)');d.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=d;g.fillRect(0,0,128,128);return new THREE.CanvasTexture(c)})();
const glow=(c,s,o=1)=>{const g=new THREE.Sprite(new THREE.SpriteMaterial({map:glowT,color:c,opacity:o,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,fog:false}));g.scale.set(s,s,1);return g};
const txt=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t};
// ---------- luces
S.add(new THREE.HemisphereLight(0x9db4ff,0x2a2448,1.5));
const sun=new THREE.DirectionalLight(0xcfdcff,2.6);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-16,right:16,top:22,bottom:-22,near:1,far:90});sun.shadow.bias=-.0006;sun.shadow.normalBias=.03;S.add(sun,sun.target);
const warm=new THREE.PointLight(0xffb866,60,40,1.6);S.add(warm);
const key=new THREE.PointLight(0xfff0c8,0,60,1.4);S.add(key);
// ---------- cielo, luna, montes, ciudad
const sky=M(new THREE.SphereGeometry(380,32,24),new THREE.MeshBasicMaterial({side:THREE.BackSide,fog:false,map:txt(16,512,(g,w,h)=>{const d=g.createLinearGradient(0,0,0,h);d.addColorStop(0,'#070c2c');d.addColorStop(.33,'#16215e');d.addColorStop(.47,'#46408f');d.addColorStop(.52,'#a05c8c');d.addColorStop(.56,'#1a2a63');d.addColorStop(1,'#0a1030');g.fillStyle=d;g.fillRect(0,0,w,h)})}),0);S.add(sky);
{const p=new Float32Array(2100);for(let i=0;i<700;i++){const a=R()*6.283,e=.12+R()*1.2;p[i*3]=Math.cos(a)*Math.cos(e)*350;p[i*3+1]=Math.sin(e)*350;p[i*3+2]=Math.sin(a)*Math.cos(e)*350}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(p,3));S.add(new THREE.Points(g,new THREE.PointsMaterial({color:0xffffff,size:2.2,sizeAttenuation:false,fog:false,transparent:true,opacity:.8})))}
{const m=M(new THREE.CircleGeometry(24,64),new THREE.MeshBasicMaterial({fog:false,map:txt(256,256,(g)=>{g.fillStyle='#fff4d6';g.fillRect(0,0,256,256);for(let i=0;i<22;i++){g.fillStyle=`rgba(205,185,150,${.15+R()*.3})`;g.beginPath();g.arc(R()*256,R()*256,6+R()*26,0,7);g.fill()}})}),0);at(m,34,92,-270,S);m.lookAt(0,5,20);const h=glow(0xffe2b0,130,.5);at(h,34,92,-268,S)}
const winT=(seed)=>txt(128,256,(g)=>{g.fillStyle='#1b2458';g.fillRect(0,0,128,256);for(let y=6;y<250;y+=16)for(let x=6;x<122;x+=16){const q=R();g.fillStyle=q<.5?['#ffd27a','#ffb95a','#ffe9b8'][Math.floor(R()*3)]:'#121a44';g.fillRect(x,y,9,10)}});
const WT=[winT(),winT(),winT()].map(t=>new THREE.MeshBasicMaterial({map:t,color:0xc8c8d8}));const roofM=mat(0xe8efff);
for(let i=0;i<90;i++){const far=i<62,w=9+R()*9,h=16+R()*(far?62:30),x=(R()-.5)*230,z=far?-165-R()*70:85+R()*60;const m=new THREE.BoxGeometry(w,h,w);const b=M(m,WT[i%3],0);at(b,x,h/2-14,z,S);at(M(new THREE.BoxGeometry(w+.6,1.2,w+.6),roofM,0),x,h-13.6,z,S)}
for(let i=0;i<16;i++){const m=M(new THREE.ConeGeometry(30+R()*25,40+R()*40,5),mat(0x3a4a92,{flatShading:true}),0);at(m,(i%2?1:-1)*(90+R()*70),-12,-150+i*20,S);m.rotation.y=R()*3}
const water=M(new THREE.PlaneGeometry(500,700),mat(0x14245e,{roughness:.25,metalness:.5}),0);water.rotation.x=-Math.PI/2;water.position.y=-26;S.add(water);
for(let i=0;i<70;i++){const s=1.5+R()*4,m=M(new THREE.CylinderGeometry(s,s*1.05,.5,6),mat(0xdfeaff),0);at(m,(R()-.5)*110,-25.7,-90+R()*150,S);m.rotation.y=R()*3}
// ---------- puente: hueco de z=0 a z=12
const RED=mat(0xd6313d,{roughness:.55}),SNOWM=mat(0xf2f6ff,{roughness:.95}),ASPH=mat(0x3c4370),EDGE=mat(0x8d94b8);
const deck=(z0,z1)=>{const L=z1-z0,c=(z0+z1)/2;at(M(new THREE.BoxGeometry(9,.8,L),ASPH),0,-.4,c,S);for(const x of[-1,1]){at(box(1.5,.22,L,SNOWM,.1),x*3.75,.06,c,S);at(M(new THREE.BoxGeometry(.3,1.5,L),RED),x*4.6,-.35,c,S);at(M(new THREE.BoxGeometry(.12,.12,L),RED),x*4.5,1.3,c,S);for(let z=z0+.3;z<z1;z+=2.4)at(M(new THREE.BoxGeometry(.13,1.3,.13),RED),x*4.5,.65,z,S)}for(let z=z0+1.5;z<z1-1;z+=4)at(M(new THREE.BoxGeometry(.2,.02,1.9),new THREE.MeshBasicMaterial({color:0xffd96b}),0),0,.012,z,S);
 // huellas de ruedas y nieve
 for(let i=0;i<L*1.1;i++){const s=.25+R()*.6;const m=M(new THREE.CylinderGeometry(s,s*1.1,.05,7),SNOWM,0);at(m,(R()<.5?-1:1)*(2.2+R()*1),.02,z0+.6+R()*(L-1.2),S)}};
deck(-190,0);deck(12,95);
// bordes rotos: hormigón y hierros
for(const[z,d]of[[0,1],[12,-1]])for(let i=0;i<13;i++){const x=-4.2+i*.7,l=.25+R()*.75;const m=box(.72,.5+R()*.25,l,EDGE,.04);at(m,x,-.42-R()*.12,z+d*l/2,S);m.rotation.set(R()*.2,R()*.3,0);if(i%2){const q=M(new THREE.CylinderGeometry(.05,.05,1.3,6),mat(0xb0603a));at(q,x,-.45,z+d*(.7+R()*.4),S);q.rotation.x=Math.PI/2+(R()-.5)*.6}}
for(const x of[-1.7,1.7])at(M(new THREE.CylinderGeometry(.1,.1,14,8),mat(0x59618f,{metalness:.4})),x,-.42,6,S).rotation.x=Math.PI/2; // dos cables donde se apoyan las piezas
const bulbs=[];const bulbC=[0xff4d5e,0xffc94a,0x46e0c8,0x7dff7a,0xff8a3a,0x7fa8ff];
for(const tz of[-34,46]){for(const x of[-1,1]){at(M(new THREE.BoxGeometry(1.3,36,1.6),RED),x*5.4,4,tz,S);at(box(1.6,.5,1.9,SNOWM,.1),x*5.4,22.2,tz,S)}for(const y of[9,15,20])at(M(new THREE.BoxGeometry(12,1.2,1.2),RED),0,y,tz,S),at(box(10,.25,1.3,SNOWM,.1),0,y+.7,tz,S)}
{const cy=z=>{const u=(z-6)/40;return 5.2+17*u*u};const BG=new THREE.SphereGeometry(.17,8,6);for(const x of[-5.1,5.1]){const p=[];for(let z=-34;z<=46;z+=2)p.push(V(x,cy(z),z));S.add(M(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(p),80,.13,6),RED,0));let k=0;for(let z=-33;z<=45;z+=1.5){const c=bulbC[k++%6],b=M(BG,new THREE.MeshBasicMaterial({color:c}),0);at(b,x,cy(z)-.3,z,S);const g=glow(c,1.5,.6);at(g,x,cy(z)-.3,z,S);bulbs.push([g,k])}for(let z=-32;z<=44;z+=3)if(z<0||z>12){const h=cy(z);at(M(new THREE.CylinderGeometry(.045,.045,h,5),EDGE,0),x*.93,h/2,z,S)}}
 for(const x of[-5.1,5.1]){const p=[];for(let z=-34;z>=-170;z-=4)p.push(V(x,22.2-19*Math.pow(ss(-34,-100,z),.6)+(z<-100?16*ss(-100,-170,z):0),z));S.add(M(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(p),50,.13,6),RED,0))}}
for(let z=-150;z<=80;z+=16)if(z<-3||z>18)for(const x of[-1,1]){at(M(new THREE.CylinderGeometry(.08,.1,4.4,6),mat(0x2a3157)),x*4.15,2.2,z,S);at(box(.5,.5,.5,new THREE.MeshBasicMaterial({color:0xffe0a0}),.1),x*4.15,4.5,z,S);at(glow(0xffc470,4,.55),x*4.15,4.5,z,S)}
// ---------- personajes
function person(o){const G=new THREE.Group(),P={g:G};const h=P.head=new THREE.Group();h.position.y=3.0;G.add(h);const sk=mat(o.skin||0xe8b080,{roughness:.6});
 at(box(1.6,1.4,1.35,sk,.3),0,.02,0,h);for(const x of[-1,1])at(box(.2,.36,.34,sk,.1),x*.86,0,0,h);
 P.eyes=[-1,1].map(x=>{const e=new THREE.Group();at(e,x*.36,.16,.67,h);const w=M(new THREE.SphereGeometry(.25,18,14),mat(0xffffff,{roughness:.25}),0);w.scale.z=.45;e.add(w);const p=M(new THREE.SphereGeometry(.115,14,10),mat(0x1a1020,{roughness:.15}),0);p.scale.z=.45;at(p,0,0,.09,e);const s=M(new THREE.SphereGeometry(.035,8,6),new THREE.MeshBasicMaterial({color:0xffffff}),0);at(s,.04,.05,.05,p);const l=box(.54,.3,.26,sk,.1);at(l,0,.36,.05,e);e.p=p;e.l=l;return e});
 P.brow=[-1,1].map(x=>{const b=box(.46,.12,.12,o.brow||0x3a2416,.05);at(b,x*.36,.52,.74,h);return b});
 at(M(new THREE.SphereGeometry(.17,14,10),mat(o.nose||0xdb9668),1),0,-.08,.76,h);
 P.mouth=new THREE.Group();at(P.mouth,0,-.42,.675,h);const mo=M(new THREE.CircleGeometry(.24,24),new THREE.MeshBasicMaterial({color:0x4a1018}),0);mo.position.z=.03;P.mouth.add(mo);const tg=M(new THREE.CircleGeometry(.13,16),new THREE.MeshBasicMaterial({color:0xe2606a}),0);at(tg,0,-.1,.035,P.mouth);
 P.smile=M(new THREE.TorusGeometry(.26,.045,8,20,Math.PI),mat(0x7a2a24),0);P.smile.rotation.z=Math.PI;at(P.smile,0,-.33,.69,h);
 const cm=mat(o.cloth);at(box(1.55,1.5,1.0,cm,.22),0,1.6,0,G);
 P.arm=[-1,1].map(x=>{const a=new THREE.Group();at(a,x*.92,2.15,0,G);at(box(.42,1.25,.46,o.sleeve?mat(o.sleeve):cm,.16),0,-.5,0,a);at(box(.46,.42,.5,o.glove?mat(o.glove):sk,.16),0,-1.25,0,a);return a});
 P.leg=[-1,1].map(x=>{const a=new THREE.Group();at(a,x*.4,1.0,0,G);at(box(.6,.85,.66,o.pants||0x24406e,.14),0,-.38,0,a);at(box(.66,.3,.95,o.shoe||0x3a2018,.1),0,-.85,.12,a);return a});
 P.face=(f)=>{const e=f.eye??1,m=f.mouth??0;P.eyes.forEach((q,i)=>{q.scale.setScalar(.95*(f.big??1));q.p.position.set((f.lx??0)*.11,(f.ly??0)*.11,.09);q.p.scale.set(f.pup??1,f.pup??1,.45);q.l.position.y=.36-.3*(1-e);q.l.visible=e<.97});P.brow.forEach((b,i)=>{b.position.y=(P.by??.52)+(f.br??0)*(P.bk??.16);b.rotation.z=(i?1:-1)*(f.ang??0)});P.mouth.visible=m>.05;P.mouth.scale.set(f.mw??1,m,1);P.smile.visible=m<=.05;P.smile.rotation.z=(f.sad?0:Math.PI);P.smile.position.y=f.sad?-.55:-.33};
 return P}
// Paco: casco amarillo, bigote, chaleco
const paco=person({cloth:0x1f8a94,sleeve:0xf4efe6,pants:0x1c5f78,glove:0xffb52e});S.add(paco.g);paco.by=.47;paco.bk=.03;
{const h=paco.head,Y=mat(0xffc42e,{roughness:.35});const d=M(new THREE.SphereGeometry(.98,28,14,0,6.3,0,1.57),Y);d.scale.set(1,.86,.95);at(d,0,.6,0,h);const br=M(new THREE.CylinderGeometry(1.1,1.14,.12,28),Y);at(br,0,.62,.12,h);br.scale.z=1.05;at(box(.3,.16,1.5,0xffa81e,.07),0,1.36,0,h);at(box(.5,.34,.08,0xffffff,.05),0,.95,.86,h).rotation.x=-.35;
 for(const x of[-1,1]){const m=box(.5,.2,.2,0x4a2c1a,.09);at(m,x*.23,-.27,.76,h);m.rotation.z=x*-.22}
 for(const x of[-1,1])at(box(.22,1.52,1.05,0xffe04a,.05,{emissive:0x8a7000,emissiveIntensity:.5}),x*.42,1.61,0,paco.g);at(box(1.6,.2,1.05,0xffe04a,.05,{emissive:0x8a7000,emissiveIntensity:.5}),0,1.25,0,paco.g);
 const sc=M(new THREE.TorusGeometry(.62,.2,10,20),mat(0xd6313d));sc.rotation.x=Math.PI/2;sc.scale.z=.9;at(sc,0,2.3,0,paco.g)}
// Abuela y conductor
const abu=person({skin:0xf0c09a,cloth:0x8a3f8f,brow:0xd8d8e0,nose:0xe59a80});
{const h=abu.head,G=mat(0xe6e8f2,{roughness:.9});const c=M(new THREE.SphereGeometry(.98,24,16),G);c.scale.set(1,.72,.82);at(c,0,.55,-.2,h);at(M(new THREE.SphereGeometry(.45,18,14),G),0,1.35,-.25,h);for(const x of[-1,1]){at(M(new THREE.SphereGeometry(.36,14,10),G),x*.8,.3,-.05,h);const g=M(new THREE.TorusGeometry(.31,.045,8,26),mat(0xffc94a,{metalness:.5,roughness:.3}),0);at(g,x*.36,.13,.86,h);const ck=M(new THREE.CircleGeometry(.15,16),new THREE.MeshBasicMaterial({color:0xf08a80,transparent:true,opacity:.6}),0);at(ck,x*.56,-.22,.69,h)}
 at(box(1.7,.36,1.15,0xffd9e8,.14),0,2.25,0,abu.g);
 const pot=abu.pot=new THREE.Group();at(pot,0,1.15,1.15,abu.g);at(M(new THREE.CylinderGeometry(.85,.75,.75,26),mat(0xe0453a,{roughness:.3})),0,0,0,pot);at(M(new THREE.CylinderGeometry(.9,.9,.1,26),mat(0xe0453a,{roughness:.3})),0,.4,0,pot);for(const x of[-1,1])at(box(.35,.16,.3,0x2a2030,.06),x*.98,.15,0,pot);for(let i=0;i<14;i++){const a=i*2.4,q=.62*Math.sqrt(i/14);const k=M(new THREE.CapsuleGeometry(.13,.2,4,8),mat(0xd99a3c));at(k,Math.cos(a)*q,.5+(.62-q)*.35,Math.sin(a)*q,pot);k.rotation.set(1.4,a,.4)}
 abu.steam=[0,1,2,3].map(()=>{const s=glow(0xffffff,1,.3);s.material.blending=THREE.NormalBlending;pot.add(s);return s})}
const dri=person({cloth:0x2b4fae,skin:0xd99a6a,brow:0x201820});{const h=dri.head;at(box(1.7,.45,1.5,0x1f3c8c,.16),0,.85,0,h);at(box(1.5,.1,.6,0x14204a,.04),0,.64,.85,h);at(box(.5,.24,.06,0xffc94a,.03),0,.9,.77,h)}
// ---------- autobús (origen: morro, suelo)
const bus=new THREE.Group(),bb=new THREE.Group();S.add(bus);bus.add(bb);const BC=mat(0xf5b32a,{roughness:.35}),CR=mat(0xfff4dc,{roughness:.4}),DK=mat(0x1b2040),LIT=new THREE.MeshBasicMaterial({color:0xffdf9a});
{const L=11,w=3.7;at(box(w,1.45,L,BC,.2),0,1.2,-L/2,bb);at(box(w,.55,L,CR,.24),0,4.35,-L/2,bb);at(box(w+.06,.16,L-.1,mat(0xd6313d),.06),0,1.55,-L/2,bb);at(box(w-.3,.2,L-.5,SNOWM,.1),0,4.68,-L/2,bb);
 for(const x of[-1,1]){at(box(.2,2.6,.24,CR,.06),x*1.74,3,-.16,bb);for(let i=1;i<7;i++)at(box(.16,2.5,.3,CR,.05),x*1.75,3,-i*1.78,bb);
  for(const z of[-2.1,-8.7]){const t=M(new THREE.CylinderGeometry(.68,.68,.5,22),mat(0x14141f));t.rotation.z=Math.PI/2;at(t,x*1.65,.68,z,bb);const c=M(new THREE.CylinderGeometry(.33,.33,.54,8),mat(0xc8ccda,{metalness:.5}));c.rotation.z=Math.PI/2;at(c,x*1.66,.68,z,bb);(bus.wh??=[]).push(c)}
  at(M(new THREE.CylinderGeometry(.36,.36,.12,24),new THREE.MeshBasicMaterial({color:0xfffbe8}),0),x*1.3,1.15,.04,bb).rotation.x=Math.PI/2;const g=glow(0xffeeb8,4.2,.8);at(g,x*1.3,1.15,.25,bb);(bus.hl??=[]).push(g);
  const mr=box(.16,.7,.35,DK,.06);at(mr,x*2.15,3.1,.1,bb)}
 at(M(new THREE.BoxGeometry(w-.3,2.6,.1),mat(0x6a4a34),0),0,2.9,-L+.1,bb);at(M(new THREE.BoxGeometry(w-.3,.08,L-.4),LIT,0),0,4.05,-L/2,bb);at(M(new THREE.BoxGeometry(w-.3,.1,L-.4),mat(0x6a4a34),0),0,1.9,-L/2,bb);
 const sg=M(new THREE.PlaneGeometry(2.9,.62),new THREE.MeshBasicMaterial({map:txt(580,124,(g,w,h)=>{g.fillStyle='#130c18';g.fillRect(0,0,w,h);g.fillStyle='#ffb52e';g.font='900 86px Inter';g.textAlign='center';g.textBaseline='middle';g.fillText('24 · A CASA',w/2,h/2+5)})}),0);at(sg,0,4.36,.02,bb);
 at(box(2.0,.34,.12,DK,.05),0,.95,.02,bb);at(box(3.8,.3,.3,CR,.1),0,.5,.05,bb);
 // corona navideña
 const co=M(new THREE.TorusGeometry(.36,.14,8,18),mat(0x2f9a4c));at(co,0,1.55,.1,bb);const bw=box(.3,.18,.14,0xd6313d,.06);at(bw,0,1.2,.2,bb);
 dri.g.scale.setScalar(.66);at(dri.g,.85,1.55,-1.15,bb);abu.g.scale.setScalar(.66);at(abu.g,-.8,1.6,-1.15,bb);
 const vo=M(new THREE.TorusGeometry(.42,.07,8,22),DK);at(vo,.85,2.55,-.35,bb);vo.rotation.x=-.5;
 // pasajeros
 for(let i=0;i<8;i++){const p=person({cloth:[0x3a8a5a,0xc8483a,0x3a5ab8,0xd8a03a][i%4],skin:[0xe8b080,0xa86a44,0xf0c09a][i%3]});p.g.scale.setScalar(.58);at(p.g,(i%2?1:-1)*(.75),1.6,-3.2-Math.floor(i/2)*1.8,bb);p.face({mouth:1.2,big:1.1,br:1});p.arm.forEach((a,j)=>a.rotation.z=(j?1:-1)*2.7);(bus.pas??=[]).push(p)}
 bus.lamp=new THREE.PointLight(0xffd9a0,9,7,1.3);at(bus.lamp,0,3.7,-.2,bb);
 bus.sp=Array.from({length:26},(_,i)=>{const s=glow(i%3?0xffb03a:0xfff0b0,.5,1);S.add(s);return s})}
// ---------- piezas
const WOOD=()=>{const g=new THREE.Group();for(let i=0;i<4;i++)at(box(1.12,.22,2.5,[0xb9773e,0xc98a4c,0xa9683a,0xc07f45][i],.05),-1.75+i*1.17,0,0,g);for(const z of[-.8,.8])at(box(4.6,.14,.3,0x8a5430,.04),0,-.17,z,g);return g};
const p1=WOOD(),p2=WOOD(),sofa=new THREE.Group(),tree=new THREE.Group();S.add(p1,p2,sofa,tree);
{const c=mat(0x2f9e8f,{roughness:.9}),c2=mat(0x43b9a8,{roughness:.9});at(box(4.4,.55,2.3,c,.2),0,.1,0,sofa);for(const x of[-1,1])at(box(1.75,.36,1.6,c2,.16),x*.9,.48,-.2,sofa);for(const x of[-1,1])at(box(.55,1.0,2.35,c,.22),x*2.1,.5,0,sofa);at(box(4.4,1.5,.55,c,.24),0,.8,.95,sofa);const cu=box(.8,.8,.3,0xffc94a,.14);at(cu,.9,.98,.5,sofa);cu.rotation.set(-.3,0,.3)}
const tl=[];{const g=mat(0x238a4c,{flatShading:true}),g2=mat(0x2fa35c,{flatShading:true});[[1.75,2.0,.9],[1.4,1.8,2.0],[1.0,1.5,3.0]].forEach(([q,h,y],i)=>at(M(new THREE.ConeGeometry(q,h,9),i%2?g2:g),0,y,0,tree));at(M(new THREE.CylinderGeometry(.25,.28,.8,8),mat(0x7a4a2a)),0,-.3,0,tree);const st=M(new THREE.OctahedronGeometry(.42),new THREE.MeshBasicMaterial({color:0xffe066}));at(st,0,3.95,0,tree);at(glow(0xffd860,2.6,.7),0,3.95,0,tree);for(let i=0;i<34;i++){const u=i/34,a=i*2.4,q=1.55*(1-u)+.12,c=bulbC[i%6];const b=M(new THREE.SphereGeometry(.13,10,8),new THREE.MeshBasicMaterial({color:c}));at(b,Math.cos(a)*q,.25+u*3.2,Math.sin(a)*q,tree);const gg=glow(c,.9,.6);gg.position.copy(b.position);tree.add(gg);tl.push([gg,i])}}
// hueco pendiente
const ghost=new THREE.Group();S.add(ghost);{const e=new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(4.6,.25,2.4)),new THREE.LineBasicMaterial({color:0xffe04a}));ghost.add(e);const f=M(new THREE.BoxGeometry(4.6,.2,2.35),new THREE.MeshBasicMaterial({color:0xffd23a,transparent:true,opacity:.4,depthWrite:false}),0);ghost.add(f);ghost.f=f;const q=new THREE.Sprite(new THREE.SpriteMaterial({map:txt(256,256,g=>{g.font='900 230px Inter';g.textAlign='center';g.textBaseline='middle';g.lineWidth=26;g.strokeStyle='#1a1030';g.strokeText('?',128,138);g.fillStyle='#ffe04a';g.fillText('?',128,138)}),depthTest:false}));q.scale.set(2.2,2.2,1);q.position.y=1.7;ghost.add(q);ghost.q=q}
// polvo de nieve en impactos y copos
const puffs=Array.from({length:5*16},()=>{const s=glow(0xffffff,1,0);s.material.blending=THREE.NormalBlending;S.add(s);return s});
const NS=1500,sp=[],sa=new Float32Array(NS*3);for(let i=0;i<NS;i++)sp.push([R(),R(),R(),.6+R()*.8]);const sg=new THREE.BufferGeometry();sg.setAttribute('position',new THREE.BufferAttribute(sa,3));const snow=new THREE.Points(sg,new THREE.PointsMaterial({map:glowT,color:0xffffff,size:.34,transparent:true,opacity:.95,depthWrite:false}));snow.frustumCulled=false;S.add(snow);

// ================= línea de tiempo
const t1=T.e[0]+.55,t2=T.e[0]+1.6,t3=T.f[0]+.78,t4=T.g[0]+.85,LEAP=T.i[1]+.25,LAND=LEAP+.75,CUT=LAND+1.35;
const cuts=[0,T.b[0]-.03,T.c[0]-.05,T.d[0]-.06,T.e[0]-.05,T.f[0]-.05,T.g[0]-.08,T.h[0]-.12,T.h[1]+.02,T.i[0]+.5,LEAP-.1,LAND+.45,CUT,T.j[0]+(T.j[1]-T.j[0])*.30];
window.EV={t1,t2,t3,t4,LEAP,LAND,CUT,cuts};
const shot=t=>{let i=0;while(i<cuts.length-1&&t>=cuts[i+1])i++;return i};
const lay=(g,z,y,t,t0,rx,from)=>{const k=lin(t0-.5,t0,t);g.visible=t>t0-.5;const e=k*k,b=t>t0?Math.exp(-(t-t0)*7)*Math.sin((t-t0)*26)*.22:0;g.position.set(mix(from[0],0,k),mix(from[1],y,e)+Math.sin(k*Math.PI)*2.2*(1-k)+b,mix(from[2],z,k));g.rotation.set(rx+(1-k)*3.2,(1-k)*1.2,b*.3+(1-k)*.8)};
function renderAt(t){
 const s=shot(t),u=t-cuts[s],D=(cuts[s+1]??TOTAL)-cuts[s],k=cl(u/D);
 // --- autobús: posición trucada por plano, siempre avanzando
 const bz=[()=>-31+u*13.6,()=>-40+u*14,()=>-120+u*18,()=>-70+u*16,()=>-58+u*7,()=>-60+u*9,()=>-52+u*9,()=>-40+u*9,()=>-30+u*17,()=>-34+u*9,()=>-21+u*5.2,()=>-10.5+6.9*Math.pow(k,.8),()=>-9,()=>-2.7+.03*u][s]();
 bus.position.set(Math.sin(t*2.6)*.35*(s<11?1:.2),0,bz);bus.rotation.y=Math.sin(t*2.6+1)*.03;const sh=s>=12?0:1;bb.position.y=Math.abs(Math.sin(t*17))*.09*sh;bb.rotation.z=Math.sin(t*9)*.018*sh;bb.rotation.x=Math.sin(t*13)*.008*sh;bus.wh.forEach(w=>w.rotation.x=t*14*sh);
 bus.hl.forEach(g=>g.scale.setScalar(4+.5*Math.sin(t*30)));bus.lamp.intensity=2.2;
 bus.sp.forEach((g,i)=>{const q=((t*2.6+i*.137)%1),sd=i%2?1:-1;g.visible=s!==2&&s<12;g.position.set(bus.position.x+sd*(1.75+q*1.3+(i%5)*.08),.15+Math.sin(q*3)*(.5+(i%4)*.25),bz-2.1-q*4);g.scale.setScalar(.75*(1-q)+.1)});
 dri.face({mouth:1.25+.25*Math.sin(t*22),big:1.18,pup:.7,br:1.2,ang:-.35});dri.arm.forEach((a,j)=>{a.rotation.z=(j?1:-1)*(2.6+.25*Math.sin(t*19+j));a.rotation.x=-.2});dri.head.rotation.z=.12*Math.sin(t*14);
 const lookP=s===2&&u>1.7;abu.face({mouth:0,eye:s===2&&u%2.2>2.05?0:.86,br:.2,lx:lookP?.9:0,ly:lookP?.1:-.1});abu.head.rotation.z=.05*Math.sin(t*3);abu.head.rotation.y=lookP?.28*ss(1.7,2,u):0;abu.arm.forEach((a,j)=>{a.rotation.x=-1.05;a.rotation.z=(j?-1:1)*.1});abu.pot.position.y=1.15+.04*Math.sin(t*17);abu.steam.forEach((q,i)=>{const w=(t*.7+i/4)%1;q.position.set(Math.sin(t*2+i*2)*.25,.7+w*1.7,0);q.scale.setScalar(.5+w*1.1);q.material.opacity=.34*(1-w)*Math.min(1,w*5)});
 bus.pas.forEach((p,i)=>p.g.position.y=1.6+.16*Math.abs(Math.sin(t*8+i)));
 // --- piezas
 lay(p1,10.8,-.16,t,t1,0,[3,6,22]);lay(p2,8.35,-.16,t,t2,0,[-3,6,21]);lay(sofa,5.95,-.1,t,t3,0,[1,9,19]);
 {const kk=lin(t4-.5,t4,t);tree.visible=t>t4-.5;const b=t>t4?Math.exp(-(t-t4)*6)*Math.sin((t-t4)*24)*.25:0;tree.position.set(mix(2,2.0,kk),mix(10,.12,kk*kk)+b,mix(16,3.55,kk));tree.scale.set(.42,1,.8);tree.rotation.set((1-kk)*4,0,Math.PI/2+(1-kk)*2.4);tl.forEach(([g,i])=>g.material.opacity=.35+.5*(Math.sin(t*7+i*2)>0))}
 ghost.visible=t>T.h[0]-.12&&t<LAND-.1&&(s===7||(s===10&&t<LEAP));ghost.position.set(0,-.1,1.2);ghost.f.material.opacity=.32+.25*Math.sin(t*11);ghost.q.position.y=1.7+.15*Math.sin(t*6);
 // --- Paco
 paco.g.visible=true;paco.g.rotation.set(0,Math.PI,0);paco.g.scale.setScalar(.82);paco.arm.forEach(a=>a.rotation.set(0,0,0));paco.leg.forEach(a=>a.rotation.set(0,0,0));paco.head.rotation.set(0,0,0);let pp=[0,0,13.6],f={};const A=paco.arm;
 if(s===0||s===1){f={mouth:.9,big:1.15,br:1};A[0].rotation.z=-2.5+.4*Math.sin(t*16);A[1].rotation.z=2.5+.4*Math.sin(t*16+1);pp[0]=-2.6}
 if(s===3){const q=ss(.35,.6,u);f={mouth:mix(0,1.35,ss(.75,.95,u)),mw:.95,eye:mix(.62,1,q),big:mix(.95,1.32,back(lin(.35,.65,u))),pup:mix(1,.6,q),br:mix(-.1,1.35,q),ang:-.25*q,sad:1,lx:.15*Math.sin(t*20)*q};paco.head.rotation.z=.03*Math.sin(t*34)*q;paco.head.position.y=3+.14*back(lin(.35,.6,u))*q;A[0].rotation.z=-2.35*ss(1,1.25,u);A[1].rotation.z=2.35*ss(1,1.25,u);A.forEach(a=>a.rotation.x=-.5*ss(1,1.25,u))}else paco.head.position.y=3;paco.head.position.z=0;
 const thr=(t0)=>{const a=ss(t0-.75,t0-.5,t)-ss(t0-.35,t0-.1,t);return a};
 if(s>=4&&s<=6){const a=Math.max(thr(t1),thr(t2),thr(t3),thr(t4));A.forEach((q,j)=>{q.rotation.x=-2.9*a-.5;q.rotation.z=(j?1:-1)*.2});paco.g.position.y=0;pp=[0,.25*a,s===4?14.2:s===5?11.6:9.6];f={mouth:.7,mw:1.1,br:-.4,ang:.4};
  if(s===4&&t>t2+.75){const q=ss(t2+.75,t2+1,t);A[0].rotation.set(-.5,0,-1.25*q);A[1].rotation.set(-.5,0,1.25*q);paco.head.rotation.y=.5*Math.sin((t-t2-.75)*7)*q}
  if(s===6)paco.g.rotation.y=Math.PI+.4}
 if(s===7){pp=[-1.2,.25,6.6];f={mouth:.6,big:1.2,br:1};A[0].rotation.z=-2.2;A[1].rotation.z=2.2}
 if(s===8)pp=[0,.1,8];
 if(s===9){pp=[0,.4,3.9];const q=ss(.25,.5,u);f={mouth:0,sad:1,eye:mix(1,.62,q),big:1.05,br:mix(.8,-.5,q),ang:mix(-.2,.42,q),ly:mix(-.9,.1,q)};paco.head.rotation.x=mix(.35,-.02,q)}
 if(s>=10){const a=ss(LEAP,LAND,t),j=Math.sin(lin(LEAP,LAND,t)*Math.PI)*1.6;pp=[0,mix(.35,.02,a)+j+(t>LAND?Math.exp(-(t-LAND)*8)*Math.sin((t-LAND)*30)*.12:0),mix(5.0,3.15,a)];paco.g.rotation.set(-Math.PI/2*ss(LEAP+.05,LAND-.1,t),Math.PI,0,'YXZ');paco.g.rotation.set(Math.PI/2*.97*ss(LEAP+.05,LAND-.12,t),Math.PI,0,'YXZ');
  A.forEach((q,i)=>{q.rotation.x=-Math.PI*.98*ss(LEAP-.1,LEAP+.25,t);q.rotation.z=(i?1:-1)*.12});paco.leg.forEach((q,i)=>q.rotation.x=t<LAND?(i?1:-1)*.6*Math.sin(t*20):0);{const hq=ss(LEAP+.2,LAND,t);paco.head.rotation.x=-1.5*hq;paco.head.position.z=-.5*hq}
  f=s>=11?{mouth:s>=12?.8:.35+.1*Math.sin(t*30),sad:1,mw:1.5,big:mix(1.1,1.38,k),pup:mix(.8,.5,k),br:1.3,ang:-.35,ly:s===12?.15:.35,lx:.1*Math.sin(t*37)}:{mouth:1.4,big:1.25,br:1,ang:.3}}
 paco.g.position.set(...pp);paco.face(f);paco.g.updateMatrixWorld(true);
 // --- impactos
 [[t1,0,.1,10.8],[t2,0,.1,8.35],[t3,0,.1,5.95],[t4,0,.2,3.5],[LAND,0,.1,.6]].forEach(([t0,x,y,z],n)=>{for(let i=0;i<16;i++){const p=puffs[n*16+i],a=i/16*6.283,q=t-t0;p.visible=q>0&&q<.9;if(!p.visible)continue;const d=1.4+3*(1-Math.exp(-q*4));p.position.set(x+Math.cos(a)*d,y+.3+q*.9,z+Math.sin(a)*d*.75);p.scale.setScalar(.8+q*2);p.material.opacity=.55*(1-q/.9)}});
 // --- cámara
 const C=[
 ()=>({p:[mix(2.3,1.9,k),mix(1.9,2.3,k),mix(13.6,12.6,k)],q:[0,1.6,-14],f:44}),
 ()=>({p:[mix(4,3.2,k),mix(7.5,9.5,k),17.4],q:[0,mix(1,-3.5,k),mix(-3,3.5,k)],f:56}),
 ()=>({p:[mix(-.5,-.62,k),3.15,bz+mix(6.2,4.1,ss(.3,2.2,u))],q:[mix(-.1,-.6,ss(.5,2.2,u)),mix(3.0,3.02,k),bz-1],f:48}),
 ()=>({p:[mix(.9,.35,k),mix(2.5,2.7,k),mix(8.9,9.9,ss(.3,.55,u))],q:[0,2.72,13.6],f:42}),
 ()=>({p:[2.4,10.5,23.5-u*.35],q:[0,.6,7.4],f:49}),
 ()=>({p:[-4.8,3.4,mix(-.6,.1,k)],q:[0,1.1,8.2],f:58}),
 ()=>({p:[mix(3.6,3,k),4.6,mix(-3.4,-2.4,k)],q:[0,1.2,6],f:52}),
 ()=>({p:[mix(1.6,.6,k),mix(9.5,7.2,k),mix(9.5,7.4,k)],q:[0,-.4,mix(.2,.9,k)],f:46}),
 ()=>({p:[1.7,.7,bz+7.5],q:[0,2.2,bz],f:58}),
 ()=>({p:[mix(.5,.2,k),2.4,mix(.4,1.0,k)],q:[0,2.75,3.9],f:46}),
 ()=>({p:[mix(5.4,4.6,k),mix(4.4,3.8,k),mix(8.8,7.6,k)],q:[0,mix(2.1,.8,k),mix(3.4,.2,k)],f:54}),
 ()=>({p:[mix(2.1,1.5,k),mix(3.6,3.0,k),mix(7.2,6.4,k)],q:[0,mix(1.6,2.1,k),-2],f:54}),
 ()=>({p:[mix(.85,.65,k),.8,mix(-3.5,-3.1,k)],q:[0,.78,0],f:46}),
 ()=>({p:[2.0-.05*u,3.5-.03*u,7.3-.12*u],q:[0,1.75,-2],f:55})][s]();
 let sk=[.05,.03,.035,.03,.012,.02,.02,.012,.09,.01,.03,.06*k+.03,.02,.006][s];[t1,t2,t3,t4,LAND].forEach(q=>{if(t>q)sk+=.28*Math.exp(-(t-q)*9)});
 cam.position.set(C.p[0]+sk*Math.sin(t*61),C.p[1]+sk*Math.sin(t*73+1),C.p[2]);cam.fov=C.f;cam.updateProjectionMatrix();cam.lookAt(...C.q);cam.rotateZ(sk*.12*Math.sin(t*47));
 const F=s===2||s===8?bz:4;sun.position.set(-14,30,F+(s===3||s===9||s===12?-22:20));sun.target.position.set(0,0,F-2);warm.position.set(-4,6,s===2?bz+7:10);warm.intensity=s===2?14:s===3||s===9?22:45;
 key.position.set(0,2.9,s===3?6:s===9?0:s===10?-1:s>=11?1.5:Math.min(bz+4,9));key.intensity=s===3?6+26*ss(.2,2.2,u):s===9?8+9*k:s===10?26:s===11?14:s===12?16:s===13?12:0;if(s===12)key.position.set(1.2,2.6,-4);
 bulbs.forEach(([g,i])=>g.material.opacity=.4+.4*(Math.sin(t*5+i*1.7)>0));
 const fw=s===2||s===8?14:3;for(let i=0;i<NS;i++){const q=sp[i];sa[i*3]=cam.position.x+((q[0]*44+t*1.2)%44)-22;sa[i*3+1]=cam.position.y+14-((q[1]*28+t*2.6*q[3])%28);sa[i*3+2]=cam.position.z-34+((q[2]*36+t*fw)%36)}sg.attributes.position.needsUpdate=true;
 r.render(S,cam)}
// ================= composición 2D
const out=document.createElement('canvas');out.width=W;out.height=H;const g=out.getContext('2d');const sm=document.createElement('canvas');sm.width=W/6;sm.height=H/6;const gs=sm.getContext('2d');document.body.append(out);
const capt={a:['ESTE AUTOBÚS','NO TIENE *FRENOS*'],b:['Y AL PUENTE','LE FALTA *UN TROZO*'],c:['DENTRO VA','LA *ABUELA CARMEN*','CON LA *CENA*'],d:['PACO TIENE','*10 SEGUNDOS*'],e:['UN *TABLÓN*','*OTRO*','Y NO HAY MÁS'],f:['PUES *EL SOFÁ*'],g:['Y *EL ÁRBOL*'],h:['FALTA *1* PIEZA','*SOLO UNA*'],i:['Y ENTONCES','UNA *LOCURA*'],j:['¿AGUANTARÁ?','*SÍGUEME*','Y MÁNDALE *UN TABLÓN*'],k:['MAÑANA, *EL FINAL*']};
const capAt={c:[0,.22,.6],d:[0,.36],e:[0,.36,.62],h:[0,.66],i:[0,.52],j:[0,.32,.56],a:[0,.42],b:[0,.45]};
function cap(line,y,sz,k){const ws=line.split(' ').reduce((a,w)=>{a.push(w);return a},[]);let on=false;const parts=ws.map(w=>{let st=on;if(w.startsWith('*')){st=on=true;w=w.slice(1)}if(w.endsWith('*')){on=false;w=w.slice(0,-1)}return[w,st]});
 g.save();g.font=`900 ${sz}px Inter`;const sp_=sz*.26,wd=parts.map(p=>g.measureText(p[0]).width);let tot=wd.reduce((a,b)=>a+b,0)+sp_*(wd.length-1);let q=Math.min(1,(W-150)/tot);g.translate(W/2,y);g.scale(q*(.72+.28*back(k)),q*(.72+.28*back(k)));g.textBaseline='middle';g.lineJoin='round';let x=-tot/2;parts.forEach(([w,h],i)=>{g.lineWidth=sz*.26;g.strokeStyle='#120a24';g.strokeText(w,x,0);x+=wd[i]+sp_});x=-tot/2;parts.forEach(([w,h],i)=>{g.fillStyle=h?'#ffd936':'#fff';g.fillText(w,x,0);x+=wd[i]+sp_});g.restore()}
window.frame=(t)=>{t=Math.min(t,TOTAL-.001);const s=shot(t);renderAt(t);g.globalCompositeOperation='source-over';g.globalAlpha=1;g.filter='none';g.drawImage(r.domElement,0,0,W,H);
 // bloom barato
 gs.filter='brightness(.55) contrast(2.6) blur(7px)';gs.drawImage(out,0,0,sm.width,sm.height);g.globalCompositeOperation='lighter';g.globalAlpha=.34;g.imageSmoothingQuality='high';g.drawImage(sm,0,0,W,H);g.globalCompositeOperation='source-over';g.globalAlpha=1;
 const vg=g.createRadialGradient(W/2,H*.46,H*.3,W/2,H*.5,H*.68);vg.addColorStop(0,'rgba(5,4,25,0)');vg.addColorStop(1,'rgba(5,4,25,.6)');g.fillStyle=vg;g.fillRect(0,0,W,H);
 if(s>=12){const u=t-CUT;g.fillStyle=`rgba(8,6,30,${.10*ss(0,.3,u)})`;g.fillRect(0,0,W,H);if(u<.14){g.fillStyle=`rgba(255,250,230,${.9*(1-u/.14)})`;g.fillRect(0,0,W,H)}}
 g.textAlign='left';
 // cronómetro
 const d0=T.d[0]+.5;if(t>d0){const left=Math.max(.1,10*(1-lin(d0,CUT,t)));const urg=left<3;const pu=1+.06*Math.exp(-((left%1)<.5?(1-(left%1)):0)*4);g.save();g.translate(W/2,330);g.scale(pu,pu);g.fillStyle=urg?'#e8202e':'rgba(18,10,36,.88)';g.beginPath();g.roundRect(-150,-66,300,132,34);g.fill();g.lineWidth=7;g.strokeStyle=urg?'#fff':'#ffd936';g.stroke();g.fillStyle='#fff';g.font='900 92px Inter';g.textAlign='center';g.textBaseline='middle';g.fillText(left.toFixed(1).replace('.',','),0,6);g.restore();g.textAlign='left'}
 // subtítulos
 for(const id in T){const[a,b]=T[id];const ks=Object.keys(T),nx=ks[ks.indexOf(id)+1];const end=Math.min(nx?T[nx][0]:TOTAL,b+.35);if((t<a&&id!=='a')||t>=end)continue;const L=capt[id],fr=capAt[id]||[0];let i=0;while(i<L.length-1&&t>=a+(b-a)*fr[i+1])i++;const st=a+(b-a)*fr[i];cap(L[i],id==='e'?1565:1450,id==='j'||id==='k'?118:112,id==='a'&&i===0?1:lin(st-.02,st+.16,t))}
 if(s===13&&t>T.j[0]+(T.j[1]-T.j[0])*.32){const a=T.j[0]+(T.j[1]-T.j[0])*.32,q=back(lin(a,a+.25,t))*(1+.03*Math.sin(t*7));g.save();g.translate(W/2,1590);g.scale(q,q);g.fillStyle='#ff2e55';g.beginPath();g.roundRect(-190,-58,380,116,58);g.fill();g.fillStyle='#fff';g.font='800 58px Inter';g.textAlign='center';g.textBaseline='middle';g.fillText('+ Seguir',0,4);g.restore();g.textAlign='left'}
 g.font='700 32px Inter';g.textAlign='center';g.textBaseline='middle';g.fillStyle='rgba(0,0,0,.45)';g.fillText('@construimosunaciudad',W/2+2,222);g.fillStyle='rgba(255,255,255,.85)';g.fillText('@construimosunaciudad',W/2,220);g.textAlign='left';
};
window.jpg=(t,q=.92)=>{window.frame(t);return out.toDataURL('image/jpeg',q).slice(23)};
await document.fonts.load('900 40px Inter');await document.fonts.ready;window.ready=true;
