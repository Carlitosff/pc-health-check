// ===== CAP. 3 "LA ISLA" =====
r.toneMappingExposure=1.1;S.background=null;S.fog=new THREE.Fog(0x24346e,60,210);
const hemi=new THREE.HemisphereLight(0x9fb4ff,0x5a6aa0,1.4);S.add(hemi);
const sun=new THREE.DirectionalLight(0xdfe6ff,2);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-20,right:20,top:20,bottom:-20,near:1,far:110});sun.shadow.bias=-.0008;sun.shadow.normalBias=.04;S.add(sun,sun.target);
const key=new THREE.PointLight(0xffe8cc,8,30,1.4);S.add(key);
const SNOWM=mat(0xf4f8ff,{roughness:.95}),bulbC=[0xff5d6e,0xffd936,0x46e0c8,0xff9a3a,0x9fb8ff,0xff8ad0];
const cielo=(a)=>{const m=M(new THREE.SphereGeometry(260,32,20),new THREE.MeshBasicMaterial({side:THREE.BackSide,fog:false,depthWrite:false,map:txt(8,512,(g,w,h)=>{const d=g.createLinearGradient(0,0,0,h);a.forEach(([p,c])=>d.addColorStop(p,c));g.fillStyle=d;g.fillRect(0,0,w,h)})}),0);S.add(m);return m};
const noche=cielo([[0,'#0b1440'],[.3,'#1c2c74'],[.47,'#4a5cae'],[.5,'#6f7cc8'],[1,'#1c2c74']]),alba=cielo([[0,'#2f6fd0'],[.3,'#58a4ec'],[.4,'#9fc4e8'],[.455,'#ffb890'],[.49,'#ffd890'],[.5,'#fff0c4'],[1,'#ffd9a0']]);
const est=new THREE.Group();S.add(est);for(let i=0;i<160;i++){const a=R()*6.283,e=.12+R()*1.2;at(M(new THREE.SphereGeometry(.35+R()*.35,5,4),new THREE.MeshBasicMaterial({color:0xffffff,fog:false}),0),Math.cos(a)*Math.cos(e)*230,Math.sin(e)*230,Math.sin(a)*Math.cos(e)*230,est)}
const luna=M(new THREE.SphereGeometry(16,28,20),new THREE.MeshBasicMaterial({color:0xfff4d2,fog:false}),0);S.add(luna);const lg=glow(0xffeec0,95,.5);S.add(lg);
const nub=[];for(let i=0;i<9;i++){const n=new THREE.Group();for(let j=0;j<5;j++)at(M(new THREE.SphereGeometry(5+R()*4,12,9),new THREE.MeshBasicMaterial({color:[0xfff4ea,0xffe0cc][j%2],fog:false}),0),j*6-12,R()*2.5,0,n);const a=i/9*6.283;at(n,Math.cos(a)*170,34+R()*40,Math.sin(a)*170,S);n.lookAt(0,40,0);nub.push(n)}
const mar=M(new THREE.PlaneGeometry(420,420,84,84),mat(0x1f4f9a,{roughness:.3,metalness:.25,flatShading:true}),0);mar.rotation.x=-Math.PI/2;S.add(mar);mar.receiveShadow=true;const mp=mar.geometry.attributes.position,m0=mp.array.slice();
const BO=new THREE.Group();S.add(BO);const RW=9.8;
// ---------- noria
const WG=new THREE.Group(),WR=new THREE.Group();BO.add(WG);WG.add(WR);const cabs=[],rb=[],slats=[];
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
const barco=new THREE.Group();BO.add(barco);const pes=person({cloth:0xffc21e,sleeve:0xffc21e,skin:0xe0a27a,brow:0xf0f0f4,pants:0xd99a10,shoe:0x2a3a5a});
{const sh=new THREE.Shape();sh.moveTo(-2.6,-6);sh.lineTo(2.6,-6);sh.lineTo(2.8,2);sh.quadraticCurveTo(2.2,6,0,8);sh.quadraticCurveTo(-2.2,6,-2.8,2);sh.closePath();const h=M(new THREE.ExtrudeGeometry(sh,{depth:2,bevelEnabled:true,bevelSize:.25,bevelThickness:.2,bevelSegments:2}),mat(0xd6413d,{roughness:.5}));h.rotation.x=Math.PI/2;at(h,0,1.0,0,barco);const dk=M(new THREE.ShapeGeometry(sh),mat(0xc98a4c),1);dk.rotation.x=Math.PI/2;dk.material.side=THREE.DoubleSide;at(dk,0,1.24,0,barco);at(box(3.2,2.6,2.6,0xfff4e0,.2),0,2.5,-4,barco);at(box(3.6,.35,3.0,0x2b6fc0,.12),0,3.95,-4,barco);at(box(1.6,1,.1,new THREE.MeshBasicMaterial({color:0xffd27a}),.04),0,2.8,-2.68,barco);
 barco.add(pes.g);pes.g.scale.setScalar(.82);pes.g.position.set(0,2.05,1.2);const Y=mat(0xffc21e,{roughness:.4});const hh=pes.head;const d=M(new THREE.SphereGeometry(.95,24,12,0,6.3,0,1.5),Y);d.scale.y=.8;at(d,0,.58,0,hh);const br=M(new THREE.CylinderGeometry(1.25,1.38,.12,26),Y);at(br,0,.62,-.08,hh);const bd=mat(0xf2f2f6,{roughness:1});at(box(1.5,.75,.4,bd,.18),0,-.72,.55,hh);for(const x of[-1,1])at(box(.32,.8,.5,bd,.14),x*.72,-.4,.45,hh);at(box(.62,.2,.24,bd,.09),0,-.23,.78,hh);
 const ro=new THREE.Group();pes.arm[1].add(ro);ro.position.set(0,-1.3,.2);const c=M(new THREE.CylinderGeometry(.04,.07,5,6),mat(0x8a5430));at(c,0,0,2.3,ro);c.rotation.x=Math.PI/2;ro.rotation.set(.5,1.25,0)}

for(const x of[-1,1]){const b=box(.5,.7,11.5,0xffbe34,.12);at(b,x*2.95,3.6,-10.6,BO);b.rotation.x=.50}
{const ch=M(new THREE.CylinderGeometry(.5,.6,2.6,16),mat(0xe03a48));at(ch,-.7,5.3,-4,BO);at(M(new THREE.CylinderGeometry(.62,.62,.35,16),mat(0xfff4e0)),-.7,6.5,-4,BO)}
const ex2=exC;
// ballena-isla
const W3=new THREE.Group();S.add(W3);const bm=mat(0x3f7fa8,{roughness:.6}),bl2=mat(0xf0e6d2,{roughness:.8});
{const b=M(new THREE.SphereGeometry(1,64,44),bm);b.scale.set(11,7.5,14);at(b,0,-1.5,0,W3);const v=M(new THREE.SphereGeometry(1,48,30),bl2);v.scale.set(10.4,6.4,13.5);at(v,0,-3.7,.35,W3);
 for(let i=0;i<9;i++){const g=M(new THREE.TorusGeometry(1,.012,6,60,Math.PI),mat(0xcdbfa6),0);}
 const sa=M(new THREE.SphereGeometry(1,40,20),mat(0xf6d99a,{roughness:1}));sa.scale.set(7.4,1.25,7.6);at(sa,0,5.25,-.4,W3);
 for(let i=0;i<26;i++){const a=i*2.4,q=6+R()*2.4;const x=Math.cos(a)*q,z=Math.sin(a)*q-.4;const y=7.5*Math.sqrt(Math.max(0,1-(x/11)**2-(z/14)**2))-1.5;if(z>5.5&&Math.abs(x)<5)continue;const m=M(new THREE.IcosahedronGeometry(.5+R()*.7,1),mat([0x5fae5a,0x4a9a58,0x7fc060][i%3],{flatShading:true}));m.scale.y=.55;at(m,x,y+.05,z,W3)}
 for(let i=0;i<14;i++){const a=i*2.4,x=Math.cos(a)*(7+R()*3),z=2+Math.sin(a)*6;const y=7.5*Math.sqrt(Math.max(0,1-(x/11)**2-(z/14)**2))-1.5;const m=M(new THREE.SphereGeometry(.35+R()*.3,10,8),mat(0xe8e0d0));m.scale.y=.6;at(m,x,y,z,W3)}}
const EY=[-1,1].map(x=>{const e=new THREE.Group();at(e,x*3.9,2.3,10.7,W3);e.rotation.y=x*.3;const w=M(new THREE.SphereGeometry(1.75,28,20),mat(0xffffff,{roughness:.2}));w.scale.z=.7;e.add(w);const p=e.p=new THREE.Group();e.add(p);const pb=M(new THREE.SphereGeometry(.85,22,16),mat(0x16121f,{roughness:.15}),0);pb.scale.z=.35;at(pb,0,0,1.02,p);at(M(new THREE.SphereGeometry(.24,10,8),new THREE.MeshBasicMaterial({color:0xffffff}),0),.3,.34,1.3,p);
 const l=e.l=new THREE.Group();e.add(l);const lm=M(new THREE.SphereGeometry(1.95,28,16,0,6.3,0,1.62),bm);lm.scale.z=.78;l.add(lm);const l2=e.l2=new THREE.Group();e.add(l2);const lm2=M(new THREE.SphereGeometry(1.95,28,16,0,6.3,0,1.62),bm);lm2.scale.z=.78;l2.add(lm2);l2.rotation.x=Math.PI;const br=e.br=box(2.6,.6,.7,0x2f6488,.25);at(br,0,2.5,.7,e);return e});
const SO=M(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(Array.from({length:17},(_,i)=>{const x=(i-8)*.55,y=-.1-1.5*Math.cos(x/4.4*1.57);return V(x,y,14*Math.sqrt(1-(x/11)**2-((y+1.5)/7.5)**2)+.12)})),50,.2,8),mat(0x173a56),0);W3.add(SO);
const BOCA=new THREE.Group();at(BOCA,0,-.6,14.2,W3);const bd=M(new THREE.CircleGeometry(1,48),new THREE.MeshBasicMaterial({map:txt(256,256,g=>{const d=g.createRadialGradient(128,150,10,128,128,130);d.addColorStop(0,'#1a0610');d.addColorStop(.6,'#4a1022');d.addColorStop(1,'#a03a50');g.fillStyle=d;g.fillRect(0,0,256,256)})}),0);BOCA.add(bd);const lab=M(new THREE.TorusGeometry(1.05,.17,14,48),bm);BOCA.add(lab);
const cola=new THREE.Group();at(cola,0,-8,-19,W3);{const s=M(new THREE.CylinderGeometry(1.1,2.6,11,16),bm);at(s,0,0,0,cola);for(const x of[-1,1]){const f=M(new THREE.SphereGeometry(1,24,16),bm);f.scale.set(4.6,1.7,.7);at(f,x*3.4,6.6,0,cola);f.rotation.z=x*.45}}
const espu=M(new THREE.TorusGeometry(1,.05,8,60),new THREE.MeshBasicMaterial({color:0xffffff}),0);espu.rotation.x=Math.PI/2;S.add(espu);
// palmera
const PA=new THREE.Group();at(PA,-.2,6.2,-4.6,W3);const PT=PA.t=new THREE.Group();PA.add(PT);{let q=PT;PA.s=[];for(let i=0;i<6;i++){const g=new THREE.Group();at(g,0,i?1.05:0,0,q);at(M(new THREE.CylinderGeometry(.34-.02*i,.42-.02*i,1.15,10),mat([0xa9713c,0x96602f][i%2])),0,.5,0,g);PA.s.push(g);q=g}for(let i=0;i<8;i++){const h=new THREE.Group();at(h,0,1.1,0,q);h.rotation.y=i*.785;const l=M(new THREE.SphereGeometry(1,14,8),mat([0x3fae52,0x5cc060][i%2],{flatShading:true}));l.scale.set(.5,.14,1.9);at(l,0,.05,1.7,h);l.rotation.x=.38}for(let i=0;i<3;i++)at(M(new THREE.SphereGeometry(.3,10,8),mat(0x7a4a26)),Math.cos(i*2.1)*.4,.8,Math.sin(i*2.1)*.4,q)}
// hoguera
const HG=new THREE.Group();W3.add(HG);for(let i=0;i<5;i++){const l=M(new THREE.CylinderGeometry(.12,.14,1.5,8),mat(0x7a4a26));l.rotation.set(1.35,i*1.256,0,'YXZ');at(l,Math.sin(i*1.256)*.35,.2,Math.cos(i*1.256)*.35,HG)}const llam=[0,1,2,3,4].map(i=>{const m=M(new THREE.ConeGeometry(.3,.9,8),new THREE.MeshBasicMaterial({color:[0xff7a1e,0xffc21e,0xff4d2e][i%3]}),0);HG.add(m);return m});
// personajes de la isla
const P=hinge(mkPaco()),A=mkAbu(),D=mkDri();[P,A,D].forEach(q=>S.add(q.g));
const CRP=croq();CRP.scale.setScalar(2.3);CRP.rotation.z=1.2;P.arm[1].add(CRP);CRP.position.set(0,-1.75,.1);
const pez=new THREE.Group();pes.head.add(pez);at(pez,0,1.35,0);{const m=mat(0x5fc8e0,{roughness:.3});const b=M(new THREE.SphereGeometry(.5,16,12),m);b.scale.set(1.3,.7,.45);pez.add(b);const t=M(new THREE.ConeGeometry(.35,.5,4),m);t.rotation.z=-Math.PI/2;t.rotation.z=Math.PI/2*-1;at(t,-.8,0,0,pez);t.scale.z=.3;for(const z of[-1,1])at(M(new THREE.SphereGeometry(.09,8,8),mat(0x14121c)),.4,.08,z*.18,pez)}
const cana=new THREE.Group();S.add(cana);const cm_=M(new THREE.CylinderGeometry(.05,.11,1,8),mat(0x8a5430));S.add(cm_);const hil=M(new THREE.CylinderGeometry(.03,.03,1,5),new THREE.MeshBasicMaterial({color:0xffffff}),0);S.add(hil);const CB=croq();CB.scale.setScalar(5.2);S.add(CB);const cbg=glow(0xffd070,5,.4);S.add(cbg);
const cs=new THREE.Shape();cs.moveTo(0,-.5);cs.bezierCurveTo(-.9,.05,-.55,.62,-.22,.55);cs.bezierCurveTo(-.08,.52,0,.4,0,.3);cs.bezierCurveTo(0,.4,.08,.52,.22,.55);cs.bezierCurveTo(.55,.62,.9,.05,0,-.5);const cg=new THREE.ExtrudeGeometry(cs,{depth:.16,bevelEnabled:true,bevelSize:.05,bevelThickness:.05,bevelSegments:2});cg.center();const cora=()=>M(cg,new THREE.MeshStandardMaterial({color:0xff2e55,roughness:.3,emissive:0xff2e55,emissiveIntensity:.35}),0);
EY.forEach(e=>{e.h=cora();e.h.scale.setScalar(2.4);at(e.h,0,0,1.5,e)});const cz=Array.from({length:10},()=>{const m=cora();S.add(m);return m});
// lengua
const LM=mat(0xf0708a,{roughness:.45});let LE=null;const lengua=(pts,w=.62)=>{if(LE){W3.remove(LE);LE.geometry.dispose()}LE=null;if(!pts)return;LE=M(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(p=>V(...p))),48,w,12),LM);W3.add(LE)};const LP=M(new THREE.SphereGeometry(.62,16,12),LM);W3.add(LP);
// agua
const gor=Array.from({length:130},(_,i)=>{const m=M(new THREE.SphereGeometry(.22+R()*.5,8,6),new THREE.MeshBasicMaterial({color:[0xffffff,0xbfe6ff,0x8fd0f8][i%3]}),0);S.add(m);const a=R()*6.283;m.v=[Math.cos(a),R(),Math.sin(a),R()];return m});
const hum=Array.from({length:26},()=>{const s=glow(0xffffff,1,0);s.material.blending=THREE.NormalBlending;S.add(s);return s});
const spd=Array.from({length:22},()=>{const m=M(new THREE.BoxGeometry(.06,4,.06),new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.4}),0);S.add(m);m.q=[R(),R(),R()];return m});
const gy=(x,z)=>Math.max(7.5*Math.sqrt(Math.max(0,1-(x/11)**2-(z/14)**2))-1.5,5.25+1.25*Math.sqrt(Math.max(0,1-(x/7.4)**2-((z+.4)/7.6)**2)));
let OV={};const T3={"a": [0.08, 1.688], "b": [1.938, 2.973], "c": [3.873, 5.484], "d": [5.734, 7.7], "e": [8.0, 9.439], "f": [9.689, 10.964], "g": [11.314, 12.65], "h": [13.35, 15.311], "i": [15.661, 16.85], "j": [17.4, 18.937], "k": [19.337, 20.361], "l": [20.911, 22.654], "m": [23.354, 25.619], "n": [25.769, 27.696]},TOT3=28.296;
// ---- tiempos
const SPL=T3.b[0]+.12,OJO=T3.g[0]+.55,EMR=T3.h[0]+.95,ZAM=T3.i[1]+.18,GRA=T3.k[1]+.1,CRAC=T3.n[0]+1.15;
const cut3=[0,T3.a[0]+.8,T3.b[0]-.22,T3.b[1]-.12,T3.c[0]-.08,T3.d[0]-.08,T3.e[0]-.12,T3.f[0]-.08,T3.g[0]-.1,T3.h[0]-.12,T3.i[0]-.12,T3.j[0]-.12,T3.k[0]-.15,T3.l[0]-.12,T3.m[0]-.15,T3.n[0]-.06];
const shot3=t=>shotOf(cut3,t);
const WY=7.6,WZ=-16.4;
function renderBal(t){const s=shot3(t),u=t-cut3[s],Du=(cut3[s+1]??TOT3)-cut3[s],k=cl(u/Du),N=s<6;let C,sk=.012,f={},fa={eye:.88,br:.2},fd={mouth:0},fp={mouth:0,eye:.8};
 noche.visible=est.visible=luna.visible=lg.visible=N;alba.visible=!N;nub.forEach(n=>n.visible=!N);S.fog.color.set(N?0x3a4c98:0xffe0b0);hemi.color.set(N?0xa8baff:0xfff2e4);hemi.groundColor.set(N?0x5a6aa0:0x8a9ac0);hemi.intensity=N?1.5:1.7;sun.color.set(N?0xdfe6ff:0xffe0b0);sun.intensity=N?2.1:2.6;mar.material.color.set(N?0x1f4f9a:0x2f9fb8);
 [P].forEach(reset);[A,D].forEach(q=>{q.g.rotation.set(0,0,0);q.arm.forEach(a=>a.rotation.set(0,0,0));q.leg.forEach(a=>a.rotation.set(0,0,0));q.head.rotation.set(0,0,0)});const pa=P.arm;
 {const a=mp.array,am=s<=1?.5:s===2?.7:.4;for(let i=0;i<mp.count;i++)a[i*3+2]=am*(Math.sin(m0[i*3]*.35+t*1.6)+.9*Math.sin(m0[i*3+1]*.5+t*1.3));mp.needsUpdate=true}
 // barco con noria
 const q=lin(SPL-.42,SPL,t),fall=t<SPL?mix(46,WY,0):WY;let wy=WY,wx=0,wz=WZ,wr=t*.9;
 if(s===0){wy=mix(27.5,20,k*k);wz=-9;wr=t*1.4}if(s===1){wy=70;wz=-9;wr=t*1.6}if(s===2)wy=t<SPL?mix(34,WY,q*q):WY-2.4*Math.exp(-(t-SPL)*3)*Math.sin((t-SPL)*9)*-1;if(s>=3)wr=-t*1.1;
 WG.position.set(0,wy,wz);WR.rotation.x=wr;cabs.forEach((c,i)=>{const a=wr+i/6*6.283;c.position.set(0,Math.cos(a)*5.2,Math.sin(a)*5.2);c.rotation.set(0,s===4?.5:s===5?0:.4,(s<=2?.3:.06)*Math.sin(t*5+i))});rb.forEach(([g,i])=>g.material.opacity=.35+.5*(Math.sin(t*8+i*1.3)>0));cabL.intensity=N?3:0;
 const jo=N?1:0;let by=.35*Math.sin(t*2),brx=.03*Math.sin(t*1.7);if(s===2&&t>SPL){const w=t-SPL;by+=3.6*Math.sin(Math.PI*cl(w/.8));brx+=.25*Math.sin(w*5)*Math.exp(-w*1.5)}BO.rotation.set(0,0,0);BO.position.set(0,by-.2,0);BO.rotation.x=brx;BO.rotation.z=.04*Math.sin(t*1.4);
 if(s===4)BO.position.z=u*4;
 if(!N){BO.position.set(-19,.1*Math.sin(t*2)-.2,-20+(s===6?-9+u*6:0));BO.rotation.set(0,.75,.03*Math.sin(t*1.5));BO.visible=true}
 [...BO.children].forEach(c=>{if(c.position.z===-10.6)c.visible=s>=3});
 const calm=s>=4;abC.g.visible=drC.g.visible=N;abC.face({mouth:0,eye:s===5&&u>.9&&u<1.05?0:.88,br:.2,lx:s===5?.1:0});abC.arm.forEach((a,j)=>{a.rotation.x=-1.05;a.rotation.z=(j?-1:1)*.1});abC.pot.position.y=1.6;steamUp(abC,t);
 drC.face(s===5?{mouth:u<.6?1.1:0,big:1.2,pup:u<.6?.5:1,br:.9,ang:-.2,sad:0,eye:1}:{mouth:1.25+.2*Math.sin(t*22),big:1.2,pup:.6,br:1.2,ang:-.35});drC.arm.forEach((a,j)=>{a.rotation.z=(j?1:-1)*(s===5&&u>.6?.4:2.6+.2*Math.sin(t*19+j));a.rotation.x=-.2});
 exC.forEach((p,i)=>{p.face(calm?{mouth:.7,mw:1.2,br:.6}:{mouth:1.2,big:1.2,br:1});p.arm.forEach((a,j)=>a.rotation.z=(j?1:-1)*(2.5+.35*Math.sin(t*11+i+j)))});
 // pescador
 pes.g.position.set(0,2.05,1.2);pes.g.rotation.set(0,0,0);pes.head.rotation.set(0,0,0);pes.arm.forEach(a=>a.rotation.set(-.3,0,0));pes.arm[1].children.at(-1).visible=s===0;pez.visible=s===3||s===4;pez.rotation.z=.2*Math.sin(t*20);
 if(s===0){pes.arm[1].rotation.x=-1.0;pes.head.rotation.x=-.18;fp={mouth:mix(.5,1.2,k),big:1.35,pup:.5,br:1.2,ang:-.25,ly:.8}}
 if(s===2){pes.arm.forEach((a,j)=>a.rotation.set(-2.7,0,(j?-1:1)*.35));fp={mouth:1.1,big:1.3,pup:.5}}
 if(s===3){const o=back(lin(.2,.4,u));pes.arm.forEach((a,j)=>a.rotation.set(-1.25,0,(j?-1:1)*.1));fp={mouth:0,eye:mix(.05,1,cl(o)),big:mix(1,1.2,cl(o)),br:.8*o,lx:.0,ly:mix(0,-.7,cl(o))}}
 if(s===4){pes.arm[1].rotation.set(0,0,2.6+.3*Math.sin(t*9));fp={mouth:.7,mw:1.2,br:.6}}
 pes.face(fp);pes.smile.visible=false;pes.mouth.position.set(0,-.5,.82);
 // ballena
 W3.visible=!N;const em=s<9?0:s===9?ss(EMR-.3,EMR+.35,t):1;let wyy=mix(-1.3,3.2,em),wrx=0,mo=0,eo=[0,0],px=[0,0],br=0,ale=0,hrt=0;
 if(s===8)eo=[0,back(lin(OJO,OJO+.3,t))];if(s===9){const e=ss(.05,.3,u);eo=[e*lin(.5,.75,u),1];br=.3}if(s>=10)eo=[1,1];
 if(s===8){px=[mix(0,-.55,ss(OJO+.35,OJO+.55,t)),mix(0,.55,ss(OJO+.35,OJO+.55,t))]}
 W3.position.set(0,wyy+.18*Math.sin(t*1.8),0);
 if(s===10){mo=t>ZAM-.25&&t<ZAM?.8*ss(ZAM-.25,ZAM-.08,t):.12;px=[0,.15]}if(s===11){hrt=1;mo=.16+.16*Math.abs(Math.sin(t*11));wrx=.05*Math.sin(t*9)}
 if(s>=12){px=[0,.75];mo=.9;br=.4}if(s>=13)wrx=.10+.035*Math.sin(t*5);if(s===15)wrx=.16;
 if(OV.w){const o={px,mo,br,hrt,wrx,...OV.w};px=o.px;mo=o.mo;br=o.br;hrt=o.hrt;wrx=o.wrx}
 W3.rotation.set(wrx,0,s===11?.05*Math.sin(t*6):0);
 EY.forEach((e,i)=>{const o=cl(eo[i]),sg=i?1:-1;e.p.visible=o>.12;e.l.rotation.x=mix(.05,-1.25,o);e.l2.rotation.x=Math.PI+mix(-.05,1.0,o);e.p.rotation.set(-px[1]*.75,(s===10?-sg*.62:s===8?-.6*cl(px[1]*2):s>=12?-sg*.32:0),0);e.h.visible=!!hrt;e.h.scale.setScalar(2.5+.25*Math.sin(t*10));e.br.position.y=2.35+br;e.br.rotation.z=sg*(s>=12?-.18:-.08);e.br.visible=em>.3});
 SO.visible=em>.2&&mo<.05;BOCA.visible=mo>=.05;BOCA.scale.set(mix(2.4,4.3,cl(mo)),mix(.2,2.5,cl(mo)),1.4);BOCA.position.set(0,mix(-.9,-1.7,cl(mo)),mix(14.0,14.5,cl(mo)));
 cola.position.y=mix(-14,1.5,s<9?0:s===9?ss(EMR+.0,EMR+.55,t):1);cola.rotation.set(-.15,0,.16*Math.sin(t*(s===11?11:3)));
 espu.visible=!N;espu.position.set(0,.25,0);{const h=(0-W3.position.y+1.5)/7.5,rr=Math.sqrt(Math.max(.05,1-h*h));espu.scale.set(11*rr+.5+.15*Math.sin(t*3),14*rr+.5+.15*Math.sin(t*3),6)}
 // reparto en la isla (coordenadas de la ballena)
 const isl=(q,x,z,ry=0,sc=.95)=>{const v=V(x,gy(x,z)+.02,z);W3.updateMatrixWorld(true);W3.localToWorld(v);q.g.position.copy(v);q.g.rotation.set(wrx,ry,0);q.g.scale.setScalar(sc)};
 P.g.visible=true;A.g.visible=D.g.visible=!N;P.g.scale.setScalar(1);CRP.visible=s===1||s===3;HG.visible=!N&&s<12;HG.position.set(-1.6,gy(-1.6,3.2),3.2);llam.forEach((m,i)=>{m.position.set(Math.cos(i*1.3)*.22,.6+.12*Math.sin(t*13+i),Math.sin(i*1.3)*.22);m.scale.set(1,.8+.3*Math.sin(t*17+i*2),1)});
 let LG=null,lt=null;cana.visible=cm_.visible=hil.visible=CB.visible=cbg.visible=false;PA.s.forEach((g,i)=>g.rotation.set(.02*Math.sin(t*1.5),0,.03*Math.sin(t*2+i*.3)));PA.t.rotation.set(0,0,0);PA.position.y=6.2;A.pot.position.set(0,1.35,1.15);A.arm.forEach((a,j)=>{a.rotation.x=-1.05;a.rotation.z=(j?-1:1)*.1});
 if(s===0){P.g.scale.setScalar(1.1);P.g.position.set(1.4,wy-RW-3.6,wz+2.5);P.g.rotation.z=.25*Math.sin(t*6);pa[0].rotation.set(0,0,-2.95);pa[1].rotation.set(0,0,2.2+.3*Math.sin(t*20));f={mouth:1.4,big:1.35,pup:.5,br:1.3}}
 if(s===1){P.g.scale.setScalar(1.1);const w=.2*Math.sin(u*9);P.g.position.set(.6+w*2,wy-RW-3.6,wz+3.4);P.g.rotation.z=w;pa[0].rotation.set(0,0,-2.95);pa[1].rotation.set(-2.2,0,.55);P.leg.forEach((l,i)=>l.rotation.x=(i?1:-1)*.8*Math.sin(t*18));f=u<.45?{mouth:1.4,big:1.38,pup:.5,br:1.3,ang:-.3}:{mouth:1.2,big:1.3,pup:.6,br:1.2,lx:.7,ly:-.6}}
 if(s===2){const w=lin(SPL-.3,SPL+.75,t);P.g.position.set(mix(1,0,w),mix(24,5,w)+7*Math.sin(w*Math.PI)*.6,mix(-10,2.6,w));P.g.rotation.set(t*7,0,t*3);pa.forEach((a,j)=>a.rotation.z=(j?1:-1)*2.4);f={mouth:1.4,big:1.35,pup:.5,br:1.2}}
 if(s===3){P.g.scale.setScalar(.8);const w=.12*Math.exp(-u*5)*Math.sin(u*30);P.g.position.set(1.75,BO.position.y+3.0+w,3.15);P.g.rotation.set(0,0,Math.PI/2);P.up.rotation.z=-.25;P.leg.forEach((l,i)=>{l.rotation.x=-.5-(i?.3:0)});pa[1].rotation.set(-1.5,0,-.2);pa[0].rotation.set(-.5,0,-.3);P.head.rotation.set(0,0,-.55);f=u<.4?{mouth:.3,eye:.02}:{mouth:0,big:1.1,br:.7,lx:.2,ly:.4}}
 if(s===4){P.g.scale.setScalar(.82);P.g.position.set(-1.35,BO.position.y+1.3,BO.position.z+3.3);P.g.position.y=BO.position.y+1.95;pa[0].rotation.z=-2.6;pa[1].rotation.z=.9;P.g.position.y+=.25*Math.abs(Math.sin(t*9));f={mouth:.8,mw:1.2,br:.6}}
 if(s===5)P.g.visible=false;
 if(s===6){isl(A,0,1);isl(D,2,0);isl(P,-2,0);[A,D,P].forEach(q=>q.g.visible=false)}
 if(s===7){isl(A,-1.6,1.4,.05);A.pot.position.set(0,1.55,1.75);A.arm.forEach((a,j)=>a.rotation.x=-1.35);A.head.rotation.x=.12;fa={mouth:0,eye:.6,br:.3,ly:-.5};isl(D,2.7,-.6,-.35);D.arm.forEach((a,j)=>a.rotation.set(-1.0+.2*Math.sin(t*20+j),0,(j?-1:1)*.5));fd={mouth:.4,sad:1,eye:.8,br:.8,ang:-.3,lx:-.5};isl(P,1.2,4.3,-.25);P.g.position.y-=.7;P.leg.forEach((l,i)=>l.rotation.set(-1.5,0,(i?1:-1)*.12));P.head.rotation.x=-.16*Math.abs(Math.sin(t*4));f={mouth:0,eye:.1,br:.5};pa.forEach((a,j)=>a.rotation.set(.45,0,(j?1:-1)*.35))}
 if(s===8){isl(A,-2.5,0);isl(D,-4,-1);A.g.visible=D.g.visible=false;isl(P,-.2,8.2,.12);P.g.position.y-=.62;P.leg.forEach((l,i)=>l.rotation.set(-1.35,0,(i?1:-1)*.12));const z=ss(OJO+.5,OJO+.68,t),b=back(lin(OJO+.68,OJO+.85,t));P.head.rotation.y=.75*z;f=z<.5?{mouth:t<OJO?.25*Math.abs(Math.sin(t*12)):0,eye:.45,br:.1}:{mouth:1.0*b,big:mix(1,1.4,b),pup:mix(1,.5,b),br:1.2*b,ang:-.25*b,lx:.7,ly:-.3};pa.forEach((a,j)=>a.rotation.set(-.3-.9*b,0,(j?1:-1)*(.25+1.2*b)))}
 if(s===9){isl(A,-.4,3.6,0);isl(D,-3.0,2.4,.15);isl(P,2.3,4.0,-.1);const b=ss(EMR-.15,EMR,t);[P,D].forEach(q=>{q.arm.forEach((a,j)=>a.rotation.set(0,0,(j?1:-1)*(.2+2.4*b+.2*b*Math.sin(t*19+j))));q.g.position.y+=.5*b*Math.abs(Math.sin(t*9))});f=fd={mouth:mix(.2,1.3,b),big:mix(1,1.35,b),pup:mix(1,.5,b),br:1.2*b,ang:-.3*b};fa={mouth:0,eye:.88,br:.5*b,ly:-.3}}
 if(s===10){isl(A,-2.6,2.6,.1);isl(D,3.6,1.4,-.2);isl(P,0,5.6,0);pa.forEach((a,j)=>a.rotation.set(-1.5,0,(j?-1:1)*.35));f={mouth:.0,sad:1,big:1.15,br:.8,ang:-.3,ly:-.6};fd={mouth:.6,big:1.2,br:1};const tip=V(0,13.0,17.8+.2*Math.sin(t*3)),a0=P.g.position.clone().add(V(0,2.1,1.4));cm_.visible=true;const d=tip.clone().sub(a0);cm_.position.copy(a0).addScaledVector(d,.5);cm_.scale.set(1.6,d.length(),1.6);cm_.quaternion.setFromUnitVectors(V(0,1,0),d.normalize());const z=ss(ZAM-.14,ZAM+.02,t),cy=mix(6.3+.35*Math.sin(t*4),1.6,z);const cz_=mix(17.8,15.6,z),cxx=.5*Math.sin(t*3)*(1-z);hil.visible=true;const L=tip.y-cy;hil.position.set(cxx/2,tip.y-L/2,cz_);hil.scale.set(1.3,L,1.3);CB.visible=cbg.visible=t<ZAM;CB.position.set(cxx,cy,cz_);CB.rotation.set(0,0,1.2+.2*Math.sin(t*5));cbg.position.copy(CB.position);px;EY.forEach((e,i)=>{e.p.rotation.x=.12-.1*Math.sin(t*4);e.p.rotation.y+=cxx*.2})}
 if(s===11){isl(A,-2.4,3.4,.1);isl(P,1.9,4.2,-.1);pa.forEach((a,j)=>a.rotation.z=(j?1:-1)*(2.4+.2*Math.sin(t*12)));f={mouth:.8,mw:1.2,br:.6};isl(D,.2,-3,0);const h=3.6*back(lin(.15,.5,u))+.3*Math.sin(t*9);D.g.position.y+=h;D.g.rotation.y=t*2.2*0+.3*Math.sin(t*4);D.arm.forEach((a,j)=>a.rotation.z=(j?1:-1)*(1.8+.4*Math.sin(t*20+j)));fd={mouth:1.2,big:1.3,pup:.5,br:1.2,ang:-.3};D.hh=h}
 if(s>=12){// la lengua y la cadena
  const tir=.35*Math.sin(t*5)+(t>CRAC?3.3*Math.pow(cl((t-CRAC)/1.25),1.8):0),za=s===12?5.0:4.9+tir,g=t>GRA;isl(A,0,za,0,1.0);A.pot.position.set(0,1.55,1.35);A.arm.forEach((a,j)=>{a.rotation.set(-1.25,0,(j?-1:1)*.12)});A.g.rotation.x=g?-.22+.06*Math.sin(t*5):0;fa=g?{mouth:0,eye:.62,br:-.1,ang:.28,ly:-.35}:{mouth:0,eye:.88,br:.2,lx:-.2};if(s===15)fa={mouth:0,eye:.8,br:-.1,ang:.25,ly:-.2};A.head.rotation.z=.05*Math.sin(t*4);
  const tr=s>=13;if(tr){isl(P,.05,za-1.75,0,.98);P.g.rotation.x=-.28;P.g.position.x+=.55;pa.forEach((a,j)=>a.rotation.set(-1.45,0,(j?-1:1)*.25));P.leg.forEach((l,i)=>l.rotation.x=(i?-.35:.1));f={mouth:.5,mw:1.3,ang:.5,br:-.4,big:1.12,lx:-.1};P.head.rotation.z=.07*Math.sin(t*22);P.g.position.y+=.35;isl(D,-.1,za-3.6,0,.98);D.g.rotation.x=-.3;D.g.position.x-=.75;D.g.position.y+=.7;D.arm.forEach((a,j)=>a.rotation.set(-1.5,0,(j?-1:1)*.2));fd={mouth:1.2+.2*Math.sin(t*20),big:1.3,pup:.55,br:1.2,ang:-.35};if(t>CRAC){f=fd={mouth:1.4,big:1.4,pup:.45,br:1.3,ang:-.3}}}
  else{isl(P,2.6,3.0,-.15);isl(D,-2.8,2.4,.2);f={mouth:0,sad:1,big:1.2,pup:.6,lx:-.5,ly:-.4,br:1};fd={mouth:.6,big:1.25,pup:.6,lx:.5,ly:-.4,br:1}}
  const bnd=t>CRAC?0:tr?.13+.02*Math.sin(t*5):0;PA.s.forEach((g,i)=>g.rotation.x=bnd);if(t>CRAC){const w=t-CRAC;PA.t.rotation.x=1.5*Math.pow(cl(w/.4),2);PA.position.y=6.2}
  W3.updateMatrixWorld(true);A.g.updateMatrixWorld(true);const po=V(0,.0,0);A.pot.localToWorld(po);W3.worldToLocal(po);const gq=s===12?ss(cut3[12]+.05,GRA,t):1;
  const full=[[0,-1.9,14.0],[0,-.5,16.8],[.1,2.6,16.6],[.4,5.0,13.6],[.9,po.y-1.0,po.z+2.6],[1.45,po.y-.05,po.z+.7],[1.0,po.y+.05,po.z-.35]];const n=mix(2.2,7,gq);const pts=full.slice(0,Math.max(3,Math.floor(n)));const fr=n-Math.floor(n);if(pts.length<7){const a=full[pts.length-1],b=full[pts.length];if(b)pts.push([mix(a[0],b[0],fr)+.02,mix(a[1],b[1],fr)+.02,mix(a[2],b[2],fr)+.3*Math.sin(t*12)*(1-fr)])}LG=pts;lt=pts.at(-1)}
 if(OV.nl){LG=null;lt=null}lengua(LG,.55);LP.visible=!!lt;lt&&LP.position.set(...lt);
 if(!N&&s!==7&&s!==12&&s<13||s===7)steamUp(A,t);else steamUp(A,t);
 A.pot.visible=true;OV.fn&&OV.fn();P.face(OV.f||f);A.face(OV.fa||fa);D.face(OV.fd||fd);
 // efectos
 gor.forEach((m,i)=>{m.visible=false;m.scale.setScalar(1);const v=m.v;let w=t-SPL;if(s===2&&w>0&&w<1.6){m.visible=true;const sp=3+v[3]*9;m.position.set(v[0]*(3.5+sp*w),.2+(12+v[1]*20)*w-15*w*w,WZ+v[2]*(5+sp*w*1.1));m.scale.setScalar(1.8);if(m.position.y<-.5)m.visible=false}
  if(s===3&&i<70){m.visible=true;const y=((v[1]-t*1.7)%1+1)%1;m.position.set(v[0]*4.5*v[3]+.3,1+y*9,1.5+v[2]*3);m.scale.setScalar(.35)}
  if(s===4&&i<90){const y=(v[1]+t*1.5)%1;m.visible=true;m.position.set((v[0]*2.7),.2+7*y*(1-y),BO.position.z+WZ-8-y*7*(.5+v[3]));m.scale.setScalar(.7)}
  if(s===9){const e=t-EMR+.25;if(e>0&&e<1.6){const a=i*2.4,y=e-(v[1]*.5);if(y>0){m.visible=true;m.position.set(Math.cos(a)*(11+2*y),1+8*y-9*y*y,Math.sin(a)*(14+2*y));m.scale.setScalar(.9);if(m.position.y<-.3)m.visible=false}}}
  if(s===11&&i<90&&u>.12){const y=(v[1]+t*2)%1;m.visible=true;const h=(D.hh||0)+5;if(i<60)m.position.set(.2+v[0]*.55,6.8+y*(h-4.4),-3+v[2]*.55);else m.position.set(.2+v[0]*(1+3*y),4+h+2*y-7*y*y,-3+v[2]*(1+3*y));m.scale.setScalar(.75)}
  if(s>=12&&i<24){const y=(v[1]+t*.9)%1;m.visible=true;m.position.set(v[0]*4.5,1.6-y*3,15.4+v[2]*.4);m.scale.setScalar(.3)}});
 hum.forEach((p,i)=>{p.visible=false;if(s===4||(!N&&i<13)){const y=(t*.7+i/26)%1;p.visible=true;const b=V(-.7,6.9,-4);BO.updateMatrixWorld(true);BO.localToWorld(b);p.position.set(b.x+y*1.5,b.y+y*7,b.z-y*5);p.scale.setScalar(1+y*3.4);p.material.opacity=.7*(1-y)}
  if((s===7||s===8)&&i>=13){const y=(t*.55+(i-13)/13)%1;p.visible=true;const a=V(-1.6,8.3,3.4);p.position.set(mix(a.x,s===8?3.6:1.4,y)+.5*Math.sin(y*9+t*2),mix(a.y,s===8?3.8:6.2,ss(.1,1,y))-(s===8?1:.0)+1.4*Math.sin(y*3.1),mix(3.4,13.4,y));p.scale.setScalar(.7+y*1.4);p.material.opacity=.42*Math.sin(y*3.14)}});
 spd.forEach(m=>{m.visible=s===1||(s===2&&t<SPL);const v=m.q;m.position.set(P.g.position.x+(v[0]-.5)*16,(s===1?wy-14:12)+(((v[1]*20+t*42)%20+20)%20)-8,(s===1?wz:WZ)-3+v[2]*4)});
 cz.forEach((m,i)=>{const w=(t*.6+i/10)%1;m.visible=s===11;m.position.set(Math.sin(i*2.4)*7,5+w*8,12+Math.cos(i*2.4)*2);m.scale.setScalar(1.2*Math.sin(w*3.14)+.05);m.rotation.y=Math.sin(t*3+i)*.6});
 const cp=cabs[0].position;let ci=0,bz=1e9;
 if(s===5){// la cabina de la abuela se queda delante
  wr=.55+u*.12;WR.rotation.x=wr;cabs.forEach((c,i)=>{const a=wr+i/6*6.283;c.position.set(0,Math.cos(a)*5.2,Math.sin(a)*5.2);c.rotation.set(.05*Math.sin(t*4),0,.03*Math.sin(t*3))})}WR.rf.visible=s!==5;WR.sp.forEach(q=>q.visible=s!==5);
 C=[()=>({p:[mix(1.7,1.5,k),mix(1.5,1.6,k),mix(9.6,8.8,k)],q:[.25,mix(5.4,5.9,k),0],f:66}),
 ()=>({p:[mix(-1.2,-.6,k),wy-RW-mix(.6,.9,k),wz+mix(11.2,10.0,k)],q:[.7,wy-RW-1.6,wz],f:46}),
 ()=>({p:[mix(12,13,k),mix(5.5,7,k),mix(20,22,k)],q:[0,mix(8.5,7.2,k),-8],f:62}),
 ()=>({p:[mix(.5,.3,k),mix(5.6,5.4,k),mix(10.4,9.6,k)],q:[.15,4.35+by*.5,1.4],f:46}),
 ()=>({p:[mix(14,16,k),mix(5.5,8,k),mix(32,34,k)],q:[-.6,mix(6.2,6.4,k),BO.position.z-4],f:52}),
 ()=>({p:[mix(6.8,6.3,k),WG.position.y+cp.y+BO.position.y+mix(.5,.6,k),wz+cp.z+mix(1.0,.6,k)],q:[0,WG.position.y+cp.y+BO.position.y-mix(.25,.45,k),wz+cp.z+mix(-.15,.1,k)],f:mix(50,47,k)}),
 ()=>({p:[mix(14,10,k),mix(15,13,k),mix(37,34,k)],q:[-3.5,mix(5.0,4.8,k),-3],f:50}),
 ()=>({p:[mix(2.6,2.0,k),mix(8.4,8.0,k),mix(17.5,16.5,k)],q:[.35,mix(6.3,6.1,k),2],f:47}),
 ()=>({p:[mix(4.4,4.2,k),mix(5.2,4.8,k),mix(24,22,k)],q:[mix(1.9,2.4,k),mix(3.3,2.9,k),9],f:44}),
 ()=>({p:[mix(2.5,6,k),mix(6.5,9.5,k),mix(33,46,ss(.25,.7,k))],q:[0,mix(3.6,5.6,k),2],f:50}),
 ()=>({p:[mix(6.5,5,k),mix(8.6,8,k),mix(41,38.5,k)],q:[0,6.6,9],f:46}),
 ()=>({p:[mix(-5,-3.5,k),mix(8.5,9.5,k),mix(40,42,k)],q:[0,mix(7.6,8.2,k),6],f:50}),
 ()=>({p:[mix(3.4,2.6,k),mix(12,11.6,k),mix(23.5,21.5,k)],q:[0,mix(9.4,9.8,k),6],f:50}),
 ()=>({p:[mix(22,20.5,k),mix(12.5,12,k),mix(27,26,k)],q:[0,7.0,6.5],f:50}),
 ()=>({p:[mix(-15,-12,k),mix(13,12,k),mix(36,34,k)],q:[0,6.6,6],f:48}),
 ()=>({p:[mix(-3.6,-3.0,k),mix(10.6,9.6,k),mix(21.5,20,k)],q:[0,mix(10.4,10.0,k),5],f:52})][s]();
 if(OV.C)C=OV.C;for(const[e,a]of[[SPL,.7],[EMR,.35],[ZAM,.3],[GRA,.25],[CRAC,.5]])if(t>e)sk+=a*Math.exp(-(t-e)*5);if(s<=1)sk+=.05;if(s>=13)sk+=.02;
 const fo=N?[0,2,s>=4?-6:0]:[0,5,4];if(s===1)fo.splice(0,3,0,wy-12,wz);sun.position.set(fo[0]+(N?14:16),fo[1]+26,fo[2]+(N?24:26));sun.target.position.set(...fo);
 if(s===5){key.position.set(5,C.p[1]+1.5,C.p[2]+1);key.intensity=5}else{key.position.set(mix(C.p[0],C.q[0],.35),C.p[1]+1.5,mix(C.p[2],C.q[2],.35));key.intensity=[30,24,40,18,60,5,0,10,10,20,20,20,14,25,25,14][s]}
 noche.position.set(...C.p);alba.position.set(...C.p);est.position.set(...C.p);mar.position.set(0,s===1?0:0,0);{const d=s===4?V(-.75,.36,-1):s===2?V(-.55,.5,-1):V(-.5,.62,-1);d.normalize().multiplyScalar(200);luna.position.set(...C.p).add(d);lg.position.copy(luna.position)}
 cam.position.set(C.p[0]+sk*Math.sin(t*61),C.p[1]+sk*Math.sin(t*73+1),C.p[2]);cam.fov=C.f;cam.updateProjectionMatrix();cam.lookAt(...C.q);cam.rotateZ(sk*.12*Math.sin(t*47));
}
