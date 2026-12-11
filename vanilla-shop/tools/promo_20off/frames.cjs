const { chromium } = require('playwright');
(async()=>{const [,, html, outdir, W, H, ...ts] = process.argv;
const b = await chromium.launch(); const p = await b.newPage({viewport:{width:+W,height:+H}});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+html+'?t=0'); await p.waitForFunction(()=>window.READY);
for (const t of ts){ await p.evaluate(t=>render(t), +t); await p.screenshot({path:`${outdir}/f_${t}.png`}); }
await b.close();})();
