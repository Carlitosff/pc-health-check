// ===== GAG "LOS TÁPERES" =====
S.background=new THREE.Color(0x8fb4e8);S.fog=new THREE.Fog(0xb9c8ee,40,120);r.toneMappingExposure=1.12;
S.add(new THREE.HemisphereLight(0xffffff,0x8a6a5a,1.55));
const sun=new THREE.DirectionalLight(0xfff0d8,2.1);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-12,right:12,top:14,bottom:-10,near:1,far:60});sun.shadow.bias=-.0006;sun.shadow.normalBias=.03;S.add(sun,sun.target);
const warm=new THREE.PointLight(0xffb060,18,26,1.5);S.add(warm);const key=new THREE.PointLight(0xfff0d8,8,20,1.5);S.add(key);
const IN=new THREE.Group(),EX=new THREE.Group();S.add(IN,EX);const LH=6.85,DW=2.15;
const wallM=mat(0xf0b98a,{roughness:.95}),wall2=mat(0xc4574a,{roughness:.9}),SNOWM=mat(0xf4f8ff,{roughness:.95});
// --- comedor
at(M(new THREE.BoxGeometry(20,.4,18),mat(0xb9784a)),0,-.2,-9,IN);for(let i=0;i<13;i++)at(M(new THREE.BoxGeometry(.05,.02,18),mat(0x8f5632),0),-9.5+i*1.55,.01,-9,IN);
const nc=m=>{m.castShadow=false;return m};
nc(at(M(new THREE.BoxGeometry(20,11,.4),wallM),0,5.5,-18,IN));for(const x of[-1,1]){nc(at(M(new THREE.BoxGeometry(.4,11,18),wallM),x*10,5.5,-9,IN));nc(at(M(new THREE.BoxGeometry(.5,1.6,18),mat(0xfff4e4)),x*9.9,.8,-9,IN))}nc(at(M(new THREE.BoxGeometry(20,1.6,.5),mat(0xfff4e4)),0,.8,-17.9,IN));
for(let i=0;i<9;i++)nc(at(M(new THREE.BoxGeometry(.9,9.4,.02),mat(0xf6c89c),0),-8.8+i*2.2,6.3,-17.78,IN));
const rug=M(new THREE.CylinderGeometry(3.4,3.4,.06,40),mat(0x2f8f8a));rug.scale.z=.7;at(rug,0,.04,-4,IN);const rug2=M(new THREE.CylinderGeometry(2.8,2.8,.08,40),mat(0xffe2a8));rug2.scale.z=.7;at(rug2,0,.04,-4,IN);
nc(at(M(new THREE.BoxGeometry(20,.4,18),mat(0xfff0dc)),0,11.2,-9,IN));for(let i=0;i<6;i++)nc(at(M(new THREE.BoxGeometry(20,.5,.5),mat(0xb9784a)),0,10.8,-1.5-i*3,IN));
// cuadros
[[1.2,7.2,0x6fa8dc],[4.2,6.7,0x7fb070],[-1.4,6.6,0xd88aa8]].forEach(([x,y,c],i)=>{at(box(2.1,2.5,.2,0x8a5430,.06),x,y,-17.6,IN);at(M(new THREE.PlaneGeometry(1.7,2.1),new THREE.MeshBasicMaterial({map:txt(170,210,(g,w,h)=>{g.fillStyle='#'+c.toString(16).padStart(6,'0');g.fillRect(0,0,w,h);g.fillStyle='#f0c09a';g.fillRect(50,80,70,70);g.fillStyle=['#4a2c1a','#e6e8f2','#ffc42e'][i];g.fillRect(44,58,82,32);g.fillStyle='#1a1020';g.fillRect(66,108,9,12);g.fillRect(96,108,9,12);g.fillStyle='#a03a48';g.fillRect(32,150,106,70);g.fillStyle='#7a2a24';g.fillRect(70,132,30,5)})}),0),x,y,-17.48,IN)});
// árbol
const tree=new THREE.Group();at(tree,7.2,0,-14.5,IN);const tb=[];{const g1=mat(0x238a4c,{flatShading:true}),g2=mat(0x2fa35c,{flatShading:true});[[2.4,2.8,2.0],[1.9,2.5,3.5],[1.3,2.1,4.9]].forEach(([q,h,y],i)=>at(M(new THREE.ConeGeometry(q,h,9),i%2?g2:g1),0,y,0,tree));at(M(new THREE.OctahedronGeometry(.45),new THREE.MeshBasicMaterial({color:0xffe066})),0,6.3,0,tree);for(let i=0;i<40;i++){const u=i/40,a=i*2.4,q=2.1*(1-u)+.15,c=[0xff4d5e,0xffc94a,0x46e0c8,0xff8a3a,0x7fa8ff][i%5],b=M(new THREE.SphereGeometry(.15,10,8),new THREE.MeshBasicMaterial({color:c}));at(b,Math.cos(a)*q,.95+u*4.6,Math.sin(a)*q,tree);const gg=glow(c,.9,.5);gg.position.copy(b.position);tree.add(gg);tb.push([gg,i])}for(const[x,z,c]of[[-1.8,1.4,0xd6313d],[.2,2.2,0x4f9fb0],[-3,.4,0xffc94a]]){at(box(1.2,1,1.2,c,.08),x,.5,z,tree);at(box(.22,1.04,1.24,0xffffff,.03),x,.5,z,tree)}}
// mesa
const mesa=new THREE.Group();at(mesa,0,0,-10,IN);at(box(8.4,.25,3.4,0xffffff,.1),0,2.0,0,mesa);at(box(8.5,.9,.1,0xd6313d,.04),0,1.65,1.72,mesa);for(let i=0;i<9;i++)at(box(.42,.42,.06,0xffffff,.03),-3.8+i*.95,1.6,1.79,mesa).rotation.z=.785;for(const x of[-3.7,3.7])at(box(.35,2,.35,0x8a5430,.08),x,.95,.9,mesa);
[[-3,.4],[1.9,1.0],[-1.7,.9]].forEach(([x,z],i)=>{at(M(new THREE.CylinderGeometry(.55,.4,.1,22),mat(0xffffff)),x,2.2,z,mesa);const c=croq();c.rotation.z=1.5;at(c,x,2.34,z,mesa)});for(const x of[-2.4,3.95]){at(M(new THREE.CylinderGeometry(.1,.1,1.1,10),mat(0xfff4e0)),x,2.6,-.6,mesa);at(glow(0xffc060,1.0,.8),x,3.3,-.6,mesa)}
// nevera llena de táperes
const LID=[0xe0453a,0x2b8fd0,0x3aa85a,0xffb52e,0xa04fc0,0xff7aa8];
const taper=(name,ci,w=2.0,h=.52,d=1.55)=>{const G=new THREE.Group();at(box(w,h*.78,d,0xf3f6ff,.1,{roughness:.25}),0,h*.39,0,G);at(box(w*.9,h*.5,d*.9,[0xe0a040,0xe06a4a,0xd9c08a,0x8a5a3a][ci%4],.06),0,h*.36,0,G);at(box(w+.12,h*.24,d+.12,LID[ci%6],.05),0,h*.88,0,G);if(name){const p=M(new THREE.PlaneGeometry(w*.92,h*.62),new THREE.MeshBasicMaterial({map:txt(460,74,(g,W_,H_)=>{g.fillStyle='#fffdf2';g.fillRect(0,0,W_,H_);g.fillStyle='#1b1436';g.font='900 56px Inter';g.textAlign='center';g.textBaseline='middle';const m=g.measureText(name).width;g.save();g.translate(W_/2,H_/2+4);g.scale(Math.min(1,430/m),1);g.fillText(name,0,0);g.restore()}),color:0xe8e8e8}),0);at(p,0,h*.4,d/2+.012,G)}return G};
const nev=new THREE.Group();at(nev,-6.2,0,-16.2,IN);{const c=mat(0x9fd8d0,{roughness:.35});at(box(4.4,8.2,.3,c,.1),0,4.1,-1.3,nev);for(const x of[-1,1])at(box(.3,8.2,2.8,c,.1),x*2.1,4.1,0,nev);for(const y of[.15,8.05])at(box(4.4,.3,2.8,c,.1),0,y,0,nev);at(M(new THREE.PlaneGeometry(4,7.8),new THREE.MeshBasicMaterial({color:0xfff6cf}),0),0,4.1,-1.1,nev);for(let f=0;f<6;f++){if(f)at(box(3.9,.08,2.2,0xffffff,.03),0,.3+f*1.28,-.1,nev);for(let i=0;i<2;i++)for(let j=0;j<2;j++){const m=taper('',f*3+i*2+j,1.75,.52,1.4);at(m,-.95+i*1.9,.36+f*1.28+j*.54,.25,nev)}}const dr=nev.dr=new THREE.Group();at(dr,-2.2,0,1.4,nev);at(box(4.4,8.1,.35,c,.12),2.2,4.1,0,dr);at(box(.2,1.8,.25,0xffffff,.08),3.9,4.6,.3,dr);nev.l=new THREE.PointLight(0xfff0b0,14,12,1.4);at(nev.l,0,5,2.6,nev);nev.h=glow(0xfff2b0,12,.35);at(nev.h,0,4.4,1.6,nev)}
// --- fachada y calle nevada
{const f=(w,h,x,y)=>{at(M(new THREE.BoxGeometry(w,h,.5),wall2),x,y,.25,EX);};f(8.5,14,-DW-4.25,7);f(8.5,14,DW+4.25,7);f(DW*2,14-LH,0,LH+(14-LH)/2);for(const x of[-1,1])at(box(.35,LH,.8,0xfff4e4,.08),x*(DW+.1),LH/2,.3,EX);at(box(DW*2+1,.4,.85,0xfff4e4,.08),0,LH+.12,.3,EX);at(box(DW*2+1.3,.25,1,SNOWM,.1),0,LH+.42,.35,EX);
 at(M(new THREE.BoxGeometry(90,.5,60),SNOWM),0,-.27,30.4,EX);at(box(5,.12,3,0x8d94b8,.05),0,.02,1.9,EX);at(box(3.2,.08,1.4,0x2f8f4c,.05),0,.1,1.6,EX);
 for(const x of[-5.4,5.4]){at(box(3,3.4,.3,0xfff4e4,.08),x,4.6,.5,EX);at(M(new THREE.PlaneGeometry(2.5,2.9),new THREE.MeshBasicMaterial({color:0xffd58a}),0),x,4.6,.67,EX);at(box(.14,2.9,.1,0xfff4e4,.02),x,4.6,.7,EX);at(box(2.5,.14,.1,0xfff4e4,.02),x,4.6,.7,EX);at(box(3.4,.4,.9,SNOWM,.15),x,2.8,.8,EX)}
 for(const x of[-3.3,3.3]){at(box(.6,.9,.6,0x2a2f50,.1),x,5.9,.9,EX);at(glow(0xffc470,3,.6),x,5.9,1.25,EX)}
 const co=M(new THREE.TorusGeometry(.7,.24,8,20),mat(0x2f9a4c));at(co,0,LH+1.6,.7,EX);at(box(.6,.3,.2,0xd6313d,.08),0,LH+.95,.85,EX);
 // casas de enfrente y arbolitos (se ven de lado)
 for(let i=0;i<10;i++){const s=i%2?1:-1,x=s*(13+R()*3),z=4+i*3.4;at(M(new THREE.CylinderGeometry(.25,.3,1.2,7),mat(0x7a4a2a)),x,.5,z,EX);at(M(new THREE.ConeGeometry(1.7,3.6,8),mat(0x2f8f5c,{flatShading:true})),x,2.6,z,EX);at(M(new THREE.ConeGeometry(1.1,1.6,8),SNOWM),x,3.9,z,EX)}
 [[-15,0xe9a94a],[-23,0x4f9fb0],[15,0xc95a7a],[23,0x7fb070]].forEach(([x,c])=>{at(box(7,9+Math.abs(x)*.1,6,c,.1),x,4.5,-1.5,EX);const rf=M(new THREE.ConeGeometry(5.6,3.2,4),SNOWM);rf.rotation.y=.785;at(rf,x,11.6,-1.5,EX)});
 for(let i=0;i<14;i++){const q=.5+R()*1.2,m=M(new THREE.SphereGeometry(q,12,8),SNOWM);m.scale.y=.4;at(m,(R()<.5?-1:1)*(4.5+R()*7),0,3+R()*12,EX)}}
// --- personajes
const P=hinge(mkPaco());S.add(P.g);const A=mkAbu();S.add(A.g);A.pot.visible=false;A.steam.forEach(q=>q.visible=false);
const esc=new THREE.Group();S.add(esc);for(const x of[-1,1])at(box(.18,4,.18,0xb9773e,.04),x*.7,2,0,esc);for(let i=0;i<5;i++)at(box(1.4,.14,.3,0xc98a4c,.04),0,.5+i*.72,0,esc);
const NM=['TURRÓN','ENSALADILLA','CROQUETAS','CANELONES','POR SI ACASO'],tp=NM.map((n,i)=>{const q=taper(n,[3,2,0,1,4][i]);S.add(q);return q}),th=.54;
const sopa=new THREE.Group();S.add(sopa);{const p=M(new THREE.LatheGeometry([[0,0],[.5,0],[.62,.1],[.95,.62],[1.0,.66],[.9,.62],[.58,.14],[0,.1]].map(q=>new THREE.Vector2(...q)),30),mat(0x3f7fd0,{side:THREE.DoubleSide,roughness:.3}));sopa.add(p);sopa.liq=M(new THREE.CylinderGeometry(.86,.86,.05,26),mat(0xffb52e,{roughness:.2,emissive:0x8a4a00,emissiveIntensity:.4}));at(sopa.liq,0,.52,0,sopa);for(let i=0;i<9;i++){const n=M(new THREE.TorusGeometry(.14,.035,6,12,4),mat(0xffe9a8),0);n.rotation.x=Math.PI/2;at(n,Math.cos(i*2.4)*.55*Math.sqrt(i/9),.04,Math.sin(i*2.4)*.55*Math.sqrt(i/9),sopa.liq)}}
const drops=Array.from({length:26},()=>{const m=M(new THREE.SphereGeometry(.11,8,8),mat(0xffb52e,{roughness:.2,emissive:0x8a4a00,emissiveIntensity:.4}),0);S.add(m);m.v=[(R()-.5)*7,2+R()*5,(R()-.3)*6];return m});
const cq=Array.from({length:16},()=>{const m=croq();m.scale.setScalar(1.5);S.add(m);m.v=[(R()-.5)*8,3+R()*6,(R()-.2)*7,R()*9,R()*9];return m});
const pan=new THREE.Group();S.add(pan);{const b=M(new THREE.CapsuleGeometry(.24,2.6,6,14),mat(0xd99a4a));pan.add(b);for(let i=0;i<5;i++){const q=box(.42,.09,.3,0xf6dca0,.03);at(q,0,-1+i*.5,.17,pan);q.rotation.z=.5}}
const nood=new THREE.Group();P.head.add(nood);for(let i=0;i<9;i++){const a=i*.7-.2,l=.5+R()*.7,m=M(new THREE.CapsuleGeometry(.05,l,4,6),mat(0xffe08a),0);at(m,Math.sin(a)*1.0,1.05-l/2,Math.cos(a)*.95,nood)}
const mano=taper('PARA MAÑANA',5);S.add(mano);
const stars=Array.from({length:18},()=>{const s=M(new THREE.OctahedronGeometry(.16),new THREE.MeshBasicMaterial({color:[0xffe066,0xffffff,0xff8ab0][Math.floor(R()*3)]}),0);S.add(s);s.a=R()*6.283;s.d=2+R()*3;s.h=R();return s});
const puffs=Array.from({length:32},()=>{const s=glow(0xffffff,1,0);s.material.blending=THREE.NormalBlending;S.add(s);return s});
const NS=500,sp=[],sa=new Float32Array(NS*3);for(let i=0;i<NS;i++)sp.push([R(),R(),R(),.6+R()*.8]);const sg=new THREE.BufferGeometry();sg.setAttribute('position',new THREE.BufferAttribute(sa,3));const snow=new THREE.Points(sg,new THREE.PointsMaterial({map:glowT,color:0xffffff,size:.24,transparent:true,opacity:.95,depthWrite:false}));snow.frustumCulled=false;S.add(snow);
// --- tiempos
const L3=[T.c[0]+.62,T.c[0]+1.75,T.c[0]+2.95],SOP=T.d[0]+.5,BUMP=T.e[0]+.95,SQ=T.f[0]+.15,TH=T.h[1]+.05,HIT=TH+.62;
const cuts=[0,T.b[0]-.05,T.c[0]-.08,T.d[0]-.08,T.e[0]-.08,T.f[0]-.06,T.g[0]-.06,T.h[0]-.12,TH,T.i[0]-.15,T.j[0]-.05];
window.EV={cuts,L3,SOP,BUMP,SQ,TH,HIT,SAL:T.g[0],NEV:cuts[1]};
const shot=t=>shotOf(cuts,t);
function renderAt(t){const s=shot(t),u=t-cuts[s],D=(cuts[s+1]??TOTAL)-cuts[s],k=cl(u/D);let C,sk=.012,f={},fa={eye:.85,br:.25},px=0,py=0,pz=-3,sway=.05,mode='stack';
 reset(P);reset(A);P.g.scale.set(1,1,1);A.g.visible=s!==4&&s!==5&&s!==6;A.g.position.set(-2.9,0,-4.6);esc.visible=s===3;mano.visible=false;nood.visible=false;pan.visible=false;P.g.visible=s!==1&&s!==7;mesa.visible=s!==1;nev.dr.rotation.y=0;
 const PA=P.arm,up=(q,a=.1)=>PA.forEach((m,j)=>{m.rotation.z=(j?1:-1)*(q+a*Math.sin(t*9+j*2))});
 const nT=2+L3.filter(q=>t>=q).length;
 // paso de puntillas
 const walk=(a=.35,w=9)=>P.leg.forEach((l,i)=>l.rotation.x=(i?1:-1)*a*Math.sin(t*w));
 if(s===0){pz=mix(-4.4,-3.1,k);walk();up(2.35);sway=.1;f={mouth:.35,mw:1.1,big:1.12,ly:.8,br:1,ang:-.3,lx:.2*Math.sin(t*5)};A.g.position.set(mix(-3.3,-2.5,k),0,mix(-6.0,-5.4,k));A.arm.forEach((a,j)=>{a.rotation.x=-1.35;a.rotation.z=(j?-1:1)*.12});A.head.rotation.z=.07*Math.sin(t*5)}
 if(s===1){nev.dr.rotation.y=-1.95*back(lin(.0,.45,u));A.g.position.set(-2.9,0,-13.6);A.g.rotation.y=-.12;A.arm[0].rotation.z=-1.25;A.arm[1].rotation.x=-.3;A.head.rotation.z=.06*Math.sin(t*6);fa={mouth:.5,mw:1.2,eye:.9,br:.8}}
 if(s===2){pz=-3.1;up(2.35,.06);const lq=L3.map(q=>t>q?Math.exp(-(t-q)*7):0),z=Math.max(...lq);P.g.scale.set(1+.13*z,1-.2*z,1+.13*z);sway=.08+.12*z;f={mouth:mix(.25,1.1,z),mw:1.1,big:mix(1.12,1.32,z),ly:.85,br:mix(.8,1.2,z),ang:-.3,pup:mix(1,.6,z),lx:-.4};A.g.position.set(-3.05,0,-4.7);A.g.rotation.y=.9;const nx=L3.find(q=>q>t)??9e9,q=lin(nx-.5,nx-.34,t);A.arm.forEach(a=>a.rotation.x=nx<9e8&&nx-t<.5?mix(-.6,-2.6,q):-.8);fa={mouth:0,eye:.85,br:.2}}
 if(s===3){pz=-3.1;up(2.35,.05);f={mouth:.3,big:1.2,ly:1,br:1,ang:-.3,pup:.8};const w=back(lin(SOP-.4,SOP,t));A.g.position.set(-2.45,3.3,-3.2);A.g.rotation.y=1.0;A.arm.forEach((a,j)=>{a.rotation.x=mix(-1.75,-1.35,w);a.rotation.z=(j?-1:1)*.1});A.head.rotation.x=.12;esc.position.set(-2.45,0,-3.6);esc.rotation.set(0,1.0,0);sway=.05;fa={eye:.85,br:.3}}
 if(s===4){const q=lin(T.e[0]-.05,BUMP,t);pz=t<BUMP?mix(-3.2,-1.0,q):-1.0-.9*(1-Math.exp(-(t-BUMP)*7));if(t<BUMP)walk();up(2.35);const z=t>BUMP?Math.exp(-(t-BUMP)*5):0;sway=.06+.25*z;P.up.rotation.x=-.08*z;f=t<BUMP?{mouth:0,big:1.1,ly:.3,br:.6}:t<BUMP+.35?{mouth:1,big:1.3,pup:.5,br:1.2,ang:-.3,ly:.6}:{mouth:0,sad:1,big:1.12,ly:1,eye:.9,ang:.35}}
 if(s===5){const q=back(lin(SQ,SQ+.35,t)),e=ss(SQ+.4,cuts[6]-.05,t);pz=mix(-1.9,2.7,e);py=-.78*cl(q,0,1.05);P.leg.forEach((l,i)=>l.rotation.x=(i?1:-1)*(1.45*q+.12*Math.sin(t*16)*(e>0&&e<1?1:0)));up(1.75,.05);sway=.05;P.g.rotation.y=.0;f={mouth:.55,mw:1.35,ang:.45,br:-.3,big:1.1,ly:.75}}
 if(s===6){pz=4.2;const q=back(lin(0,.3,u));py=mix(-.78,0,q);P.leg.forEach((l,i)=>l.rotation.x=(i?1:-1)*1.45*(1-q));up(mix(1.75,2.6,q),.15);sway=.07;f={mouth:1.05,mw:1.25,big:1.1,br:.8}}
 if(s===7){pz=4.4;px=1.3;P.g.rotation.y=0;up(2.35,.05);f={mouth:.7,mw:1.2,br:.6};A.g.visible=true;A.g.position.set(-.35,.1,.75);const q=ss(T.h[0]+.8,T.h[0]+1.0,t);A.g.rotation.z=-.04;A.arm[1].rotation.set(mix(-.8,-.4,q),0,mix(.2,2.5,q));A.arm[0].rotation.z=-1.1*(1-q);A.head.rotation.z=.07*Math.sin(t*6);fa={mouth:t<T.h[1]&&Math.sin(t*22)>-.2?.75:.15,mw:.9,eye:1,br:.6};pan.visible=true}
 if(s===8){pz=4.4;px=0;A.g.position.set(-.35,.1,.75);A.g.visible=true;const z=lin(HIT,HIT+.35,t);mode=t<HIT?'stack':'boom';up(mix(2.35,2.9,z),.1+.2*z);const a=t-HIT;if(t<HIT){const w=lin(TH+.1,HIT-.15,t);f={mouth:.8*(1-w)+.5*w,mw:1.1,big:mix(1.1,1.32,w),lx:0,ly:mix(0,1,w),br:1,pup:mix(1,.55,w),ang:-.3*w};A.arm[1].rotation.x=mix(-2.8,-1.2,lin(0,.12,u))}else{py=-.55*ss(.1,.3,a);P.leg.forEach((l,i)=>{l.rotation.x=-1.4*ss(.1,.3,a);l.rotation.z=(i?1:-1)*.3});f=a<.55?{mouth:1.3,big:1.35,pup:.45,br:1.2,ang:-.3,ly:.6}:{mouth:0,sad:1,eye:.55,big:1.05}}pan.visible=true;sway=.05}
 if(s>=9){mode='mesa';px=0;pz=-12.6;py=.15;nood.visible=true;A.g.position.set(s===10?2.35:2.9,.15,s===10?-12.2:-12.5);A.g.rotation.y=-.35;P.head.rotation.z=.05*Math.sin(t*2);f={mouth:0,sad:1,eye:.62,big:1.05,ly:-.1,lx:.0};A.head.rotation.z=.08*Math.sin(t*6);A.arm.forEach((a,j)=>{a.rotation.x=-.9});
  if(s===10){const q=back(lin(.0,.28,u));mano.visible=true;mano.position.set(mix(4.5,1.1,q),2.42,mix(-9.4,-9.3,q));mano.rotation.set(0,-.12,.04*Math.sin(t*8));mano.scale.setScalar(.82);A.arm.forEach((a,j)=>{a.rotation.x=-1.5;a.rotation.z=j?-.1:-.35});const e=ss(.2,.4,u);f={mouth:e*.9,big:mix(1.05,1.4,back(e)),eye:mix(.62,1,e),pup:mix(1,.45,e),br:e*1.2,ang:-.3*e,lx:.45*e,ly:-.35*e,sad:1}}}
 P.g.position.set(px,py,pz);P.face(f);A.face(fa);
 // torre
 const top=[px,py+4.38*P.g.scale.y,pz];const off=i=>[Math.sin(t*3.1+i*.45)*sway*(i+1)*.55,Math.cos(t*2.3+i*.5)*sway*(i+1)*.28];
 tp.forEach((m,i)=>{m.visible=s!==1&&s!==7;m.scale.setScalar(1);m.rotation.set(0,0,0);if(mode==='stack'){const o=off(i);let x=top[0]+o[0],y=top[1]+i*th,z=top[2]+o[1];m.rotation.set(0,(i%2?.1:-.08),-Math.cos(t*3.1+i*.45)*sway*.5);const l=L3[i-2];if(i>=2&&t<l){const q=lin(l-.45,l,t);m.visible=s===2&&q>0;const a=[-2.3,3.6,-4.0];x=mix(a[0],x,q);y=mix(a[1],y,q)+Math.sin(q*Math.PI)*1.9;z=mix(a[2],z,q);m.rotation.z+=(1-q)*2.2;m.rotation.x=(1-q)*1.2}else if(i<2)m.visible=s!==1&&s!==7;m.position.set(x,y,z)}
  else if(mode==='boom'){const q=t-HIT,o=off(i),v=[[3.4,2.5,1],[-4.2,3.5,1.5],[4.6,4.2,.5],[-3.3,5,2.5],[1.6,6,3.2]][i];m.position.set(top[0]+o[0]+v[0]*q,Math.max(.05,4.38+i*th+v[1]*q-11*q*q),top[2]+v[2]*q);const g=m.position.y>.06?1:.25;m.rotation.set(q*3*(i%2?1:-1)*g,q*2*g,q*4*(i%2?-1:1)*g)}
  else{m.position.set([-3.3,-3.2,-3.4,3.2,3.3][i],2.13+[0,th,2*th,0,th][i],-10.6);m.rotation.y=[.1,-.1,.15,-.1,.1][i];if(i>=3&&s>=9)m.visible=false}});
 // sopa
 sopa.visible=s>=3&&s!==7;sopa.scale.setScalar(1);sopa.rotation.set(0,0,0);{const o=off(5);const sl=.18*Math.sin(t*7)*(s===3||s===4?1:.6);sopa.liq.rotation.set(sl,0,sl*.8);sopa.liq.visible=true;if(mode==='stack'){let y=top[1]+5*th;const h=s===3?1-lin(SOP-.35,SOP,t):0;sopa.position.set(top[0]+o[0]-h*.7,y+h*h*1.1,top[2]+o[1])}else if(mode==='boom'){const q=t-HIT,e=lin(0,.62,q);sopa.position.set(px+o[0]*(1-e)+Math.sin(e*Math.PI)*.5,mix(7.1,py+4.95,e*e)+Math.sin(e*Math.PI)*1.0,pz);sopa.rotation.z=Math.PI*e;sopa.liq.visible=e<.5}else{sopa.position.set(px,py+4.95,pz);sopa.rotation.z=Math.PI+.1;sopa.rotation.x=.0;sopa.liq.visible=false}}
 // gotas y croquetas al aire
 drops.forEach(m=>{const q=t-HIT-.18;const z=s===3?t-SOP:-1;m.visible=(s===8&&q>0);if(s===3&&z>0&&z<.5&&m.v[0]>2.0){m.visible=true;m.position.set(px+m.v[0]*.25*z*3,top[1]+3.3+m.v[1]*.4*z*3-6*z*z,pz+m.v[2]*z)}else if(m.visible)m.position.set(px+m.v[0]*q,Math.max(.05,6+m.v[1]*q-11*q*q),pz+m.v[2]*q)});
 cq.forEach(m=>{const q=t-HIT-.05;m.visible=s===8&&q>0;if(m.visible){m.position.set(px+m.v[0]*q,Math.max(.1,6+m.v[1]*q-11*q*q),pz+m.v[2]*q);m.rotation.set(m.v[3]*q,0,m.v[4]*q)}});
 // pan
 if(s===7){const q=ss(T.h[0]+.8,T.h[0]+1.0,t);const sx=A.g.position.x+.92,sy=2.25,a=mix(.6,2.5,q);pan.position.set(sx+Math.sin(a)*1.35,sy-Math.cos(a)*1.35,1.5);pan.rotation.set(0,0,mix(.3,-.9,q)+.06*Math.sin(t*14))}
 if(s===8){const q=lin(TH+.03,HIT,t),a=t-HIT;if(a<0){pan.position.set(mix(.6,px+.2,q),mix(4,6.6,q)+Math.sin(q*Math.PI)*1.6,mix(1.5,pz-.7,q));pan.rotation.set(q*9,0,.5)}else{pan.position.set(px+.2-2.4*a,Math.max(.3,6.6+4*a-11*a*a),pz-.7+1.6*a);pan.rotation.set(9+a*8,0,.5+a*3)}}
 stars.forEach(m=>{const z=t-BUMP;if(s===4){m.visible=z>0&&z<.55;const q=1-Math.exp(-z*6);m.position.set(px+Math.cos(m.a)*m.d*q,LH-.2+Math.sin(m.a)*m.d*q*.45,1);m.rotation.set(t*5,t*4,0);m.scale.setScalar(1.5*Math.max(.01,1-z/.55));return}m.visible=s===6&&u>.05;if(m.visible){const q=1-Math.exp(-(u-.05)*4);m.position.set(px+Math.cos(m.a)*m.d*q*1.2,3+m.h*4*q+1.2*q,pz-1+Math.sin(m.a)*m.d*q*.4);m.rotation.set(t*5,t*4,0);m.scale.setScalar(1.3*(1-.4*k))}});
 puffs.forEach((p,i)=>{const n=i>>4,a=(i%16)/16*6.283,t0=n?HIT+.28:HIT,q=t-t0;p.visible=s===8&&q>0&&q<.8;if(p.visible){const d=.5+3*(1-Math.exp(-q*4));p.position.set(px+Math.cos(a)*d,n?.4+q:6.4+Math.sin(a)*d*.6,pz+(n?Math.sin(a)*d*.7:-.6));p.scale.setScalar(1+q*2);p.material.opacity=.55*(1-q/.8)}});
 tb.forEach(([m,i])=>m.material.opacity=.3+.4*(Math.sin(t*6+i*1.7)>0));
 C=[()=>({p:[mix(1.5,1.1,k),mix(3.0,2.9,k),mix(4.0,4.3,k)],q:[-.45,3.15,-4],f:52}),
 ()=>({p:[mix(-2.4,-3.6,k),mix(3.6,4.0,k),mix(-3.4,-5.2,k)],q:[-5.0,3.5,-15.6],f:56}),
 ()=>({p:[mix(1.0,.6,k),mix(3.4,4.4,k),mix(4.0,5.2,k)],q:[-.5,mix(3.7,4.6,k),-3.3],f:52}),
 ()=>({p:[mix(3.7,3.2,k),mix(9.0,8.3,k),mix(3.4,2.9,k)],q:[-.75,5.7,-3.1],f:56}),
 ()=>({p:[mix(1.4,1.0,k),mix(3.6,3.9,k),mix(9.8,9.0,k)],q:[0,4.05,0],f:50}),
 ()=>({p:[mix(5.6,5.0,k),mix(2.8,3.0,k),mix(9.0,10.4,k)],q:[mix(.2,0,k),mix(3.3,3.0,k),mix(0,2.2,k)],f:52}),
 ()=>({p:[mix(-1.6,-1.0,k),mix(1.9,1.7,k),mix(14.4,13.6,k)],q:[0,4.0,4],f:48}),
 ()=>({p:[mix(-1.5,-1.0,k),mix(3.3,3.2,k),mix(9.2,8.0,k)],q:[mix(.35,.3,k),3.35,1],f:48}),
 ()=>({p:[mix(-5.6,-4.4,k),mix(3.2,2.7,k),mix(13.6,12.2,k)],q:[0,mix(4.5,2.9,ss(HIT-cuts[8],HIT-cuts[8]+.45,u)),4],f:52}),
 ()=>({p:[mix(.2,.35,k),mix(4.3,4.2,k),mix(-3.0,-3.9,k)],q:[1.05,3.2,-12],f:51}),
 ()=>({p:[mix(.4,.45,k),mix(4.2,4.1,k),mix(-4.2,-4.6,k)],q:[1.15,3.1,-12],f:51})][s]();
 for(const q of[...L3,BUMP,HIT])if(t>q)sk+=(q===HIT?.4:.16)*Math.exp(-(t-q)*8);
 const ins=s<=3||s>=9;EX.visible=!ins||s===0;EX.visible=!ins;IN.visible=true;snow.visible=!ins;const F=s===1?-13:s>=9?-11:s>=5?4:-2;sun.position.set(5,16,F+13);sun.target.position.set(0,2,F);sun.castShadow=true;
 warm.position.set(s===1?1:-5,6,s===1?-11:s>=9?-8:-9);warm.intensity=ins?14:s===4||s===5?18:8;if(!ins)warm.position.set(1,5,-6);key.position.set(C.p[0]*.6,C.p[1]+.6,mix(C.p[2],C.q[2],.35));key.intensity=s>=9?4:s===8||s===6?6:9;
 cam.position.set(C.p[0]+sk*Math.sin(t*61),C.p[1]+sk*Math.sin(t*73+1),C.p[2]);cam.fov=C.f;cam.updateProjectionMatrix();cam.lookAt(...C.q);cam.rotateZ(sk*.12*Math.sin(t*47));
 if(snow.visible){for(let i=0;i<NS;i++){const q=sp[i];sa[i*3]=cam.position.x+((q[0]*30+t)%30)-15;sa[i*3+1]=14-((q[1]*16+t*2.2*q[3])%16);sa[i*3+2]=.9+q[2]*14}sg.attributes.position.needsUpdate=true}
 r.render(S,cam)}
const capY={a:1520,b:1520,c:1640,d:1690,e:1560,f:1560,g:1560,h:1560,i:1500,j:1640};
window.frame=(t)=>{t=Math.min(t,TOTAL-.001);renderAt(t);base2d(t,[[HIT,.7]],.2);subs(t,capY);if(t<cuts[10])pill(t,T.i[0]+.5,'Pásaselo a tu madre',1660);firma()};
