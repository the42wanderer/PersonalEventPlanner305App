const { chromium } = require('playwright'); const { spawn } = require('child_process');
(async()=>{const [,, html, out, fps='30'] = process.argv;
const b = await chromium.launch(); const p = await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+html+'?t=0'); await p.waitForFunction(()=>window.READY);
const dur = await p.evaluate(()=>window.DUR); const N = Math.round(dur*fps);
const ff = spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',fps,'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','slow','-crf','18','-pix_fmt','yuv420p','-profile:v','high','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
for (let i=0;i<N;i++){ await p.evaluate(t=>render(t), i/fps); const buf = await p.screenshot({type:'jpeg',quality:95});
  if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r)); if(i%100===0) console.log('frame',i,'/',N); }
ff.stdin.end(); await new Promise(r=>ff.on('close',r)); await b.close(); console.log('done',out);})();
