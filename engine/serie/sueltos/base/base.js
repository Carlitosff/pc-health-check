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
function mkPaco(){const paco=person({cloth:0x1f8a94,sleeve:0xf4efe6,pants:0x1c5f78,glove:0xffb52e});paco.by=.47;paco.bk=.03;
{const h=paco.head,Y=mat(0xffc42e,{roughness:.35});const d=M(new THREE.SphereGeometry(.98,28,14,0,6.3,0,1.57),Y);d.scale.set(1,.86,.95);at(d,0,.6,0,h);const br=M(new THREE.CylinderGeometry(1.1,1.14,.12,28),Y);at(br,0,.62,.12,h);br.scale.z=1.05;at(box(.3,.16,1.5,0xffa81e,.07),0,1.36,0,h);at(box(.5,.34,.08,0xffffff,.05),0,.95,.86,h).rotation.x=-.35;
 // 1/1/2027: promesa del vídeo del bigote: Paco no se afeita en todo 2027 y le crece un poco cada día (x1 el 1 de enero, x2,1 el 31 de diciembre)
 const BIG=1+1.1*cl((Date.now()-Date.UTC(2027,0,1))/31536e6);for(const x of[-1,1]){const m=box(.5*BIG,.2,.2,0x4a2c1a,.09);at(m,x*.23*BIG,-.27-.05*(BIG-1),.76,h);m.rotation.z=x*-.22*BIG;(paco.big=paco.big||[]).push(m)}
 for(const x of[-1,1])at(box(.22,1.52,1.05,0xffe04a,.05,{emissive:0x8a7000,emissiveIntensity:.5}),x*.42,1.61,0,paco.g);at(box(1.6,.2,1.05,0xffe04a,.05,{emissive:0x8a7000,emissiveIntensity:.5}),0,1.25,0,paco.g);
 const sc=M(new THREE.TorusGeometry(.62,.2,10,20),mat(0xd6313d));sc.rotation.x=Math.PI/2;sc.scale.z=.9;at(sc,0,2.3,0,paco.g)}
 return paco}
// Abuela y conductor
function mkAbu(){const abu=person({skin:0xf0c09a,cloth:0x8a3f8f,brow:0xd8d8e0,nose:0xe59a80});
{const h=abu.head,G=mat(0xe6e8f2,{roughness:.9});const c=M(new THREE.SphereGeometry(.98,24,16),G);c.scale.set(1,.72,.82);at(c,0,.55,-.2,h);at(M(new THREE.SphereGeometry(.45,18,14),G),0,1.35,-.25,h);for(const x of[-1,1]){at(M(new THREE.SphereGeometry(.36,14,10),G),x*.8,.3,-.05,h);const g=M(new THREE.TorusGeometry(.31,.045,8,26),mat(0xffc94a,{metalness:.5,roughness:.3}),0);at(g,x*.36,.13,.86,h);const ck=M(new THREE.CircleGeometry(.15,16),new THREE.MeshBasicMaterial({color:0xf08a80,transparent:true,opacity:.6}),0);at(ck,x*.56,-.22,.69,h)}
 at(box(1.7,.36,1.15,0xffd9e8,.14),0,2.25,0,abu.g);
 const pot=abu.pot=new THREE.Group();at(pot,0,1.15,1.15,abu.g);at(M(new THREE.CylinderGeometry(.85,.75,.75,26),mat(0xe0453a,{roughness:.3})),0,0,0,pot);at(M(new THREE.CylinderGeometry(.9,.9,.1,26),mat(0xe0453a,{roughness:.3})),0,.4,0,pot);for(const x of[-1,1])at(box(.35,.16,.3,0x2a2030,.06),x*.98,.15,0,pot);for(let i=0;i<14;i++){const a=i*2.4,q=.62*Math.sqrt(i/14);const k=M(new THREE.CapsuleGeometry(.13,.2,4,8),mat(0xd99a3c));at(k,Math.cos(a)*q,.5+(.62-q)*.35,Math.sin(a)*q,pot);k.rotation.set(1.4,a,.4)}
 abu.steam=[0,1,2,3].map(()=>{const s=glow(0xffffff,1,.3);s.material.blending=THREE.NormalBlending;pot.add(s);return s})}
 return abu}
function mkDri(){const dri=person({cloth:0x2b4fae,skin:0xd99a6a,brow:0x201820});{const h=dri.head;at(box(1.7,.45,1.5,0x1f3c8c,.16),0,.85,0,h);at(box(1.5,.1,.6,0x14204a,.04),0,.64,.85,h);at(box(.5,.24,.06,0xffc94a,.03),0,.9,.77,h)}
 return dri}
function mkPes(){const pes=person({cloth:0xffc21e,sleeve:0xffc21e,skin:0xe0a27a,brow:0xf0f0f4,pants:0xd99a10,shoe:0x2a3a5a});const hh=pes.head,bd=mat(0xf2f2f6,{roughness:1});at(box(1.5,.75,.4,bd,.18),0,-.72,.55,hh);for(const x of[-1,1])at(box(.32,.8,.5,bd,.14),x*.72,-.4,.45,hh);at(box(.62,.2,.24,bd,.09),0,-.23,.78,hh);pes.smile.visible=false;pes.bigM=1;return pes}
// torso articulado: todo menos las piernas gira por la cadera (y=1)
function hinge(P){const u=P.up=new THREE.Group();u.position.y=1;[...P.g.children].forEach(c=>{if(!P.leg.includes(c)){u.add(c);c.position.y-=1}});P.g.add(u);P.hy=P.head.position.y;return P}
const croq=()=>M(new THREE.CapsuleGeometry(.13,.2,4,8),mat(0xe0a040));
const reset=P=>{P.g.rotation.set(0,0,0);P.up&&P.up.rotation.set(0,0,0);P.arm.forEach(a=>a.rotation.set(0,0,0));P.leg.forEach(a=>a.rotation.set(0,0,0));P.head.rotation.set(0,0,0)};
const steamUp=(P,t)=>P.steam.forEach((q,i)=>{const w=(t*.7+i/4)%1;q.position.set(Math.sin(t*2+i*2)*.25,.7+w*1.7,0);q.scale.setScalar(.5+w*1.1);q.material.opacity=.22*(1-w)*Math.min(1,w*5)});
const shotOf=(cuts,t)=>{let i=0;while(i<cuts.length-1&&t>=cuts[i+1])i++;return i};
