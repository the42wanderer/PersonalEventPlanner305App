const { chromium } = require('playwright');
(async()=>{const [,, input, output, w='1200', h='800'] = process.argv;
const b = await chromium.launch(); const p = await b.newPage({viewport:{width:+w,height:+h}});
await p.goto('file://'+input); await p.waitForTimeout(400); await p.screenshot({path:output}); await b.close();})();
