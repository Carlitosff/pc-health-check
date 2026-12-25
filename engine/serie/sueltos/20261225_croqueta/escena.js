// ===== TRUCO "LA CROQUETA IMPOSIBLE" =====
S.background=new THREE.Color(0x7cc4f2);S.fog=new THREE.Fog(0xbfe2f8,45,130);r.toneMappingExposure=1.08;
S.add(new THREE.HemisphereLight(0xeaf6ff,0xb8a898,1.6));
const sun=new THREE.DirectionalLight(0xfff0cf,2.7);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-13,right:13,top:14,bottom:-12,near:1,far:70});sun.shadow.bias=-.0006;sun.shadow.normalBias=.03;S.add(sun,sun.target);
const key=new THREE.PointLight(0xfff4e0,8,22,1.5);S.add(key);const bl=new THREE.PointLight(0xfff0d0,10,14,1.4);S.add(bl);
const SNOWM=mat(0xf4f8ff,{roughness:.95}),FAC=mat(0xf2a33c,{roughness:.9}),WH=mat(0xfff6e8),TILE=mat(0xffffff,{roughness:.35,map:txt(256,256,(g)=>{g.fillStyle='#e8fbfa';g.fillRect(0,0,256,256);for(let y=0;y<4;y++)for(let x=0;x<4;x++){g.fillStyle=(x+y)%2?'#6fd0cb':'#a5e6e0';g.fillRect(x*64+3,y*64+3,58,58)}})});TILE.map.wrapS=TILE.map.wrapT=THREE.RepeatWrapping;TILE.map.repeat.set(2,2);
const nc=m=>{m.castShadow=false;return m},EX=new THREE.Group();S.add(EX);
at(M(new THREE.BoxGeometry(120,.5,90),SNOWM),0,-.25,45,EX);
// fachada fija
for(const x of[-1,1]){at(M(new THREE.BoxGeometry(9,8,.5),FAC),x*7.2,4,-.25,EX);at(box(2.6,3.2,.3,WH,.08),x*6.6,4.2,.05,EX);at(M(new THREE.PlaneGeometry(2.1,2.7),new THREE.MeshBasicMaterial({color:0x9ed8f0}),0),x*6.6,4.2,.22,EX);at(box(.14,2.7,.1,WH,.02),x*6.6,4.2,.26,EX);at(box(2.1,.14,.1,WH,.02),x*6.6,4.2,.26,EX);for(const y of[-1,1])at(box(.9,3.2,.2,0x2f8f8a,.06),x*6.6+y*1.75,4.2,.1,EX);at(box(3,.35,.8,SNOWM,.14),x*6.6,2.6,.35,EX)}
at(M(new THREE.BoxGeometry(23.4,3.4,.5),FAC),0,9.7,-.25,EX);at(box(23.8,.4,1.0,WH,.08),0,8.15,.05,EX);at(box(24.4,1.0,2.4,0xc4503a,.1),0,11.7,.3,EX);at(box(24.4,.55,2.6,SNOWM,.24),0,12.35,.35,EX);for(let i=0;i<14;i++)at(M(new THREE.ConeGeometry(.12,.5+R()*.8,6),mat(0xe8f6ff,{roughness:.1})),-11+i*1.7,11,1.4,EX).rotation.x=Math.PI;
for(let i=0;i<12;i++){const s=i%2?1:-1,x=s*(12+R()*10),z=3+i*3;at(M(new THREE.CylinderGeometry(.3,.35,1.4,7),mat(0x7a4a2a)),x,.6,z,EX);at(M(new THREE.ConeGeometry(2,4.4,8),mat(0x2f9f62,{flatShading:true})),x,3.2,z,EX);at(M(new THREE.ConeGeometry(1.2,1.8,8),SNOWM),x,4.7,z,EX)}
for(let i=0;i<9;i++){const q=1+R()*1.4,m=M(new THREE.SphereGeometry(q,14,10),SNOWM);m.scale.y=.35;at(m,(R()<.5?-1:1)*(6+R()*7),0,2+R()*14,EX)}
const MU=new THREE.Group();at(MU,0,0,34,EX);for(let i=0;i<9;i++){const w=5+R()*4,h=7+R()*9,m=at(M(new THREE.BoxGeometry(w,h,5),mat([0xe0725a,0x4f9fb0,0xc95a7a,0x7fb070,0x6f8fd0][i%5]),0),-32+i*8,h/2,R()*4,MU);at(M(new THREE.BoxGeometry(w+.6,.8,5.6),SNOWM,0),m.position.x,h+.3,m.position.z,MU);for(let a=0;a<3;a++)for(let b=0;b<Math.floor(h/2.4);b++)at(M(new THREE.BoxGeometry(.9,1.2,.1),mat(0xfff0b8),0),m.position.x-1.6+a*1.6,1.6+b*2.3,m.position.z-2.55,MU)}
const nube=[];for(let i=0;i<7;i++){const n=new THREE.Group();for(let j=0;j<4;j++){const q=M(new THREE.SphereGeometry(1.6+R()*1.5,14,10),new THREE.MeshBasicMaterial({color:0xffffff,fog:false}),0);at(q,j*2-3,R()*.8,0,n)}at(n,-30+i*11,22+R()*9,40,S);nube.push(n)}
// pared que cae (gira por la base)
const PW=new THREE.Group();S.add(PW);{const b=(w,h,x,y)=>{at(M(new THREE.BoxGeometry(w,h,.38),FAC),x,y,-.19,PW);at(M(new THREE.BoxGeometry(w,h,.12),TILE),x,y,-.44,PW)};b(5.4,1.6,0,.8);b(5.4,1.7,0,7.15);for(const x of[-1,1])b(.9,4.7,x*2.25,3.95);for(const x of[-1,1])at(box(.22,5,.7,WH,.05),x*1.86,3.95,-.2,PW);at(box(4,.24,.75,WH,.05),0,1.56,-.2,PW);at(box(4,.24,.7,WH,.05),0,6.36,-.2,PW)}
const vid=new THREE.Group();PW.add(vid);at(M(new THREE.BoxGeometry(3.6,4.7,.08),mat(0xc9ecf2,{roughness:.3})),0,3.95,-.12,vid);at(box(.16,4.7,.14,WH,.03),0,3.95,-.07,vid);for(const y of[3.1,4.8])at(box(3.6,.14,.14,WH,.03),0,y,-.07,vid);
// cuarto de baño
const BA=new THREE.Group();S.add(BA);const T2=TILE.clone();T2.map=TILE.map.clone();T2.map.repeat.set(5,5);nc(at(M(new THREE.BoxGeometry(11,8,.3),T2),0,4,-8,BA));for(const x of[-1,1])nc(at(M(new THREE.BoxGeometry(.3,8,8),T2),x*4.6,4,-4,BA));nc(at(M(new THREE.BoxGeometry(11,.3,8),mat(0xf4efe6)),0,8,-4,BA));at(M(new THREE.BoxGeometry(11,.1,8.2),mat(0x3f8f9a)),0,.02,-4,BA);
at(M(new THREE.CylinderGeometry(1.6,1.6,.1,30),mat(0xff9ab8)),0,.12,-1.4,BA);
{const w=mat(0xffffff,{roughness:.2});const tub=new THREE.Group();at(tub,0,0,-4.6,BA);at(box(6,2.0,2.9,w,.6),0,1.15,0,tub);at(box(6.3,.28,3.2,w,.14),0,2.1,0,tub);for(const x of[-2.3,2.3])for(const z of[-1,1])at(M(new THREE.SphereGeometry(.26,12,10),mat(0xffc94a,{metalness:.5,roughness:.3})),x,.2,z,tub);const e=mat(0xffffff,{roughness:.6});for(let i=0;i<46;i++){const q=.25+R()*.35;at(M(new THREE.SphereGeometry(q,12,10),e),-2.6+R()*5.2,2.25+R()*.25,-1.1+R()*2.3,tub)}
 const c=mat(0xffc94a,{metalness:.6,roughness:.25});at(M(new THREE.CylinderGeometry(.09,.09,5,10),c),2.7,4.6,-1.2,tub);at(M(new THREE.CylinderGeometry(.09,.09,2.2,10),c),1.7,7,-1.2,tub).rotation.z=Math.PI/2;at(M(new THREE.CylinderGeometry(.6,.35,.25,18),c),.6,6.85,-1.2,tub)}
const pato=new THREE.Group();BA.add(pato);{const y=mat(0xffd21e,{roughness:.35});const b=M(new THREE.SphereGeometry(.42,16,12),y);b.scale.set(1.2,.8,.9);pato.add(b);at(M(new THREE.SphereGeometry(.28,14,12),y),-.3,.45,0,pato);at(box(.26,.1,.2,0xff7a1e,.04),-.62,.42,0,pato);for(const z of[-1,1])at(M(new THREE.SphereGeometry(.045,8,8),mat(0x1a1020)),-.48,.52,z*.17,pato)}
const gota=Array.from({length:40},()=>{const m=M(new THREE.CapsuleGeometry(.025,.3,3,5),new THREE.MeshBasicMaterial({color:0xdff6ff}),0);BA.add(m);m.v=[R()-.5,R(),R()-.5];return m});
const cort=new THREE.Group();S.add(cort);{const a=mat(0xff6f91,{roughness:.8}),b=mat(0xfff2f5,{roughness:.8});for(let i=0;i<16;i++)at(M(new THREE.CylinderGeometry(.32,.32,6.4,10),i%2?a:b),i*.56,3.6,0,cort)}const barra=M(new THREE.CylinderGeometry(.08,.08,9,8),mat(0xd8dcec,{metalness:.6}),0);barra.rotation.z=Math.PI/2;at(barra,0,6.9,-2.6,BA);
// personajes
const P=hinge(mkPaco()),D=hinge(mkDri()),A=mkAbu(),F=mkPes();[P,D,A,F].forEach(q=>S.add(q.g));
{const Y=mat(0xffc21e,{roughness:.4});const d=M(new THREE.SphereGeometry(.95,24,12,0,6.3,0,1.5),Y);d.scale.y=.8;at(d,0,.58,0,F.head);const br=M(new THREE.CylinderGeometry(1.25,1.38,.12,26),Y);at(br,0,.62,-.08,F.head);const esp=box(.7,.45,.5,0xffe066,.12);at(esp,0,-1.55,.2,F.arm[1])}
const nieve=[];for(const q of[P,D]){const m=new THREE.Group();q.head.add(m);[[0,-.02,.9,.24],[.45,.42,.72,.2],[-.5,-.4,.72,.24],[.3,-.55,.75,.2]].forEach(([x,y,z,s])=>at(M(new THREE.SphereGeometry(s,10,8),SNOWM),x,y,z,m));m.visible=false;q.nv=m}
// plato y croqueta
const pl=new THREE.Group();S.add(pl);at(M(new THREE.CylinderGeometry(.75,.5,.14,28),mat(0x3f7fd0,{roughness:.3})),0,.07,0,pl);at(M(new THREE.CylinderGeometry(.6,.6,.03,28),mat(0xffffff)),0,.15,0,pl);const CR=croq();CR.scale.setScalar(2.1);S.add(CR);const cg=glow(0xffd070,2.6,.35);S.add(cg);
// pizarra
const piz=new THREE.Group();S.add(piz);at(box(3.7,3.5,.16,0x8a5430,.06),0,2.7,0,piz);for(const x of[-1,1]){const l=box(.16,4.4,.16,0x8a5430,.04);at(l,x*1.3,1.9,-.25,piz);l.rotation.z=x*-.08}
const pzT=[0,1,2,3].map(n=>txt(660,620,(g,w,h)=>{g.fillStyle='#1f4a3c';g.fillRect(0,0,w,h);g.textBaseline='middle';[['1','TALONES','A LA PARED'],['2','PIERNAS','RECTAS'],['3','¡CÓGELA!','']].forEach(([a,b,c],i)=>{const on=i<n;g.globalAlpha=on?1:.0;const y=110+i*200;g.fillStyle='#ffd936';g.font='900 130px Inter';g.fillText(a,34,y);g.fillStyle='#fff';g.font='900 68px Inter';g.fillText(b,150,c?y-36:y);g.fillText(c,150,y+38)})}));
const pzM=new THREE.MeshBasicMaterial({map:pzT[0],color:0xe6e6e6});at(M(new THREE.PlaneGeometry(3.35,3.15),pzM,0),0,2.7,.09,piz);
// flechas
const flecha=(c)=>{const G=new THREE.Group(),m=new THREE.MeshBasicMaterial({color:c});at(M(new THREE.BoxGeometry(.32,.32,1.1),m,0),0,0,.3,G);const p=M(new THREE.ConeGeometry(.48,.75,4),m,0);p.rotation.x=-Math.PI/2;p.rotation.y=0;at(p,0,0,-.6,G);S.add(G);return G};const f1=flecha(0xff2e55),f2=flecha(0xff2e55),f3=flecha(0x18b85a);
const equis=new THREE.Group();S.add(equis);for(const a of[-1,1]){const m=box(.28,1.7,.28,new THREE.MeshBasicMaterial({color:0xff2e2e}),.05);m.rotation.x=a*.785;equis.add(m)}
const puffs=Array.from({length:4*18},()=>{const s=glow(0xffffff,1,0);s.material.blending=THREE.NormalBlending;S.add(s);return s});
const casc=Array.from({length:26},()=>{const m=box(.2+R()*.3,.2+R()*.2,.2,R()<.5?FAC:0xffffff,.03);S.add(m);m.v=[(R()-.5)*8,3+R()*5,R()*5,R()*8];return m});
// --- tiempos
const FA=T.d[1]+.05,FD=T.f[1]+.02,GB=[T.h[0]+.12,T.h[0]+.5,T.h[0]+.88],BU=T.i[0]+.55,CA=T.i[0]+1.95,PK=T.j[0]+.45,VE=T.k[0]+.35;
const TAL=T.b[0]+1.0,REC=T.c[0]+.75,COR=T.l[1]+.1;
const cuts=[0,T.b[0]-.06,T.c[0]-.05,T.d[0]-.05,T.e[0]-.08,T.f[0]-.08,T.g[0]-.1,T.h[0]-.05,T.i[0]-.08,T.j[0]-.1,T.k[0]-.08,T.l[0]-.15];
window.EV={cuts,TAL,REC,FA,FD,GB,BU,CA,PK,VE,COR};const shot=t=>shotOf(cuts,t);
const ZT=1.38; // punta del pie con los talones en la pared
// cuerpo rígido que cae hacia delante girando por la punta de los pies
const cae=(Q,th,x=0,zt=ZT)=>{Q.g.rotation.x=th;Q.g.position.set(x,.6*Math.sin(th),zt-.6*Math.cos(th))};
const flop=(t,t0)=>{const q=cl((t-t0+.42)/.42);return 1.5*q*q*q};
function renderAt(t){const s=shot(t),u=t-cuts[s],Du=(cuts[s+1]??TOTAL)-cuts[s],k=cl(u/Du);let C,sk=.012,f={},fd={},fa={eye:.85,br:.25},ff={};
 [P,D,A,F].forEach(reset);P.nv.visible=D.nv.visible=false;const pa=P.arm,da=D.arm;const caida=s>=9||t>=CA;
 const th=t<BU+.45?0:t<CA?1.571*Math.pow(lin(BU+.45,CA,t),2.6):1.571+.03*Math.exp(-(t-CA)*8)*Math.sin((t-CA)*40);PW.rotation.x=th+(t>BU&&t<BU+.45?.03*Math.sin(t*50)*Math.exp(-(t-BU)*3):0);vid.visible=th<.12;
 BA.visible=t>BU||s>=9;cort.visible=s>=9;MU.visible=s===9||s===6||s===7||s===5;
 D.g.visible=s===5;A.g.visible=s===0||s===3||s===5||s===8;A.g.position.set(3.7,0,1.7);A.g.rotation.y=-.35;A.pot.position.y=1.35;A.arm.forEach((a,j)=>{a.rotation.x=-1.05;a.rotation.z=(j?-1:1)*.1});steamUp(A,t);
 piz.visible=s<=3||s===8;piz.position.set(s===1||s===2?-2.4:-3.75,0,s===1||s===2?.75:1.3);piz.scale.setScalar(s===1||s===2?.74:1);piz.rotation.y=s===1||s===2?.06:.3;pzM.map=pzT[s===0?0:s===1?(u>.12?1:0):s===2?(u>.12?2:1):3];
 F.g.visible=s>=8;let plp=[0,.02,2.35],cr=null;f1.visible=f2.visible=f3.visible=equis.visible=false;P.g.position.set(0,0,.78);
 const flap=(ar,q,w=22)=>ar.forEach((a,j)=>{a.rotation.x=-1.6*q+(j?1:-1)*.9*Math.sin(t*w)*q;a.rotation.z=(j?1:-1)*.5*q});
 const chin=(Q,q)=>{Q.head.rotation.x=-q};
 if(s===0){const w=.5+.5*Math.sin(t*5.5-.6),b=mix(.62,.85,w);P.up.rotation.x=b;cae(P,.10+.07*Math.sin(t*7));chin(P,b*.55);pa.forEach((a,j)=>{a.rotation.x=-1.7-.25*w+.12*Math.sin(t*16+j*2);a.rotation.z=(j?1:-1)*.05});f={mouth:.55,mw:1.2,big:1.18,ly:-.55,br:.9,ang:-.2,pup:1.25}}
 if(s===1){const q=ss(TAL-.35,TAL,t);P.g.position.z=mix(1.7,.78,q);P.leg.forEach((l,i)=>l.rotation.x=(1-q)*(i?1:-1)*.5*Math.sin(t*14));f={mouth:0,ly:-1,br:.2};const p=.18*Math.sin(t*14);[f1,f2].forEach((m,i)=>{m.visible=t>TAL-.05;m.visible=m.visible&&!i;m.rotation.y=Math.PI/2;m.position.set(1.62+p,.36,.5);m.scale.setScalar(.72*back(lin(TAL-.05,TAL+.18,t))+.001)});P.g.scale.setScalar(1)}
 if(s===2){const q=back(lin(REC-.12,REC,t));const b=1-q;P.leg.forEach((l,i)=>{l.rotation.z=(i?1:-1)*.55*b});P.g.position.y=-.16*b;P.up.rotation.x=.1*b;f=t<REC?{mouth:0,ly:-.6,br:.4}:{mouth:0,ang:.4,br:-.2,big:1.05};pa.forEach((a,j)=>a.rotation.z=(j?1:-1)*(.12+.2*b));[f1,f2].forEach((m,i)=>{m.visible=false})}
 if(s===3||s===4){const fl=flop(t,FA),b=mix(0,.95,ss(cuts[3]+.45,FA-.25,t))*(1-cl(fl/1.5));P.up.rotation.x=b;cae(P,fl);if(t<FA){flap(pa,ss(cuts[3]+.4,FA-.3,t),20);chin(P,b*.5);const e=lin(FA-.45,FA-.15,t);f={mouth:mix(.2,1.3,e),big:mix(1.1,1.36,e),pup:mix(1.1,.5,e),br:mix(.4,1.3,e),ang:-.25*e,ly:-.5}}else{pa.forEach((a,j)=>{a.rotation.z=(j?1:-1)*1.75;a.rotation.x=0})}
  const j=t-FA;if(j>-.12){const q=cl((j+.12)/.62);plp=[0,mix(.02,1.18,q)+Math.sin(q*Math.PI)*2.4,2.75]}
  if(s===4){const q=back(lin(.1,.4,u));P.head.rotation.x=-1.42*q;P.nv.visible=true;f={mouth:0,sad:1,eye:.6,big:1.05,lx:.0,ly:.1}}}
 if(s===5){P.g.position.set(-3.0,0,1.6);P.g.rotation.y=.8;P.nv.visible=true;pa.forEach((a,j)=>a.rotation.z=(j?1:-1)*.1);f={mouth:0,sad:1,eye:.7,lx:.8,ly:-.1};const fl=flop(t,FD),b=mix(.25,.9,ss(.1,FD-.3-cuts[5],u))*(1-cl(fl/1.5));D.up.rotation.x=b;cae(D,fl);if(t<FD){flap(da,1,26);chin(D,b*.6);fd={mouth:1.2+.2*Math.sin(t*24),big:1.28,pup:.55,br:1.2,ang:-.3,ly:-.3}}else{da.forEach((a,j)=>a.rotation.z=(j?1:-1)*1.75);D.head.rotation.x=-1.2*lin(FD+.25,FD+.4,t);D.nv.visible=true;fd={mouth:0,sad:1,eye:.5}}const j=t-FD;if(j>-.12){const q=cl((j+.12)/.6);plp=[0,mix(.02,1.18,q)+Math.sin(q*Math.PI)*2.4,2.75]}A.g.position.set(3.0,0,1.7);A.g.rotation.y=-.6;fa={eye:t>FD?.3:.85,br:.1}}
 if(s===6){const q=ss(.55,1.35,u)*(1-0);P.g.position.set(0,0,3.6);P.g.rotation.x=-.30*q;P.up.rotation.x=1.32*q;P.leg.forEach(l=>l.rotation.x=0);P.g.position.y=-.12*q;chin(P,.75*q);pa.forEach(a=>a.rotation.x=-1.45*q);plp=[0,.02,5.75];f={mouth:q>.6?.6:0,mw:1.2,br:.4,ly:-.4};f3.visible=u>.6;f3.position.set(0,1.75,2.0-.25*Math.sin(t*9));f3.scale.setScalar(1.15*back(lin(.6,.85,u))+.001)}
 if(s===7){let hit=0;GB.forEach(q=>{hit=Math.max(hit,1-Math.min(1,Math.abs(t-q)/.17))});P.up.rotation.x=.35+.35*hit;P.g.position.set(0,0,mix(1.25,.72,hit));chin(P,.3);pa.forEach(a=>a.rotation.x=-1.2);f={mouth:hit>.4?.6:0,sad:1,ang:.4,br:-.2,eye:.9};sk+=.08*hit;f3.visible=false;equis.visible=true;equis.position.set(0,1.45,-.0);equis.position.x=1.6;equis.position.z=.2;equis.scale.setScalar(back(lin(.1,.3,u))+.001)}
 if(s===8){const a=t-BU;if(a<0){const q=ss(0,.4,u);P.g.position.z=mix(.78,2.1,q)*(1-ss(BU-.12-cuts[8],BU-cuts[8],u))+.75*ss(BU-.12-cuts[8],BU-cuts[8],u);P.up.rotation.x=.55*ss(.2,.45,u);chin(P,.3);f={mouth:0,ang:.5,br:-.4,big:1.08}}else{const q=lin(0,.35,a);P.g.position.z=mix(.75,3.55,q);P.g.position.y=1.0*Math.sin(q*Math.PI);P.up.rotation.x=.5*(1-q);const w=cl((t-BU-.7)/.3);pa.forEach((m,j)=>m.rotation.z=(j?1:-1)*.12);f=t<CA?{mouth:.6,mw:1.25,br:.6,eye:1}:{mouth:0,big:1.2,pup:.7,br:1}}
  plp=[0,.02,2.35];if(a>0&&a<.4)plp[0]=0;piz.visible=true;fa=a>.5?{eye:1,big:1.15,br:1,mouth:.4}:fa;piz.position.x=-4.6;A.g.position.set(4.5,0,2.2);A.head.rotation.y=-.3}
 if(s>=9){P.g.rotation.y=Math.PI;P.g.position.set(0,0,3.75)}
 if(s===9){const q=ss(0,.35,u)*(1-ss(PK-cuts[9]+.02,PK-cuts[9]+.3,u));P.up.rotation.x=1.25*q;P.g.position.z=3.75+.55*q;chin(P,.75*q);const z=t>PK;pa[1].rotation.x=z?0:-1.75*q;if(z)pa[1].rotation.set(-1.75*(1-lin(PK,PK+.25,t)),0,2.75*back(lin(PK,PK+.3,t)));pa[0].rotation.x=-.4*q;pa[0].rotation.z=z?-.9*lin(PK,PK+.3,t):0;f=z?{mouth:1,mw:1.25,big:1.1,br:.8}:{mouth:.4,ly:-.7,br:.4};cr=z}
 if(s===10){pa[1].rotation.z=2.75;cr=true;f={}}
 if(s===11){P.g.position.set(-1.7,.0,-1.35);P.g.rotation.y=.5;const o=ss(.35,.75,u)*(1-ss(1.5,1.75,u)),bite=u>1.75;pa[1].rotation.set(mix(-1.2,-1.7,o)-(bite?.75:0),0,mix(-.2,.35,o)-(bite?.35:0));cr=true;f=bite?{mouth:Math.max(.06,.4*Math.abs(Math.sin(t*13))),mw:.9,eye:.8,lx:.1}:{mouth:.35,mw:1.3,br:.8,ang:-.25,lx:.7,big:1.08}}
 P.face(f);D.face(fd);A.face(fa);
 // pescador en la bañera
 if(F.g.visible){F.g.position.set(.35,.75,-4.9);const q=s>=10?(s===10?lin(VE-.05,VE+.1,t):1):0;F.arm[1].rotation.set(-.35,0,2.45+.22*Math.sin(t*9)*(1-q));F.arm[0].rotation.set(-1.1,0,.25);F.head.rotation.set(0,s===11?-.3:0,.05*Math.sin(t*3));ff=s===10?{mouth:q*.9,big:mix(1,1.38,back(q)),eye:mix(.15,1,q),pup:mix(1,.5,q),br:q*1.2,ang:-.2*q}:{mouth:0,eye:.8,ang:.42,br:-.3,lx:-.5};F.face(ff);F.smile.visible=false;F.mouth.position.set(0,-.5,.82)}
 pato.position.set(-1.7,2.72+.08*Math.sin(t*4),-3.9);pato.rotation.set(.08*Math.sin(t*3),.6,.1*Math.sin(t*4));
 gota.forEach(m=>{const y=(m.v[1]+t*1.6)%1;m.position.set(.6+m.v[0]*(.6+y*.8),6.7-y*4.2,-5.8+m.v[2]*(.6+y*.6))});
 {const q=s===11?ss(COR,COR+.38,t):0;cort.position.set(-4.3,0,-2.6);cort.children.forEach((m,i)=>m.position.x=i*mix(.10,.585,q)+.06*Math.sin(t*9+i)*q)}
 // croqueta y plato
 pl.position.set(...plp);pl.visible=s!==11&&s!==10;if(cr){const h=new THREE.Vector3(0,-1.55,.12);S.updateMatrixWorld(true);P.arm[1].localToWorld(h);CR.position.copy(h);CR.rotation.set(0,.4,1.2);CR.scale.setScalar(s===11&&u>1.75?1.3:2.1)}else{CR.position.set(plp[0],plp[1]+.42,plp[2]);CR.rotation.set(0,.5+(plp[1]>.1&&plp[1]!==1.18?t*9:0),1.571);CR.scale.setScalar(2.1)}cg.position.copy(CR.position);cg.material.opacity=.28+.1*Math.sin(t*6);cg.visible=s!==10&&s!==11;
 [[FA,0,3.6],[FD,0,3.6],[BU,0,.4],[CA,0,5]].forEach(([t0,x,z],n)=>{for(let i=0;i<18;i++){const p=puffs[n*18+i],a=i/18*6.283,q=t-t0,b=n===3?2.1:1;p.visible=q>0&&q<.95&&s<9&&(n>1||s===3||s===5);if(!p.visible)continue;const d=(1.0+2.4*(1-Math.exp(-q*4)))*b;p.position.set(x+Math.cos(a)*d,.35+q*1.3,z+Math.sin(a)*d*(n===3?1:.8));p.scale.setScalar((.9+q*2)*b*.9);p.material.opacity=.6*(1-q/.95)}});
 casc.forEach(m=>{const q=t-BU;m.visible=s===8&&q>0&&q<1.3;if(m.visible){m.position.set(m.v[0]*q*.7,Math.max(.1,1.4+m.v[1]*q-10*q*q),.2+m.v[2]*q);m.rotation.set(m.v[3]*q,m.v[3]*q,0)}});
 C=[()=>({p:[mix(3.0,2.5,k),mix(1.7,1.5,k),mix(9.6,8.9,k)],q:[-.15,2.1,1.2],f:50}),
 ()=>({p:[mix(.5,.1,k),mix(3.5,3.2,k),mix(11.0,10.2,k)],q:[-1.0,1.95,.9],f:52}),
 ()=>({p:[mix(-1.4,-1.1,k),mix(3.2,3.0,k),mix(10.4,9.8,k)],q:[-1.1,1.95,.9],f:52}),
 ()=>({p:[mix(-1.2,-.5,k),mix(3.0,2.6,k),mix(12.2,11.2,k)],q:[0,mix(2.2,1.6,k),1.8],f:47}),
 ()=>({p:[mix(.9,.6,k),1.5,mix(10.6,9.8,k)],q:[0,1.15,4],f:42}),
 ()=>({p:[mix(-3.4,-2.6,k),mix(2.9,2.5,k),mix(13.6,12.6,k)],q:[-.1,mix(2.2,1.5,ss(.6,1,k)),1.8],f:50}),
 ()=>({p:[mix(12,11.4,k),mix(2.6,2.4,k),mix(5.8,5.4,k)],q:[0,1.9,3.9],f:47}),
 ()=>({p:[mix(9.4,9.0,k),mix(2.6,2.4,k),mix(5.4,5.0,k)],q:[0,2.0,1.3],f:46}),
 ()=>({p:[mix(4.6,3.6,k),mix(2.6,3.4,k),mix(15.5,16.5,k)],q:[0,mix(2.9,3.4,k),1.2],f:52}),
 ()=>({p:[mix(-1.5,-1.1,k),mix(2.4,2.1,k),mix(-3.0,-2.6,k)],q:[0,mix(2.0,2.9,ss(.5,.8,k)),3.6],f:62}),
 ()=>({p:[mix(2.6,1.5,k),mix(4.6,4.0,k),mix(8.4,4.6,ss(.1,.8,k))],q:[mix(0,.2,k),mix(2.8,3.1,k),-4.6],f:52}),
 ()=>({p:[mix(.5,.3,k),mix(3.5,3.4,k),mix(5.4,4.9,k)],q:[-.75,2.95,-3.5],f:55})][s]();
 P.g.visible=true;
 for(const[q,a]of[[FA,.35],[FD,.35],[BU,.3],[CA,.6],[TAL,.12]])if(t>q)sk+=a*Math.exp(-(t-q)*7);
 const fo=s>=10?-2:s===9?2:2.5;const inb=s===10||s===11;sun.position.set(s===9?-6:7,15,fo+(s===9?-4:12));sun.target.position.set(0,1.5,fo);
 bl.position.set(0,6.4,-2);bl.intensity=s>=8?14:0;key.position.set(mix(C.p[0],C.q[0],.3),C.p[1]+.8,mix(C.p[2],C.q[2],.3));key.intensity=s===9?16:7;
 cam.position.set(C.p[0]+sk*Math.sin(t*61),C.p[1]+sk*Math.sin(t*73+1),C.p[2]);cam.fov=C.f;cam.updateProjectionMatrix();cam.lookAt(...C.q);cam.rotateZ(sk*.12*Math.sin(t*47));
 r.render(S,cam)}
const capY={a:1640,b:1640,c:1640,d:1580,e:1630,f:1580,g:1560,h:1560,i:1580,j:1600,k:1580,l:1500};
window.frame=(t)=>{t=Math.min(t,TOTAL-.001);renderAt(t);base2d(t,[[CA,.6]],.16);subs(t,capY);pill(t,T.l[0]+.35,'Mándaselo a tu cuñado',1650);firma()};
