const {chromium}=require('playwright'),fs=require('fs');(async()=>{const a=process.argv.slice(2).map(Number),uji=a.length>0,N=555;fs.mkdirSync('f',{recursive:true});
const b=await chromium.launch();const L=uji?a.map(x=>Math.round(x*30)):[...Array(N).keys()];const P=4;
await Promise.all([...Array(P).keys()].map(async w=>{const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+__dirname+'/video.html');await p.evaluate(()=>document.fonts.ready);
for(let i=w;i<L.length;i+=P){await p.evaluate(t=>gambar(t),L[i]/30);await p.screenshot({path:`f/${uji?'uji-':''}${String(L[i]).padStart(4,'0')}.jpg`,type:'jpeg',quality:93})}}));await b.close()})()
