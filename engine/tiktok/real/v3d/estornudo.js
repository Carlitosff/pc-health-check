// Mito '¿se te para el corazón al estornudar?' (3803, v41 30/11). Fuentes en mito_estornudo.py (Cleveland Clinic, Kenneth Mayuga; Live Science).
// Reutilizable: SALÓN con sofá y ventana, ESTORNUDO (cabeza atrás → golpe adelante, ojos cerrados, chorro de gotas a toda velocidad),
// CORAZÓN DE VÓXELES (de playa.js) que late, se aprieta con la presión del pecho y SIGUE latiendo, y CRONÓMETRO 3D de pausa (3 s).
import {THREE,J,mk,ss,V3,clamp,stage,sun,box,glow,pixTex,capataz,abuela,segAt,mouthAt,puffs,sofa} from './bloques.js';
const TL=J.tl;const{r,scene,cam}=stage({bg:0xf0e2cc,exposure:1.12});const R=mk(3803);
const hemi=new THREE.HemisphereLight(0xfff4e4,0x8a7060,1.05);scene.add(hemi);const S=sun(scene,{pos:[8,22,16],span:22,power:2.0});
const lerp=(a,b,x)=>a+(b-a)*x;
const wood=pixTex(64,64,(g,w,h)=>{g.fillStyle='#b88452';g.fillRect(0,0,w,h);g.fillStyle='#a8743f';for(let y=0;y<h;y+=8)g.fillRect(0,y,w,2)},[14,14]);
const fl=new THREE.Mesh(new THREE.PlaneGeometry(120,120),new THREE.MeshStandardMaterial({map:wood,roughness:.75}));fl.rotation.x=-Math.PI/2;fl.receiveShadow=true;scene.add(fl);
const wp=pixTex(64,64,(g,w,h)=>{g.fillStyle='#cfe0d8';g.fillRect(0,0,w,h);g.fillStyle='#bcd2c8';for(let x=0;x<w;x+=16)g.fillRect(x,0,6,h)},[12,5]);
const wall=new THREE.Mesh(new THREE.PlaneGeometry(60,24),new THREE.MeshStandardMaterial({map:wp,roughness:.9}));wall.position.set(0,12,-6);scene.add(wall);
const win=box(5,4,.2,0x9ad8ff,.05);win.position.set(-6,7,-5.85);scene.add(win);const wf=box(5.4,.3,.3,0xffffff,.02);wf.position.set(-6,5,-5.8);scene.add(wf);
const so=sofa(0x6a4a8a);so.position.set(1.5,0,-3.6);scene.add(so);
const lamp=box(.3,5,.3,0x333344,.03);lamp.position.set(6.5,2.5,-4);scene.add(lamp);const sh=box(1.6,1.2,1.6,0xffe8b0,.1);sh.position.set(6.5,5.4,-4);scene.add(sh);
const hero=capataz();hero.g.position.set(0,0,0);scene.add(hero.g);
const nana=abuela();nana.g.scale.setScalar(.9);nana.g.position.set(3.3,0,-1.2);nana.g.rotation.y=-.5;scene.add(nana.g);
// corazón de vóxeles (mismo implícito que playa.js)
const heart=new THREE.Group();{const m=new THREE.MeshStandardMaterial({color:0xe8233c,roughness:.35,emissive:0x400008});const G=new THREE.BoxGeometry(.28,.28,.28);const P=[];for(let x=-11;x<=11;x++)for(let y=-11;y<=11;y++)for(let z=-5;z<=5;z++){const a=x/8.2,b=(y+1)/8.2,c=z/5.2;const v=Math.pow(a*a+2.25*c*c+b*b-1,3)-a*a*b*b*b-.1*c*c*b*b*b;if(v<0)P.push([x,y,z])}const I=new THREE.InstancedMesh(G,m,P.length);const O=new THREE.Object3D();P.forEach((p,i)=>{O.position.set(p[0]*.28,p[1]*.28,p[2]*.28);O.updateMatrix();I.setMatrixAt(i,O.matrix)});heart.add(I)}
const hg=glow(0xff4060,9,.45);heart.add(hg);scene.add(heart);
// costillas (corte del pecho) alrededor del corazón en el primer plano
const ribs=new THREE.Group();for(let i=0;i<5;i++){const rb=new THREE.Mesh(new THREE.TorusGeometry(4.2-.15*Math.abs(i-2),.18,6,40,Math.PI*1.25),new THREE.MeshStandardMaterial({color:0xf4efe2,roughness:.6}));rb.rotation.z=-Math.PI*.12;rb.position.y=(i-2)*1.1;ribs.add(rb)}scene.add(ribs);
const DROPS=puffs(scene,140,.09,0xd8f2ff,{opacity:.9});const dr=[...Array(140)].map(()=>[R(),R()-.5,R()-.5,.6+R()*.8]);
// cronómetro 3D (pausa de 3 s)
const clockG=new THREE.Group();const face=new THREE.Mesh(new THREE.CylinderGeometry(1.6,1.6,.3,40),new THREE.MeshStandardMaterial({color:0xffffff,roughness:.4}));face.rotation.x=Math.PI/2;clockG.add(face);
const rim=new THREE.Mesh(new THREE.TorusGeometry(1.65,.16,8,40),new THREE.MeshStandardMaterial({color:0xffc23a,metalness:.4,roughness:.3}));clockG.add(rim);
const hand=box(.12,1.3,.06,0xe5343f,.02);hand.geometry.translate(0,.6,0);hand.position.z=.2;clockG.add(hand);for(let i=0;i<12;i++){const tk=box(.08,.3,.05,0x222233,.01);const a=i/12*6.283;tk.position.set(Math.sin(a)*1.3,Math.cos(a)*1.3,.18);tk.rotation.z=-a;clockG.add(tk)}
const btn=box(.5,.4,.4,0xffc23a,.05);btn.position.y=1.95;clockG.add(btn);scene.add(clockG);
// fase del estornudo: 0 normal, sube a 1 (cabeza atrás, 'aaa'), y en tS golpe adelante
const tS=TL.s1[0]+1.1;
const sneeze=t=>{if(t<TL.h[1]){return{back:ss(TL.h[0]+.4,TL.h[1],t),fwd:0}}const u=t-tS;if(u<0)return{back:1,fwd:0};return{back:Math.max(0,1-u*6),fwd:Math.exp(-u*3)*ss(0,.08,u)}};
window.renderAt=t=>{const s=segAt(TL,t),lt=t-TL[s][0],d=TL[s][1]-TL[s][0],m=mouthAt(t),k=ss(0,d,lt);
 for(let i=0;i<140;i++)DROPS.set(i,0,-99,0,0);
 const sn=sneeze(t);const room=(s==='h'||s==='s1'||s==='s4'||s==='cta');
 hero.g.visible=nana.g.visible=room;ribs.visible=!room&&s!=='s3';clockG.visible=s==='s3';
 hero.pose(t,s==='h'?.4*sn.back:m,{look:0,wave:s==='cta'?1:0});
 hero.head.rotation.x=-.5*sn.back+.55*sn.fwd;hero.g.rotation.x=.12*sn.fwd;hero.g.rotation.y=s==='cta'?.25:.55;
 const closed=(s==='h'&&sn.back>.8)||(s==='s1'&&t>tS-.15&&t<tS+.6)||(s==='s4'&&(lt%2.4)>.9&&(lt%2.4)<1.5);
 hero.eyes.forEach(e=>e.scale.y=closed?.08:1);
 if(t>tS-.05&&t<tS+1.6){const u=t-tS;const hp=new THREE.Vector3();hero.head.getWorldPosition(hp);const dir=V3(Math.sin(hero.g.rotation.y),-.1,Math.cos(hero.g.rotation.y));
  dr.forEach(([a,b,c,v],i)=>{const tt=Math.max(0,u-a*.12);if(tt<=0)return;const dist=tt*14*v;DROPS.set(i,hp.x+dir.x*(.8+dist)+b*tt*3,hp.y-.2+c*tt*2-tt*tt*1.5,hp.z+dir.z*(.8+dist)+c*tt*3,Math.max(.01,1-tt*.6))})}
 nana.pose(t,0,{look:.4,wave:s==='s4'?.6:0});
 // corazón: late a ~75 lpm; en s2 la presión lo aprieta un instante y SIGUE latiendo
 heart.visible=!room&&s!=='s3'||s==='h'||s==='s1';let per=.8,beat;const ph=((t/per)%1);beat=1+.14*Math.exp(-ph*9);
 let sq=0;if(s==='s2'){const u=lt-1.4;sq=u>0&&u<1.2?Math.sin(clamp(u/1.2)*Math.PI):0}
 if(s==='h'||s==='s1'){heart.scale.setScalar(.2*beat*(s==='s1'&&t>tS&&t<tS+.5?.8:1));const cp=new THREE.Vector3();hero.g.localToWorld(cp.set(.15,2.25,.75));heart.position.copy(cp);heart.rotation.y=hero.g.rotation.y}
 else{heart.scale.setScalar(.9*beat*(1-.22*sq));heart.position.set(0,6,0);heart.rotation.y=Math.sin(t*.6)*.35;ribs.position.set(0,6,0);ribs.scale.set(1-.08*sq,1-.08*sq,1);ribs.rotation.y=Math.sin(t*.6)*.35}
 hg.material.opacity=.35+.3*(beat-1)/.14;
 if(s==='s3'){const run=clamp((lt-1.2)/3);hand.rotation.z=-run*Math.PI*2*(3/12)*4;clockG.position.set(0,6,0);clockG.rotation.y=Math.sin(t*.7)*.25;heart.visible=true;heart.scale.setScalar(.28*beat);heart.position.set(2.0,7.6,.5)}
 let p,q;
 if(s==='h'){p=V3(5.2-k*.8,4.6,13.5-k*2);q=V3(-.6,3.6,0)}
 else if(s==='s1'){p=V3(7.5,3.8,11);q=V3(.8,3.2,0)}
 else if(s==='s2'){p=V3(Math.sin(t*.3)*1.5,6.6,23-k*2);q=V3(0,6.65,0)}
 else if(s==='s3'){p=V3(.4,6.3,16);q=V3(.9,6.6,0)}
 else if(s==='s4'){p=V3(2.5,3.8,11.5-k);q=V3(0,3.5,0)}
 else{p=V3(4,4.8,17);q=V3(1.6,4.6,0)}
 DROPS.done();cam.position.copy(p);cam.lookAt(q);r.render(scene,cam)};
window.ready=true;
