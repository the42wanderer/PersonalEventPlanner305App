const { chromium } = require('playwright'); const path=require('path');
(async()=>{const [,, outdir, ...files] = process.argv;
const b = await chromium.launch(); const p = await b.newPage({viewport:{width:1600,height:1600},deviceScaleFactor:4});
for (const f of files){ await p.goto('file://'+f); const el = await p.$('svg');
  await p.evaluate(()=>{document.documentElement.style.background='transparent';document.body&&(document.body.style.background='transparent')});
  await el.screenshot({path: path.join(outdir, path.basename(f,'.svg')+'.png'), omitBackground:true}); }
await b.close();})();
