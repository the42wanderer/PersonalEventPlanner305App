const { chromium } = require('playwright');
(async()=>{const [,, html, out, scale='0.25', q=''] = process.argv;
const b = await chromium.launch(); const p = await b.newPage({viewport:{width:4000,height:3600},deviceScaleFactor:+scale});
await p.goto('file://'+html+(q?'?'+q:'')); await p.waitForFunction(()=>window.READY); await p.waitForTimeout(300);
if(out.endsWith('.pdf')) await p.pdf({path:out,width:'40in',height:'36in',printBackground:true,preferCSSPageSize:true});
else await p.screenshot({path:out,omitBackground:true});
await b.close();})();
