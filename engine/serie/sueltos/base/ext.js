// ---- utilidades comunes (29/12): va detrás de base.js
const bas=(c,o={})=>new THREE.MeshBasicMaterial({color:c,...o});
const cielo=(st,p,R0=300)=>{const m=M(new THREE.SphereGeometry(R0,32,20),new THREE.MeshBasicMaterial({side:THREE.BackSide,fog:false,depthWrite:false,map:txt(8,512,(g,w,h)=>{const d=g.createLinearGradient(0,0,0,h);st.forEach(([q,c])=>d.addColorStop(q,c));g.fillStyle=d;g.fillRect(0,0,w,h)})}),0);p.add(m);return m};
const letr=(s,w,h,c,bg,z=.8)=>M(new THREE.PlaneGeometry(w,h),bas(0xffffff,{transparent:true,map:txt(Math.round(256*w/h),256,(g,W2,H2)=>{if(bg){g.fillStyle=bg;g.beginPath();g.roundRect(4,4,W2-8,H2-8,50);g.fill()}g.fillStyle=c;g.font=`900 ${256*z}px Inter`;g.textAlign='center';g.textBaseline='middle';const m=g.measureText(s).width;g.translate(W2/2,H2/2+8);g.scale(Math.min(1,(W2-40)/m),1);g.fillText(s,0,0)})}),0);
// apunta el brazo i a un punto local del cuerpo (coordenadas de la persona, antes de hinge) y lo estira si hace falta
const _d=new THREE.Vector3(),_dn=new THREE.Vector3(0,-1,0);
const aim=(P,i,x,y,z)=>{const a=P.arm[i];_d.set(x-a.position.x,y-(a.position.y+(P.up?1:0)),z-a.position.z);const L=_d.length();a.quaternion.setFromUnitVectors(_dn,_d.normalize());const k=Math.max(.6,L/1.25);a.scale.set(1,k,1);if(a.children[1])a.children[1].scale.y=1/k;if(P.pu)P.pu[i].scale.set(1,1/k,1)};
const rst=P=>{reset(P);P.arm.forEach(a=>{a.scale.set(1,1,1);a.children[1].scale.y=1})};
// puño con dedos: mat propio para poder cambiarle el color
const puno=(s=1,c=0xe8a080)=>{const G=new THREE.Group(),m=mat(c,{roughness:.55});at(box(1,.95,.8,m,.24),0,0,0,G);for(let i=0;i<4;i++)at(box(.25,.62,.4,m,.11),-.38+i*.253,-.04,.36,G);const p=box(.62,.27,.34,m,.12);at(p,.12,-.4,.52,G);p.rotation.z=.25;G.m=m;const v=G.v=mat(0x5a78c8,{roughness:.5});for(const[x,r]of[[-.22,.25],[.05,-.1],[.28,-.3]]){const q=M(new THREE.CapsuleGeometry(.035,.42,4,8),v,0);at(q,x,.485,-.02,G);q.rotation.set(1.57,0,r)}G.scale.setScalar(s);return G};
const polvo=(n,c,s=.6,o=.5)=>Array.from({length:n},(_,i)=>{const g=glow(Array.isArray(c)?c[i%c.length]:c,s,o);g.material.blending=THREE.NormalBlending;g.v=[(R()-.5)*2,R(),(R()-.5)*2,R()];S.add(g);return g});
