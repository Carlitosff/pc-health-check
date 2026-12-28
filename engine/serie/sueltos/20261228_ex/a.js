// ===== TRUCO B "¿CUÁNTAS EX TIENE EL PESCADOR?" =====
S.background=new THREE.Color(0xf7a56a);S.fog=new THREE.Fog(0xf3a27c,50,170);r.toneMappingExposure=1.1;
S.add(new THREE.HemisphereLight(0xffd8c0,0x4a6a90,1.25));
const sun=new THREE.DirectionalLight(0xffdcb0,2.0);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-11,right:11,top:12,bottom:-8,near:1,far:60});sun.shadow.bias=-.0006;sun.shadow.normalBias=.03;S.add(sun,sun.target);sun.position.set(8,13,14);sun.target.position.set(0,1,0);
const key=new THREE.PointLight(0xffe8cc,8,18,1.5);S.add(key);const bas=(c,o={})=>new THREE.MeshBasicMaterial({color:c,...o});
const CI=new THREE.Group();S.add(CI);
at(M(new THREE.SphereGeometry(200,32,20),new THREE.MeshBasicMaterial({side:THREE.BackSide,fog:false,depthWrite:false,map:txt(8,512,(g,w,h)=>{const d=g.createLinearGradient(0,0,0,h);[[0,'#3a4a9c'],[.25,'#8a62b0'],[.4,'#f0869a'],[.5,'#ffcf80'],[1,'#ffcf80']].forEach(([p,c])=>d.addColorStop(p,c));g.fillStyle=d;g.fillRect(0,0,w,h)})}),0),0,0,0,CI);
{const s=M(new THREE.CircleGeometry(11,48),bas(0xffffff,{fog:false}),0);at(s,-20,9,-150,CI);at(glow(0xffd890,60,.55),-20,9,-153,CI)}
for(let i=0;i<7;i++){const n=new THREE.Group();for(let j=0;j<5;j++){const m=M(new THREE.SphereGeometry(3+R()*2.4,14,10),bas([0xffc0b0,0xffb0b8][j%2],{fog:false}),0);m.scale.y=.6;at(m,j*3.6-7,R()*1.6,0,n)}at(n,-60+i*21,34+(i*5%4)*8,-130,CI)}
// mar
const mg=new THREE.PlaneGeometry(260,170,64,44);mg.rotateX(-Math.PI/2);const mar=M(mg,mat(0x2f8fa8,{roughness:.35,metalness:.1,flatShading:true}));at(mar,0,-1.3,-82,CI);const mb=mg.attributes.position.array.slice();const olas=t=>{const p=mg.attributes.position;for(let i=0;i<p.count;i++)p.array[i*3+1]=.3*Math.sin(mb[i*3]*.45+t*1.8)+.28*Math.sin(mb[i*3+2]*.6+t*1.4+mb[i*3]*.2);p.needsUpdate=true;mg.computeVertexNormals()};
for(let i=0;i<26;i++){const m=M(new THREE.PlaneGeometry(2.5+R()*6,.22),bas(0xffe6a8,{transparent:true,opacity:.75,fog:false}),0);m.rotation.x=-Math.PI/2;at(m,-14+(R()-.5)*(4+i*.6),-.55,-22-i*3.4,CI)}
// muelle
const w1=mat(0xb9804e),w2=mat(0xa87244);for(let i=0;i<22;i++)at(box(16,.3,.98,i%2?w1:w2,.05),0,-.15,-6.6+i*1.03,CI);for(const x of[-5.4,5.4])for(let i=0;i<4;i++){at(M(new THREE.CylinderGeometry(.34,.38,4.4,12),mat(0x7a5236)),x,.2,-6.6+i*5,CI);at(M(new THREE.CylinderGeometry(.38,.38,.18,12),mat(0xfff2e0)),x,2.4,-6.6+i*5,CI);const rp=M(new THREE.TorusGeometry(.42,.09,8,18),mat(0xe8d8b0));rp.rotation.x=Math.PI/2;at(rp,x,1.7,-6.6+i*5,CI)}
// faro
{const F0=new THREE.Group();at(F0,15,-1.2,-34,CI);const k=M(new THREE.DodecahedronGeometry(6,0),mat(0x7a7488,{flatShading:true}));k.scale.y=.45;at(k,0,.6,0,F0);for(let i=0;i<6;i++)at(M(new THREE.CylinderGeometry(2.1-i*.18,2.28-i*.18,3,24),mat(i%2?0xfff4ea:0xe0453a)),0,4+i*3,0,F0);at(M(new THREE.CylinderGeometry(1.7,1.7,.4,24),mat(0x3a3a50)),0,20.8,0,F0);at(M(new THREE.CylinderGeometry(.95,.95,2,18),bas(0xfff2a8)),0,22,0,F0);at(M(new THREE.ConeGeometry(1.5,1.6,24),mat(0xe0453a)),0,23.8,0,F0);at(glow(0xffeaa0,11,.7),0,22,1,F0)}
const haz=M(new THREE.ConeGeometry(3.6,34,24,1,true),bas(0xfff2b0,{transparent:true,opacity:.16,side:THREE.DoubleSide,depthWrite:false,fog:false}),0);haz.geometry.translate(0,-17,0);at(haz,15,20.8,-34,CI);
// guirnaldas
const BL=[];for(let k=0;k<3;k++)for(let i=0;i<13;i++){const x=-5.4+i*.9,y=8.4-1.5*Math.sin(i/12*Math.PI)+k*.3,z=-6+k*3.6,c=[0xffe08a,0xff8a6a,0x8af0e0][i%3];at(M(new THREE.SphereGeometry(.13,8,8),bas(c),0),x,y,z,CI);const g=glow(c,.9,.4);at(g,x,y,z,CI);BL.push([g,i+k])}for(let k=0;k<3;k++)for(const x of[-5.4,5.4])at(M(new THREE.CylinderGeometry(.07,.09,8.8,8),mat(0x5a3a2c)),x,4.2,-6+k*3.6,CI);
// barca amarrada
{const b=new THREE.Group();at(b,-8.5,-.7,-13,CI);b.rotation.y=.5;const sh=new THREE.Shape();sh.moveTo(-3,0);sh.lineTo(2.4,0);sh.quadraticCurveTo(3.8,.6,4.2,1.7);sh.lineTo(-3.4,1.7);sh.closePath();const h=M(new THREE.ExtrudeGeometry(sh,{depth:2.4,bevelEnabled:true,bevelSize:.12,bevelThickness:.12,bevelSegments:2}),mat(0x2f9a8c));at(h,0,0,-1.2,b);at(box(1.9,1.7,1.7,0xfff4e4,.1),-1,2.5,0,b);at(box(2.3,.25,2.1,0xe0453a,.08),-1,3.45,0,b);CI.bar=b}
// mesa barril con vela
const ME=new THREE.Group();S.add(ME);{at(M(new THREE.CylinderGeometry(.85,.85,1.7,22),mat(0x9a6038)),0,.95,0,ME);for(const y of[.45,1.45])at(M(new THREE.CylinderGeometry(.9,.9,.14,22),mat(0x4a4a5a,{metalness:.5})),0,y,0,ME);at(M(new THREE.CylinderGeometry(1.7,1.7,.14,36),mat(0xfff6ee)),0,1.95,0,ME);at(M(new THREE.CylinderGeometry(1.73,1.85,.4,36,1,true),mat(0x3f6fd0,{side:THREE.DoubleSide})),0,1.78,0,ME);at(M(new THREE.CylinderGeometry(.13,.13,.8,12),mat(0xfff8e8)),0,2.45,.1,ME);at(M(new THREE.CylinderGeometry(.3,.36,.1,16),mat(0xffc42e,{metalness:.5,roughness:.3})),0,2.07,.1,ME)}
const llama=M(new THREE.ConeGeometry(.1,.34,10),bas(0xffd23a),0);at(llama,0,3.02,.1,ME);const lg=glow(0xffb040,1.3,.4);at(lg,0,3.02,.1,ME);const humo=[0,1,2].map(()=>{const s=glow(0xffffff,1,0);s.material.blending=THREE.NormalBlending;ME.add(s);return s});
const cs=new THREE.Shape();cs.moveTo(0,-.5);cs.bezierCurveTo(-.9,.05,-.55,.62,-.22,.55);cs.bezierCurveTo(-.08,.52,0,.4,0,.3);cs.bezierCurveTo(0,.4,.08,.52,.22,.55);cs.bezierCurveTo(.55,.62,.9,.05,0,-.5);const cg=new THREE.ExtrudeGeometry(cs,{depth:.16,bevelEnabled:true,bevelSize:.05,bevelThickness:.05,bevelSegments:2});cg.center();
const cora=(c=0xff2e55)=>M(cg,new THREE.MeshStandardMaterial({color:c,roughness:.3,emissive:c,emissiveIntensity:.35}),0);
const cz=Array.from({length:14},(_,i)=>{const m=cora(i%3?0xff2e55:0xff7aa8);S.add(m);return m});
// personajes
const A=mkAbu(),F=hinge(mkPes());[A,F].forEach(q=>S.add(q.g));
{const Y=mat(0xffc21e,{roughness:.4});const d=M(new THREE.SphereGeometry(.95,24,12,0,6.3,0,1.5),Y);d.scale.y=.8;at(d,0,.58,0,F.head);const br=M(new THREE.CylinderGeometry(1.25,1.38,.12,26),Y);at(br,0,.62,-.08,F.head)}
F.ck=[-1,1].map(x=>{const c=M(new THREE.CircleGeometry(.2,16),bas(0xff5a6a,{transparent:true,opacity:.7}),0);at(c,x*.6,-.14,.69,F.head);return c});
A.hj=A.eyes.map(e=>{const m=cora();at(m,0,0,.2,e);return m});F.hj=F.eyes.map(e=>{const m=cora();at(m,0,0,.2,e);return m});
const sud=[0,1,2,3].map(i=>{const m=M(new THREE.SphereGeometry(.1,10,8),mat(0x9fe6ff,{roughness:.05,emissive:0x3fa0d8,emissiveIntensity:.4}),0);m.scale.y=1.5;F.head.add(m);return m});
const ira=[0,1,2,3,4,5].map(i=>{const s=glow(0xffffff,1,0);s.material.blending=THREE.NormalBlending;A.head.add(s);return s});
// lupa
const LU=new THREE.Group();A.arm[1].add(LU);at(LU,0,-1.45,.2);{const o=mat(0xffc42e,{metalness:.5,roughness:.25});at(M(new THREE.CylinderGeometry(.07,.09,.9,10),mat(0x7a3f34)),0,-.35,0,LU);at(M(new THREE.TorusGeometry(.5,.08,10,30),o),0,.6,0,LU);at(M(new THREE.CircleGeometry(.46,30),bas(0xd8f4ff,{transparent:true,opacity:.35,depthWrite:false}),0),0,.6,0,LU)}
// fotos de las ex en acordeón
const HA=[0x7a3f24,0xf0c850,0x2a1a18,0xd8642a,0xe6e8f2,0xc07ab8,0x8a5a38,0x3a2a50],TE=[0xe0453a,0x2f9a8c,0xffc42e,0x8a5fd0,0xff7a9a,0x3f7fe0];
const foto=i=>txt(200,220,(g,w,h)=>{g.fillStyle='#fffaf0';g.fillRect(0,0,w,h);g.fillStyle=['#8ad0e8','#ffd0a0','#c8e8a0','#f0b8d8'][i%4];g.fillRect(14,14,172,168);const hx=c=>'#'+new THREE.Color(c).getHexString();g.fillStyle=hx(HA[i%8]);g.beginPath();g.arc(100,88,54,0,7);g.fill();g.beginPath();g.arc(100,34,20,0,7);g.fill();g.fillStyle='#f0c09a';g.beginPath();g.roundRect(64,66,72,72,20);g.fill();g.fillStyle=hx(TE[i%6]);g.fillRect(56,138,88,44);g.fillStyle='#1a1020';for(const x of[84,116]){g.beginPath();g.arc(x,96,7,0,7);g.fill()}g.strokeStyle='#a02a34';g.lineWidth=6;g.beginPath();g.arc(100,108,14,.3,2.84);g.stroke();g.fillStyle='#e0304a';g.font='900 34px Inter';g.textAlign='center';g.fillText('♥',100,212)});
const AC=new THREE.Group();S.add(AC);const fo=[...Array(9)].map((_,i)=>{const G=new THREE.Group();at(M(new THREE.PlaneGeometry(.8,.88),mat(0xffffff,{map:foto(i),side:THREE.DoubleSide,roughness:.9})),0,-.44,0,G);AC.add(G);return G});at(box(.95,.6,.2,0x6a3a24,.08),0,.12,0,AC);
