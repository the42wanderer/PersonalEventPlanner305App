const { chromium } = require('playwright');
(async()=>{const [,, html, pdf, png] = process.argv;
const b = await chromium.launch(); const p = await b.newPage({viewport:{width:794,height:1123},deviceScaleFactor:2});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+html); await p.waitForFunction(()=>window.READY); await p.waitForTimeout(300);
await p.screenshot({path:png,clip:{x:0,y:0,width:794,height:1123}});
await p.emulateMedia({media:'print'});
await p.pdf({path:pdf,width:'210mm',height:'297mm',printBackground:true,preferCSSPageSize:true});
await b.close();})();
