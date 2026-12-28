// ===== VÍDEO C "¿Y SI LLEGAMOS A 500?" (la bajada del ascensor) =====
const N=452,META=500;
r.toneMappingExposure=1.12;const hemi=new THREE.HemisphereLight(0xeaf4ff,0xb0a8b0,1.5);S.add(hemi);
const sun=new THREE.DirectionalLight(0xfff0d8,2.3);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-15,right:15,top:18,bottom:-14,near:1,far:90});sun.shadow.bias=-.0006;sun.shadow.normalBias=.04;S.add(sun,sun.target);
const key=new THREE.PointLight(0xffecd0,12,26,1.5);S.add(key);S.fog=new THREE.Fog(0xcfe6fa,120,330);S.background=null;const bas=(c,o={})=>new THREE.MeshBasicMaterial({color:c,...o});
const C2=new THREE.Group();S.add(C2);
