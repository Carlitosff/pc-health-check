window.frame=(t)=>{t=Math.min(t,TOTAL-.001);const s=shot(t);renderAt(t);g.globalCompositeOperation='source-over';g.globalAlpha=1;g.filter='none';g.drawImage(r.domElement,0,0,W,H);
 gs.filter='brightness(.55) contrast(2.6) blur(7px)';gs.drawImage(out,0,0,sm.width,sm.height);g.globalCompositeOperation='lighter';g.globalAlpha=.30;g.imageSmoothingQuality='high';g.drawImage(sm,0,0,W,H);g.globalCompositeOperation='source-over';g.globalAlpha=1;
 const vg=g.createRadialGradient(W/2,H*.46,H*.3,W/2,H*.5,H*.68);vg.addColorStop(0,'rgba(5,4,25,0)');vg.addColorStop(1,'rgba(5,4,25,.55)');g.fillStyle=vg;g.fillRect(0,0,W,H);
 for(const[q,a]of[[HIT,.55],[SNOW,.8],[FENCE,.7]]){const u=t-q;if(u>=0&&u<.12){g.fillStyle=`rgba(255,250,235,${a*(1-u/.12)})`;g.fillRect(0,0,W,H)}}
 g.textAlign='left';
 // metros que faltan hasta el mar
 if(s>=10&&s<=18&&t>DROP+.25){const m=Math.max(0,Math.round(232-Math.max(0,zw(t))));const urg=m<60&&s!==15&&s!==16;g.save();g.translate(W/2,330);const pu=back(lin(DROP+.25,DROP+.5,t));g.scale(pu,pu);g.fillStyle=urg?'#e8202e':'rgba(18,10,36,.88)';g.beginPath();g.roundRect(-235,-62,470,124,34);g.fill();g.lineWidth=7;g.strokeStyle=urg?'#fff':'#ffd936';g.stroke();g.fillStyle='#fff';g.font='900 74px Inter';g.textAlign='center';g.textBaseline='middle';g.fillText(`MAR: ${m} m`,0,5);g.restore();g.textAlign='left'}
 for(const id in T){const[a,b]=T[id];const ks=Object.keys(T),nx=ks[ks.indexOf(id)+1];const end=Math.min(nx?T[nx][0]:TOTAL,b+.35);if((t<a&&id!=='a')||t>=end)continue;const L=capt[id],fr=capAt[id]||[0];let i=0;while(i<L.length-1&&t>=a+(b-a)*fr[i+1])i++;const st=a+(b-a)*fr[i];cap(L[i],capY[id]||1450,118,id==='a'&&i===0?1:lin(st-.02,st+.16,t))}
 if(s>=19&&t>T.n[0]){const a=T.n[0]+.1,q=back(lin(a,a+.25,t))*(1+.03*Math.sin(t*7));g.save();g.translate(W/2,1620);g.scale(q,q);g.fillStyle='#ff2e55';g.beginPath();g.roundRect(-190,-58,380,116,58);g.fill();g.fillStyle='#fff';g.font='800 58px Inter';g.textAlign='center';g.textBaseline='middle';g.fillText('+ Seguir',0,4);g.restore();g.textAlign='left'}
 g.font='700 32px Inter';g.textAlign='center';g.textBaseline='middle';g.fillStyle='rgba(0,0,0,.45)';g.fillText('@construimosunaciudad',W/2+2,222);g.fillStyle='rgba(255,255,255,.85)';g.fillText('@construimosunaciudad',W/2,220);g.textAlign='left';
};
window.jpg=(t,q=.92)=>{window.frame(t);return out.toDataURL('image/jpeg',q).slice(23)};
await document.fonts.load('900 40px Inter');await document.fonts.ready;window.ready=true;
