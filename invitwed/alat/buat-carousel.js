// node buat-carousel.js <folder berisi konten.html>
const {chromium}=require('playwright'),path=require('path');
(async()=>{const d=path.resolve(process.argv[2]);const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+d+'/konten.html');await p.evaluate(()=>document.fonts.ready);
const s=await p.$$('.slide');
for(let i=0;i<s.length;i++)await s[i].screenshot({path:`${d}/slide-${i+1}.png`,animations:'disabled'});
await b.close();console.log(s.length+' slide selesai')})().catch(e=>{console.error(e);process.exit(1)});
