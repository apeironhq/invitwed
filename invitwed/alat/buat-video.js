// node buat-video.js <folder berisi konten.html>  -> video.mp4 (tanpa suara)
const {chromium}=require('playwright'),path=require('path'),fs=require('fs'),os=require('os'),{execFileSync}=require('child_process');
(async()=>{const d=path.resolve(process.argv[2]),FPS=24,N=4,t=fs.mkdtempSync(path.join(os.tmpdir(),'video-'));
const b=await chromium.launch();
const buka=async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+d+'/konten.html');
 await p.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode()));});return p};
const ps=await Promise.all(Array.from({length:N},buka));
const dur=await ps[0].$$eval('.slide',a=>a.map(x=>+x.dataset.durasi||3));
const fr=[];dur.forEach((s,i)=>{for(let k=0;k<Math.round(s*FPS);k++)fr.push([i,k/FPS*1000])});
await Promise.all(ps.map(async(p,w)=>{for(let f=w;f<fr.length;f+=N){
 await p.evaluate(([i,ms])=>{document.querySelectorAll('.slide').forEach((x,j)=>x.style.display=j===i?'':'none');
  document.getAnimations().forEach(a=>{a.pause();a.currentTime=ms})},fr[f]);
 await p.screenshot({path:`${t}/${String(f).padStart(5,'0')}.jpg`,type:'jpeg',quality:93})}}));
await b.close();
// Jika ada musik.wav di folder, musik ikut dimasukkan
const musik=fs.existsSync(d+'/musik.wav')?['-i',d+'/musik.wav','-c:a','aac','-b:a','192k','-shortest']:[];
execFileSync('ffmpeg',['-y','-loglevel','error','-framerate',FPS,'-i',`${t}/%05d.jpg`,...musik,'-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',d+'/video.mp4']);
fs.rmSync(t,{recursive:true});console.log(`video ${fr.length/FPS} detik selesai`)})().catch(e=>{console.error(e);process.exit(1)});
