// Mito '¿el azúcar pone a los niños como locos?' (3901, v42 01/12). Fuentes en mito_azucar.py (Wolraich, JAMA 1995; Hoover y Milich 1994).
// Reutilizable: SALÓN NAVIDEÑO (árbol con luces que parpadean, ventana con nieve, mesa de fiesta con tarta y bol de caramelos), MADRE (rig nuevo con
// melena), NIÑO que salta con los brazos arriba y lanza envoltorios de colores, LABORATORIO con dos mesas (azúcar / placebo) y dos niños gemelos.
import {THREE,J,mk,ss,V3,clamp,stage,sun,box,glow,pixTex,rig,nieto,segAt,mouthAt,puffs,feast,sofa} from './bloques.js';
const TL=J.tl;const{r,scene,cam}=stage({bg:0x1a1630,exposure:1.12});const R=mk(3901);
const hemi=new THREE.HemisphereLight(0xfff0dc,0x6a5060,1.0);scene.add(hemi);const S=sun(scene,{pos:[8,22,16],span:24,power:1.8});
const warmL=new THREE.PointLight(0xffb060,30,30,1.6);warmL.position.set(-4,7,6);scene.add(warmL);
function room(G,{floor='#b88452',stripe='#a8743f',wall='#c9b28a',wall2='#bba27a'}={}){
 const wood=pixTex(64,64,(g,w,h)=>{g.fillStyle=floor;g.fillRect(0,0,w,h);g.fillStyle=stripe;for(let y=0;y<h;y+=8)g.fillRect(0,y,w,2)},[14,14]);
 const fl=new THREE.Mesh(new THREE.PlaneGeometry(120,120),new THREE.MeshStandardMaterial({map:wood,roughness:.75}));fl.rotation.x=-Math.PI/2;fl.receiveShadow=true;G.add(fl);
 const wp=pixTex(64,64,(g,w,h)=>{g.fillStyle=wall;g.fillRect(0,0,w,h);g.fillStyle=wall2;for(let x=0;x<w;x+=16)g.fillRect(x,0,6,h)},[12,5]);
 const wl=new THREE.Mesh(new THREE.PlaneGeometry(90,34),new THREE.MeshStandardMaterial({map:wp,roughness:.9}));wl.position.set(0,17,-7);wl.receiveShadow=true;G.add(wl)}
function mom(){const o=rig({skin:0xe8b892,body:0xd8455f,legC:0x3a3f66,shoe:0x2a2230});const h=o.head;const top=box(1.62,.42,1.42,0x6a3a1c,.12);top.position.y=.58;h.add(top);
 const back=box(1.62,1.5,.4,0x6a3a1c,.12);back.position.set(0,-.1,-.6);h.add(back);[-1,1].forEach(s=>{const sd=box(.22,1.3,1.1,0x6a3a1c,.08);sd.position.set(s*.82,-.05,-.1);h.add(sd)});return o}
// ---------- SALÓN NAVIDEÑO (origen)
const HOME=new THREE.Group();scene.add(HOME);room(HOME);
const win=new THREE.Mesh(new THREE.PlaneGeometry(5,4.4),new THREE.MeshBasicMaterial({color:0x1a2a5a,toneMapped:false}));win.position.set(5.5,8.4,-6.95);HOME.add(win);
[[5.5,10.7,5.6,.3],[5.5,6.1,5.6,.3],[2.8,8.4,.3,4.9],[8.2,8.4,.3,4.9],[5.5,8.4,.2,4.4]].forEach(([x,y,w,h])=>{const f=box(w,h,.25,0xf4efe6,.03);f.position.set(x,y,-6.85);HOME.add(f)});
const SNOWW=puffs(scene,40,.12,0xffffff,{opacity:.9});const sw=[...Array(40)].map(()=>[R()*4.6-2.3,R()*4,R()]);
// árbol con luces
const TREE=new THREE.Group();TREE.position.set(-7.5,0,-3.5);HOME.add(TREE);{const tr=box(.6,1,.6,0x5a3a1e,.05);tr.position.y=.5;TREE.add(tr);[[2.4,2,1],[1.9,1.8,2.6],[1.4,1.6,4.0],[.9,1.4,5.2]].forEach(([rr,h,y])=>{const m=new THREE.Mesh(new THREE.ConeGeometry(rr,h,8),new THREE.MeshStandardMaterial({color:0x237a3c,roughness:.7,flatShading:true}));m.position.y=y+h/2-.3;TREE.add(m)})}
const st=new THREE.Mesh(new THREE.OctahedronGeometry(.45,0),new THREE.MeshBasicMaterial({color:0xffe070,toneMapped:false}));st.position.y=6.6;TREE.add(st);TREE.add(Object.assign(glow(0xffd860,3,.8),{}));TREE.children[TREE.children.length-1].position.y=6.6;
const BUL=[];{const q=mk(7);const PAL=[0xff2a3a,0xffc23a,0x2ad8ff,0xff3fb0,0x7dff6a];for(let i=0;i<26;i++){const y=.9+q()*4.8,rr=Math.max(.3,2.3*(1-(y-.7)/5.8))+.05,a=q()*6.283;const m=new THREE.Mesh(new THREE.SphereGeometry(.15,8,6),new THREE.MeshBasicMaterial({color:PAL[i%5],toneMapped:false}));m.position.set(Math.cos(a)*rr,y,Math.sin(a)*rr);TREE.add(m);BUL.push(m)}}
const F=feast(9);F.g.position.set(1.5,0,-3.2);F.g.scale.setScalar(.8);HOME.add(F.g);
// bol de caramelos de colores
const CAND=new THREE.Group();{const bw=new THREE.Mesh(new THREE.CylinderGeometry(1.1,.75,.6,20),new THREE.MeshStandardMaterial({color:0xf4f6ff,roughness:.2}));bw.position.y=.3;CAND.add(bw);const PAL=[0xff2a3a,0xffc23a,0x2ad8ff,0xff3fb0,0x7dff6a];for(let i=0;i<16;i++){const c=box(.34,.22,.22,PAL[i%5],.08);c.position.set(Math.cos(i*1.7)*.55,.68+(i%3)*.13,Math.sin(i*2.3)*.45);c.rotation.y=i;CAND.add(c)}}
CAND.position.set(-1.2,2.75,-2.3);HOME.add(CAND);
const KID=nieto();KID.g.position.set(.2,0,1.2);HOME.add(KID.g);
const MOM=mom();MOM.g.position.set(4.2,0,.6);MOM.g.rotation.y=-.5;HOME.add(MOM.g);
const WRAP=puffs(scene,60,.22,0xffffff,{opacity:1});const wr=[...Array(60)].map(()=>[R()*6.283,R(),R()*1.2,[0xff2a3a,0xffc23a,0x2ad8ff,0xff3fb0,0x7dff6a][(R()*5)|0]]);WRAP.m.material.color.set(0xffffff);wr.forEach((w,i)=>WRAP.m.setColorAt(i,new THREE.Color(w[3])));WRAP.m.instanceColor.needsUpdate=true;
// bloques de juguete en el suelo (niño tranquilo en s3/s4)
const TOY=new THREE.Group();[[0,0,0xff2a3a],[.7,0,0x2ad8ff],[.35,.6,0xffc23a],[-.7,0,0x7dff6a]].forEach(([x,y,c])=>{const b=box(.6,.6,.6,c,.06);b.position.set(x,y+.3,0);TOY.add(b)});TOY.position.set(.8,0,2.6);HOME.add(TOY);
// ---------- LABORATORIO (x=300): dos mesas, dos niños iguales
const LAB=new THREE.Group();LAB.position.set(300,0,0);scene.add(LAB);room(LAB,{floor:'#d8dee8',stripe:'#c8d0dc',wall:'#b8c8dc',wall2:'#a8bad0'});
const labL=new THREE.PointLight(0xffffff,6,40,1.4);labL.position.set(300,10,6);scene.add(labL);
const KIDS=[-2.0,2.0].map((x,i)=>{const tb=box(2.6,1.7,1.8,0xf4f6fa,.06);tb.position.set(x,.85,-1.6);LAB.add(tb);
 const plate=new THREE.Mesh(new THREE.CylinderGeometry(.8,.7,.1,20),new THREE.MeshStandardMaterial({color:0xffffff,roughness:.3}));plate.position.set(x,1.76,-1.6);LAB.add(plate);
 if(i===0){for(let k=0;k<6;k++){const c=box(.36,.36,.36,0xffffff,.03);c.position.set(x-.4+(k%3)*.4,2.0+Math.floor(k/3)*.38,-1.6+(k%2)*.15);LAB.add(c)}}
 else{const pk=box(.9,.08,.6,0x4aa8ff,.03);pk.position.set(x,1.85,-1.6);pk.rotation.y=.3;LAB.add(pk);const pk2=box(.9,.08,.6,0x4aa8ff,.03);pk2.position.set(x+.2,1.94,-1.4);pk2.rotation.y=-.2;LAB.add(pk2)}
 const k=nieto();k.g.position.set(x,0,.6);LAB.add(k.g);return k});
const clip=box(1.2,1.6,.1,0xd8b04a,.03);clip.position.set(0,5.5,-6.8);LAB.add(clip);
window.renderAt=t=>{const s=segAt(TL,t),lt=t-TL[s][0],d=TL[s][1]-TL[s][0],m=mouthAt(t),k=ss(0,d,lt);
 for(let i=0;i<60;i++)WRAP.set(i,0,-99,0,0);
 const home=s!=='s1'&&s!=='s2';
 // nieve por la ventana
 sw.forEach(([x,y0,ph],i)=>{const y=((y0-t*.6*(0.6+ph))%4+4)%4;SNOWW.set(i,5.5+x+Math.sin(t+ph*6)*.15,6.4+y,-6.8,home?1:0)});
 BUL.forEach((b,i)=>{const on=(Math.sin(t*3+i*1.3)>-.2);b.material.color.setHSL(((i%5)/5),1,on?.6:.18)});st.rotation.y=t;
 const crazy=s==='h';
 // niño: en h salta como loco con los brazos arriba; en s3/s4 juega tranquilo sentado con bloques
 if(crazy){const j=Math.abs(Math.sin(t*7));KID.g.position.set(.2+Math.sin(t*2.3)*1.2,j*1.1,1.2);KID.g.rotation.y=Math.sin(t*3)*.7;KID.pose(t,.6,{armsUp:1,walk:t*14});
  const hp=KID.g.position;wr.forEach(([a,ph,sp],i)=>{const u=((t*.9+ph)%1);WRAP.set(i,hp.x+Math.cos(a)*u*3.5*(.6+sp),hp.y+2.6+u*3.2-u*u*4.5,hp.z+Math.sin(a)*u*2.5,(1-u)*1.1,t*3+i)})}
 else{KID.g.position.set(.2,-.62,2.2);KID.g.rotation.y=.25;KID.pose(t,0,{look:.2});KID.legL.rotation.x=KID.legR.rotation.x=-1.4;KID.armR.rotation.x=-.9+Math.sin(t*2)*.15;KID.armL.rotation.x=-.9+Math.sin(t*2+1)*.15}
 TOY.visible=!crazy;
 // madre: en h se lleva las manos a la cabeza; en s3/s4 se acerca y vigila de cerca (cada vez más cerca en s4)
 if(crazy){MOM.g.position.set(4.2,0,.6);MOM.g.rotation.y=-.6;MOM.pose(t,0,{armsUp:.7+.1*Math.sin(t*4)})}
 else{const near=s==='s4'?ss(0,d*.6,lt):s==='cta'?1:0;MOM.g.position.set(3.6-1.6*near,0,1.2+.4*near);MOM.g.rotation.y=-.9;MOM.pose(t,s==='s3'?0:0,{point:s==='s4'?.6*ss(d*.4,d*.6,lt):0,look:-.2});MOM.head.rotation.x=.25;
  MOM.g.rotation.x=.12*near}
 // laboratorio: los dos niños igual de tranquilos (mismo vaivén suave), dibujando
 KIDS.forEach((kk,i)=>{kk.pose(t,0,{look:i?-.15:.15});kk.armR.rotation.x=-1.0+Math.sin(t*3)*.12;kk.g.rotation.y=Math.PI;kk.g.rotation.y=0;kk.g.position.y=Math.abs(Math.sin(t*1.6))*.05});
 let p,q;
 if(s==='h'){p=V3(2.2+Math.sin(t*.8)*.6,4.4,20-k*2.5);q=V3(2.0,2.6,0)}
 else if(s==='s1'){p=V3(300+Math.sin(t*.4)*1.0,4.4,19-k*2);q=V3(300,1.6,-.5)}
 else if(s==='s2'){p=V3(300+Math.sin(t*.5)*.8,3.8,16-k);q=V3(300,1.4,0)}
 else if(s==='s3'){p=V3(4.5-k*1.5,4.6,19-k*2);q=V3(2.0,1.8,1)}
 else if(s==='s4'){p=V3(-2.0+k*1.2,4.8,16-k*1.5);q=V3(2.0,2.0,1.2)}
 else{p=V3(2,4.2,20);q=V3(2,.6,0)}
 WRAP.done();SNOWW.done();cam.position.copy(p);cam.lookAt(q);r.render(scene,cam)};
window.ready=true;
