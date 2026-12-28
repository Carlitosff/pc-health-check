 const ind=CAB.ind=M(new THREE.PlaneGeometry(1.9,.95),new THREE.MeshBasicMaterial({map:null}),0);at(box(2.3,1.2,.3,0x1c2340,.1),0,6.9,1.6,CAB);at(ind,0,6.9,1.77,CAB);at(M(new THREE.CylinderGeometry(.12,.12,1.6,8),mat(0x3a3a4a)),0,7,0,CAB)}
const ic=document.createElement('canvas');ic.width=200;ic.height=100;const ig=ic.getContext('2d'),it=new THREE.CanvasTexture(ic);it.colorSpace=THREE.SRGBColorSpace;CAB.ind.material.map=it;const indi=s=>{ig.fillStyle='#10162c';ig.fillRect(0,0,200,100);ig.fillStyle='#ffd936';ig.font='900 84px Inter';ig.textAlign='center';ig.textBaseline='middle';ig.fillText(s,100,54);it.needsUpdate=true};
const cabLuz=new THREE.PointLight(0xfff0d0,0,12,1.3);CAB.add(cabLuz);cabLuz.position.set(0,4.6,2.6);
// ---- portal
