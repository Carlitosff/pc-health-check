// ===== GAG "CINCO MINUTOS" =====
S.background=new THREE.Color(0xa9c6ea);S.fog=new THREE.Fog(0xb4cdea,40,110);r.toneMappingExposure=1.08;
const hemi=new THREE.HemisphereLight(0xdce8ff,0x9aa4c0,1.5);S.add(hemi);
const sun=new THREE.DirectionalLight(0xfff0dc,2);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-11,right:11,top:12,bottom:-8,near:1,far:60});sun.shadow.bias=-.0006;sun.shadow.normalBias=.03;S.add(sun,sun.target);sun.position.set(8,15,13);sun.target.position.set(0,1,0);
const key=new THREE.PointLight(0xffe8cc,6,20,1.5);S.add(key);
const EX=new THREE.Group(),B1=new THREE.Group(),B2=new THREE.Group(),B3=new THREE.Group();S.add(EX,B1,B2,B3);
const SN=mat(0xf6f9ff,{roughness:.95}),GR=mat(0x7cc060,{roughness:1});
// ---- calle
const suelo=M(new THREE.CylinderGeometry(60,60,.4,40),mat(0xf2f6ff,{roughness:1}));at(suelo,0,-.2,0,EX);
at(M(new THREE.BoxGeometry(60,.24,5.5),mat(0x9aa0b4)),0,.0,6.6,EX);at(box(9,.34,6.4,0xd9c8b0,.1),0,.0,-.2,EX);
const fac=(col,seed)=>new THREE.MeshStandardMaterial({roughness:.9,map:txt(384,384,g=>{g.fillStyle='#'+new THREE.Color(col).getHexString();g.fillRect(0,0,384,384);let k=seed;for(let y=0;y<3;y++)for(let x=0;x<3;x++){k=(k*37+11)%101;const X=38+x*118,Y=26+y*124;g.fillStyle='#fff8ea';g.fillRect(X-8,Y-8,88,96);g.fillStyle=k>55?'#ffd98a':'#6f9cc4';g.fillRect(X,Y,72,80);g.fillStyle='#fff8ea';g.fillRect(X+33,Y,6,80);g.fillRect(X,Y+36,72,5)}})});
const HC=[0xe07a8a,0x5fa6c8,0xf0a050,0x8a92e0,0x6fb890,0xeec060,0xc07ab8],techos=[];
for(let i=0;i<9;i++){const x=(i-4)*8.7,h=11+((i*7)%4)*2.2;at(M(new THREE.BoxGeometry(8.4,h,6),fac(HC[i%7],i*13+5)),x,h/2,-14,EX);const rf=M(new THREE.ConeGeometry(6.6,3.4,4),mat(0xa8504a));rf.rotation.y=.785;at(rf,x,h+1.7,-14,EX);const rs=M(new THREE.ConeGeometry(6.75,3.45,4),SN);rs.rotation.y=.785;at(rs,x,h+1.95,-14,EX);techos.push(rs)}
// reloj de calle
const RE=new THREE.Group();at(RE,2.75,0,-2.0,EX);{const v=mat(0x24584e,{roughness:.4,metalness:.3});at(M(new THREE.CylinderGeometry(.16,.26,6.2,14),v),0,3.1,0,RE);at(M(new THREE.CylinderGeometry(.5,.62,.6,16),v),0,.3,0,RE);const c=M(new THREE.CylinderGeometry(1.32,1.32,.5,36),v);c.rotation.x=Math.PI/2;at(c,0,6.9,0,RE);const f=M(new THREE.CircleGeometry(1.14,40),new THREE.MeshBasicMaterial({map:txt(512,512,g=>{g.fillStyle='#fffaf0';g.fillRect(0,0,512,512);g.fillStyle='#24304e';for(let i=0;i<12;i++){g.save();g.translate(256,256);g.rotate(i*Math.PI/6);g.fillRect(-(i%3?7:13),-236,i%3?14:26,i%3?34:56);g.restore()}}),color:0xe8e8e8}),0);at(f,0,6.9,.27,RE)}
const hand=(l,w,c)=>{const G=new THREE.Group();at(M(new THREE.BoxGeometry(w,l,.05),new THREE.MeshBasicMaterial({color:c}),0),0,l/2-.08,0,G);at(G,0,6.9,.33,RE);return G};const hH=hand(.6,.15,0x24304e),hM=hand(.95,.1,0xe0303e);
const gorN=M(new THREE.SphereGeometry(1.3,24,10,0,6.3,0,1.2),SN);gorN.scale.set(1,.5,.5);at(gorN,0,7.95,0,RE);
// árbol
const AR=new THREE.Group();at(AR,-3.7,0,-3.6,EX);{const w=mat(0x7a5236);at(M(new THREE.CylinderGeometry(.24,.4,4.2,10),w),0,2.1,0,AR);for(const[a,b,l]of[[.7,3.4,2.2],[-.7,3.7,2.0],[.15,4.2,2.0]]){const q=M(new THREE.CylinderGeometry(.09,.17,l,8),w);q.position.set(-Math.sin(a)*l/2,b+Math.cos(a)*l/2,0);q.rotation.z=a;AR.add(q)}}
const copa=new THREE.Group();AR.add(copa);for(let i=0;i<16;i++){const a=i*2.4,q=1.9*Math.sqrt(i/16);at(M(new THREE.IcosahedronGeometry(.85,1),mat([0xffa8cc,0xffc4dc,0xf587b4][i%3],{flatShading:true})),Math.cos(a)*q,5.4+1.1*Math.sin(i*1.7),Math.sin(a)*q*.7,copa)}
const flor=(c,s=1)=>{const G=new THREE.Group();for(let i=0;i<5;i++){const a=i*1.2566;at(M(new THREE.SphereGeometry(.13,8,6),mat(c)),Math.cos(a)*.17,Math.sin(a)*.17,0,G)}at(M(new THREE.SphereGeometry(.11,8,6),mat(0xffd23a)),0,0,.07,G);G.scale.setScalar(s);return G};
const jard=new THREE.Group();EX.add(jard);for(let i=0;i<34;i++){const x=(R()-.5)*13,z=-3+R()*6.5;if(Math.abs(x)<1.1&&z>-1)continue;const f=flor([0xff5d7e,0xffffff,0xb07aff,0xff9a3a][i%4],1.3+R()*.5);at(f,x,.75+R()*.2,z,jard);f.rotation.x=-.35;at(M(new THREE.CylinderGeometry(.03,.03,.8,5),mat(0x4a9a48)),x,.35,z-.03,jard)}
// ---- personajes
const P=mkPaco();EX.add(P.g);
function mkPri(o={},pelo=1){const q=person({cloth:0x4fae5a,skin:0xe8ae86,brow:0xb8501e,pants:0x3a4a80,shoe:0xf4f4f8,...o}),h=q.head,H=mat(0xd8642a,{roughness:.8});const c=M(new THREE.SphereGeometry(.98,22,14,0,6.3,0,1.5),H);c.scale.set(1,.62,.86);at(c,0,.5,-.08,h);if(pelo)for(let i=0;i<9;i++){const k=M(new THREE.ConeGeometry(.24,.75,7),H);const a=(i-4)*.32;at(k,Math.sin(a)*.95,.95+Math.cos(a)*.35,-.05+(i%2)*.25,h);k.rotation.z=-a*1.1}for(const x of[-1,1])for(let j=0;j<3;j++)at(M(new THREE.SphereGeometry(.035,6,5),mat(0xc07040),0),x*(.5+j*.09),-.12-(j%2)*.09,.69,h);return q}
const X=mkPri();EX.add(X.g);const XB=mkPri({cloth:0xe8ae86},0),XC=mkPri({cloth:0xe8ae86,pants:0xe8ae86,shoe:0x7a90e0}),XD=mkPri({cloth:0x6a78d8,pants:0x6a78d8,shoe:0xff9ab0});B1.add(XB.g);B2.add(XC.g);B3.add(XD.g);
// móvil y globo
const mov=()=>{const m=new THREE.Group();at(box(.5,.95,.14,0x22305a,.07),0,0,0,m);at(M(new THREE.PlaneGeometry(.4,.8),new THREE.MeshBasicMaterial({color:0xaef0ff}),0),0,0,.075,m);return m};
const mvP=mov();P.arm[1].add(mvP);at(mvP,0,-1.45,.35);mvP.rotation.x=1.3;const mvX=mov();X.arm[1].add(mvX);at(mvX,0,-1.45,.35);mvX.rotation.x=1.3;const mvB=mov();XB.arm[1].add(mvB);at(mvB,0,-1.45,.3);mvB.rotation.x=1.3;
const GL=M(new THREE.PlaneGeometry(3.7,1.72),new THREE.MeshBasicMaterial({transparent:true,fog:false,map:txt(1000,465,(g,w,h)=>{g.fillStyle='#17b26a';g.beginPath();g.roundRect(10,10,980,350,90);g.fill();g.beginPath();g.moveTo(300,340);g.lineTo(230,455);g.lineTo(480,340);g.fill();g.fillStyle='#fff';g.font='900 215px Inter';g.textAlign='center';g.textBaseline='middle';g.fillText('5 MIN',500,195)})}),0);GL.renderOrder=5;GL.material.depthTest=false;S.add(GL);
// nieve encima de Paco
const mont=[[0,0,1.6],[-1.0,.35,1.0],[1.05,.25,1.1],[.35,1.0,.9],[-.5,-.6,1.1]].map(([x,z,q])=>{const m=M(new THREE.SphereGeometry(1,26,18),SN);at(m,x,0,z,EX);m.q=q;return m});
const cap=M(new THREE.SphereGeometry(1.0,24,12,0,6.3,0,1.35),SN);cap.scale.set(1.03,.75,1);at(cap,0,.82,0,P.head);const hm=[-1,1].map(x=>{const m=M(new THREE.SphereGeometry(.5,16,10),SN);m.scale.y=.55;at(m,x*.95,2.3,0,P.g);return m});
const barba=new THREE.Group();P.head.add(barba);{const b=mat(0xf0f0f4,{roughness:1}),c=mat(0xdcdce6,{roughness:1});for(let i=0;i<5;i++)at(box(1.35-i*.2,.62,.42-i*.03,i%2?c:b,.18),0,-.72-i*.46,.62+i*.05,barba);for(const x of[-1,1])at(box(.3,.9,.5,b,.13),x*.74,-.42,.42,barba)}
const caram=[-.42,-.12,.2,.46].map((x,i)=>{const m=M(new THREE.ConeGeometry(.075,.42+.2*(i%2),8),mat(0xbfe4ff,{roughness:.1}));m.rotation.x=Math.PI;at(m,x,.38,1.14,P.head);return m});
const nido=new THREE.Group();at(nido,0,1.62,0,P.head);for(let i=0;i<4;i++){const m=M(new THREE.TorusGeometry(.62+.04*i,.13,7,18),mat([0x8a5c34,0xa9713c][i%2]));m.rotation.x=Math.PI/2;m.rotation.y=.12*(i%2?1:-1);at(m,0,i*.13,0,nido)}
const paj=(c,s)=>{const G=new THREE.Group(),b=mat(c);at(M(new THREE.SphereGeometry(.42,16,12),b),0,.3,0,G);at(M(new THREE.SphereGeometry(.3,16,12),b),0,.78,.12,G);const k=M(new THREE.ConeGeometry(.1,.3,8),mat(0xff9a2a));k.rotation.x=Math.PI/2;at(k,0,.76,.5,G);for(const x of[-1,1]){at(M(new THREE.SphereGeometry(.07,8,6),mat(0x14121c,{roughness:.1}),0),x*.14,.86,.37,G);const w=M(new THREE.SphereGeometry(.26,10,8),b);w.scale.set(.35,.8,1);at(w,x*.42,.34,-.05,G)}G.scale.setScalar(s);return G};
const mama=paj(0x3f9fe0,1);at(mama,0,.4,0,nido);const poll=[-.38,0,.38].map((x,i)=>{const p=paj(0xffd23a,.62);at(p,x,.4,.15,nido);return p});
const flB=new THREE.Group();barba.add(flB);[[-.4,-.7],[.35,-.95],[-.1,-1.45],[.2,-1.95],[-.25,-2.3]].forEach(([x,y],i)=>at(flor([0xff5d7e,0xb07aff,0xff9a3a][i%3],1.1),x,y,.92,flB));
// pingüino
const PG=new THREE.Group();EX.add(PG);{const n=mat(0x232c46),w=mat(0xffffff),o=mat(0xff9a2a);const b=M(new THREE.SphereGeometry(.8,22,16),n);b.scale.set(1,1.35,.9);at(b,0,1.15,0,PG);const v=M(new THREE.SphereGeometry(.68,20,14),w);v.scale.set(.95,1.3,.8);at(v,0,1.08,.22,PG);const h=PG.h=new THREE.Group();at(h,0,2.35,0,PG);at(M(new THREE.SphereGeometry(.6,20,14),n),0,0,0,h);for(const x of[-1,1]){at(M(new THREE.SphereGeometry(.2,12,10),w),x*.22,.06,.45,h);at(M(new THREE.SphereGeometry(.1,10,8),mat(0x100e18,{roughness:.1}),0),x*.22,.06,.61,h);const a=box(.2,1.1,.5,n,.09);at(a,x*.88,1.25,0,PG);a.rotation.z=x*.3;at(box(.5,.18,.75,o,.08),x*.35,.1,.2,PG)}const k=M(new THREE.ConeGeometry(.16,.45,10),o);k.rotation.x=Math.PI/2;at(k,0,-.12,.75,h);const sc=M(new THREE.TorusGeometry(.5,.15,10,20),mat(0xd6313d));sc.rotation.x=Math.PI/2;at(sc,0,1.95,0,PG)}
// ---- baño
const cuarto=(G,cp,cs)=>{at(M(new THREE.BoxGeometry(16,14,.3),cp),0,7,-3.4,G);at(M(new THREE.BoxGeometry(16,.3,16),cs),0,-.15,3,G);for(const x of[-1,1])at(M(new THREE.BoxGeometry(.3,14,16),cp),x*6.2,7,4,G)};
const az=(a,b,n)=>{const t=txt(256,256,g=>{g.fillStyle=a;g.fillRect(0,0,256,256);g.strokeStyle=b;g.lineWidth=7;g.strokeRect(0,0,128,128);g.strokeRect(128,0,128,128);g.strokeRect(0,128,128,128);g.strokeRect(128,128,128,128)});t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(n,n);return new THREE.MeshStandardMaterial({map:t,roughness:.35})};
cuarto(B1,az('#8fd8d4','#e8fffc',5),az('#f4f0ea','#c8c0b8',5));
{const w=mat(0xffffff,{roughness:.25});at(box(5.6,2.0,3,w,.55),0,1.25,0,B1);at(box(5.9,.3,3.3,w,.14),0,2.2,0,B1);for(const x of[-1,1])for(const z of[-1,1])at(M(new THREE.SphereGeometry(.28,12,10),mat(0xffc94a,{metalness:.5,roughness:.3})),x*2,.2,z*1.0,B1);const g=mat(0xd8dcec,{metalness:.6,roughness:.25});at(M(new THREE.CylinderGeometry(.1,.1,1.6,10),g),2.4,3,-1.2,B1);const t=M(new THREE.TorusGeometry(.35,.1,8,14,Math.PI),g);at(t,2.05,3.8,-1.2,B1);
 at(box(2.6,2.6,.12,0xffc94a,.2),0,7.6,-3.15,B1);at(M(new THREE.PlaneGeometry(2.2,2.2),new THREE.MeshBasicMaterial({color:0xd4f0ff}),0),0,7.6,-3.05,B1)}
const espum=[];for(let i=0;i<46;i++){const m=M(new THREE.SphereGeometry(.28+R()*.32,12,9),mat(0xffffff,{roughness:.5}));const x=(R()-.5)*5;let z=(R()-.5)*2.3;const ce=Math.abs(x+.7)<1.1&&z>0;at(m,x,ce?2.2:2.42+R()*.2,z,B1);m.y=m.position.y;espum.push(m)}
const burb=Array.from({length:18},()=>{const m=M(new THREE.SphereGeometry(.1+R()*.17,14,10),new THREE.MeshStandardMaterial({color:0xffffff,transparent:true,opacity:.45,roughness:.05}),0);B1.add(m);m.q=[R(),R(),R()];return m});
const pato=new THREE.Group();B1.add(pato);{const y=mat(0xffd21e,{roughness:.3});const b=M(new THREE.SphereGeometry(.6,18,14),y);b.scale.set(1,.75,1.2);pato.add(b);at(M(new THREE.SphereGeometry(.4,16,12),y),0,.65,.4,pato);const k=box(.36,.13,.32,0xff8a1e,.06);at(k,0,.58,.84,pato);for(const x of[-1,1])at(M(new THREE.SphereGeometry(.075,8,6),mat(0x14121c),0),x*.17,.76,.74,pato)}
const gorro=new THREE.Group();XB.head.add(gorro);{const c=M(new THREE.SphereGeometry(1.12,24,14,0,6.3,0,1.6),mat(0xff8ab4,{roughness:.35}));c.scale.set(1,.92,.95);at(c,0,.5,0,gorro);const t=M(new THREE.TorusGeometry(1.05,.13,8,30),mat(0xffc4dc));t.rotation.x=Math.PI/2;t.scale.y=.95;at(t,0,.52,.02,gorro);for(let i=0;i<10;i++)at(M(new THREE.SphereGeometry(.11,8,6),mat(0xffffff)),Math.cos(i*2.4)*.8,.95+(i%3)*.2,Math.abs(Math.sin(i*2.4))*.75,gorro)}
// ---- calcetines
cuarto(B2,mat(0xf5c878),mat(0xb07848));
const calc=(c,c2)=>{const G=new THREE.Group(),m=mat(c),n=mat(c2);at(box(.42,.75,.3,m,.1),0,0,0,G);at(box(.44,.16,.33,n,.05),0,.34,0,G);at(box(.42,.34,.62,m,.12),0,-.45,.17,G);at(box(.44,.14,.32,n,.04),0,-.02,0,G);return G};
const CC=[0xff5d6e,0x46b8e0,0xffd936,0x8a6ae0,0x4fc08a,0xff9a3a,0xffffff,0x35406a],pared=[];for(let y=0;y<5;y++){at(M(new THREE.CylinderGeometry(.035,.035,11.6,5),mat(0xffffff),0),0,3.0+y*1.55,-2.9,B2);for(let x=0;x<9;x++){const c=calc(CC[(x*3+y*5)%8],CC[(x+y*3+4)%8]);at(c,-5+x*1.25,2.5+y*1.55,-2.75,B2);c.rotation.y=.9;pared.push(c)}}
const c1=calc(0x46b8e0,0xffffff),c2=calc(0x46b8e0,0xffffff);c1.scale.setScalar(1.5);c2.scale.setScalar(1.5);XC.arm[0].add(c1);XC.arm[1].add(c2);at(c1,0,-1.75,.1);at(c2,0,-1.75,.1);
at(box(1.75,1.5,1.2,0xffffff,.2),0,.72,0,XC.g);const c3=calc(0xff5d6e,0xffd936);c3.scale.setScalar(1.35);at(c3,.85,1.05,.1,XC.head);c3.rotation.set(.2,.9,-1.2);
// ---- cocina
cuarto(B3,mat(0x7a86c4),az('#e8e4f4','#b8b0d0',5));
{const w=mat(0xdfe8f4,{roughness:.3});at(box(4.2,8.4,.4,w,.1),0,4.3,-2.6,B3);for(const x of[-1,1])at(box(.35,8.4,2.6,w,.12),x*2.1,4.3,-1.4,B3);at(box(4.5,.4,2.6,w,.12),0,8.5,-1.4,B3);at(box(4.5,.4,2.6,w,.12),0,.2,-1.4,B3);at(M(new THREE.PlaneGeometry(3.9,8),new THREE.MeshBasicMaterial({color:0xfff6d8}),0),0,4.3,-2.35,B3);const d=box(.35,8.4,3.6,w,.12);at(d,-3.0,4.3,1.3,B3);d.rotation.y=-.5;for(let i=0;i<4;i++)at(box(3.9,.12,2.0,0xbfd8ee,.04),0,2.2+i*1.65,-1.4,B3);
 const it=[[0xe0453a,1],[0x4fae5a,0],[0xffc21e,1],[0xffffff,0],[0xff8ab4,1],[0x46b8e0,0]];for(let y=0;y<4;y++)for(let x=0;x<4;x++){const[c,q]=it[(x*5+y*3)%6];const h=.5+((x+y)%3)*.22;at(q?M(new THREE.CylinderGeometry(.28,.28,h,14),mat(c)):box(.55,h,.55,c,.1),-1.4+x*.93,2.28+y*1.65+h/2,-1.3,B3)}}
const muslo=new THREE.Group();{const m=M(new THREE.SphereGeometry(.45,16,12),mat(0xc87a34));m.scale.set(1,1.3,1);muslo.add(m);at(M(new THREE.CylinderGeometry(.1,.1,.8,8),mat(0xfff4e4)),0,-.8,0,muslo);at(M(new THREE.SphereGeometry(.17,10,8),mat(0xfff4e4)),0,-1.2,0,muslo)}XD.arm[1].add(muslo);at(muslo,-.1,-1.55,.3);muslo.rotation.set(1.5,0,1.0);muslo.scale.setScalar(.85);
const frio=Array.from({length:10},()=>{const s=glow(0xffffff,1,.2);s.material.blending=THREE.NormalBlending;B3.add(s);s.q=[R(),R(),R()];return s});
// partículas
const copos=Array.from({length:230},()=>{const m=M(new THREE.SphereGeometry(.05+R()*.06,6,5),new THREE.MeshBasicMaterial({color:0xffffff}),0);EX.add(m);m.q=[R(),R(),R(),R()];return m});
const pets=Array.from({length:40},(_,i)=>{const m=M(new THREE.CircleGeometry(.13,7),new THREE.MeshBasicMaterial({color:[0xffa8cc,0xffd0e2][i%2],side:THREE.DoubleSide}),0);EX.add(m);m.q=[R(),R(),R(),R()];return m});
const vaho=Array.from({length:6},()=>{const s=glow(0xffffff,1,.3);s.material.blending=THREE.NormalBlending;EX.add(s);return s});
// ---- tiempos
const cuts=[0,T.b[0]-.12,T.c[0]-.22,T.d[0]-.12,T.e[0]-.25,T.f[0]-.12,T.g[0]-.3,T.g[0]+1.0,T.h[0]-.15,T.h[1]+.1,T.i[1]-.55];
const CRI=T.h[1]+.18;window.EV={cuts,CRI};const shot=t=>shotOf(cuts,t);
function renderAt(t){const s=shot(t),u=t-cuts[s],Du=(cuts[s+1]??TOTAL)-cuts[s],k=cl(u/Du);let C,sk=.006,f={},fx={};
 [P,X,XB,XC,XD].forEach(reset);const int=s===1?1:s===3?2:s===5?3:0,pri=s>=6;EX.visible=!int;B1.visible=int===1;B2.visible=int===2;B3.visible=int===3;
 const inv=s===10?ss(.15,.9,u):0; // vuelve el invierno
 const N=pri?inv:1;S.background.set(0x9fb8dc).lerp(new THREE.Color(0x7ccaf6),1-N);S.fog.color.copy(S.background);suelo.material.color.set(0x7cc868).lerp(new THREE.Color(0xf2f6ff),N);hemi.intensity=int?1.35:mix(1.55,1.4,N);sun.color.set(N>.5?0xe8eeff:0xffe8b8);sun.intensity=int?1.5:mix(2.5,1.7,N);techos.forEach(q=>q.visible=N>.5);gorN.visible=N>.5;copa.visible=pri&&N<.6;copa.scale.setScalar(pri?1-.3*N:1);jard.visible=pri&&N<.6;
 const sp=s===0||s===10?.25:s===8||s===9?.2:7;hM.rotation.z=-(t*sp+.3);hH.rotation.z=-(s*1.1+t*sp/12+1);
 // Paco esperando
 const niv=s<2?0:s===2?1:s===4?2:0;P.g.visible=s!==10;P.g.position.set(-.55,.17,.4);X.g.visible=pri;P.g.rotation.y=.08;mvP.visible=s<6;
 mont.forEach(m=>{const h=[.22,1.25+.35*k,2.05+.25*k][niv]*m.q/1.3;m.visible=!pri;m.scale.set([1.0,1.75,2.1][niv]*m.q/1.2,h,[.9,1.3,1.45][niv]*m.q/1.2)});
 cap.visible=!pri;cap.scale.set(1.03,[.32,.8,.45][niv],1);hm.forEach(m=>{m.visible=!pri;m.scale.set([.8,1.1,1.3][niv],[.3,.6,.7][niv],1)});
 barba.visible=s===4||(s>=6);barba.scale.setScalar(1);flB.visible=s>=6;caram.forEach(m=>m.visible=s===2||s===4);nido.visible=s===4||s>=6;mama.visible=s===4;poll.forEach((p,i)=>{p.visible=s>=6;p.position.y=.4+.14*Math.abs(Math.sin(t*9+i*1.3));p.rotation.y=.4*Math.sin(t*4+i)});mama.rotation.y=.9*Math.sin(t*2.3);
 PG.visible=s===4;mont.forEach(m=>0);
 GL.visible=s===0||s===2||s===4||s===10;
 P.arm[1].rotation.set(-1.0,0,-.12);P.arm[0].rotation.set(0,0,-.1);
 if(s===0){const w=ss(1.1,1.35,u);f={mouth:0,eye:.95,big:1.05,br:.4,lx:mix(.5,0,w),ly:mix(-.7,.1,w)};P.head.rotation.z=.05*Math.sin(t*4);P.head.rotation.x=mix(.12,0,w);P.arm[0].rotation.z=-.1-2.1*back(lin(1.25,1.5,u))*(1);P.leg[1].rotation.x=-.12*Math.abs(Math.sin(t*8))}
 if(s===2){const w=.045*Math.sin(t*46);P.g.position.x+=w;P.arm[0].rotation.set(-1.2,0,.75);P.arm[1].rotation.set(-1.1,0,-.05);f={mouth:0,sad:1,eye:.75,br:.7,ang:-.35,lx:.45,ly:-.5}}
 if(s===4){const z=ss(.55,.75,u),y=ss(1.05,1.25,u);P.g.position.x+=.02*Math.sin(t*40);P.arm[0].rotation.set(0,0,-.2);P.arm[1].rotation.set(0,0,.2);f={mouth:0,eye:.55,br:.2,lx:-.9*z,ly:-.35*z};PG.position.set(mix(-4.4,-2.35,ss(0,.55,u)),1.0,2.0);PG.rotation.y=mix(1.4,.35,z)+0;PG.rotation.z=.14*Math.sin(t*16)*(1-z);PG.h.rotation.y=.75*z;PG.h.rotation.z=.25*y}
 // baño
 if(int===1){XB.g.position.set(-.7,.95,-.15);XB.g.rotation.y=.12;XB.arm[1].rotation.set(-1.7,0,.45);XB.arm[0].rotation.set(-.3,0,-1.35);XB.head.rotation.z=.1*Math.sin(t*6);fx={mouth:0,eye:.42,br:.4,lx:.3,ly:-.2};XB.leg.forEach(l=>l.visible=false);pato.position.set(1.75,2.95+.12*Math.sin(t*5),.75);pato.rotation.set(0,-.5+.3*Math.sin(t*2),.1*Math.sin(t*5));espum.forEach((m,i)=>m.position.y=m.y+.05*Math.sin(t*4+i));burb.forEach(m=>{const y=(m.q[1]+t*.35)%1;m.position.set((m.q[0]-.5)*5.5,2.6+y*6,(m.q[2]-.3)*2+.6);m.scale.setScalar(y>.95?.01:1)});XB.face(fx)}
 if(int===2){XC.g.position.set(0,0,.3);const z=Math.floor(u/.38)%2;const a=ss(0,.1,(u%.38));XC.arm[0].rotation.set(-1.9+(z?.35:0),0,-.45);XC.arm[1].rotation.set(-1.9+(z?0:.35),0,.45);const d=(z?1:-1)*mix(-1,1,a);XC.head.rotation.y=.28*d;XC.head.rotation.z=-.08*d;fx={mouth:0,sad:1,eye:.85,br:.5,ang:.3,lx:.8*d,ly:.25};pared.forEach((c,i)=>c.rotation.z=.06*Math.sin(t*3+i));XC.face(fx)}
 if(int===3){XD.g.position.set(.1,0,1.1);XD.g.rotation.y=-.2;const m=Math.abs(Math.sin(u*13));XD.arm[1].rotation.set(-1.58+.12*m,0,-.1);XD.arm[0].rotation.set(-.2,0,-.9);XD.head.rotation.z=.08*Math.sin(u*13);fx={mouth:.25+.7*m,mw:1.1,eye:.62,br:.6,lx:-.5};XD.face(fx);frio.forEach(q=>{const y=(q.q[1]+t*.5)%1;q.position.set((q.q[0]-.5)*4,4-y*4,-.4+y*1.5);q.scale.setScalar(1+y*2);q.material.opacity=.2*(1-y)})}
 // primavera
 if(pri){X.g.rotation.y=-.3;X.g.position.set(1.75,.17,.7);mvX.visible=s===10;P.arm[1].rotation.set(0,0,.1);P.arm[0].rotation.set(0,0,-.1);
  if(s===6){X.g.visible=false;const w=lin(.45,.6,u)-lin(.7,.85,u);f={mouth:0,eye:.6*(1-w)+.03,br:.1,lx:.0,ly:.7*ss(.3,.5,u)}}
  if(s===7){const w=ss(0,.75,u);X.g.position.x=mix(5.8,1.75,w);X.g.position.y=.17+.35*Math.abs(Math.sin(u*11))*(1-w*.7);X.arm[1].rotation.set(0,0,2.6+.35*Math.sin(t*16));X.leg.forEach((l,i)=>l.rotation.x=(i?1:-1)*.8*Math.sin(u*14)*(1-w));fx={mouth:.8,mw:1.25,br:.7,big:1.05,lx:-.5};f={mouth:0,eye:.6,br:-.1,lx:ss(.35,.5,u)}}
  if(s===8){X.arm[1].rotation.set(-1.2,0,.4);X.arm[0].rotation.set(0,0,-.35);const h=t<T.h[1]?Math.abs(Math.sin(t*15)):0;fx={mouth:.15+.6*h,mw:1.1,br:.7,lx:-.75};X.head.rotation.y=-.35;X.head.rotation.z=.08*Math.sin(t*5);f={mouth:0,eye:.6,lx:.75,ly:.1};P.head.rotation.y=.15}
  if(s===9){const z=ss(.62,.78,u),wk=ss(.95,Du,u);X.arm.forEach((a,j)=>a.rotation.set(-.2,0,(j?1:-1)*.15));X.head.rotation.y=-.35;const ti=u>.12&&u<.5;f=z<.5?{mouth:0,eye:ti?(Math.sin(u*70)>0?.35:.75):.6,sad:1,ang:.45*ss(.1,.2,u),br:-.2,lx:0}:{mouth:0,eye:.9,br:.5,big:1.05,lx:.5};if(z>.5&&wk<=0)P.arm[1].rotation.set(-1.3,0,.5);P.head.rotation.y=.4*z*(1-wk);if(wk>0){P.g.rotation.y=mix(.08,-1.35,cl(wk*5));P.g.position.x=mix(-.55,-5.2,wk);P.g.position.y=.17+.2*Math.abs(Math.sin(u*12));P.leg.forEach((l,i)=>l.rotation.x=(i?1:-1)*.75*Math.sin(u*12));P.arm.forEach((l,i)=>l.rotation.x=(i?-1:1)*.6*Math.sin(u*12))}fx={mouth:wk>.1?.5:.0,eye:1,br:.8,big:mix(1,1.15,wk),lx:-.8}}
  if(s===10){const z=ss(.55,.8,u);X.g.position.set(mix(1.75,-.55,ss(0,.35,u)),.17,.4);X.g.rotation.y=.08;X.arm[1].rotation.set(-1.0,0,-.12);X.head.rotation.x=.12*(1-z);fx=z<.5?{mouth:0,eye:.95,lx:.5,ly:-.7,br:.4}:{mouth:.9,big:1.32,pup:.55,br:1.2,ang:-.3};}
  X.face(fx)}
 P.face(f);if(s>=6)P.smile.visible=false;P.smile.position.z=.69;
 {const o=s===10?back(lin(.35,.55,u)):s===0?1:back(lin(.12,.34,u));const b=s===10?X.g.position:P.g.position;GL.position.set(b.x+.75,5.75+(niv?.1:0)+.07*Math.sin(t*4),1.7);if(s===4)GL.position.set(.95,7.15,1.7);GL.scale.setScalar(Math.max(.001,o)*(s===4?.72:.88))}
 const vi=s===2||s===4?3.2:1.4;copos.forEach((m,i)=>{m.visible=!int&&(!pri||(N>.05&&i<230*N));const y=((m.q[1]-t*(.14+.12*m.q[3])*vi*.7)%1+1)%1;m.position.set((m.q[0]-.5)*15+Math.sin(t*1.5+i)*.4-(s===2||s===4?(1-y)*4:0),y*12,-5+m.q[2]*12)});
 pets.forEach((m,i)=>{m.visible=pri&&N<.5;const y=((m.q[1]-t*.16)%1+1)%1;m.position.set(-5+m.q[0]*10+Math.sin(t*2+i)*.6,y*8,-3+m.q[2]*6);m.rotation.set(t*2+i,t*3,i)});
 vaho.forEach((q,i)=>{const w=(t*.8+i/6)%1;q.visible=s===2;q.position.set(P.g.position.x+.2+w*1.2,2.75+w*.7,1.5+w*.8);q.scale.setScalar(.3+w*1.1);q.material.opacity=.35*(1-w)});
 C=[()=>({p:[mix(1.0,.4,k),mix(3.4,3.7,k),mix(11.8,10.7,k)],q:[mix(.45,.3,k),mix(3.75,3.8,k),0],f:50}),
 ()=>({p:[mix(.6,.1,k),mix(4.7,4.4,k),mix(10.2,8.9,k)],q:[.1,3.2,0],f:46}),
 ()=>({p:[mix(-1.2,-.4,k),mix(3.0,3.4,k),mix(10.6,9.6,k)],q:[.2,3.75,0],f:50}),
 ()=>({p:[mix(-.7,.3,k),mix(3.6,3.8,k),mix(9.6,8.8,k)],q:[0,3.1,0],f:50}),
 ()=>({p:[mix(.7,.1,k),mix(3.8,3.9,k),mix(12.9,12.1,k)],q:[-.45,4.1,0],f:50}),
 ()=>({p:[mix(1.0,.4,k),mix(3.7,3.6,k),mix(9.9,8.8,k)],q:[0,3.2,0],f:50}),
 ()=>({p:[mix(.4,-.1,k),mix(4.0,4.1,k),mix(8.4,9.3,k)],q:[-.5,mix(3.8,3.7,k),0],f:46}),
 ()=>({p:[mix(.9,.7,k),mix(3.8,3.6,k),mix(11.2,10.6,k)],q:[.55,3.4,0],f:50}),
 ()=>({p:[mix(.9,.7,k),mix(3.8,3.7,k),mix(9.4,8.9,k)],q:[.55,3.25,.2],f:50}),
 ()=>({p:u<.92?[-.4,3.6,mix(6.9,6.2,cl(u/.92))]:[mix(.5,.7,k),3.6,mix(10.4,11,k)],q:u<.92?[-.45,3.25,.4]:[.2,3.4,0],f:u<.92?48:50}),
 ()=>({p:[mix(.7,.9,k),mix(3.5,3.4,k),mix(11.2,11.7,k)],q:[mix(.6,.45,k),3.75,0],f:50})][s]();
 key.position.set(C.p[0]*.6+1.2,C.p[1]+1,C.p[2]*.55);key.intensity=int?14:9;
 cam.position.set(C.p[0]+sk*Math.sin(t*61),C.p[1]+sk*Math.sin(t*73+1),C.p[2]);cam.fov=C.f;cam.updateProjectionMatrix();cam.lookAt(...C.q);
 r.render(S,cam)}
const capY={a:1560,b:1560,c:1560,d:1560,e:1560,f:1560,g:1560,h:1560,i:1560};
window.frame=(t)=>{t=Math.min(t,TOTAL-.001);renderAt(t);base2d(t,[[T.g[0]-.3,.6]],.12);subs(t,capY);if(t>T.i[1]-.2)pill(t,T.i[1]-.2,'Mándaselo al que nunca llega',1680);firma()};
