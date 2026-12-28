// ===== TRUCO "EL SUELDO DE PACO" =====
S.background=new THREE.Color(0x8fd3f5);S.fog=new THREE.Fog(0xbfe6f7,50,150);r.toneMappingExposure=1.02;
S.add(new THREE.HemisphereLight(0xe4f4ff,0xc49a6a,1.35));
const sun=new THREE.DirectionalLight(0xfff0d0,2.3);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-11,right:11,top:12,bottom:-8,near:1,far:60});sun.shadow.bias=-.0006;sun.shadow.normalBias=.03;S.add(sun,sun.target);sun.position.set(7,14,13);sun.target.position.set(0,1,0);
const key=new THREE.PointLight(0xfff0dc,6,18,1.5);S.add(key);const bas=(c,o={})=>new THREE.MeshBasicMaterial({color:c,...o});
const CI=new THREE.Group();S.add(CI);
at(M(new THREE.CylinderGeometry(70,70,.4,40),mat(0xe0b67c)),0,-.2,0,CI);
for(let i=0;i<60;i++){const s=M(new THREE.DodecahedronGeometry(.1+R()*.16,0),mat([0xc99a62,0xb58550,0xefd0a0][i%3]));at(s,(R()-.5)*22,.03,(R()-.6)*16,CI)}
// nubes y ciudad
for(let i=0;i<6;i++){const n=new THREE.Group();for(let j=0;j<5;j++){const m=M(new THREE.SphereGeometry(2.4+R()*2,14,10),bas(0xffffff,{fog:false}),0);m.scale.y=.62;at(m,j*3-6,R()*1.3,0,n)}at(n,-46+i*19,27+(i*5%3)*7,-90,CI)}
const HC=[0xf2a65a,0x6fb7d8,0xf07a7a,0x8fc98a,0xf5cf6a,0xb79be0];
for(let i=0;i<11;i++){const h=10+((i*7)%5)*2.6,m=new THREE.Group();at(M(new THREE.BoxGeometry(6.4,h,5),mat(HC[i%6])),0,h/2,0,m);for(let y=0;y<Math.floor(h/3);y++)for(let x=-1;x<=1;x++)at(M(new THREE.PlaneGeometry(1.1,1.5),mat(0x3f6f9c,{roughness:.2}),0),x*1.9,2+y*3,2.53,m);at(m,-34+i*6.8,0,-30-(i%2)*4,CI)}
// edificio en obras
{const B=new THREE.Group();at(B,0,0,-8.5,CI);const cg=mat(0xc9c4bc),lad=txt(512,512,g=>{g.fillStyle='#f0d8c0';g.fillRect(0,0,512,512);for(let y=0;y<16;y++)for(let x=-1;x<9;x++){g.fillStyle=['#d9693f','#cf5c36','#e27a4c'][(x*3+y*5+9)%3];g.fillRect(x*64+(y%2?32:0)+3,y*32+3,58,26)}});
 for(let f=0;f<4;f++){at(box(15,.45,4,cg,.05),0,.2+f*4.2,0,B);for(const x of[-7,-2.4,2.4,7])at(box(.6,4,.6,cg,.05),x,2.2+f*4.2,1.4,B);if(f<2){const w=M(new THREE.BoxGeometry(14,3.8,.3),mat(0xffffff,{map:lad}));at(w,0,2.2+f*4.2,-.6,B)}}
 for(let f=0;f<3;f++)for(let i=0;i<9;i++){const v=M(new THREE.CylinderGeometry(.07,.07,4.2,6),mat(0xffb52e));if(i%2===0)at(v,-8+i*2,2.1+f*4.2,3,B)}
 for(let f=1;f<4;f++){at(box(16.4,.16,1.2,0xb9803e,.03),0,f*4.2-.2,2.9,B);const h=M(new THREE.CylinderGeometry(.06,.06,16.4,6),mat(0xffb52e));h.rotation.z=Math.PI/2;at(h,0,f*4.2+1,3.4,B)}}
// grúa
const GR=new THREE.Group();at(GR,10,0,-17,CI);{const y=mat(0xffc42e);at(box(1,27,1,y,.05),0,13.5,0,GR);const br=GR.br=new THREE.Group();at(br,0,26,0,GR);at(box(24,.8,.8,y,.05),-7,0,0,br);at(box(2,2,1.4,0x7a7f8c,.1),4.4,-.6,0,br);at(box(1.8,2,1.8,0xe0453a,.15),0,-1,.6,br);at(M(new THREE.CylinderGeometry(.05,.05,9,5),mat(0x33333c)),-15,-4.8,0,br);at(box(3.4,.9,1.2,0xd9693f,.06),-15,-9.6,0,br)}
// ladrillos, saco, hormigonera, conos, valla
const pila=(x,z,n)=>{for(let i=0;i<n;i++)for(let j=0;j<3-(i>2?1:0);j++)at(box(.95,.42,.5,[0xd9693f,0xcf5c36,0xe27a4c][(i+j)%3],.05),x+(j-1)*1.0+(i%2?.12:0),.22+i*.44,z,CI)};pila(-4.6,-3.2,5);pila(4.9,-3.6,4);
for(const[x,z]of[[-5.2,1.2],[5.2,.6],[5.9,-1.4]]){const o=mat(0xff6a2a);at(M(new THREE.ConeGeometry(.42,1.2,18),o),x,.65,z,CI);at(M(new THREE.CylinderGeometry(.24,.3,.22,18),mat(0xffffff)),x,.68,z,CI);at(box(1,.1,1,o,.04),x,.06,z,CI)}
at(box(7.6,1.5,.25,0x18808a,.12),0,9.05,-4.9,CI);at(M(new THREE.PlaneGeometry(7.2,1.2),bas(0xffffff,{map:txt(1200,200,(g,w,h)=>{g.fillStyle='#18808a';g.fillRect(0,0,w,h);g.font='900 140px Inter';g.textAlign='center';g.textBaseline='middle';g.fillStyle='#ffe066';g.fillText('OBRAS PACO',w/2,h/2+8)})}),0),0,9.05,-4.76,CI);
// personajes
const A=mkAbu(),P=hinge(mkPaco());
function mkCun(){const q=person({cloth:0xff7f9c,sleeve:0xff7f9c,skin:0xe6a878,brow:0x3a2216,pants:0xe6d3ae,shoe:0x7a4a2a});const h=q.head,H=mat(0x4a2a18,{roughness:.55});at(box(1.72,.55,1.5,H,.24),0,.82,-.08,h);at(box(1.72,.9,.4,H,.16),0,.35,-.66,h);const tu=box(1.2,.42,.6,H,.2);at(tu,.12,1.08,.5,h);tu.rotation.z=-.12;for(const x of[-1,1])at(box(.16,.5,.5,H,.07),x*.83,.32,.1,h);
 const gf=q.gaf=new THREE.Group();at(gf,0,.86,.86,h);for(const x of[-1,1])at(box(.62,.42,.12,0x15151f,.14,{roughness:.15,metalness:.4}),x*.37,0,0,gf);at(box(.3,.08,.1,0xffc94a,.03),0,.08,0,gf);
 const j=mat(0x24407e);const n=M(new THREE.TorusGeometry(.66,.2,10,22),j);n.rotation.x=Math.PI/2;at(n,0,2.3,0,q.g);for(const x of[-1,1]){const s=box(.3,.95,.2,j,.09);at(s,x*.2,1.85,.58,q.g);s.rotation.z=x*.22}at(box(.42,.3,.3,j,.1),0,2.2,.62,q.g);
 const bg=M(new THREE.SphereGeometry(.68,18,14),mat(0xff7f9c));bg.scale.set(1,.8,.75);at(bg,0,1.25,.3,q.g);return q}
const K=hinge(mkCun());[A,P,K].forEach(q=>S.add(q.g));
const cs=new THREE.Shape();cs.moveTo(0,-.5);cs.bezierCurveTo(-.9,.05,-.55,.62,-.22,.55);cs.bezierCurveTo(-.08,.52,0,.4,0,.3);cs.bezierCurveTo(0,.4,.08,.52,.22,.55);cs.bezierCurveTo(.55,.62,.9,.05,0,-.5);const cg2=new THREE.ExtrudeGeometry(cs,{depth:.16,bevelEnabled:true,bevelSize:.05,bevelThickness:.05,bevelSegments:2});cg2.center();
P.hj=P.eyes.map(e=>{const m=M(cg2,new THREE.MeshStandardMaterial({color:0xff2e55,roughness:.3,emissive:0xff2e55,emissiveIntensity:.35}),0);at(m,0,0,.2,e);return m});
// casco del cuñado (final), lupa y sobre
const CK=new THREE.Group();K.head.add(CK);{const Y=mat(0xffc42e,{roughness:.35});const d=M(new THREE.SphereGeometry(1.02,28,14,0,6.3,0,1.57),Y);d.scale.y=.86;at(d,0,.95,0,CK);at(M(new THREE.CylinderGeometry(1.18,1.22,.12,28),Y),0,.97,.1,CK);CK.rotation.z=-.1}
const LU=new THREE.Group();S.add(LU);{at(M(new THREE.CylinderGeometry(.08,.1,1.0,10),mat(0x7a3f34)),0,-1.0,0,LU);at(M(new THREE.TorusGeometry(.62,.1,10,30),mat(0xffc42e,{metalness:.5,roughness:.25})),0,0,0,LU);at(M(new THREE.CircleGeometry(.58,30),bas(0xd8f4ff,{transparent:true,opacity:.3,depthWrite:false}),0),0,0,0,LU)}
const SO=new THREE.Group();S.add(SO);at(box(2.1,1.35,.12,0xfff4d8,.05),0,0,0,SO);at(M(new THREE.PlaneGeometry(2.0,1.25),bas(0xf0f0f0,{map:txt(640,400,(g,w,h)=>{g.fillStyle='#fff4d8';g.fillRect(0,0,w,h);g.strokeStyle='#d9b978';g.lineWidth=8;g.beginPath();g.moveTo(0,0);g.lineTo(w/2,150);g.lineTo(w,0);g.stroke();g.fillStyle='#d62a44';g.font='900 128px Inter';g.textAlign='center';g.fillText('SUELDO',w/2,300);g.font='900 50px Inter';g.fillStyle='#17233f';g.fillText('de Paco',w/2,365)})}),0),0,0,.07,SO);
// mesa de obra con bandeja
const ME=new THREE.Group();S.add(ME);{at(box(4.4,.2,2.2,0xc98a4a,.05),0,1.9,0,ME);for(const x of[-1.7,1.7])for(const z of[-.8,.8])at(box(.2,1.9,.2,0xa06a34,.04),x,.95,z,ME);at(M(new THREE.CylinderGeometry(1.35,1.15,.12,30),mat(0xffffff)),0,2.06,.2,ME)}
const CR=Array.from({length:13},(_,i)=>{const c=croq();c.scale.setScalar(1.75);S.add(c);const f=i<6?[(i%3-1)*.62,2.32,.55-(i/3|0)*.62]:i<10?[(i%2-.5)*.66,2.72,.5-((i-6)/2|0)*.55]:i<12?[(i-10.5)*.6,3.1,.25]:[0,3.5,.25];c.f=f;c.rotation.z=Math.PI/2;return c});
const NO=new THREE.Group();S.add(NO);const ncv=document.createElement('canvas');ncv.width=900;ncv.height=330;const nx=ncv.getContext('2d'),nt=new THREE.CanvasTexture(ncv);nt.colorSpace=THREE.SRGBColorSpace;at(box(5.6,2.05,.18,0xffffff,.12),0,0,0,NO);at(M(new THREE.PlaneGeometry(5.4,1.9),bas(0xf4f4f4,{map:nt}),0),0,0,.1,NO);
const nom=n=>{nx.fillStyle='#fffaf0';nx.fillRect(0,0,900,330);nx.fillStyle='#18808a';nx.fillRect(0,0,900,96);nx.textAlign='center';nx.textBaseline='middle';nx.font='900 70px Inter';nx.fillStyle='#fff';nx.fillText('NÓMINA DE PACO',450,52);nx.font='900 118px Inter';nx.fillStyle=n>12?'#17a05a':'#d62a44';nx.fillText(n+' croquetas',450,216);nt.needsUpdate=true};
const PV=new THREE.Group();S.add(PV);at(M(new THREE.CylinderGeometry(.8,.65,.1,26),mat(0xffffff)),0,0,0,PV);
// móvil
// móvil con pantalla viva
const SW=560,SH=1040,cv=document.createElement('canvas');cv.width=SW;cv.height=SH;const cx=cv.getContext('2d'),ct=new THREE.CanvasTexture(cv);ct.colorSpace=THREE.SRGBColorSpace;ct.anisotropy=8;
const MO=new THREE.Group();S.add(MO);at(box(2.1,3.9,.22,0x1c2a4e,.2),0,0,0,MO);at(M(new THREE.PlaneGeometry(1.92,3.566),new THREE.MeshBasicMaterial({map:ct,color:0xe6e6e6}),0),0,0,.115,MO);
const rr=(x,y,w,h,q)=>{cx.beginPath();cx.roundRect(x,y,w,h,q);cx.fill()},ft=(s,x,y,z,c,al='left',mx=500)=>{cx.font=`900 ${z}px Inter`;cx.fillStyle=c;cx.textAlign=al;cx.textBaseline='middle';const w=cx.measureText(s).width;cx.save();cx.translate(x,y);cx.scale(Math.min(1,mx/w),1);cx.fillText(s,0,0);cx.restore()};

const OP=['Tu sueldo × 2','+ 5','× 50','+ tu edad','− 250'];
function pant(mode,n=0,eq=0,t=0){cx.fillStyle='#fff8ea';cx.fillRect(0,0,SW,SH);
 if(mode===0){cx.fillStyle='#17233f';rr(24,24,SW-48,200,34);if(n<0)ft('0',SW-52,126,120,'#ffd936','right');else if(eq)ft('= ?',SW/2,126,130,'#ffd936','center');else ft(OP[n],SW/2,126,104,'#fff','center',450);
  const Y=[244,398,552,706,860],HH=140;OP.forEach((o,i)=>{const on=i===n;cx.fillStyle=on?'#ff2e55':i<n?'#cdeedd':'#efe4d0';rr(24,Y[i],SW-48,HH,26);ft(o,50,Y[i]+74,84,on?'#fff':i<n?'#1f7a55':'#b3a48c','left',455)})}
 if(mode===1){cx.fillStyle=Math.sin(t*16)>0?'#17233f':'#24365e';rr(24,24,SW-48,SH-48,34);ft('=',SW/2,180,170,'#fff','center');ft('12',SW/2,440,340,'#ffd936','center',450);ft('42',SW/2,780,340,'#ffd936','center',450)}
 if(mode===2){const a=n===1,p=1+.05*Math.sin(t*9);cx.fillStyle='#17233f';cx.fillRect(0,0,SW,SH);cx.fillStyle=a?'#ff2e55':'#24365e';rr(24,24,SW-48,488,34);ft('12',SW/2,220,a?330*p:270,a?'#fff':'#6478a8','center');ft('SUELDO',SW/2,430,100,a?'#ffd936':'#6478a8','center',440);cx.fillStyle=a?'#24365e':'#ff2e55';rr(24,528,SW-48,488,34);ft('42',SW/2,730,a?270:330*p,a?'#6478a8':'#fff','center');ft('AÑOS',SW/2,940,100,a?'#6478a8':'#ffd936','center',440)}
 ct.needsUpdate=true}
const sud=[0,1,2,3].map(()=>{const m=M(new THREE.SphereGeometry(.1,10,8),mat(0x9fe6ff,{roughness:.05,emissive:0x3fa0d8,emissiveIntensity:.4}),0);m.scale.y=1.5;S.add(m);return m});
const lag=[0,1,2,3,4,5].map(()=>{const m=M(new THREE.SphereGeometry(.13,10,8),mat(0x8fdcff,{roughness:.05,emissive:0x3fa0d8,emissiveIntensity:.4}),0);K.head.add(m);return m});
const chis=Array.from({length:44},(_,i)=>{const g=glow([0xffe066,0xff9ac8,0x9ff0ff][i%3],.8,.4);S.add(g);g.v=[(R()-.5)*7,2+R()*5,(R()-.2)*3,R()];return g});
const conf=Array.from({length:60},(_,i)=>{const m=M(new THREE.PlaneGeometry(.2,.3),new THREE.MeshBasicMaterial({color:[0xff5a7a,0xffd936,0x46c8e0,0x8adf6a,0xc08aff][i%5],side:THREE.DoubleSide}),0);S.add(m);m.v=[(R()-.5)*9,R()*8,(R()-.6)*4,R()*6];return m});
// tiempos
const STP=[T.c[0]-.05,T.c[1]-.62,T.d[0]-.05,T.d[0]+.95,T.e[0]-.05],EQ=[STP[1]-.25,T.c[1]+.08,STP[3]-.22,T.d[1]+.05,T.e[1]+.02],REV=T.f[0]+.02,HOR=T.g[1]-.85,SUB=T.i[0]+.95;
const cuts=[0,T.b[0]-.06,T.c[0]-.1,T.d[0]-.1,T.e[0]-.1,T.f[0]-.12,T.g[0]-.12,T.h[0]-.15,T.i[0]-.12,T.j[0]-.25];window.EV={cuts,EQ,STP,REV,HOR,SUB};
function renderAt(t){const s=shotOf(cuts,t),u=t-cuts[s],Du=(cuts[s+1]??TOTAL)-cuts[s],k=cl(u/Du);let C,sk=.008,fp={eye:.88},fk={br:.2},fa={eye:.8};[P,K].forEach(reset);A.arm.forEach(a=>a.rotation.set(0,0,0));A.head.rotation.set(0,0,0);A.g.rotation.set(0,0,0);
 const mano=s>=2&&s<=5;GR.br.rotation.y=.35*Math.sin(t*.35);ME.visible=s>=7;NO.visible=s>=7;CR.forEach(c=>c.visible=false);SO.visible=LU.visible=MO.visible=PV.visible=false;CK.visible=s===9;A.g.visible=false;A.pot.visible=true;steamUp(A,t);A.pot.position.set(0,1.35,1.15);A.arm.forEach((a,j)=>{a.rotation.x=-1.05;a.rotation.z=(j?-1:1)*.1});let hp=0,su=0,la=0;
 K.g.position.set(-1.8,.05,-.3);K.g.rotation.y=.5;P.g.position.set(1.8,.05,-.3);P.g.rotation.y=-.5;
 if(s===0){const w=ss(1.0,1.35,u);K.g.position.set(-1.75,.05,.5);K.g.rotation.y=.6;K.up.rotation.x=.1;LU.visible=true;LU.position.set(-.35,3.05+.08*Math.sin(t*4),1.9);LU.rotation.set(0,.25,-.35);LU.scale.setScalar(.9);K.arm[1].rotation.set(-1.75,0,-.1);K.arm[0].rotation.set(-.4,0,-.2);fk={mouth:0,eye:.75,big:1.12,lx:.9,ly:-.25,ang:.25,br:.2};SO.visible=true;SO.position.set(mix(1.25,1.5,w),mix(2.05,1.9,w),1.75);SO.rotation.set(-.1,-.15,.05*Math.sin(t*5)-.12*w);P.g.position.set(1.7,.05,.3);P.g.rotation.y=mix(-.15,.15,w);P.arm[0].rotation.set(-1.15,0,.25);P.arm[1].rotation.set(-1.15,0,-.25);fp={mouth:0,eye:.95,lx:mix(.1,-.95,w),ly:mix(-.7,.1,w),ang:-.2*w,big:1+.12*w};su=w}
 if(s===1){K.g.position.set(-.1,.05,.6);K.g.rotation.y=.05;P.g.position.set(3.0,.05,-3.4);P.g.rotation.y=-.4;const q=back(lin(T.b[0]+1.15,T.b[0]+1.45,t));fk={mouth:0,ang:.3,br:.2,lx:t<T.b[0]+1.1?.8:0,eye:q>.3?.55:.8};MO.visible=q>.02;MO.scale.setScalar(.45);MO.position.set(1.05,1.4+q*1.6,1.7);MO.rotation.set(-.08,-.2+.25*Math.sin(t*3)*q,-.12+.08*Math.sin(t*9));pant(0,-1);K.arm[1].rotation.set(-1.1-.6*q,0,.35);K.arm[0].rotation.set(-.2,0,-.5);K.head.rotation.z=.06*Math.sin(t*5);fp={lx:-.6}}
 if(mano){MO.visible=true;MO.scale.setScalar(1.06);MO.position.set(0,2.75,3.1);MO.rotation.set(-.07,.05*Math.sin(t*2),.018*Math.sin(t*3));let n=0;STP.forEach((a,i)=>{if(t>=a)n=i});const eq=t>=EQ[n];pant(0,n,eq);if(eq)MO.scale.multiplyScalar(1+.035*Math.exp(-(t-EQ[n])*7));
  K.g.position.set(-1.7,1.95,.6);K.g.rotation.y=.35;P.g.position.set(1.7,1.95,.6);P.g.rotation.y=-.35;K.arm[0].rotation.set(-2.2+.3*Math.sin(t*9),0,-.3);K.arm[1].rotation.x=-.9;fk={mouth:0,eye:.7,lx:.8,ang:.2,br:.2};P.arm[0].rotation.set(-1.25,0,.3);P.arm[1].rotation.set(-1.35+.12*Math.sin(t*18),0,-.35);
  if(s===2){fp={mouth:0,eye:.9,lx:-.4,ly:-.9};if(u>.9){fk.ly=-.6;fk.big=1.1}}
  if(s===3){const w=u>1.1;fp={mouth:0,eye:w?.7:.9,lx:w?.7*Math.sin(t*5):-.4,ly:w?.9:-.9};if(w)P.arm[1].rotation.set(-2.6,0,-.5)}
  if(s===4){fp={mouth:0,eye:.85,lx:-.4,ly:-.9};fk={mouth:0,eye:1,big:1.18,lx:.6,ly:-.5,br:.6};K.arm[0].rotation.set(-1.9,0,.3);K.arm[1].rotation.set(-1.9,0,-.3);K.g.position.y+=.05*Math.sin(t*24)}
  if(s>=3){const z=s===3?back(lin(.75,1.05,u)):1;A.g.visible=true;A.pot.visible=false;A.steam.forEach(q=>q.visible=false);A.g.position.set(0,mix(-1.4,s===5?3.4:2.9,z)+.04*Math.sin(t*6),-1.7);fa={mouth:0,eye:.7,lx:.2*Math.sin(t*5),ly:-.8,br:.4,ang:.1}}
  if(s===5){const q=t>REV;MO.scale.setScalar(1.02*(q?1+.14*Math.exp(-(t-REV)*6):1));MO.rotation.set(-.05,.12*Math.sin(t*4),.05*Math.sin(t*(q?18:3)));q?pant(1,0,0,t):pant(0,4,1);fk={mouth:.85,mw:1.1,big:1.35,pup:.6,br:1,lx:.4,ly:-.3};fp={mouth:0,eye:.8,lx:-.5};K.arm.forEach((a,j)=>a.rotation.set(-.4,0,(j?1:-1)*2.1));K.g.position.y+=.2*Math.abs(Math.sin(t*8));fa={mouth:0,eye:.55,br:.2,ly:-.3,lx:-.5}}}
 if(s===6){const h=t>HOR;MO.visible=true;MO.position.set(0,2.85,2.6);MO.scale.setScalar(.95);MO.rotation.set(-.05,.08*Math.sin(t*3),.03*Math.sin(t*5));pant(2,h?1:0,0,t);K.g.position.set(-1.75,2.35,.4);P.g.position.set(1.75,2.35,.4);K.g.rotation.y=.4;P.g.rotation.y=-.4;const z=h?back(lin(HOR,HOR+.25,t)):0;fk={mouth:.55*z,big:1+.3*z,pup:1-.35*z,br:.3+.7*z,lx:.7,ly:-.2,ang:h?-.2:.2};fp={mouth:0,eye:h?.65:.85,lx:-.6};K.arm.forEach((a,j)=>a.rotation.set(-1.25,0,(j?-1:1)*.6));P.arm.forEach((a,j)=>a.rotation.set(-.2,0,(j?1:-1)*.2*(1+z)));K.head.rotation.z=.08*Math.sin(t*6);P.head.rotation.z=-.05*Math.sin(t*4);if(h)K.g.position.x+=.03*Math.sin(t*55)}
 if(s>=7){ME.position.set(0,0,.6);NO.position.set(0,7.5+.05*Math.sin(t*2),-1.6);NO.rotation.z=.02*Math.sin(t*3);A.g.visible=true;A.pot.visible=false;A.steam.forEach(q=>q.visible=false);A.g.position.set(0,1.15,-1.4);K.g.position.set(-2.15,.35,-.3);P.g.position.set(2.15,.35,-.3);const n=s===7?12:13;nom(s===8&&t<SUB?12:n);const cae=(i)=>s===7?cl((u-.05-i*.055)/.18):1;CR.forEach((c,i)=>{if(i===12)return;const z=cae(i);c.visible=z>0;c.position.set(c.f[0],c.f[1]+(1-z)*3,c.f[2]+.6);c.scale.setScalar(1.75)})}
 if(s===7){P.arm.forEach((a,j)=>a.rotation.set(-.15,0,(j?1:-1)*.75));P.head.rotation.x=-.12;fp={mouth:0,eye:.55,lx:-.4,ly:.1};fk={mouth:.95,mw:1.1,big:1.4,pup:.5,br:1.1,ang:-.3,lx:.5,ly:-.4};K.arm.forEach((a,j)=>a.rotation.set(-.3,0,(j?1:-1)*2.3));fa={mouth:0,eye:.7,br:.4,ly:-.5};A.arm.forEach((a,j)=>a.rotation.set(-1.2,0,(j?1:-1)*.4))}
 if(s===8){const z=lin(SUB-.55,SUB,t),d=t>SUB;const c=CR[12];c.visible=true;c.scale.setScalar(1.75*(1+.5*(1-z)));c.position.set(mix(.9,0,z),mix(4.9,3.5,z*z)+.5*Math.sin(z*Math.PI),mix(.7,.85,z));A.arm[1].rotation.set(mix(-2.6,-1.5,z),0,.25);A.arm[0].rotation.set(-1.0,0,-.2);fa={mouth:d?.5:0,eye:.8,br:.6,lx:d?.6:.1,ly:d?0:.4};fp=d?{mouth:.8,big:1.1,br:1}:{mouth:0,big:1.15,lx:-.5,ly:.4};if(d){hp=1;P.arm.forEach((a,j)=>a.rotation.set(0,0,(j?1:-1)*(2.6+.25*Math.sin(t*14))));P.g.position.y+=.55*Math.abs(Math.sin((t-SUB)*7))}else P.arm.forEach((a,j)=>a.rotation.set(-1.5,0,(j?-1:1)*.4));fk={mouth:d?.7:0,mw:1.3,sad:1,eye:.9,big:1.15,ang:-.45,br:.6,lx:.6,ly:d?0:.3};la=d;K.arm.forEach((a,j)=>a.rotation.set(-.35,0,(j?1:-1)*(d?.9:.3)))}
 if(s===9){const c=CR[12];c.visible=true;c.scale.setScalar(1.75);c.position.set(0,3.5,.85);PV.visible=true;PV.position.set(-1.25,2.75+.05*Math.sin(t*8),1.35);PV.rotation.set(.35,0,.05*Math.sin(t*20));K.g.position.set(-2.0,.45,.1);K.g.rotation.y=.35;K.arm[0].rotation.set(-1.45,0,.35);K.arm[1].rotation.set(-1.45,0,.1);fk={mouth:0,big:1.3,pup:1.35,br:.9,ang:-.45,lx:.65,ly:.25};K.head.rotation.z=-.12+.04*Math.sin(t*4);fa={mouth:0,eye:.5,ang:.35,lx:-.8,ly:-.2,br:0};A.arm.forEach((a,j)=>a.rotation.set(-1.0,0,(j?-1:1)*.75));A.head.rotation.y=-.12;fp={mouth:.3+.25*Math.abs(Math.sin(t*9)),eye:.6,lx:-.5,ly:-.2};P.head.rotation.z=.05*Math.sin(t*6);P.arm.forEach((a,j)=>a.rotation.set(-1.6,0,(j?-1:1)*.5))}
 P.hj.forEach(m=>{m.visible=!!hp;const z=.6+.07*Math.sin(t*9);m.scale.set(z,z,.3)});P.face(fp);K.face(fk);A.face(fa);
 sud.forEach((m,i)=>{const y=(t*1.4+i*.27)%1;m.visible=su>.4;m.position.set(P.g.position.x+(i%2?1:-1)*(.75+.1*i),4.0-y*1.1,1.15)});
 lag.forEach((m,i)=>{const w=(t*1.8+i/6)%1,x=i%2?1:-1;m.visible=!!la;m.position.set(x*(.45+w*1.0),.05+w*.7-w*w*1.9,.85+w*.2)});
 chis.forEach(g=>{let t0=-9,b=[0,3.4,3];if(s>=2&&s<=4)EQ.forEach(e=>{if(t>e)t0=e});if(s===5)t0=REV;if(s===8&&t>SUB){t0=SUB;b=[0,3.6,1.2]}const q=t-t0;g.visible=q>0&&q<.75&&t0>=cuts[s]-.01;if(g.visible){g.position.set(b[0]+g.v[0]*q*1.2,b[1]+g.v[1]*q-5*q*q,b[2]+g.v[2]*q*.5);g.scale.setScalar(.6*(1-q/.75)+.1)}});
 conf.forEach(m=>{const q=t-SUB;m.visible=s>=8&&q>0&&q<2.6;if(!m.visible)return;m.position.set(m.v[0]*Math.min(1,q*1.6),5+m.v[1]*Math.min(1,q*2)*.8-q*q*1.5-q*.8,-1+m.v[2]*Math.min(1,q*2));m.rotation.set(q*m.v[3],q*4+m.v[3],q*2)});
 C=[()=>({p:[mix(-.4,.1,k),mix(4.0,3.8,k),mix(10.6,9.6,k)],q:[.05,2.85,0],f:50}),
 ()=>({p:[mix(-.4,.1,k),mix(3.8,3.7,k),mix(9.0,8.0,k)],q:[.35,2.85,.4],f:46}),
 ()=>({p:[mix(.3,.1,k),mix(3.6,3.5,k),mix(11.6,11.1,k)],q:[0,3.15,2],f:50}),
 ()=>({p:[mix(-.4,-.2,k),mix(3.6,3.5,k),mix(11.4,10.9,k)],q:[0,3.15,2],f:50}),
 ()=>({p:[mix(.4,.1,k),mix(3.6,3.5,k),mix(11.2,10.7,k)],q:[0,3.15,2],f:50}),
 ()=>({p:[mix(-.3,.1,k),mix(3.4,3.5,k),mix(11.2,10.4,k)],q:[0,3.25,1.5],f:50}),
 ()=>({p:[mix(.3,-.1,k),mix(3.8,3.6,k),mix(10.4,9.6,k)],q:[0,3.4,.8],f:50}),
 ()=>({p:[mix(.5,.1,k),mix(4.8,4.6,k),mix(12.4,11.4,k)],q:[0,4.1,-.3],f:50}),
 ()=>({p:[mix(-.4,.1,k),mix(4.8,4.6,k),mix(12.2,11.5,k)],q:[0,4.2,-.3],f:50}),
 ()=>({p:[mix(.1,-.35,k),mix(4.5,4.4,k),mix(11.8,10.9,k)],q:[-.05,3.95,-.3],f:50})][s]();
 for(const[q,a]of[[REV,.2],[SUB,.16],...EQ.map(e=>[e,.04])])if(t>q&&s>1)sk+=a*Math.exp(-(t-q)*6);
 key.position.set(mix(C.p[0],C.q[0],.4)+1,C.p[1]+1.2,mix(C.p[2],C.q[2],.42));key.intensity=[7,5,8,8,8,8,7,8,8,8][s];
 cam.position.set(C.p[0]+sk*Math.sin(t*61),C.p[1]+sk*Math.sin(t*73+1),C.p[2]);cam.fov=C.f;cam.updateProjectionMatrix();cam.lookAt(...C.q);cam.rotateZ(sk*.12*Math.sin(t*47));r.render(S,cam)}
const capY={a:1590,b:1600,c:1705,d:1705,e:1705,f:1690,g:1705,h:1620,i:1620,j:1540};
window.frame=(t)=>{t=Math.min(t,TOTAL-.001);renderAt(t);base2d(t,[[REV,.5]],.12);subs(t,capY,94);pill(t,T.j[0]+.6,'Mándaselo ya',1690);firma()};
