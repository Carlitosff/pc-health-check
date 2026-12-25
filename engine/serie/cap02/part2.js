// ================= CAP. 2 — montaña de nieve en el puente
const mound=new THREE.Group();B.add(mound);{const sm_=mat(0xf4f8ff,{roughness:1,flatShading:true});[[0,0,0,3.6],[-2.6,-.4,-.6,2.4],[2.7,-.3,-.4,2.6],[-1.2,1.2,1.4,2.6],[1.6,1,1.5,2.5],[0,-.6,-2,2.2]].forEach(([x,y,z,q])=>{const m=M(new THREE.IcosahedronGeometry(q,2),sm_);m.scale.y=.85;at(m,x,y,z,mound)});mound.position.set(0,.2,62)}
const chunks=Array.from({length:46},()=>{const m=M(new THREE.IcosahedronGeometry(.18+R()*.42,0),mat(0xffffff,{flatShading:true}));B.add(m);m.v=[(R()-.5)*13,5+R()*9,-1-R()*9];return m});
const hatA=M(new THREE.SphereGeometry(.95,18,12,0,6.3,0,1.5),SNOWM);hatA.scale.set(1,.5,.8);at(hatA,0,1.05,-.05,abu.head);const hatD=M(new THREE.SphereGeometry(1,18,12,0,6.3,0,1.5),SNOWM);hatD.scale.set(1,.6,.85);at(hatD,0,1.05,0,dri.head);
const croq=()=>M(new THREE.CapsuleGeometry(.13,.2,4,8),mat(0xe0a040));const jumpC=croq();abu.pot.add(jumpC);
// ================= CIUDAD (grupo C2): plaza en z<0, calle z 0..236, rampa y mar
const RW=9.8;
at(M(new THREE.BoxGeometry(16.4,.6,290),mat(0x4b5383)),0,-.3,91,C2);
for(const x of[-1,1]){at(box(3.4,.5,232,mat(0xdfe8ff,{roughness:.95}),.1),x*9.7,.05,120,C2);at(box(1.6,.2,232,SNOWM,.09),x*7.5,.02,120,C2)}
for(let z=6;z<232;z+=6)at(M(new THREE.BoxGeometry(.28,.03,2.8),new THREE.MeshBasicMaterial({color:0xffd96b}),0),0,.02,z,C2);
for(let i=0;i<120;i++){const q=.3+R()*.8,m=M(new THREE.CylinderGeometry(q,q*1.1,.06,7),SNOWM,0);at(m,(R()-.5)*13,.02,-20+R()*250,C2)}
at(M(new THREE.CylinderGeometry(30,30,.5,40),mat(0x8088b8)),0,-.29,-20,C2);
const WCOL=[0xe0725a,0xe9a94a,0x4f9fb0,0xc95a7a,0x6f8fd0,0x7fb070,0xd98a5a,0xa070c0];
const fac=(col,seed)=>{const paint=em=>txt(256,384,g=>{g.fillStyle=em?'#000':'#'+new THREE.Color(col).getHexString();g.fillRect(0,0,256,384);let k=seed;for(let y=0;y<4;y++)for(let x=0;x<3;x++){k=(k*37+11)%101;const on=k>38;const X=26+x*76,Y=22+y*92;if(!em){g.fillStyle='#fff6e4';g.fillRect(X-7,Y-7,66,74)}g.fillStyle=on?'#ffce74':(em?'#0a0e20':'#26305e');g.fillRect(X,Y,52,60);g.fillStyle=em?'#000':'#fff6e4';g.fillRect(X+24,Y,4,60);g.fillRect(X,Y+28,52,4)}});return new THREE.MeshStandardMaterial({map:paint(0),emissiveMap:paint(1),emissive:0xffffff,emissiveIntensity:.75,roughness:.85})};
const FM=WCOL.map((c,i)=>fac(c,i*13+5)),props=[];const AWN=[0xd6313d,0x2f9a6c,0xffb52e,0x2b6fc0];
const HX=new THREE.Group();C2.add(HX);const HL=new THREE.Group();C2.add(HL);
let hi=0;for(const x of[-1,1])for(let z=9;z<230;z+=11.2){hi++;const h=13+((hi*7)%5)*2.2,c=hi%8;at(M(new THREE.BoxGeometry(10,h,10.4),FM[c]),x*16.6,h/2+2.6,z,(x>0?HX:HL));at(M(new THREE.BoxGeometry(10,2.7,10.4),mat(0x5a4038)),x*16.6,1.3,z,(x>0?HX:HL));
 const rf=M(new THREE.ConeGeometry(8.4,5+(hi%3)*1.5,4),SNOWM);rf.rotation.y=Math.PI/4;at(rf,x*16.6,h+2.6+2.5,z,(x>0?HX:HL));
 at(box(.12,1.9,7.4,new THREE.MeshBasicMaterial({color:0xffc676}),.05),x*11.58,1.35,z,(x>0?HX:HL));const aw=box(1.7,.22,8.4,AWN[hi%4],.08);at(aw,x*10.9,2.75,z,(x>0?HX:HL));aw.rotation.z=x*.28;at(box(1.2,.16,8.4,SNOWM,.07),x*11.05,2.96,z,(x>0?HX:HL)).rotation.z=x*.28;
 for(let k=0;k<9;k++){const cc=bulbC[(k+hi)%6];at(M(new THREE.SphereGeometry(.15,8,6),new THREE.MeshBasicMaterial({color:cc}),0),x*11.45,4.6-.6*Math.sin(k/8*Math.PI),z-5+k*1.25,(x>0?HX:HL))}
 if(hi%2){const lp=new THREE.Group();at(lp,x*8.7,0,z+5.6,(x>0?HX:HL));at(M(new THREE.CylinderGeometry(.09,.13,5.4,7),mat(0x222a4a)),0,2.7,0,lp);at(box(.6,.7,.6,new THREE.MeshBasicMaterial({color:0xffe6ae}),.12),0,5.6,0,lp);at(glow(0xffc470,5,.5),0,5.6,0,lp);props.push(lp)}
 else{const ca=new THREE.Group();at(ca,x*6.1,0,z+3,(x>0?HX:HL));at(box(2.1,.95,4.3,AWN[(hi>>1)%4],.3),0,.85,0,ca);at(box(1.8,.85,2.3,0x1d2547,.28),0,1.6,-.1,ca);at(box(1.75,.3,2.2,SNOWM,.13),0,2.1,-.1,ca);for(const a of[-1,1])for(const b of[-1,1]){const w=M(new THREE.CylinderGeometry(.4,.4,.3,14),mat(0x14141f));w.rotation.z=Math.PI/2;at(w,a*.95,.4,b*1.35,ca)}props.push(ca)}}
// ayuntamiento, abeto y fondo
{const T_=fac(0xe8d2a8,29);at(M(new THREE.BoxGeometry(30,13,8),T_),0,6.5,-46,C2);at(box(31,1,9,SNOWM,.3),0,13.2,-46,C2);at(M(new THREE.BoxGeometry(7,24,7),mat(0xe8d2a8)),0,12,-45,C2);const rf=M(new THREE.ConeGeometry(6,8,4),mat(0xb03a48));rf.rotation.y=Math.PI/4;at(rf,0,28,-45,C2);const ck=M(new THREE.CircleGeometry(2.5,32),new THREE.MeshBasicMaterial({map:txt(256,256,g=>{g.fillStyle='#fff4d8';g.fillRect(0,0,256,256);g.strokeStyle='#2a2040';g.lineWidth=14;g.beginPath();g.arc(128,128,118,0,7);g.moveTo(128,128);g.lineTo(128,44);g.moveTo(128,128);g.lineTo(180,150);g.stroke()})}),0);at(ck,0,20,-41.4,C2)
 for(let i=0;i<34;i++){const h=16+R()*34,w=9+R()*8;at(M(new THREE.BoxGeometry(w,h,w),WT[i%3],0),(i%2?1:-1)*(22+R()*75),h/2-1,-70-R()*40,C2)}for(let i=0;i<36;i++){const h=14+R()*22,w=9+R()*6;at(M(new THREE.BoxGeometry(w,h,w),WT[i%3],0),(i%2?1:-1)*(31+R()*26),h/2-1,-30+i*7,C2)}}
const abeto=new THREE.Group();at(abeto,10.5,0,-20,C2);{const g=mat(0x238a4c,{flatShading:true}),g2=mat(0x2fa35c,{flatShading:true});[[4.2,5,3],[3.3,4.5,6],[2.3,4,9]].forEach(([q,h,y],i)=>at(M(new THREE.ConeGeometry(q,h,10),i%2?g2:g),0,y,0,abeto));at(M(new THREE.CylinderGeometry(.5,.6,1.4,8),mat(0x7a4a2a)),0,.4,0,abeto);at(M(new THREE.OctahedronGeometry(.9),new THREE.MeshBasicMaterial({color:0xffe066})),0,11.6,0,abeto);for(let i=0;i<46;i++){const u=i/46,a=i*2.4,q=3.7*(1-u)+.3;at(M(new THREE.SphereGeometry(.24,8,6),new THREE.MeshBasicMaterial({color:bulbC[i%6]}),0),Math.cos(a)*q,1.8+u*8.6,Math.sin(a)*q,abeto)}}
// mesa de la cena
const mesa=new THREE.Group();at(mesa,-8.2,0,-6,C2);mesa.p=[];{at(box(2.7,.18,11.4,0xfff6ee,.08),0,1.75,0,mesa);at(box(2.72,.75,11.2,0xd6313d,.08),0,1.35,0,mesa);
 for(let i=0;i<6;i++){at(M(new THREE.CylinderGeometry(.42,.34,.09,18),mat(0xffffff)),(i%2?.75:-.75),1.89,-4.4+i*1.75,mesa);const c=croq();at(c,(i%2?.75:-.75),2.02,-4.4+i*1.75,mesa);c.rotation.z=1.5}
 for(let i=0;i<4;i++){at(M(new THREE.CylinderGeometry(.08,.08,.7,8),mat(0xfff0d0)),0,2.2,-4.2+i*2.8,mesa);at(glow(0xffc060,1.0,.5),0,2.75,-4.2+i*2.8,mesa);const pv=M(new THREE.SphereGeometry(.42,14,10),mat(0xb0662e,{roughness:.4}));pv.scale.set(1,.75,1.35);at(pv,0,2.1,-2.8+i*2.8,mesa)}
 for(let i=0;i<8;i++){const p=person({cloth:[0x3a8a5a,0xc8483a,0x3a5ab8,0xd8a03a][i%4],skin:[0xe8b080,0xa86a44,0xf0c09a][i%3]});const sd=i%2?1:-1;p.g.scale.setScalar(.72);at(p.g,sd*2.25,.35,-4.2+Math.floor(i/2)*2.7,mesa);p.g.rotation.y=-sd*Math.PI/2+sd*.55;p.leg.forEach(a=>a.rotation.x=-1.4);const h=M(new THREE.ConeGeometry(.62,1.15,14),mat([0xd6313d,0x2f9a6c,0xffb52e][i%3]));at(h,0,1.25,0,p.head);at(M(new THREE.SphereGeometry(.17,8,8),SNOWM),0,1.85,0,p.head);mesa.p.push(p)}}
const abT=mkAbu(),drT=mkDri();mesa.add(abT.g,drT.g);abT.g.position.set(-1.0,.75,-7.1);drT.g.position.set(1.25,.6,-7.2);abT.g.scale.setScalar(.8);drT.g.scale.setScalar(.78);
// ---------- noria
const WG=new THREE.Group(),WR=new THREE.Group();C2.add(WG);WG.add(WR);const cabs=[],rb=[],slats=[];
{const wh=mat(0xfff2e0,{roughness:.4}),rd=mat(0xe03a48,{roughness:.4}),yl=mat(0xffbe34,{roughness:.4});
 for(const x of[-2.4,2.4]){const a=M(new THREE.TorusGeometry(RW-.25,.27,10,72),rd);a.rotation.y=Math.PI/2;at(a,x,0,0,WR);const b=M(new THREE.TorusGeometry(5.2,.13,8,56),yl);b.rotation.y=Math.PI/2;at(b,x,0,0,WR);if(x>0)WR.rf=b;
  for(let i=0;i<12;i++){const an=i/12*6.283;const sp_=M(new THREE.CylinderGeometry(.1,.1,RW-.3,7),i%2?wh:yl);sp_.position.set(x,Math.cos(an)*RW/2,Math.sin(an)*RW/2);sp_.rotation.x=an;WR.add(sp_);if(x>0)(WR.sp??=[]).push(sp_)}
  for(let i=0;i<36;i++){const an=i/36*6.283,c=bulbC[i%6];at(M(new THREE.SphereGeometry(.23,10,8),new THREE.MeshBasicMaterial({color:c}),0),x*1.13,Math.cos(an)*(RW-.25),Math.sin(an)*(RW-.25),WR);const g=glow(c,1.7,.6);at(g,x*1.16,Math.cos(an)*(RW-.25),Math.sin(an)*(RW-.25),WR);rb.push([g,i])}}
 for(let i=0;i<40;i++){const an=i/40*6.283,b=box(4.7,.16,.62,[0xc98a4c,0xb9773e][i%2],.05);b.position.set(0,Math.cos(an)*(RW-.15),Math.sin(an)*(RW-.15));b.rotation.x=an;WR.add(b);slats.push(b)}
 const ax=M(new THREE.CylinderGeometry(.6,.6,6.2,20),yl);ax.rotation.z=Math.PI/2;WR.add(ax);for(const x of[-1,1]){const st=M(new THREE.CylinderGeometry(1.25,1.25,.4,20),rd);st.rotation.z=Math.PI/2;at(st,x*2.55,0,0,WR)}
 const cc=[0x2fa9c0,0xffbe34,0x57b86a,0xe06a9a,0x7a7ae0,0xff8a3a];
 for(let i=0;i<6;i++){const c=new THREE.Group();WG.add(c);const m=mat(cc[i],{roughness:.4});at(box(2.7,.85,2.9,m,.2),0,-1.45,0,c);at(box(2.9,.3,3.1,m,.14),0,.62,0,c);at(box(2.7,.16,2.9,SNOWM,.07),0,.82,0,c);for(const x of[-1,1])for(const z of[-1,1])at(box(.13,1.7,.13,wh,.05),x*1.25,-.25,z*1.32,c);cabs.push(c)}}
const abC=mkAbu(),drC=mkDri();cabs[0].add(abC.g,drC.g);abC.g.scale.setScalar(.52);drC.g.scale.setScalar(.52);abC.g.position.set(.1,-1.75,.68);drC.g.position.set(0,-1.75,-.7);abC.g.rotation.y=drC.g.rotation.y=Math.PI/2;abC.pot.scale.setScalar(.8);
const exC=[2,3,5].map((k,i)=>{const p=person({cloth:[0x3a8a5a,0xc8483a,0x3a5ab8][i],skin:[0xa86a44,0xe8b080,0xf0c09a][i]});p.g.scale.setScalar(.52);cabs[k].add(p.g);p.g.position.set(0,-1.75,0);p.g.rotation.y=Math.PI/2;return p});
const cabL=new THREE.PointLight(0xffe0b0,0,9,1.4);cabs[0].add(cabL);cabL.position.set(3.2,.6,.4);
// tenedor con la croqueta
const fork=new THREE.Group();C2.add(fork);{at(M(new THREE.CylinderGeometry(.05,.05,1.5,6),mat(0xd8dcec,{metalness:.6,roughness:.3})),0,.95,0,fork);const c=croq();c.scale.setScalar(1.9);c.rotation.z=1.2;fork.add(c);fork.c=c;at(glow(0xffd070,2.2,.35),0,0,0,fork)}
const croP=croq();croP.scale.setScalar(2.3);croP.rotation.z=1.2;
// soporte
const legs=[-1,1].map(x=>{const g=new THREE.Group();at(g,x*3.6,0,-12,C2);for(const s of[-1,1]){const l=box(.5,12.4,.5,0x2b6fc0,.1);at(l,0,5.7,s*2.3,g);l.rotation.x=-s*.39}at(box(.5,.4,6.5,0x2b6fc0,.1),0,3.2,0,g);at(box(.95,1.0,1.1,0xffbe34,.15),0,11.1,0,g);return g});
// Paco, tornillo, llave, valla
const paco=mkPaco();C2.add(paco.g);paco.arm[1].add(croP);croP.position.set(0,-1.75,.1);
const screw=new THREE.Group();{const m=mat(0xe4e8f6,{metalness:.55,roughness:.25}),h=M(new THREE.CylinderGeometry(.42,.42,.26,6),m);at(h,0,.62,0,screw);at(M(new THREE.CylinderGeometry(.19,.19,1.1,14),m),0,0,0,screw);for(let i=0;i<6;i++){const t=M(new THREE.TorusGeometry(.2,.045,6,18),m);t.rotation.x=Math.PI/2+.12;at(t,0,.35-i*.16,0,screw)}at(glow(0xfff0b0,2.6,.35),0,.2,-.2,screw)}C2.add(screw);
const wrench=new THREE.Group();{const m=mat(0xaab2cc,{metalness:.5,roughness:.35});at(box(.22,1.5,.14,m,.06),0,0,0,wrench);const t=M(new THREE.TorusGeometry(.26,.1,8,16,4.6),m);t.rotation.z=2.4;at(t,0,.95,0,wrench)}C2.add(wrench);
const stripe=txt(256,64,g=>{g.fillStyle='#fff';g.fillRect(0,0,256,64);g.fillStyle='#e02a38';for(let i=-1;i<5;i++){g.beginPath();g.moveTo(i*64,64);g.lineTo(i*64+32,64);g.lineTo(i*64+64,0);g.lineTo(i*64+32,0);g.fill()}});
const ZF=74,bits=Array.from({length:30},(_,i)=>{const col=i%5,row=Math.floor(i/5)%3,post=i>=15;const m=post?box(.3,.55,.3,0xffb52e,.06):M(new THREE.BoxGeometry(1.24,.62,.16),new THREE.MeshStandardMaterial({map:stripe,emissive:0xffffff,emissiveMap:stripe,emissiveIntensity:.25}));C2.add(m);m.h=post?[(i%3-1)*2.9,.3+((i-15)/3|0)*.55,ZF+.12]:[-2.48+col*1.24,.75+row*.85,ZF];m.v=[(R()-.5)*17,6+R()*11,4+R()*15];m.w=[R()*14-7,R()*14-7,R()*14-7];return m});
// rampa, mar, barco y pescador
{const s=new THREE.Shape();s.moveTo(0,0);s.quadraticCurveTo(9,.3,13,5.2);s.lineTo(13,0);const g=new THREE.ExtrudeGeometry(s,{depth:8,bevelEnabled:false});const m=M(g,mat(0xdfe8ff,{roughness:.9}));m.rotation.y=-Math.PI/2;at(m,4,0,224,C2);for(const x of[-1,1])for(let i=0;i<5;i++)at(M(new THREE.SphereGeometry(.3,8,8),new THREE.MeshBasicMaterial({color:i%2?0xff4d5e:0xffe066}),0),x*4.1,.6+i*i*.27,226+i*2.6,C2)}
const mar=M(new THREE.PlaneGeometry(700,500,60,60),mat(0x1b3a86,{roughness:.28,metalness:.35,flatShading:true}),0);mar.rotation.x=-Math.PI/2;at(mar,0,-3,486,C2);mar.receiveShadow=true;const mp=mar.geometry.attributes.position,m0=mp.array.slice();
for(let i=0;i<40;i++){const q=1+R()*3,m=M(new THREE.CylinderGeometry(q,q*1.05,.6,6),mat(0xdfeaff),0);at(m,(R()<.5?-1:1)*(12+R()*60),-2.6,250+R()*130,C2);m.rotation.y=R()*3}
const barco=new THREE.Group();C2.add(barco);const pes=person({cloth:0xffc21e,sleeve:0xffc21e,skin:0xe0a27a,brow:0xf0f0f4,pants:0xd99a10,shoe:0x2a3a5a});
{const sh=new THREE.Shape();sh.moveTo(-2.6,-6);sh.lineTo(2.6,-6);sh.lineTo(2.8,2);sh.quadraticCurveTo(2.2,6,0,8);sh.quadraticCurveTo(-2.2,6,-2.8,2);sh.closePath();const h=M(new THREE.ExtrudeGeometry(sh,{depth:2,bevelEnabled:true,bevelSize:.25,bevelThickness:.2,bevelSegments:2}),mat(0xd6413d,{roughness:.5}));h.rotation.x=Math.PI/2;at(h,0,1.0,0,barco);const dk=M(new THREE.ShapeGeometry(sh),mat(0xc98a4c),1);dk.rotation.x=Math.PI/2;dk.material.side=THREE.DoubleSide;at(dk,0,1.24,0,barco);at(box(3.2,2.6,2.6,0xfff4e0,.2),0,2.5,-4,barco);at(box(3.6,.35,3.0,0x2b6fc0,.12),0,3.95,-4,barco);at(box(1.6,1,.1,new THREE.MeshBasicMaterial({color:0xffd27a}),.04),0,2.8,-2.68,barco);
 barco.add(pes.g);pes.g.scale.setScalar(.82);pes.g.position.set(0,2.05,1.2);const Y=mat(0xffc21e,{roughness:.4});const hh=pes.head;const d=M(new THREE.SphereGeometry(.95,24,12,0,6.3,0,1.5),Y);d.scale.y=.8;at(d,0,.58,0,hh);const br=M(new THREE.CylinderGeometry(1.25,1.38,.12,26),Y);at(br,0,.62,-.08,hh);const bd=mat(0xf2f2f6,{roughness:1});at(box(1.5,.75,.4,bd,.18),0,-.72,.55,hh);for(const x of[-1,1])at(box(.32,.8,.5,bd,.14),x*.72,-.4,.45,hh);at(box(.62,.2,.24,bd,.09),0,-.23,.78,hh);
 const ro=new THREE.Group();pes.arm[1].add(ro);ro.position.set(0,-1.3,.2);const c=M(new THREE.CylinderGeometry(.04,.07,5,6),mat(0x8a5430));at(c,0,0,2.3,ro);c.rotation.x=Math.PI/2;ro.rotation.set(.5,1.25,0)}
// marcas de velocidad
const spd=Array.from({length:22},()=>{const m=M(new THREE.BoxGeometry(.05,.05,3.4),new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.35}),0);C2.add(m);m.q=[R(),R(),R()];return m});
const fl=[];// brillo del impacto

// ================= línea de tiempo
const HIT=T.b[1]+.12,SNOW=T.d[0]+1.0,CROQ=T.e[0]+.15,DROP=T.i[0]-.25,FENCE=T.j[1]+.12,JUMP=T.k[0]+.55,STOP=T.l[0]+.1,OFFER=T.l[0]+1.15,GO=T.l[1]+.05,FLY=T.m[0]+.95;
const cuts=[0,T.b[0]-.03,T.b[0]+.72,HIT,T.c[0]+.35,T.d[0]-.12,T.e[0]-.22,T.f[0]-.06,T.g[0]-.05,T.h[0]-.06,DROP-.22,T.i[0]+.95,T.j[0]-.06,T.k[0]-.06,T.k[0]+1.12,T.l[0]-.12,OFFER-.05,GO,T.m[0]-.08,T.n[0]-.3,T.o[0]-.06];
window.EV={HIT,SNOW,CROQ,DROP,FENCE,JUMP,STOP,OFFER,GO,FLY,CUT:T.o[0]-.06,cuts};
const shot=t=>{let i=0;while(i<cuts.length-1&&t>=cuts[i+1])i++;return i};
const run=(P,t,f=16,a=1)=>{P.leg.forEach((q,i)=>q.rotation.x=(i?1:-1)*a*Math.sin(t*f));P.arm.forEach((q,i)=>q.rotation.x=(i?-1:1)*a*1.1*Math.sin(t*f)-.3)};
// distancia al mar que enseña el rótulo
const zw=t=>{const s=shot(t),u=t-cuts[s];
 if(t<DROP+.25)return -12;if(s===10)return -12+11*Math.pow(t-DROP-.25,1.7);if(s===11)return 14+u*15;if(s===12)return ZF-RW*.55-(FENCE-t)*17;if(s===13)return 96+u*13;if(s===14)return 118+u*11*(1-.35*ss(0,1.3,u));
 if(s===15)return 150-1.1*Math.pow(1-lin(0,.55,u),2);if(s===16)return 150;if(s===17)return 151+u*13+9*u*u;if(s===18)return 178+54*Math.pow(u,1.4);return 262};
function renderAt(t){
 const s=shot(t),u=t-cuts[s],D=(cuts[s+1]??TOTAL)-cuts[s],k=cl(u/D),br=s<7;B.visible=br;C2.visible=!br;let C,sk=.02,F=4,foc=[0,0,0];
 if(br){
  // ===== PUENTE
  const vb=SNOW-(cuts[5]);
  const bz=[()=>-4.5+.95*u,()=>-9+u*3,()=>-9.5+8.2*Math.pow(k,1.6),()=>-.5+17*u,()=>30+u*20,()=>t<SNOW?58-(SNOW-t)*24:58+1.2*(1-Math.exp(-(t-SNOW)*9)),()=>59.2][s]();
  const mv=t<SNOW;bus.position.set(mv?Math.sin(t*2.6)*.2:0,s===3?.18*Math.abs(Math.sin(t*15)):0,bz);bus.rotation.y=mv?Math.sin(t*2.6+1)*.02:0;const sh=mv?1:0;bb.position.y=Math.abs(Math.sin(t*17))*.1*sh;bb.rotation.z=Math.sin(t*9)*.018*sh;bb.rotation.x=(mv?Math.sin(t*13)*.008:.10*Math.exp(-(t-SNOW)*4)*Math.cos((t-SNOW)*14));bus.wh.forEach(w=>w.rotation.x=t*14*sh);
  bus.hl.forEach(g=>{g.scale.setScalar(4+.5*Math.sin(t*30));g.visible=s<5});bus.lamp.intensity=2.2;
  bus.sp.forEach((g,i)=>{const q=((t*2.6+i*.137)%1),sd=i%2?1:-1;g.visible=mv&&s!==1;g.position.set(bus.position.x+sd*(1.75+q*1.3+(i%5)*.08),.15+Math.sin(q*3)*(.5+(i%4)*.25),bz-2.1-q*4);g.scale.setScalar(.75*(1-q)+.1)});
  const af=!mv;hatA.visible=hatD.visible=af;
  dri.face(af?{mouth:.5,mw:1.3,big:1.2,pup:.55,br:1.1,ang:-.3,eye:(t-SNOW)%1.1>1?0:1}:{mouth:1.25+.25*Math.sin(t*22),big:1.18,pup:.7,br:1.2,ang:-.35});dri.arm.forEach((a,j)=>{a.rotation.z=(j?1:-1)*(2.6+(af?0:.25)*Math.sin(t*19+j));a.rotation.x=-.2});dri.head.rotation.z=af?.03*Math.sin(t*40):.12*Math.sin(t*14);
  abu.face({mouth:0,eye:s===6&&u>.95&&u<1.08?0:.88,br:.2,lx:0,ly:s===6?(u<.9?.7*Math.sin(Math.PI*cl(u/.8)):-.2):-.1});abu.head.rotation.z=.05*Math.sin(t*3);abu.head.rotation.x=s===6?-.12*Math.sin(Math.PI*cl(u/.8)):0;abu.arm.forEach((a,j)=>{a.rotation.x=-1.05;a.rotation.z=(j?-1:1)*.1});abu.pot.position.y=1.15+.04*Math.sin(t*17)*sh;abu.steam.forEach((q,i)=>{const w=(t*.7+i/4)%1;q.position.set(Math.sin(t*2+i*2)*.25,.7+w*1.7,0);q.scale.setScalar(.5+w*1.1);q.material.opacity=.3*(1-w)*Math.min(1,w*5)});
  {const q=lin(CROQ,CROQ+.75,t);jumpC.visible=s===6;jumpC.position.set(.1,.75+11*q*(1-q),.75);jumpC.rotation.set(q*12,0,1.4);jumpC.scale.setScalar(1.35)}
  bus.pas.forEach((p,i)=>p.g.position.y=1.6+.16*Math.abs(Math.sin(t*8+i))*sh);
  const jol=s===3?.16*Math.abs(Math.sin(t*22)):s===4?.05*Math.exp(-u*4)*Math.sin(t*30):0;
  p1.position.set(0,-.16+jol,10.8);p2.position.set(0,-.16+jol*.7,8.35);sofa.position.set(0,-.1+jol*1.3,5.95);p1.rotation.x=jol*.3;tree.position.set(2,.12+jol,3.55);tree.scale.set(.42,1,.8);tree.rotation.set(0,0,Math.PI/2);tl.forEach(([g,i])=>g.material.opacity=.35+.5*(Math.sin(t*7+i*2)>0));
  mound.scale.setScalar(t<SNOW?1:1-.18*ss(0,.2,t-SNOW));chunks.forEach((m,i)=>{const q=t-SNOW;m.visible=q>0&&q<1.7;if(m.visible){m.position.set(m.v[0]*q*.8,2.5+m.v[1]*q-13*q*q,59.5+m.v[2]*q*.6+((i%3)-1)*2);m.rotation.set(q*6+i,q*4,0);m.position.y=Math.max(.1,m.position.y)}});
  // Paco tumbado: se hunde al llegar el peso y vuelve
  const pb=pB,sag=s<3?0:s===3?1:1-back(lin(.25,.6,u));pb.g.visible=s<5;pb.g.scale.set(.82,.82,.82*(1-.12*sag));pb.g.rotation.set(Math.PI/2*.97,Math.PI,0,'YXZ');pb.g.position.set(0,.02-.8*sag+(s===3?.05*Math.sin(t*50):0),3.15);pb.arm.forEach((q,i)=>{q.rotation.x=-Math.PI*.98;q.rotation.z=(i?1:-1)*.12});pb.leg.forEach(q=>q.rotation.x=0);pb.head.rotation.set(-1.5,0,0);pb.head.position.set(0,3,-.5);
  let f={mouth:.75,sad:1,mw:1.4,big:1.3,pup:.55,br:1.3,ang:-.35,ly:.2,lx:.1*Math.sin(t*37)};
  if(s===0){pb.head.rotation.set(-1.5,-1.3,.05*Math.sin(t*34));f={...f,mouth:.8,lx:.75*Math.min(1,.4+.6*ss(.1,.4,t)),ly:.1}}
  if(s===3){pb.head.rotation.set(-1.5,1.0,0);f={...f,mouth:1.2,big:1.4,pup:.45}}
  if(s===1)f={...f,mouth:mix(.6,1.25,k),big:mix(1.25,1.42,k),pup:mix(.6,.38,k)};
  if(s===4){const q=ss(.45,.6,u);f=q<.5?{mouth:0,sad:1,eye:.02,big:1,ang:.4}:{mouth:0,big:1.12,eye:.95,br:.4,ang:.1,ly:0,lx:.3*Math.sin(t*3)};pb.head.rotation.z=.16*back(lin(.3,.6,u))}
  pb.face(f);
  [[HIT,0,.1,2],[SNOW,0,1.5,59],[SNOW+.07,0,3,58],[-9,0,0,0],[-9,0,0,0]].forEach(([t0,x,y,z],n)=>{for(let i=0;i<16;i++){const p=puffs[n*16+i],a=i/16*6.283,q=t-t0,bg=n?2.3:1;p.visible=q>0&&q<.9;if(!p.visible)continue;const d=(1.4+3*(1-Math.exp(-q*4)))*bg*.8;p.position.set(x+Math.cos(a)*d,y+.3+q*.9+(n?Math.sin(a)*d*.6+1:0),z+(n?-1.5:Math.sin(a)*d*.75));p.scale.setScalar((.8+q*2)*bg);p.material.opacity=.6*(1-q/.9)}});
  C=[
  ()=>({p:[mix(6.4,5.8,k),mix(2.9,2.7,k),mix(3.3,3.0,k)],q:[0,1.6,mix(-1.25,-.75,k)],f:70}),
  ()=>({p:[mix(.8,.45,k),.8,mix(-3.7,-3.0,k)],q:[0,.8,0],f:46}),
  ()=>({p:[1.6,2.9,6.6],q:[0,1.7,-3],f:56}),
  ()=>({p:[mix(-9.5,-9,k),mix(1.7,1.4,k),mix(.4,1.4,k)],q:[0,.9,mix(1.0,1.9,k)],f:58}),
  ()=>({p:[mix(.6,.4,k),mix(.5,.95,ss(.25,.6,u)),mix(-3.6,-3.2,k)],q:[0,mix(.1,.85,ss(.25,.55,u)),0],f:46}),
  ()=>({p:[mix(3.9,3.3,k),mix(7.2,6.4,k),mix(76,73.5,k)],q:[0,mix(2.6,2.2,k),mix(50,58,ss(0,.8,u))],f:52}),
  ()=>({p:[mix(-.35,-.62,k),3.35,bz+mix(4.6,4.0,k)],q:[mix(-.3,-.6,k),mix(3.2,3.1,k),bz-1],f:48})][s]();
  sk=[.03,.05,.07,.16,.015,.05,.006][s];for(const q of[HIT,SNOW])if(t>q)sk+=.45*Math.exp(-(t-q)*6);
  F=s===6?bz:s===5?56:4;foc=[0,0,F];sun.position.set(-14,30,F+(s===1||s===4||s===0?-22:20));
  mound.visible=s===5;warm.position.set(-4,6,s===6?bz+7:s===5?52:10);warm.intensity=s===6?13:45;key.intensity=[22,13,20,20,14,24,0][s];key.position.set(...[[3.5,3,-4],[1.2,2.6,-4],[1,3,2],[-5,3,1],[1.2,2.4,-4],[3,5,52],[0,0,0]][s]);
  bulbs.forEach(([g,i])=>g.material.opacity=.4+.4*(Math.sin(t*5+i*1.7)>0));
  MOON[0].position.set(34,92,-270);MOON[0].lookAt(0,5,20);MOON[1].position.set(34,92,-268);MOON[0].scale.setScalar(1);MOON[1].scale.set(130,130,1);
 }else{
  // ===== CIUDAD
  const Z=zw(t);let y=RW,tilt=0,rot=Z/RW;
  if(t<DROP)y=RW+1.3;else if(t<DROP+.25)y=RW+1.3-1.3*Math.pow((t-DROP)/.25,2);else if(s===10)y=RW+Math.abs(Math.sin((t-DROP-.25)*9))*.55*Math.exp(-(t-DROP-.25)*3);
  if(t<DROP)rot=t*.55;
  const off=[0,0,0,0,0,0,0,0,2.2,0,2.2-DROP*0,0,0,0,0,0,0,0,0,0,0][s];
  let zc=Z,fy=0;
  if(s===17&&0)fy=0;
  if(s===18){const q=t-FLY;// sube la rampa y despega
   const zr=Z;if(zr>222){const e=Math.min(1,(zr-222)/14);fy=5.4*e*e}if(q>0)fy+=q*16}
  if(s===19){fy=15+2.0*u-.5*u*u;zc=262+u*2.2;rot=u*.5+.6;tilt=.10*Math.sin(u*1.2)}
  if(s===20){fy=34-3.5*u-4*u*u;zc=300-u*2;rot=u*1.1;tilt=.16}
  WG.visible=true;WG.position.set(0,y+fy,zc);WG.rotation.set(0,0,tilt);
  // ángulo de cabina de la abuela, según lo que hay que ver
  const base={8:.55+u*.55,9:.3+t*.6,10:t<DROP?1.1+u*.55:1.25+(Z+12)/RW,11:.95+u*1.05,12:2.2+Z/RW,13:4.2+u*1.3,14:-.75+u*.35,15:3.75-.08*(1-lin(0,.5,u)),16:3.75,17:3.75+(Z-150)/RW,18:5.2+(Z-178)/RW,19:.45+u*.28,20:.6+u*.8}[s]??t*.4;
  WR.rotation.x=base;WR.rf.visible=s!==11;WR.sp.forEach(q=>q.visible=s!==11);slats.forEach((b,i)=>{const a=base+i/40*6.283,dz=Math.sin(a)*RW,yy=RW+Math.cos(a)*RW;b.visible=!(s>=14&&s<=16&&dz<(s===14?-3.5:-4.4)&&yy<9.5)});cabs.forEach((c,i)=>{const a=base+i/6*6.283;c.position.set(0,Math.cos(a)*5.2,Math.sin(a)*5.2);const sw={10:.25,11:.16,12:.3,13:.2,14:.2,17:.45,18:.35,19:.25,20:.35}[s]??.05;c.rotation.set(0,({7:-.9,8:-1.0,9:-.9,10:-.75,11:-.12,12:-1.2,15:1.0,16:.95,18:1.1,19:.85,20:-1.0}[s]??0),0);c.rotateZ(sw*Math.sin(t*5+i));if(s===11)c.rotation.set(.08*Math.sin(t*6),-.12,.05*Math.sin(t*5))});
  rb.forEach(([g,i])=>g.material.opacity=.35+.5*(Math.sin(t*8+i*1.3)>0));cabL.intensity=s===11?2.5:3;
  const rolling=t>DROP;const calm=!rolling||s===15;
  abC.face({mouth:0,eye:s===11&&u>.75&&u<.86?0:.88,br:.2,lx:s===16?-.2:0,ly:s===16?-.9:-.05});abC.head.rotation.set(s===16?.35:0,0,.05*Math.sin(t*3));abC.arm.forEach((a,j)=>{a.rotation.x=-1.05;a.rotation.z=(j?-1:1)*.1});abC.pot.position.y=s===11?1.75:1.55;abC.steam.forEach((q,i)=>{const w=(t*.7+i/4)%1;q.position.set(Math.sin(t*2+i*2)*.25,.7+w*1.7,0);q.scale.setScalar(.5+w*1.1);q.material.opacity=.22*(1-w)*Math.min(1,w*5)});
  drC.face(calm?{mouth:.4,big:1.05,br:.6}:{mouth:1.25+.25*Math.sin(t*22),big:1.2,pup:.65,br:1.2,ang:-.35});drC.arm.forEach((a,j)=>{a.rotation.z=(j?1:-1)*(calm?.2:2.6+.25*Math.sin(t*19+j));a.rotation.x=calm?-.6:-.2});drC.head.rotation.z=calm?0:.12*Math.sin(t*14);
  exC.forEach((p,i)=>{p.face({mouth:calm?.5:1.2,big:1.15,br:1});p.arm.forEach((a,j)=>a.rotation.z=(j?1:-1)*(calm?.3:2.6+.2*Math.sin(t*15+i+j)))});
  mesa.visible=s<=10;abT.g.visible=drT.g.visible=s===7;abT.face({mouth:0,eye:.9,br:.3});abT.arm.forEach((a,j)=>{a.rotation.x=-1.05;a.rotation.z=(j?-1:1)*.1});abT.pot.position.y=1.3;abT.head.rotation.z=.06*Math.sin(t*4);abT.steam.forEach((q,i)=>{const w=(t*.7+i/4)%1;q.position.set(0,.7+w*1.7,0);q.scale.setScalar(.5+w);q.material.opacity=.25*(1-w)*Math.min(1,w*5)});drT.face({mouth:.7,mw:1.2,br:.6});drT.arm.forEach((a,j)=>a.rotation.z=(j?1:-1)*(2.4+.2*Math.sin(t*12)));mesa.p.forEach((p,i)=>{p.face(s>=10&&t>DROP?{mouth:1,big:1.2,br:1}:{mouth:(Math.sin(t*9+i*2)>0?.75:.0),br:.3,eye:.95});p.arm.forEach((a,j)=>{a.rotation.x=-1.2+.35*Math.sin(t*8+i+j*2)});p.g.position.y=.35+.1*Math.abs(Math.sin(t*6+i))});
  legs.forEach((g,i)=>{g.visible=s>=7&&s<=10;const q=t>DROP+.15?ss(DROP+.15,DROP+.95,t):0;g.rotation.z=(i?-1:1)*q*q*1.35});
  // valla
  bits.forEach((m,i)=>{m.visible=s===12;if(!m.visible)return;const q=t-FENCE;if(q<=0){const pop=back(lin(.0,.22,u));m.position.set(m.h[0],m.h[1]*pop,m.h[2]);m.rotation.set(0,0,0);m.scale.setScalar(Math.max(.01,pop))}else{m.scale.setScalar(1);m.position.set(m.h[0]+m.v[0]*q,Math.max(.1,m.h[1]+m.v[1]*q-13*q*q),m.h[2]+m.v[2]*q);m.rotation.set(m.w[0]*q,m.w[1]*q,m.w[2]*q)}});
  // ---- Paco
  const P=paco,A=P.arm;P.g.visible=s!==7&&s!==11;P.g.scale.setScalar(.82);P.g.rotation.set(0,0,0);A.forEach(a=>a.rotation.set(0,0,0));P.leg.forEach(a=>a.rotation.set(0,0,0));P.head.rotation.set(0,0,0);P.head.position.set(0,3,0);let pp=[0,.08,0],f={};screw.visible=s===9;croP.visible=false;wrench.visible=s===8;fork.visible=s===16;
  if(s===8){pp=[2.1,.08,0.2];P.g.rotation.y=.25;A[1].rotation.z=2.7+.12*Math.sin(t*10);A[0].rotation.z=-2.3-.2*Math.sin(t*10);f={mouth:.7,mw:1.2,br:.6,big:1.05};pp[1]+=.25*Math.abs(Math.sin(t*9));wrench.position.set(3.75,4.0+pp[1],.5);wrench.rotation.z=-.4+.12*Math.sin(t*10)}
  if(s===9){pp=[0,.08,3];const q=ss(1.0,1.2,u),l=ss(.2,.4,u);A[1].rotation.set(-2.2,0,.42);f={mouth:q*1.2,mw:1.1,sad:u>.9?1:0,eye:1,big:mix(1.05,1.36,back(lin(1,1.25,u))),pup:mix(1,.5,q),br:mix(.3,1.3,q),ang:-.25*q,lx:mix(0,.85*(1-q),l),ly:mix(0,-.1,l)};P.head.rotation.y=.18*l*(1-q);P.head.rotation.z=.03*Math.sin(t*34)*q;screw.position.set(1.3,2.72+.04*Math.sin(t*7),4.75);screw.rotation.set(.25,t*2.2,-.3);screw.scale.setScalar(.8*back(lin(.12,.32,u))+.001)}
  if(s===10){pp=[mix(4.0,5.2,ss(DROP+.35,cuts[11],t)),.08,mix(2.4,6.6,ss(DROP+.35,cuts[11],t))];P.g.rotation.y=t<DROP+.4?Math.PI+.35:Math.PI*(1-ss(DROP+.4,DROP+.6,t))+.15;if(t>DROP+.45)run(P,t);else{A[0].rotation.z=-1.4;A[1].rotation.z=1.4}if(t>DROP)pp[1]+=.5*Math.abs(Math.sin((t-DROP)*8))*Math.exp(-(t-DROP)*3);f={mouth:1.2,big:1.3,br:1.2,pup:.6,ang:-.3}}
  if(s===12){const q=lin(FENCE-.12,FENCE+.28,t);if(t<FENCE-.12){pp=[mix(0,.4,k),.08,ZF+2.2];P.g.rotation.y=.0;A[1].rotation.set(0,0,1.45);A[0].rotation.set(0,0,-1.45);f={mouth:0,ang:.42,br:-.3,lx:.3,ly:.1}}else{pp=[mix(.4,6.2,q),.08+2.4*Math.sin(q*Math.PI),ZF+2.2+3.5*q];P.g.rotation.z=-q*2.2;A[0].rotation.z=-2.4;A[1].rotation.z=2.4;f={mouth:1.35,big:1.35,br:1.3,pup:.5,ang:-.3}}}
  const flo=dz=>RW-Math.sqrt((RW-.25)*(RW-.25)-dz*dz)+.05;
  if(s===13){const q=lin(JUMP,JUMP+.42,t);const x=mix(6.6,.9,q);pp=[x,mix(.08,.3,q)+2.3*Math.sin(q*Math.PI),mix(Z+4.6,Z+.5,ss(JUMP-.3,JUMP+.4,t))];P.g.scale.setScalar(mix(.82,.66,q));P.g.rotation.y=mix(.35,.95,ss(JUMP-.2,JUMP+.05,t));run(P,t,19,q>0?.4:1);if(q>0&&q<1){A[0].rotation.set(-2.6,0,0);A[1].rotation.set(-2.6,0,0)}f={mouth:.7,mw:1.2,ang:.45,br:-.3,big:1.1}}
  if(s===14){const dz=-2.9+.5*Math.sin(t*3);pp=[0,flo(dz),Z+dz];P.g.scale.setScalar(.62);P.g.rotation.set(.22,Math.PI,0,'YXZ');run(P,t,27,1.25);pp[1]+=.12*Math.abs(Math.sin(t*27));P.head.rotation.z=.06*Math.sin(t*27);f={mouth:.55,mw:1.3,ang:.5,br:-.4,big:1.08,ly:.1}}
  if(s===15){const dz=-3;pp=[0,flo(dz),Z+dz];P.g.scale.setScalar(.64);P.g.rotation.y=Math.PI-.25;const q=lin(.4,.6,u);if(u<.4)run(P,t,24-u*30,1.1*(1-u*1.5));A[1].rotation.set(0,0,2.5*q);A[0].rotation.set(0,0,-2.5*q);pp[1]+=u>.55?.35*Math.abs(Math.sin((u-.55)*9)):0;f=u<.45?{mouth:.5,mw:1.3,ang:.45,br:-.3}:{mouth:.95,mw:1.25,big:1.1,br:.8}}
  if(s===16){const dz=-3.7,q=ss(.35,.7,u),e=ss(1.0,1.3,u);pp=[0,flo(dz),Z+dz];P.g.scale.setScalar(.62);P.g.rotation.y=Math.PI-.25;P.head.rotation.x=-.12*q;P.head.rotation.y=-.35*q;A[1].rotation.set(-2.9*ss(.8,1.1,u),0,.1);A[0].rotation.set(-2.9*ss(.8,1.1,u),0,-.1);f={mouth:mix(0,.8,q),mw:1.05,big:mix(1.05,1.36,back(q)),pup:mix(1,1.6,q),ly:.2*q,br:.8*q,lx:-.75*q};pp[1]+=.25*e*Math.abs(Math.sin(t*12));fork.position.set(1.2,mix(5.6,3.25,back(lin(.12,.55,u))),Z-5.0);fork.rotation.set(.12*Math.sin(t*5),0,.18*Math.sin(t*4));fork.c.visible=true}
  if(s===17){const a=Math.PI-.25+(Z-150)/RW*1.0;const q=RW-.35;P.g.scale.setScalar(.7);pp=[0,y+Math.cos(a)*q,Z+Math.sin(a)*q];P.g.rotation.set(a-Math.PI,0,0);P.g.rotation.set(a+Math.PI,0,0);A[0].rotation.z=-2.5+.3*Math.sin(t*20);A[1].rotation.z=2.5+.3*Math.sin(t*20+1);P.leg.forEach((l,i)=>l.rotation.z=(i?1:-1)*.5);f={mouth:1.4,big:1.38,pup:.5,br:1.3,ang:-.3}}
  if(s===18){pp=[0,WG.position.y-RW+.6,zc-1];P.g.scale.setScalar(.7);P.g.rotation.y=Math.PI;P.g.rotation.z=.2*Math.sin(t*9);A[0].rotation.z=-2.6+.3*Math.sin(t*20);A[1].rotation.z=2.6+.3*Math.sin(t*20+1);f={mouth:1.4,big:1.35,pup:.5,br:1.3,ang:-.3}}
  if(s===19){P.g.scale.setScalar(1.15);{const w=.28*Math.sin(u*3.2);pp=[1.6-4.0*Math.sin(-w)*.5,WG.position.y-RW-3.75,zc-1.2];P.g.rotation.set(0,2.75,w,'YXZ')}A[0].rotation.set(0,0,-2.95);A[1].rotation.set(-1.9,0,.35);croP.visible=true;P.leg.forEach((l,i)=>l.rotation.x=(i?1:-1)*.7*Math.sin(t*7));f={mouth:1.1,big:1.35,pup:.6,br:1.3,ang:-.3}}
  if(s===20){P.g.scale.setScalar(1.3);const w=.3*Math.sin(u*5);pp=[1.2+2*w,WG.position.y-RW-4.2,zc-1];P.g.rotation.set(0,Math.PI,w,'YXZ');A[0].rotation.set(0,0,-2.95);A[1].rotation.set(0,0,2.2+.3*Math.sin(t*20));P.leg.forEach((l,i)=>l.rotation.x=(i?1:-1)*.8*Math.sin(t*12));f={mouth:1.4,big:1.35,pup:.5,br:1.3}}
  P.g.position.set(...pp);P.face(f);
  // barco y mar
  barco.visible=s>=19;pes.g.visible=barco.visible;if(s>=18){const a=mp.array;for(let i=0;i<mp.count;i++)a[i*3+2]=.45*Math.sin(m0[i*3]*.35+t*1.6)+.4*Math.sin(m0[i*3+1]*.5+t*1.3);mp.needsUpdate=true}
  barco.position.set(s===20?1.2:-9,-3.1+.15*Math.sin(t*2),s===20?272:330);barco.rotation.set(.03*Math.sin(t*1.7),s===20?Math.PI:1.2,.05*Math.sin(t*1.4));barco.scale.setScalar(1);
  if(s===20){const q=ss(1.05,1.2,u);pes.g.rotation.y=0;pes.head.rotation.set(-.12*q,0,.06*Math.sin(t*3)*(1-q));pes.arm[1].rotation.x=-1.0;pes.arm[0].rotation.x=-.3;pes.face({mouth:1.15*q,mw:1,eye:mix(.7,1,q),big:mix(1.05,1.42,back(q)),pup:mix(1,.5,q),br:mix(.2,1.2,q),ang:-.25*q,lx:.5*(1-q),ly:mix(-.3,.75,q)});pes.smile.visible=false;pes.mouth.position.set(0,-.5,.82)}
  // velocidad
  const fast=s===12||s===13||s===14||s===17||s===18;spd.forEach(m=>{m.visible=fast;const q=m.q;m.position.set((q[0]<.5?-1:1)*(3.6+q[0]*5),1+q[1]*12,Z-14+((q[2]*34-t*46)%34+34)%34)});
  const bmp=[DROP+.25,FENCE,FLY];[[DROP+.25,0,.2,-12],[FENCE,0,1,ZF],[JUMP+.42,0,.3,Z],[STOP+.25,0,.2,Z-3],[GO+.1,0,.2,Z-9]].forEach(([t0,x,yy,z],n)=>{for(let i=0;i<16;i++){const p=puffs[n*16+i],a=i/16*6.283,q=t-t0;p.visible=q>0&&q<.9&&s!==19&&s!==20;if(!p.visible)continue;const d=2+4*(1-Math.exp(-q*4));p.position.set(x+Math.cos(a)*d,yy+.3+q*1.2,z+Math.sin(a)*d*.75);p.scale.setScalar(1.2+q*2.6);p.material.opacity=.5*(1-q/.9)}});
  const cp=cabs[0].position;
  C=({
  7:()=>({p:[mix(-7.6,-8.4,k),mix(6.2,5.4,k),mix(4.6,1.6,k)],q:[-8.1,mix(2.1,2.5,k),-9],f:54}),
  8:()=>({p:[mix(8.2,7.4,k),mix(1.6,2.0,k),mix(11.5,13,k)],q:[mix(.6,.4,k),mix(5.5,9.0,ss(0,.75,k)),-10],f:mix(62,68,k)}),
  9:()=>({p:[mix(.75,.6,k),mix(2.9,2.75,k),mix(9.0,8.0,ss(.9,1.25,u))],q:[.42,2.5,3],f:47}),
  10:()=>({p:[mix(7.8,7.2,k),mix(2.6,3.2,k),mix(12.5,15,k)],q:[0,mix(9.2,8.4,k),mix(-12,-6,k)],f:66}),
  11:()=>({p:[mix(6.6,5.9,k),WG.position.y+cp.y+mix(.5,.3,k),zc+cp.z+mix(1.6,.5,k)],q:[0,WG.position.y+cp.y-.35,zc+cp.z],f:44}),
  12:()=>({p:[mix(2.6,3.2,k),mix(2.0,2.6,k),ZF+mix(11.5,13,k)],q:[0,mix(3.6,6.2,k),ZF-6],f:62}),
  13:()=>({p:[13.5,mix(3.6,4.2,k),Z+mix(9,5,k)],q:[mix(2.5,0,k),mix(3.4,4.2,k),Z+mix(1.5,0,k)],f:60}),
  14:()=>({p:[mix(1.7,1.2,k),mix(1.9,1.6,k),Z-mix(10,9.4,k)],q:[0,mix(1.95,1.85,k),Z-2.6],f:52}),
  15:()=>({p:[mix(1.6,1.0,k),mix(2.4,2.2,k),Z-mix(9.0,8.0,k)],q:[0,mix(2.2,2.1,k),Z-3],f:48}),
  16:()=>({p:[mix(1.5,1.1,k),mix(4.4,4.0,k),Z-mix(12.6,11.6,k)],q:[0,mix(3.9,3.4,ss(.5,1.1,u)),Z-3],f:48}),
  17:()=>({p:[mix(19,17,k),mix(5,4,k),Z+mix(10,5,k)],q:[0,8.6,Z],f:62}),
  18:()=>({p:[mix(5.5,3.8,k),mix(6.5,8,k),mix(150,222,Math.pow(k,1.35))],q:[mix(1,.4,k),mix(9,WG.position.y+1,ss(.4,1,k)),zc],f:60}),
  19:()=>({p:[mix(11,9.5,k),mix(9,11,k),232-u*.3],q:[0,WG.position.y-4.2,zc],f:mix(62,59,k)}),
  20:()=>({p:[mix(1.5,1.35,k),mix(.9,1.0,k),mix(262.6,263.6,k)],q:[1.2,mix(3.0,2.9,k),272],f:62})})[s]();
  sk=({7:.006,8:.01,9:.008,10:.03,11:.05,12:.05,13:.05,14:.06,15:.012,16:.008,17:.08,18:.07,19:.03,20:.01})[s];for(const q of[DROP+.25,FENCE,STOP+.3,FLY])if(t>q)sk+=(q===STOP+.3?.12:.5)*Math.exp(-(t-q)*6);
  foc=s===9?[0,0,2]:s>=19&&s===20?[0,0,272]:s===19?[0,WG.position.y-8,zc]:[0,0,s===7?-6:s===8?-6:s===12?ZF:Z];
  const bk=s>=14&&s<=16||s===18||s===19?-1:1;sun.position.set(foc[0]+14,foc[1]+30,foc[2]+20*bk);
  warm.position.set(s===7?-5:4,s===7?6:5,foc[2]+(s===9?6:bk*8));warm.intensity=s===7?24:s===9?26:55;
  key.position.set(cam.position.x*.4,s===9?3.4:4,foc[2]);key.intensity=0;
  if(s===9){key.position.set(-1.6,3.6,7.4);key.intensity=11}if(s===12){key.position.set(1,4,ZF+7);key.intensity=30}if(s===14||s===15||s===16){key.position.set(2.5,3.6,Z-7.5);key.intensity=s===14?26:22}if(s===17){key.position.set(9,8,Z);key.intensity=60}if(s===19){key.position.set(5,WG.position.y-3,zc-9);key.intensity=70}if(s===20){key.position.set(2.2,3.4,266.4);key.intensity=20}if(s===13){key.position.set(9,4,Z+3);key.intensity=40}if(s===10){key.position.set(6,6,11);key.intensity=60}if(s===8){key.position.set(4,4,6);key.intensity=26}
  HX.visible=!(s===13||s===17||s===14);props.forEach(o=>o.visible=Math.hypot(o.position.x-C.p[0],o.position.z-C.p[2])>7.5&&!(o.position.x>4&&(s===13||s===14||s===17)&&Math.abs(o.position.z-Z)<16));
  // luna: detrás de la noria cuando vuela
  if(s>=18){const L=s===20?[-46,120,-300]:null;const d=s===20?null:V(...(s===19?[0,WG.position.y+2,zc]:[6,30,262])).sub(V(...C.p)).normalize().multiplyScalar(300);const mpz=s===20?V(C.p[0]+30,150,C.p[2]+290):V(...C.p).add(d);MOON[0].position.copy(mpz);MOON[0].lookAt(...C.p);MOON[1].position.copy(mpz);const q=s===19?3.1:s===18?1.9:1.2;MOON[0].scale.setScalar(q);MOON[1].scale.set(130*q,130*q,1)}
  else{MOON[0].position.set(34,150,-270);MOON[0].lookAt(0,5,20);MOON[1].position.set(34,150,-268);MOON[0].scale.setScalar(1);MOON[1].scale.set(130,130,1)}
 }
 sky.position.set(0,0,C.p[2]);window.DBG=C;
 cam.position.set(C.p[0]+sk*Math.sin(t*61),C.p[1]+sk*Math.sin(t*73+1),C.p[2]);cam.fov=C.f;cam.updateProjectionMatrix();cam.lookAt(...C.q);cam.rotateZ(sk*.12*Math.sin(t*47)+(s===10||s===12?.05:0));
 sun.target.position.set(...foc);sun.shadow.camera.left=br?-16:-20;sun.shadow.camera.right=br?16:20;sun.shadow.camera.updateProjectionMatrix();
 const fw=s===6?0:br?3:[13,14,17,18].includes(s)?16:3;for(let i=0;i<NS;i++){const q=sp[i];sa[i*3]=cam.position.x+((q[0]*44+t*1.2)%44)-22;sa[i*3+1]=cam.position.y+14-((q[1]*28+t*2.6*q[3])%28);sa[i*3+2]=cam.position.z-34+((q[2]*68+t*fw)%68)}sg.attributes.position.needsUpdate=true;
 r.render(S,cam)}
// ================= composición 2D
const out=document.createElement('canvas');out.width=W;out.height=H;const g=out.getContext('2d');const sm=document.createElement('canvas');sm.width=W/6;sm.height=H/6;const gs=sm.getContext('2d');document.body.append(out);
const capt={a:['*PACO* HACE','DE *PUENTE*'],b:['Y VIENE','UN BUS *SIN FRENOS*'],c:['Y PACO','*AGUANTA*'],d:['EL BUS FRENA','EN LA *NIEVE*'],e:['Y NO SE CAE','NI *UNA CROQUETA*'],f:['TODOS LLEGAN','*A LA CENA*'],g:['PACO MONTA','UNA *NORIA*'],h:['PERO LE SOBRA','*UN TORNILLO*'],i:['Y LA NORIA','*SE VA*','CON *LA ABUELA*'],j:['LE PONE','*UNA VALLA*'],k:['SE METE *DENTRO*','Y CORRE','*AL REVÉS*'],l:['¡LA *FRENA!*','PERO *LA ABUELA*','OFRECE *UNA CROQUETA*'],m:['SE ACABA','*LA CALLE*'],n:['*SÍGUEME*','Y MÁNDALE','*UN TORNILLO*'],o:['MAÑANA,','*EL ATERRIZAJE*']};
const capAt={a:[0,.5],b:[0,.34],c:[0,.35],d:[0,.58],e:[0,.42],f:[0,.52],g:[0,.42],h:[0,.45],i:[0,.32,.56],j:[0,.45],k:[0,.5,.72],l:[0,.34,.66],m:[0,.5],n:[0,.35,.56],o:[0,.36]};
const capY={a:1540,c:1610,g:1520,h:1560,i:1640,k:1560,l:1590,n:1480};
