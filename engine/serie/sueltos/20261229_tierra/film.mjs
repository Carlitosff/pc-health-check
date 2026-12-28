import{createRequire}from'module';import http from'http';import fs from'fs';import path from'path';import{spawn}from'child_process';
const require=createRequire('/home/claude/.npm-global/lib/node_modules/x.js');const pw=require('playwright');const root=process.cwd();
const M={'.html':'text/html','.js':'text/javascript','.json':'application/json','.jpg':'image/jpeg'};
const srv=http.createServer((q,s)=>{const u=q.url.split('?')[0],f=path.join(root,u==='/'?'index.html':u);fs.readFile(f,(e,d)=>{if(e){s.writeHead(404);return s.end()}s.writeHead(200,{'content-type':M[path.extname(f)]||'application/octet-stream'});s.end(d)})}).listen(0);await new Promise(r=>srv.once('listening',r));
const b=await pw.chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage();p.on('pageerror',e=>console.error('ERR',e.stack));p.on('console',m=>m.type()==='error'&&console.error(m.text()));
await p.goto(`http://localhost:${srv.address().port}/`);await p.waitForFunction('window.ready===true',{timeout:120000});
const[mode,...a]=process.argv.slice(2);const t0=Date.now();
if(mode==='st'){console.log(JSON.stringify(await p.evaluate('EV')));for(const t of a){const x=await p.evaluate(t=>window.jpg(t),+t);fs.writeFileSync(`st_${String((+t).toFixed(2)).padStart(5,'0')}.jpg`,Buffer.from(x,'base64'))}}
else{const[i0,i1,out]=[+a[0],+a[1],a[2]];const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','tmp_'+out]);for(let i=i0;i<i1;i++){const x=await p.evaluate(t=>window.jpg(t),i/30);if(!ff.stdin.write(Buffer.from(x,'base64')))await new Promise(r=>ff.stdin.once('drain',r));if(i%60===0)console.log(i,i1,(Date.now()-t0)/1000|0)}ff.stdin.end();const c=await new Promise(r=>ff.on('close',r));if(c===0)fs.renameSync('tmp_'+out,out)}
console.log('ms',Date.now()-t0);await b.close();srv.close();
