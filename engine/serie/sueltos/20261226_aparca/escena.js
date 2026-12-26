// ===== GAG "APARCAR DE OÍDO" (el cuñado) =====
S.background=new THREE.Color(0x69bdf0);S.fog=new THREE.Fog(0xbfe4f8,60,170);r.toneMappingExposure=1.05;
S.add(new THREE.HemisphereLight(0xeaf6ff,0xc8a888,1.7));
const sun=new THREE.DirectionalLight(0xfff0cf,2.7);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-16,right:16,top:16,bottom:-14,near:1,far:80});sun.shadow.bias=-.0006;sun.shadow.normalBias=.03;S.add(sun,sun.target);
const key=new THREE.PointLight(0xfff4e0,8,20,1.5);S.add(key);
const nc=m=>{m.castShadow=false;return m};
// calle a lo largo de z: aceras, casas, naranjos
const CI=new THREE.Group();S.add(CI);
at(M(new THREE.BoxGeometry(12.6,.4,130),mat(0x6d748e)),4.3,-.2,20,CI);at(M(new THREE.BoxGeometry(9,.5,130),mat(0xe9d8bd)),-6.4,-.02,20,CI);at(box(.45,.62,130,0xf7eedd,.05),-1.95,.0,20,CI);
at(M(new THREE.BoxGeometry(30,.5,130),mat(0x8fce7a)),25.5,-.02,20,CI);at(box(.45,.62,130,0xf7eedd,.05),10.6,0,20,CI);
for(let z=-30;z<60;z+=5)at(M(new THREE.BoxGeometry(.24,.03,2.4),new THREE.MeshBasicMaterial({color:0xffffff}),0),5.6,.02,z,CI);
for(let i=0;i<8;i++){at(M(new THREE.BoxGeometry(2.6,.03,.14),new THREE.MeshBasicMaterial({color:0xffffff}),0),-.3,.02,-1.5+(i-1)*0,CI)}
const fac=(col,seed)=>new THREE.MeshStandardMaterial({roughness:.9,map:txt(384,384,g=>{g.fillStyle='#'+new THREE.Color(col).getHexString();g.fillRect(0,0,384,384);let k=seed;for(let y=0;y<3;y++)for(let x=0;x<3;x++){k=(k*37+11)%101;const X=38+x*118,Y=26+y*124;g.fillStyle='#fff8ea';g.fillRect(X-8,Y-8,88,96);g.fillStyle=k>45?'#3f6f96':'#5d93b8';g.fillRect(X,Y,72,80);g.fillStyle='#fff8ea';g.fillRect(X+33,Y,6,80);g.fillStyle='#2f8f6a';g.fillRect(X-22,Y-4,14,88);g.fillRect(X+80,Y-4,14,88);g.fillStyle='#c4503a';g.fillRect(X-10,Y+88,92,10)}})});
const HC=[0xf2a33c,0xe8705a,0xf6d06a,0x58b0b8,0xe88aa0,0x86bf70,0xf4e4c8];
for(let i=0;i<13;i++){const z=-32+i*8.2,h=11+((i*7)%4)*1.8;at(M(new THREE.BoxGeometry(8,h,8),fac(HC[i%7],i*13+5)),-14.6,h/2,z,CI);at(M(new THREE.BoxGeometry(8.8,.6,8.3),mat(0xc4603f)),-14.6,h+.2,z,CI);at(box(.2,2.8,5.6,[0xffffff,0xfff0c0][i%2],.05),-10.55,1.5,z,CI);const aw=box(2.2,.2,6.2,[0xd6313d,0x2f9a6c,0x2b6fc0][i%3],.07);at(aw,-9.7,3.3,z,CI);aw.rotation.z=.25}
for(let i=0;i<9;i++){const z=-26+i*9.6;if(Math.abs(z-2)<3)continue;at(M(new THREE.CylinderGeometry(.2,.26,2.6,7),mat(0x8a5a34)),-7.4,1.3,z,CI);at(M(new THREE.IcosahedronGeometry(1.7,1),mat(0x3f9f4a,{flatShading:true})),-7.4,3.9,z,CI);for(let j=0;j<8;j++)at(M(new THREE.SphereGeometry(.2,8,8),mat(0xff8a1e)),-7.4+Math.cos(j*2.4)*1.5,3.7+Math.sin(j*1.7)*1.0,z+Math.sin(j*2.4)*1.5,CI)}
for(let i=0;i<14;i++){const z=-30+i*7,x=16+R()*12;at(M(new THREE.CylinderGeometry(.3,.4,2.6,7),mat(0x8a5a34)),x,1.3,z,CI);at(M(new THREE.IcosahedronGeometry(2.4+R(),1),mat([0x4fae52,0x6cbf5a][i%2],{flatShading:true})),x,4.3,z,CI)}
for(let i=0;i<12;i++){const h=12+R()*14;at(M(new THREE.BoxGeometry(9,h,8),fac(HC[(i*3)%7],i*7+3),0),-30+i*7,h/2,82+R()*8,CI);const m=M(new THREE.BoxGeometry(9,h,8),fac(HC[(i*5)%7],i*9+3),0);at(m,-30+i*7,h/2,-44-R()*8,CI)}
for(let i=0;i<9;i++){const n=new THREE.Group();for(let j=0;j<4;j++)at(M(new THREE.SphereGeometry(1.6+R()*1.5,14,10),new THREE.MeshBasicMaterial({color:0xffffff,fog:false}),0),j*2-3,R()*.8,0,n);at(n,-40+i*11,26+R()*12,i%2?85:-60,S)}
// guirnaldas
const GB_=[];for(let k=0;k<5;k++)for(let i=0;i<15;i++){const b=M(new THREE.SphereGeometry(.2,8,8),new THREE.MeshBasicMaterial({color:[0xff4d5e,0xffd936,0x46c8b0,0xff8a3a][i%4]}),0);at(b,-10+i*1.5,8.6-1.6*Math.sin(i/14*Math.PI),-12+k*14,CI);if(i<14){const y0=8.75-1.6*Math.sin(i/14*Math.PI),y1=8.75-1.6*Math.sin((i+1)/14*Math.PI),w=M(new THREE.CylinderGeometry(.035,.035,Math.hypot(1.5,y1-y0),5),mat(0x3a3a4a),0);at(w,-9.25+i*1.5,(y0+y1)/2,-12+k*14,CI);w.rotation.z=Math.atan2(y1-y0,1.5)-Math.PI/2}}
// coches
function coche(c,o={}){const G=new THREE.Group(),b=G.b=new THREE.Group();G.add(b);const m=mat(c,{roughness:.32,metalness:.1}),gl=mat(0x2a4766,{roughness:.15,metalness:.3});
 at(box(2.3,.85,4.2,m,.32),0,.88,0,b);if(!o.open){at(box(1.95,.95,2.2,gl,.3),0,1.62,-.25,b);at(box(1.85,.22,1.9,m,.1),0,2.08,-.25,b);for(const x of[-1,1])at(box(.12,.8,.14,m,.04),x*.93,1.6,-.2,b)}else{at(box(1.8,.1,1.9,0x3a2a30,.04),0,1.29,-.4,b);at(box(1.9,.62,.22,o.seat||0xf4e4c8,.1),0,1.62,-1.4,b);const w=M(new THREE.BoxGeometry(1.8,.62,.06),mat(0xc9ecf6,{transparent:true,opacity:.45}),0);at(w,0,1.6,.72,b);w.rotation.x=-.3;const v=b.vol=M(new THREE.TorusGeometry(.36,.07,8,20),mat(0x201820));at(v,0,1.62,.42,b);v.rotation.x=-.45}
 for(const x of[-1,1]){const l=M(new THREE.SphereGeometry(.27,14,12),new THREE.MeshBasicMaterial({color:0xfffbe0}),0);l.scale.z=.45;at(l,x*.72,.98,2.08,b);at(box(.42,.24,.1,new THREE.MeshBasicMaterial({color:0xe02a38}),.04),x*.76,1.0,-2.1,b)}
 const pt=txt(256,64,(g,w,h)=>{g.fillStyle='#fff';g.fillRect(0,0,w,h);g.fillStyle='#2456c8';g.fillRect(0,0,30,h);g.fillStyle='#14141c';g.font='900 46px Inter';g.textAlign='center';g.textBaseline='middle';g.fillText(o.mat||'0000 XXX',143,35,215)});for(const z of[-1,1]){const p=M(new THREE.PlaneGeometry(o.mat?1.25:.95,o.mat?.34:.25),new THREE.MeshBasicMaterial({map:pt}),0);at(p,0,.8,z*2.13,b);if(z<0)p.rotation.y=Math.PI}
 G.par=z=>{const p=box(2.4,.3,.3,0xe6e9f0,.12);at(p,0,.5,z*2.12,b);return p};G.pd=G.par(1);G.pt=G.par(-1);
 G.wh=[];for(const x of[-1,1])for(const z of[-1,1]){const w=new THREE.Group();const t=M(new THREE.CylinderGeometry(.46,.46,.34,18),mat(0x1c1c26));t.rotation.z=Math.PI/2;w.add(t);const h=M(new THREE.CylinderGeometry(.24,.24,.36,8),mat(0xd8dcec,{metalness:.5,roughness:.3}));h.rotation.z=Math.PI/2;w.add(h);at(w,x*1.05,.46,z*1.3,G);G.wh.push(w)}
 S.add(G);return G}
const L1=coche(0x6a86d0),L0=coche(0xe8b23a),RC=[0xe9e4da,0x46b38a,0xffb52e,0x6f8fd0].map(c=>coche(c)),RK=coche(0xff5f8f,{mat:'CUÑAO 1'}),PC=coche(0x18a0a8,{open:1,mat:'PACO 1'});
{const s=box(1.7,.12,.5,0xff3f78,.05);at(s,0,1.75,-1.95,RK.b);for(const x of[-.35,.35])at(box(.3,.05,3.9,0xffffff,.02),x,1.315,0,RK.b);for(const x of[-.35,.35])at(box(.3,.05,1.8,0xffffff,.02),x,2.2,-.25,RK.b)}
const Z0=i=>3.6+4.45*i;
// fuente
const FU=new THREE.Group();at(FU,.4,0,31,S);{const st=mat(0xf0e4d0),wa=mat(0x4fc4e8,{roughness:.1,transparent:true,opacity:.88,emissive:0x1a6a90,emissiveIntensity:.35});at(M(new THREE.CylinderGeometry(4.6,4.8,.3,40),mat(0xd8c4a4)),0,.15,0,FU);const rg=M(new THREE.TorusGeometry(4,.42,12,44),st);rg.rotation.x=Math.PI/2;rg.scale.z=2.2;at(rg,0,.75,0,FU);at(M(new THREE.CylinderGeometry(3.9,3.9,.2,40),wa,0),0,1.05,0,FU)}
const chor=Array.from({length:60},()=>{const m=M(new THREE.SphereGeometry(.13,8,6),new THREE.MeshBasicMaterial({color:0xe6faff}),0);S.add(m);m.v=[R(),R(),R()];return m});
const gor=Array.from({length:70},()=>{const m=M(new THREE.SphereGeometry(.16+R()*.3,8,6),new THREE.MeshBasicMaterial({color:R()<.4?0xffffff:0xa8e8fa}),0);S.add(m);const a=R()*6.283,q=2+R()*6;m.v=[Math.cos(a)*q,7+R()*10,Math.sin(a)*q];return m});
// pato de la fuente
const pato=new THREE.Group();S.add(pato);{const y=mat(0xffd21e,{roughness:.35});const b=M(new THREE.SphereGeometry(.42,16,12),y);b.scale.set(.9,.8,1.2);pato.add(b);at(M(new THREE.SphereGeometry(.28,14,12),y),0,.45,.3,pato);at(box(.2,.1,.26,0xff7a1e,.04),0,.42,.62,pato);for(const x of[-1,1])at(M(new THREE.SphereGeometry(.05,8,8),mat(0x1a1020)),x*.17,.52,.5,pato);pato.scale.setScalar(1.5)}
// grúa
const GR=new THREE.Group();S.add(GR);{const y=mat(0xffc21e,{roughness:.4});at(box(3.2,1.6,6,y,.25),0,1.6,0,GR);at(box(3,2,2,0x2a4766,.25),0,3.2,2,GR);for(const x of[-1,1])for(const z of[-2,0,2]){const w=M(new THREE.CylinderGeometry(.7,.7,.6,16),mat(0x1c1c26));w.rotation.z=Math.PI/2;at(w,x*1.5,.7,z,GR)}const br=box(.7,.7,13,y,.1);at(br,0,6.6,4.2,GR);br.rotation.x=-.72;GR.position.set(8.2,0,22.5);GR.rotation.y=-.75}
const cab=M(new THREE.CylinderGeometry(.06,.06,1,6),mat(0x2a2a34),0);S.add(cab);const gan=M(new THREE.TorusGeometry(.35,.1,8,16,4.6),mat(0xd8dcec,{metalness:.6,roughness:.3}));S.add(gan);
// personajes
const P=hinge(mkPaco());S.add(P.g);
function mkCun(){const q=person({cloth:0xff7f9c,sleeve:0xff7f9c,skin:0xe6a878,brow:0x3a2216,pants:0xe6d3ae,shoe:0x7a4a2a});const h=q.head,H=mat(0x4a2a18,{roughness:.55});at(box(1.72,.55,1.5,H,.24),0,.82,-.08,h);at(box(1.72,.9,.4,H,.16),0,.35,-.66,h);const tu=box(1.2,.42,.6,H,.2);at(tu,.12,1.08,.5,h);tu.rotation.z=-.12;for(const x of[-1,1])at(box(.16,.5,.5,H,.07),x*.83,.32,.1,h);
 const gf=q.gaf=new THREE.Group();at(gf,0,.86,.86,h);for(const x of[-1,1])at(box(.62,.42,.12,0x15151f,.14,{roughness:.15,metalness:.4}),x*.37,0,0,gf);at(box(.3,.08,.1,0xffc94a,.03),0,.08,0,gf);
 const j=mat(0x24407e);const n=M(new THREE.TorusGeometry(.66,.2,10,22),j);n.rotation.x=Math.PI/2;at(n,0,2.3,0,q.g);for(const x of[-1,1]){const s=box(.3,.95,.2,j,.09);at(s,x*.2,1.85,.58,q.g);s.rotation.z=x*.22}at(box(.42,.3,.3,j,.1),0,2.2,.62,q.g);
 const bg=M(new THREE.SphereGeometry(.68,18,14),mat(0xff7f9c));bg.scale.set(1,.8,.75);at(bg,0,1.25,.3,q.g);return q}
const K=hinge(mkCun());S.add(K.g);
const bump=box(2.4,.3,.3,0xe6e9f0,.12);S.add(bump);const llave=new THREE.Group();S.add(llave);{const m=mat(0xffd24a,{metalness:.5,roughness:.3});const t=M(new THREE.TorusGeometry(.2,.06,8,16),m);llave.add(t);at(box(.1,.6,.08,m,.02),0,-.45,0,llave);at(box(.34,.44,.16,0x15151f,.08),.32,-.25,0,llave)}
const puffs=Array.from({length:60},()=>{const s=glow(0xffffff,1,0);s.material.blending=THREE.NormalBlending;S.add(s);return s});
const chis=Array.from({length:50},()=>{const m=box(.1+R()*.22,.08+R()*.14,.1,[0xffffff,0xffe066,0xd8dcec][R()*3|0],.02);S.add(m);m.v=[(R()-.5)*8,3+R()*6,(R()-.5)*8,R()*9];return m});
// --- tiempos
const TOUCH=T.b[1]+.1,GO=T.d[1]+.12,DL=.13,FLY=GO+DL*4+.12,SPL=FLY+1.0,CAE=T.g[1]+.05;
const cuts=[0,T.b[0]-.06,T.c[0]-.1,T.d[0]-.06,GO-.03,FLY+.22,T.e[0]-.12,T.f[0]-.1,T.g[0]-.2,T.h[0]-.12,T.i[0]-.1];
const HITS=[0,1,2,3,4].map(i=>GO+i*DL+.04);
window.EV={cuts,TOUCH,GO,HITS,FLY,SPL,CAE};const shot=t=>shotOf(cuts,t);
const wob=(t,t0,a=1)=>t>t0?a*Math.exp(-(t-t0)*6)*Math.sin((t-t0)*34):0;
const D=5.6;
function renderAt(t){const s=shot(t),u=t-cuts[s],Du=(cuts[s+1]??TOTAL)-cuts[s],k=cl(u/Du);let C,sk=.012,f={},fk={};[P,K].forEach(reset);
 // coches aparcados
 L1.position.set(0,0,-3.65);L0.position.set(0,0,-8.15);RC.forEach((c,i)=>{const a=GO+i*DL+.04;const q=1-Math.pow(1-lin(a,a+.75,t),2.4);c.position.set(.06*(i%2?1:-1)*(t>a?1:0),0,Z0(i)+D*q+(i===0?.12*ss(TOUCH,TOUCH+.08,t):0));c.b.rotation.x=wob(t,a,.12)+(i===0?wob(t,TOUCH,.05):0);c.b.rotation.z=wob(t,a+.03,.07);c.rotation.y=(i%2?1:-1)*.05*q;c.wh.forEach(w=>w.rotation.x=D*q*2)});
 RC[0].pt.visible=t<TOUCH;
 // coche del cuñado: sale volando a la fuente
 {const q=lin(FLY,SPL,t);RK.position.set(0,0,Z0(4));RK.rotation.set(0,0,0);RK.b.rotation.x=0;if(t>FLY){RK.position.set(mix(0,.4,q),7*4*q*(1-q)*.8+mix(0,2.0,q),mix(Z0(4),31,q));RK.rotation.x=mix(0,2.0,q*q)+wob(t,SPL,.1);RK.rotation.x=mix(0,.98,ss(0,1,q))+wob(t,SPL,.12)}
 if(s>=9){const h=s===9?mix(2.4,5.6,ss(.1,1.5,u)):5.6;RK.position.set(.4,h+.8,31-(s===10?0:0));RK.rotation.set(1.5+.06*Math.sin(t*3),0,.12*Math.sin(t*2.6))}
 }
 GR.visible=s>=9||s===10;cab.visible=gan.visible=s>=9;if(s>=9){const y=RK.position.y+2.4;gan.position.set(.4,y+.1,31);cab.position.set(.4,y+6,31);cab.scale.y=11.6}
 // coche de Paco
 let px=3.0,pz=-1.9,py=-.18;PC.b.rotation.set(0,0,0);
 if(s===0){const w=Math.sin(t*3.1);pz=-1.9+.35*w;px=2.7;py=-.2-.08*Math.sin(t*3.1+1)}
 else if(t<GO){const q=Math.pow(ss(cuts[1]+.05,TOUCH,t),1.5);px=mix(3.0,1.55,q);pz=mix(-2.2,-.85,q)-.14*Math.max(0,wob(t,TOUCH));py=mix(-.2,-.62,q);PC.b.rotation.x=wob(t,TOUCH,.10);if(s===3){PC.b.position.y=.04*Math.sin(t*60);pz-=.5*ss(cuts[3]+.1,cuts[3]+.6,t)}else PC.b.position.y=0}
 else{const q=1-Math.pow(1-lin(GO-.02,GO+.6,t),2.2);px=mix(1.55,0,ss(0,.7,q));pz=mix(-1.35,2.75,q);py=-.62*(1-ss(.2,.9,q));PC.b.rotation.x=wob(t,GO,.1);PC.b.position.y=0}
 PC.position.set(px,0,pz);PC.rotation.y=py;PC.wh.forEach(w=>w.rotation.x=s===3?t*40:pz*2.2);PC.b.vol.rotation.z=s===0?1.2*Math.sin(t*6):s===1?t*5:0;
 // Paco sentado
 {const o=V(0,.12,-.72).applyEuler(PC.b.rotation).add(V(0,PC.b.position.y,0)).applyEuler(PC.rotation).add(PC.position);P.g.position.copy(o);P.g.rotation.y=py;P.leg.forEach(l=>l.rotation.x=-1.5);P.g.scale.setScalar(.92);P.arm.forEach((a,j)=>{a.rotation.x=-1.0+.12*Math.sin(t*7+j*3);a.rotation.z=(j?-1:1)*.12})}
 K.g.position.set(-2.45,.23,1.0);K.g.rotation.y=.62;bump.visible=llave.visible=false;const ka=K.arm;K.gaf.position.set(0,.9,.8);K.gaf.rotation.x=-.45;
 const dale=(w=9)=>{const a=Math.sin(t*w);ka.forEach((m,j)=>{m.rotation.x=-1.75+.55*(j?a:a);m.rotation.z=(j?1:-1)*.28});K.head.rotation.x=.08*a;K.g.position.y+=.06*Math.abs(a)};
 const habla=q=>(Math.abs(Math.sin(t*15))*.75+.15)*q,ent=id=>t>T[id][0]&&t<T[id][1]?1:0;
 if(s===0){dale(9);fk={mouth:habla(ent('a')),mw:1.2,br:.5,eye:.85,lx:-.3};f={mouth:0,sad:1,big:1.2,br:.8,ang:-.3,lx:.85*Math.sin(t*4),pup:.75};P.head.rotation.y=.35*Math.sin(t*4)}
 if(s===1){K.g.position.set(-2.9,.23,1.1);K.g.rotation.y=.75;ka[1].rotation.set(-1.45,0,.2);ka[0].rotation.set(-1.45,0,-.2);const w=.32*(1-ss(cuts[1]+.2,TOUCH-.1,t));ka[1].rotation.z=.1+w;ka[0].rotation.z=-.1-w;fk=t<TOUCH?{mouth:habla(ent('b')),br:.4,eye:.8,lx:-.3}:{mouth:0,big:1.1,br:.9,lx:.7};const h=t>TOUCH;f=h?{mouth:.9,mw:1.3,big:1.35,pup:.5,br:1.2,ang:-.3,ly:-.2}:{mouth:0,sad:1,ang:-.3,big:1.1,lx:.3,ly:-.5};P.up.rotation.x=h?.25*Math.exp(-(t-TOUCH)*5):.12}
 if(s===2){K.g.position.set(-2.8,.23,1.9);K.g.rotation.y=.3;bump.visible=true;ka[0].rotation.set(-1.35,0,.12);ka[1].rotation.set(-1.35,0,-.12);const b=Math.sin(t*9);bump.position.set(-2.4+.02*b,2.12,3.32);bump.rotation.set(0,.3,.14*b);const sh=s===2?ss(.95,1.15,u):0;K.up.rotation.z=.06*Math.sin(t*5);fk={mouth:habla(ent('c')),mw:1.25,br:.35+.4*sh,eye:.72,lx:mix(0,-.4,sh),ang:.05};K.head.rotation.z=.12*Math.sin(t*5);f={mouth:.5,big:1.2,sad:1}}
 if(s===3){dale(12);fk={mouth:1,br:.6};const q=ss(.35,.6,u);f=q<.5?{mouth:0,sad:1,big:1.2,pup:.7,lx:.2,br:.7,ang:-.3}:{mouth:0,ang:.55,br:-.4,big:1.05,ly:-.1};P.up.rotation.x=-.12*q}
 if(s===4||s===5){dale(10);fk={mouth:1.1,big:1.2,br:1,lx:.5};f={mouth:1.2,big:1.35,pup:.5,br:1.2,ang:-.3}}
 if(s===6){K.g.position.set(-2.6,.23,5.2);K.g.position.set(3.4,.02,5.4);K.g.rotation.y=.3;const q=back(lin(.02,.3,u));ka.forEach((a,j)=>{a.rotation.z=(j?1:-1)*(1.45*q+.08*Math.sin(t*6));a.rotation.x=-.3});K.head.rotation.z=.07*Math.sin(t*6);fk={mouth:habla(ent('e')),mw:1.35,eye:.75,br:.7};f={mouth:0,sad:1,big:1.15,lx:.6,eye:.8,br:.4,ang:-.2};P.head.rotation.y=.5}
 if(s===7){K.g.position.set(-20,0,0);f={mouth:.5};}
 if(s===8){K.g.position.set(3,.02,22);K.g.rotation.y=.1;const q=ss(.12,.32,u),g=ss(.55,.75,u);fk={mouth:mix(0,.5,q),sad:q>.5?1:0,mw:.8,big:mix(1,1.36,back(q)),pup:mix(1,.45,q),br:mix(.6,1.3,q),ang:-.35*q,ly:.12,lx:.3*q};ka.forEach((a,j)=>a.rotation.z=(j?1:-1)*mix(1.45,.12,q));const d=ss(.62,.8,u);K.gaf.position.set(0,mix(.9,.2,d*d),mix(.8,.92,d));K.gaf.rotation.x=mix(-.45,0,d);const y=t<CAE-.5?2.0:2.0;llave.position.set(4.25,Math.max(.4,1.0-(u>.3?6*(u-.3)*(u-.3)*2:0)),22.6);K.up.rotation.z=.02*Math.sin(t*40)*q}
 if(s===9){K.g.position.set(-3.4,.23,25.3);K.g.rotation.y=-.1;ka.forEach((a,j)=>{a.rotation.x=-2.75;a.rotation.z=(j?-1:1)*.35});K.gaf.position.set(0,.9,.8);fk={mouth:.45,sad:1,big:1.15,br:1,ang:-.35,ly:.6,pup:.7};K.head.rotation.x=-.18;K.head.rotation.z=.07*Math.sin(t*8)}
 if(s===10){K.g.position.set(-3.4,.23,25.3);K.g.rotation.y=.35;dale(9);fk={mouth:habla(1),mw:1.2,br:.5,eye:.85}}
 P.g.visible=PC.visible;if(s>=9){P.g.position.set(3.6,.02,25.6);P.g.rotation.y=-.12;P.g.scale.setScalar(1);P.leg.forEach(l=>l.rotation.x=0);P.arm.forEach((a,j)=>{a.rotation.set(-1.15,0,(j?-1:1)*.55)});f={mouth:0,eye:.62,lx:-.7,br:.1,ang:.1};P.head.rotation.y=-.3;P.head.rotation.z=.04*Math.sin(t*4)}
 P.face(f);K.face(fk);
 // pieza que salta, humo, agua
 [[TOUCH,.9,.9,1.4],[GO,0,.9,1.6],[HITS[1],0,1,Z0(1)-2+D*.3],[HITS[3],0,1,Z0(3)-2+D*.3]].forEach(([t0,x,y,z],n)=>{for(let i=0;i<12;i++){const m=chis[n*12+i],q=t-t0;m.visible=q>0&&q<.8;if(m.visible){m.position.set(x+m.v[0]*q,Math.max(.08,y+m.v[1]*q-10*q*q),z+m.v[2]*q);m.rotation.set(m.v[3]*q,m.v[3]*q,0)}}});chis[48].visible=chis[49].visible=false;
 for(let i=0;i<60;i++){const p=puffs[i];p.visible=false;if(i<20&&s===3){const q=(t*2.2+i/20)%1,sd=i%2?1:-1;const o=V(sd*1.05,.3,-1.4-q*2.2).applyEuler(PC.rotation).add(PC.position);p.visible=u>.12;p.position.copy(o);p.position.y+=q*1.2;p.scale.setScalar(.7+q*2);p.material.opacity=.6*(1-q)}
  if(i>=20){const n=(i-20)/8|0,a=(i%8)/8*6.283,t0=HITS[n];if(t0){const q=t-t0;if(q>0&&q<.8){p.visible=true;p.position.set(Math.cos(a)*(1+q*2.4),.4+q*1.5,Z0(n)-2.2+D*.4+Math.sin(a)*(1+q*2));p.scale.setScalar(1+q*2.4);p.material.opacity=.6*(1-q/.8)}}}}
 chor.forEach((m,i)=>{const q=(m.v[0]+t*.9)%1,a=i*2.4;m.visible=t<SPL||s>=9?s<9:true;m.visible=t<SPL;m.position.set(.4+Math.cos(a)*q*2.6,1+13*q*(1-q)*(.8+m.v[1]*.5),31+Math.sin(a)*q*2.6)});
 gor.forEach((m,i)=>{const q=t-SPL;if(q>0&&q<1.5){m.visible=true;m.position.set(.4+m.v[0]*q,Math.max(.6,1+m.v[1]*q-11*q*q),31+m.v[2]*q)}else if(t>SPL+1.2){const w=(m.v[0]*.1+1+t*.9+i*.07)%1;m.visible=i<34;const top=RK.position.y-1.8;if(s>=9)m.position.set(.4+(i%5-2)*.35,mix(top,1.1,w*w),31+(i%7-3)*.28);else{const a=i*2.4;m.position.set(.4+Math.cos(a)*w*2.8,1.2+9*w*(1-w),31+Math.sin(a)*w*2.8)}}else m.visible=false;m.scale.setScalar(t>SPL+1.2?.5:1)});
 pato.position.set(-1.9,1.35+.08*Math.sin(t*4)+(t>SPL&&t<SPL+1?3.2*Math.sin(Math.PI*(t-SPL)):0),28.9);pato.rotation.set(.1*Math.sin(t*3),.35+(t>SPL&&t<SPL+1?(t-SPL)*6.28:0),.1*Math.sin(t*4));
 C=[()=>({p:[mix(3.2,2.8,k),mix(9.4,8.8,k),mix(12.2,11.4,k)],q:[.05,1.55,-.6],f:55}),
 ()=>({p:[mix(5.6,5.2,k),mix(4.6,4.2,k),mix(6.6,5.9,k)],q:[mix(2.1,1.3,k),1.7,mix(-1.0,-.1,k)],f:52}),
 ()=>({p:[mix(-1.6,-1.8,k),mix(3.4,3.3,k),mix(9.0,8.3,k)],q:[-2.55,2.45,2],f:44}),
 ()=>({p:[mix(5.8,5.2,k),mix(2.2,2.1,k),mix(4.4,3.6,k)],q:[1.4,1.9,-1.9],f:50}),
 ()=>({p:[mix(5.8,5.0,k),mix(6.6,4.2,k),mix(27,33,k)],q:[-.2,mix(1.6,2.6,k),mix(5,20,ss(.2,1,k))],f:50}),
 ()=>({p:[mix(8.6,8.0,k),mix(3.0,3.4,k),mix(43,42,k)],q:[.3,mix(4.6,2.9,ss(0,.5,k)),29.5],f:50}),
 ()=>({p:[mix(6.4,6.0,k),mix(9.6,10.6,k),mix(16.4,16.8,k)],q:[1.5,1.3,3.4],f:50}),
 ()=>({p:[mix(-2.2,-.9,k),mix(6.6,7.2,k),mix(18.0,22.0,ss(0,.7,k))],q:[.4,mix(2.4,3.0,k),30.4],f:mix(52,42,k)}),
 ()=>({p:[mix(3.5,3.4,k),mix(3.4,3.3,k),mix(28.6,27.8,k)],q:[3.0,2.9,22],f:44}),
 ()=>({p:[mix(.8,.5,k),mix(3.4,3.1,k),mix(38.5,39.5,k)],q:[.2,mix(4.2,4.6,k),28],f:54}),
 ()=>({p:[mix(-.6,-.8,k),3.4,mix(34.5,34,k)],q:[-2.2,3.2,25.5],f:46})][s]();
 if(s===9||s===10){// cámara al otro lado: los personajes delante de la fuente
  K.g.position.set(-2.0,0.02,36.2);P.g.position.set(2.3,.02,36.4);K.g.rotation.y=s===9?.35:.55;P.g.rotation.y=-.3;C=s===9?{p:[mix(.7,.4,k),mix(3.1,2.9,k),mix(50,49.2,k)],q:[.15,mix(4.0,4.5,k),33],f:52}:{p:[mix(-.3,-.6,k),3.3,mix(45.6,45,k)],q:[-1.4,3.3,34],f:46}}
 for(const[q,a]of[[TOUCH,.22],[GO,.3],[SPL,.5],...HITS.map(h=>[h,.12])])if(t>q)sk+=a*Math.exp(-(t-q)*7);
 const fo=s<=3?0:s===4?mix(8,26,k):s===6?5:s===8?22:31;sun.position.set(12,17,fo+(s===1?10:9));sun.target.position.set(0,1,fo);
 key.position.set(mix(C.p[0],C.q[0],.35),C.p[1]+.6,mix(C.p[2],C.q[2],.35));key.intensity=s===8||s===2?7:12;
 cam.position.set(C.p[0]+sk*Math.sin(t*61),C.p[1]+sk*Math.sin(t*73+1),C.p[2]);cam.fov=C.f;cam.updateProjectionMatrix();cam.lookAt(...C.q);cam.rotateZ(sk*.12*Math.sin(t*47));
 r.render(S,cam)}
const capY={a:1560,b:1580,c:1560,d:1580,e:1600,f:1600,g:1540,h:1530,i:1560};
window.frame=(t)=>{t=Math.min(t,TOTAL-.001);renderAt(t);base2d(t,[[TOUCH,.35],[GO+.02,.4],[SPL,.5]],.14);subs(t,capY);if(t<T.i[0]-.1)pill(t,T.h[0]+.4,'Mándaselo ya',1660);firma()};
