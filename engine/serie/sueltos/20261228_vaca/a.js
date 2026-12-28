// ===== TRUCO A "¿QUÉ BEBE LA VACA?" (inocentada) =====
S.background=new THREE.Color(0x8fd0f6);S.fog=new THREE.Fog(0xbfe4f6,45,130);r.toneMappingExposure=1.05;
const hemi=new THREE.HemisphereLight(0xe4f2ff,0x9ab070,1.35);S.add(hemi);
const sun=new THREE.DirectionalLight(0xfff0d0,2.3);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-11,right:11,top:12,bottom:-8,near:1,far:60});sun.shadow.bias=-.0006;sun.shadow.normalBias=.03;S.add(sun,sun.target);sun.position.set(-8,15,13);sun.target.position.set(0,1,-1);
const key=new THREE.PointLight(0xffecd0,8,20,1.5);S.add(key);
const W0=new THREE.Group();S.add(W0);
const bas=(c,o={})=>new THREE.MeshBasicMaterial({color:c,...o});
// prado
at(M(new THREE.CylinderGeometry(70,70,.4,48),mat(0x86c85a,{roughness:1})),0,-.2,0,W0);
for(const[x,z,q,c]of[[-26,-46,20,0x72b850],[8,-54,26,0x7cc258],[34,-44,18,0x68ae4c],[-50,-40,18,0x7cc258]]){const m=M(new THREE.SphereGeometry(q,28,16),mat(c,{roughness:1}));m.scale.y=.42;at(m,x,-1,z,W0)}
for(let i=0;i<70;i++){const x=(R()-.5)*26,z=-13+R()*15;at(M(new THREE.ConeGeometry(.07,.4+R()*.3,4),mat(0x5fa840)),x,.2,z,W0);if(i%3===0){const f=M(new THREE.SphereGeometry(.13,8,6),mat([0xffffff,0xffe04a,0xff7a9a][i%4%3]));at(f,x+.2,.45,z,W0)}}
// valla
for(let i=0;i<13;i++){at(box(.28,1.9,.28,0xf6eedf,.07),-12+i*2,.95,-5.2,W0)}for(const y of[.75,1.45])at(box(26,.26,.16,0xf6eedf,.05),0,y,-5.1,W0);
// granero
{const G=new THREE.Group();at(G,-7.5,0,-17,W0);at(M(new THREE.BoxGeometry(10,8,8),mat(0xd2453c)),0,4,0,G);for(const x of[-1,1]){const t=M(new THREE.BoxGeometry(6.4,.5,9),mat(0x7a3a34));at(t,x*2.6,9.6,0,G);t.rotation.z=-x*.72}const sh=new THREE.Shape();sh.moveTo(-5,0);sh.lineTo(5,0);sh.lineTo(0,4.4);sh.closePath();const g2=M(new THREE.ExtrudeGeometry(sh,{depth:7.8,bevelEnabled:false}),mat(0xd2453c));at(g2,0,8,-3.9,G);at(box(4.4,5,.3,0xfff4e4,.05),0,2.5,4,G);at(box(3.9,4.6,.34,0xa8322c,.05),0,2.3,4.05,G);for(const a of[-1,1]){const b=box(.35,5.8,.1,0xfff4e4,.03);at(b,0,2.3,4.27,G);b.rotation.z=a*.7}at(M(new THREE.CylinderGeometry(1.1,1.1,.3,24),mat(0xfff4e4)),0,9.2,4,G).rotation.x=Math.PI/2}
// silo, árboles, nubes, sol
{at(M(new THREE.CylinderGeometry(2.4,2.4,12,24),mat(0xdfe6ee,{metalness:.2,roughness:.5})),10,6,-20,W0);at(M(new THREE.SphereGeometry(2.4,24,12,0,6.3,0,1.57),mat(0x5fa6c8)),10,12,-20,W0)}
for(const[x,z,q]of[[6.5,-13,1.1],[13,-15,1.3],[-15,-14,1.2],[4,-22,1.4]]){at(M(new THREE.CylinderGeometry(.35*q,.5*q,3*q,8),mat(0x8a5a38)),x,1.5*q,z,W0);for(let i=0;i<5;i++)at(M(new THREE.IcosahedronGeometry(1.5*q,1),mat([0x4f9c44,0x5fb04e][i%2],{flatShading:true})),x+Math.cos(i*1.3)*1.1*q,(3.6+(i%3)*.9)*q,z+Math.sin(i*1.3)*.9*q,W0)}
const nub=[];for(let i=0;i<8;i++){const n=new THREE.Group();for(let j=0;j<5;j++)at(M(new THREE.SphereGeometry(2+R()*1.6,14,10),bas(0xffffff,{fog:false}),0),j*2.4-5,R()*1.2,0,n);at(n,-44+i*13,17+(i*5%4)*4.6,-60,W0);nub.push(n)}
// mesa de picnic
const ME=new THREE.Group();S.add(ME);at(ME,0,0,.35);{const mm=txt(512,160,(g,w,h)=>{g.fillStyle='#fff8ee';g.fillRect(0,0,w,h);g.fillStyle='rgba(224,48,62,.75)';for(let i=0;i<16;i+=2)g.fillRect(i*32,0,32,h);for(let j=0;j<5;j+=2)g.fillRect(0,j*32,w,32)});at(M(new THREE.BoxGeometry(6.6,.14,2.1),mat(0xffffff,{map:mm})),0,1.95,0,ME);at(M(new THREE.BoxGeometry(6.6,.62,.08),mat(0xffffff,{map:mm})),0,1.68,1.05,ME);for(const x of[-1,1]){const l=box(.32,2,1.6,0xb9773e,.06);at(l,x*2.5,.95,0,ME)}}
// croqueta de oro, plato y tenedor
const CRO=croq();CRO.scale.setScalar(2.5);S.add(CRO);const PL=new THREE.Group();S.add(PL);at(M(new THREE.CylinderGeometry(.72,.55,.1,30),mat(0x3f7fd0,{roughness:.3})),0,.05,0,PL);at(M(new THREE.CylinderGeometry(.5,.5,.02,30),mat(0xffffff,{roughness:.3})),0,.11,0,PL);
const rayos=[...Array(10)].map((_,i)=>{const m=M(new THREE.PlaneGeometry(.12,.7),bas(0xfff2a0,{transparent:true,opacity:.9,side:THREE.DoubleSide}),0);S.add(m);return m});
