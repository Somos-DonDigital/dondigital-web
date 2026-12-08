const { chromium } = require('playwright');
const [,, html, out, qs, w='2000', h='1500'] = process.argv;
(async()=>{const b=await chromium.launch({channel:'chrome'});const p=await b.newPage({viewport:{width:+w,height:+h}});
await p.goto('file:///home/claude/mockups/'+html+'?'+qs);await p.waitForTimeout(800);
await p.screenshot({path:out});await b.close();})();
