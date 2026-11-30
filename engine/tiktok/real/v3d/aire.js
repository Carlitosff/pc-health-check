// ¿Y si la Tierra se quedara sin atmósfera? (3804). Serie ¿QUÉ PASARÍA SI…? Parte 27. Fuentes en serie_aire.py. Derivada de oceanos.js (v41):
// el cielo se apaga a NEGRO con estrellas a mediodía (sin dispersión), las nubes se van, ondas de sonido que se cortan, y en el espacio el globo pierde su capa de aire.
// Reutilizable: PLAYA CON MAR QUE SE VACÍA (nivel del agua animable, talud y fondo marino con rocas, algas, barcas que encallan y peces que saltan),
// burbujas verdes de OXÍGENO que suben del mar, GLOBO QUE SE SECA (dryGlobe de bloques.js), BOLA DE TODA EL AGUA a escala y CAPA de agua sobre el globo.
import {THREE,J,mk,ss,V3,clamp,stage,sun,box,glow,pixTex,capataz,segAt,mouthAt,puffs,stars,dryGlobe,goldfish} from './bloques.js';
const TL=J.tl;const{r,scene,cam}=stage({bg:0x8ad4ff,fog:[0xbfe6ff,80,320],exposure:1.08});const R=mk(3804);
const hemi=new THREE.HemisphereLight(0xdcefff,0xc8a878,1.3);scene.add(hemi);const S=sun(scene,{pos:[-16,34,18],span:40});
const lerp=(a,b,x)=>a+(b-a)*x;
const st=new THREE.Group();scene.add(st);
// DIORAMA EN CORTE: playa a la derecha, cubeta de mar a la izquierda con agua que baja (se ve por delante, con peces dentro)
const X0=-9,X1=3,XB=9,ZD=5,BOT=-7,DEPTH=6.2;
const sandT=pixTex(64,64,(g,w,h)=>{const q=mk(4);g.fillStyle='#e8d29a';g.fillRect(0,0,w,h);for(let i=0;i<300;i++){g.fillStyle=['#dcc489','#f2dfac','#cfb57a'][Math.floor(q()*3)];g.fillRect(Math.floor(q()*w/4)*4,Math.floor(q()*h/4)*4,4,4)}},[3,3]);
const rockT=pixTex(64,64,(g,w,h)=>{const q=mk(8);for(let y=0;y<h;y+=8){g.fillStyle=['#8a6a4a','#7a5a3e','#9a7a58','#6a4e36'][(y/8)%4];g.fillRect(0,y,w,8)}for(let i=0;i<120;i++){g.fillStyle='rgba(0,0,0,.12)';g.fillRect(Math.floor(q()*w/4)*4,Math.floor(q()*h/4)*4,4,4)}},[4,2]);
const bedT=pixTex(64,64,(g,w,h)=>{const q=mk(9);g.fillStyle='#7e7058';g.fillRect(0,0,w,h);for(let i=0;i<300;i++){g.fillStyle=['#6e6250','#8e826a','#5e5444'][Math.floor(q()*3)];g.fillRect(Math.floor(q()*w/4)*4,Math.floor(q()*h/4)*4,4,4)}},[4,2]);
const mat=(map)=>new THREE.MeshStandardMaterial({map,roughness:1});
const blk=(x0,x1,y0,y1,top)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(x1-x0,y1-y0,2*ZD),[mat(rockT),mat(rockT),mat(top),mat(rockT),mat(rockT),mat(rockT)]);m.position.set((x0+x1)/2,(y0+y1)/2,0);m.receiveShadow=true;m.castShadow=true;st.add(m);return m};
blk(X1,XB,BOT-1.5,0,sandT);blk(X0,X1,BOT-1.5,-DEPTH,bedT);blk(X0-1.2,X0,BOT-1.5,.3,rockT);
// fondo: muro trasero bajo del corte para que la cubeta se lea como 'mar'
const back=new THREE.Mesh(new THREE.BoxGeometry(X1-X0,DEPTH,.4),mat(bedT));back.position.set((X0+X1)/2,-DEPTH/2,-ZD+.2);st.add(back);
const water=new THREE.Mesh(new THREE.BoxGeometry(X1-X0-.04,1,2*ZD-.5),new THREE.MeshStandardMaterial({color:0x1a8ad0,roughness:.15,metalness:.05,transparent:true,opacity:.62,depthWrite:false}));st.add(water);
const wtop=new THREE.Mesh(new THREE.PlaneGeometry(X1-X0-.04,2*ZD-.5),new THREE.MeshStandardMaterial({color:0x3aa8f0,roughness:.1,transparent:true,opacity:.8}));wtop.rotation.x=-Math.PI/2;st.add(wtop);
const foam=[];for(let i=0;i<8;i++){const f=box(.5,.1,1.2,0xffffff,.03);st.add(f);foam.push(f)}
const rocks=[];for(let i=0;i<14;i++){const rk=box(.5+R()*1.2,.4+R()*1.2,.6+R()*1.2,[0x6a6a62,0x7a7a6a,0x5a6066][i%3],.15);rk.position.set(X0+.8+R()*(X1-X0-1.6),-DEPTH+.3,(R()-.5)*(2*ZD-2));st.add(rk);rocks.push(rk)}
const weeds=[];for(let i=0;i<9;i++){const w=new THREE.Group();for(let k=0;k<4;k++){const l=box(.22,.8,.2,0x2f8a4a,.04);l.position.y=.4+k*.75;w.add(l)}w.position.set(X0+1+i*1.25,-DEPTH,(R()-.5)*6);st.add(w);weeds.push(w)}
function boat(col){const g=new THREE.Group();const hull=box(2.4,.7,1.1,col,.1);hull.position.y=.35;g.add(hull);const deck=box(2.1,.1,.9,0xf2e8d0,.03);deck.position.y=.72;g.add(deck);const mast=box(.1,2.1,.1,0x5a3a1a,.02);mast.position.set(-.2,1.75,0);g.add(mast);const sail=box(.05,1.5,1.1,0xffffff,.01);sail.position.set(.06,1.8,0);sail.rotation.y=Math.PI/2;g.add(sail);st.add(g);return g}
const boats=[[boat(0xe5343f),-6.5,-1.2],[boat(0x2a7de1),-1.2,1.5]].map(([g,x,z],i)=>{g.position.set(x,0,z);g.userData.tilt=i?.2:-.25;return g});
const fish=[...Array(6)].map((_,i)=>{const f=goldfish(i%2?0xff8a1e:0x9aa8b8,i%2?0xffc46a:0xe6ecf2);f.g.scale.setScalar(.55);st.add(f.g);f.u=[X0+1.2+i*1.7,-DEPTH+1.5+(i%3)*1.4,(i%2?1:-1)*1.5];return f});
function palm(x,z,h,lean){const g=new THREE.Group();for(let i=0;i<h;i++){const s=box(.45,.6,.45,i%2?0x8a6238:0x7a5430,.05);s.position.set(Math.sin(i/h*1.2)*lean,i*.6+.3,0);g.add(s)}const top=V3(Math.sin(1.2)*lean,h*.6,0);for(let k=0;k<7;k++){const a=k/7*6.283;const lf=new THREE.Group();lf.position.copy(top);lf.rotation.y=a;for(let j=0;j<4;j++){const b=box(.7,.16,.55,j%2?0x3f9a3a:0x4fb04a,.03);b.position.set(.55+j*.6,-j*j*.08,0);lf.add(b)}g.add(lf)}g.position.set(x,0,z);st.add(g);return g}
const palms=[palm(7.6,-2.6,8,-.9),palm(8.3,2.8,6,-.6)];
const hero=capataz();hero.g.scale.setScalar(.9);hero.g.position.set(5.2,0,.8);scene.add(hero.g);
const O2=puffs(scene,60,.22,0x6aff9a,{opacity:.9});const o2=[...Array(60)].map(()=>[X0+.5+R()*(X1-X0-1),R(),(R()-.5)*(2*ZD-1.5)]);
const SPL=puffs(scene,24,.14,0xdff6ff,{opacity:.9});
const clouds=[...Array(6)].map((_,i)=>{const c=box(4+R()*4,1.2,1.6,0xffffff,.4);c.position.set(-24+i*10,14+R()*5,-30);st.add(c);return c});
// ---------- ESPACIO (x=600): globo que se seca, bola de toda el agua y capa
const GL=new THREE.Group();GL.position.set(600,0,0);scene.add(GL);const glb=dryGlobe(9000,10);GL.add(glb.group);
const ST=stars(scene,1500,{r0:200,r1:240,size:1.2});ST.material.fog=false;ST.material.transparent=true;
const BALL_R=10*1385/12742;   // misma escala que el globo (diámetro de la Tierra 12.742 km)
const ball=new THREE.Mesh(new THREE.SphereGeometry(1,40,28),new THREE.MeshStandardMaterial({color:0x2a9ae8,roughness:.15,metalness:.1,emissive:0x0a3a6a,emissiveIntensity:.5}));GL.add(ball);const ballG=glow(0x6ac8ff,BALL_R*6,.7);ball.add(ballG);
const bring=new THREE.Mesh(new THREE.TorusGeometry(2.6,.12,8,48),new THREE.MeshBasicMaterial({color:0xffc23a,toneMapped:false,transparent:true,opacity:.95,depthTest:false}));bring.renderOrder=8;GL.add(bring);
const shell=new THREE.Mesh(new THREE.SphereGeometry(10.42,64,48),new THREE.MeshStandardMaterial({color:0x3aa8ff,transparent:true,opacity:.0,roughness:.2,emissive:0x0a4a8a,emissiveIntensity:.6,depthWrite:false}));GL.add(shell);
const gS=new THREE.DirectionalLight(0xfff4e0,0);gS.position.set(560,30,60);gS.target=GL;scene.add(gS);
const SKY=new THREE.Color(0x8ad4ff),SPACE=new THREE.Color(0x02030a);
const AIR=new THREE.Mesh(new THREE.SphereGeometry(10.9,64,48),new THREE.MeshBasicMaterial({color:0x6ab8ff,transparent:true,opacity:.35,depthWrite:false,blending:THREE.AdditiveBlending}));GL.add(AIR);const airG=glow(0x7ac8ff,30,.8);GL.add(airG);
const SUNG=glow(0xfff2c0,14,1);SUNG.position.set(-16,24,-40);SUNG.material.fog=false;scene.add(SUNG);const SUNC=new THREE.Mesh(new THREE.SphereGeometry(1.6,24,16),new THREE.MeshBasicMaterial({color:0xfffbe8,fog:false}));SUNC.position.copy(SUNG.position);scene.add(SUNC);
const RINGS=[...Array(4)].map(()=>{const m=new THREE.Mesh(new THREE.TorusGeometry(1,.06,6,40),new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:0}));scene.add(m);return m});
// cuánto aire queda (1 = normal, 0 = nada) por segmento
const air=(s,lt,d)=>s==='h'?1-.15*ss(1,d,lt):s==='s1'?.85-.85*ss(.3,d*.7,lt):0;
const p0=()=>V3(596,6,84);
window.renderAt=t=>{const s=segAt(TL,t),lt=t-TL[s][0],d=TL[s][1]-TL[s][0],m=mouthAt(t),k=ss(0,d,lt);
 const beach=s!=='s4';st.visible=beach;hero.g.visible=beach;GL.visible=!beach;SUNG.visible=SUNC.visible=beach;
 for(let i=0;i<90;i++)O2.set(i,0,-99,0,0);for(let i=0;i<30;i++)SPL.set(i,0,-99,0,0);
 RINGS.forEach(r=>r.material.opacity=0);
 let p,q;
 if(beach){const a=air(s,lt,d);scene.background=SPACE.clone().lerp(SKY,a);scene.fog.color.copy(scene.background);scene.fog.near=200;scene.fog.far=400;S.intensity=2.6+.6*(1-a);hemi.intensity=.35+.95*a;gS.intensity=0;
  ST.visible=a<.95;ST.material.opacity=1-a;ST.material.fog=false;
  const hw=DEPTH*.95;const top=-DEPTH+hw;water.scale.y=hw;water.position.set((X0+X1)/2,-DEPTH+hw/2,0);wtop.position.set((X0+X1)/2,top+.01+Math.sin(t*2)*.02*a,0);
  foam.forEach((f,i)=>{f.visible=a>.5;f.position.set(X1-.4-Math.abs(Math.sin(t*1.4+i))*.6,top+.06,-4+i*1.15)});
  boats.forEach((b,i)=>{b.position.y=top-.15;b.rotation.z=Math.sin(t*1.3+i)*.06*a;b.rotation.x=Math.sin(t*1.1+i)*.04*a;b.children[3].rotation.y=Math.PI/2+.25*Math.sin(t+i)*a});
  fish.forEach((f,i)=>{const [x,y,z]=f.u;f.g.position.set(x+Math.sin(t*.7+i)*.8,y+Math.sin(t*1.5+i)*.3,z);f.g.rotation.y=Math.sin(t*.7+i)>0?0:Math.PI;f.pose(t+i,{swim:1})});
  weeds.forEach((w,i)=>w.children.forEach((l,j)=>l.rotation.z=Math.sin(t*1.2+i+j*.5)*.15*j));
  clouds.forEach((c,i)=>{c.position.x=-24+i*10+Math.sin(t*.1+i)*2;c.visible=a>.05;c.scale.setScalar(Math.max(.01,a))});
  palms.forEach((pl,i)=>pl.rotation.z=Math.sin(t*1.6+i)*.04*a);
  if(s==='s2'){// ondas de sonido que salen de la boca y se cortan al momento: sin aire no viajan
   const hp=V3(hero.g.position.x-.6,3.3,hero.g.position.z+.4);RINGS.forEach((r,i)=>{const u=((lt*1.4+i/4)%1);r.position.copy(hp).add(V3(-u*1.4,0,0));r.rotation.y=Math.PI/2;r.scale.setScalar(.3+u*1.6);r.material.opacity=lt<1.2?.85*(1-u):.85*(1-u)*Math.max(0,1-(lt-1.2)/.4)*(u<.15?1:0)})}
  hero.pose(t,m,{wave:s==='cta'?1:0,point:s==='h'?.7*ss(.5,1.2,lt):s==='s1'?.8:0,look:s==='cta'?.3:s==='s1'?.9:-.5});hero.g.rotation.y=s==='cta'?-.3:-1.0;
  if(s==='h'){p=V3(.5+k*1.0,6.5,50-k*4);q=V3(.2,1.2,0)}
  else if(s==='s1'){p=V3(5-k*1,2.2+k*.5,26-k*2);q=V3(-2-k*2,10+k*3,-12)}
  else if(s==='s2'){p=V3(3.4,3.6,24-k*3);q=V3(3.4,2.4,0)}
  else if(s==='s3'){p=V3(-3+k*1.5,8+k*2,38-k*5);q=V3(-2.5,-2.2,0)}
  else{p=V3(4.6,5.5,34);q=V3(4.4,2.4,0)}}
 else{scene.background=SPACE;scene.fog.near=900;scene.fog.far=2000;S.intensity=0;hemi.intensity=.35;gS.intensity=3;ST.visible=true;ST.material.opacity=1;
  glb.group.rotation.x=.25;glb.group.rotation.y=t*.12;glb.setDry(0);ball.visible=false;bring.visible=false;shell.material.opacity=0;
  const g=ss(.8,d*.75,lt);AIR.material.opacity=.35*(1-g);AIR.scale.setScalar(1+.25*g);airG.material.opacity=.8*(1-g);
  p=V3(600+Math.sin(t*.2)*2,6,62-k*5);q=V3(600,1.5,0)}
 O2.done();SPL.done();
 cam.position.copy(p);cam.lookAt(q);r.render(scene,cam)};
window.ready=true;
