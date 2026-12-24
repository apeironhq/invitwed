# Membuat index.html dari cue.json. Semua gerakan berputar pada engsel, seperti pintu. Ubah waktu lewat cue.json, bukan di sini.
import json,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
CUE=json.load(open('cue.json'));T={c['k']:c['t'] for c in CUE};DUR=24.5
HP=lambda i:f'<img class="hp" id="{i}" src="a/undangan-digital-invitwed-khitanan.webp">'
mata=lambda i:f'<div class="mata" id="{i}"><div class="bola"><i></i></div><div class="bola"><i></i></div></div>'
handuk=lambda i:f'<svg class="handuk" id="{i}" viewBox="0 0 330 420"><path d="M0 0H330V392H0z" fill="#F16464"/><path d="M0 300H330v26H0zM0 342H330v14H0z" fill="#FAF8F7"/>'+''.join(f'<rect x="{x}" y="392" width="12" height="28" fill="#F16464"/>' for x in range(5,325,22))+'</svg>'
panel='<b class="pn" style="top:70px;height:330px"></b><b class="pn" style="top:460px;height:450px"></b>'
def pintu(n,dalam='',kelas=''):
    return f'<div class="kusen {kelas}"></div><div class="lubang" id="l{n}">{dalam}</div>'
daun=lambda n,isi='',kelas='':f'<div class="daun {kelas}" id="d{n}">{panel}<b class="gagang"></b>{isi}</div>'
kt=lambda i,*w:f'<div class="kt" id="{i}">'+''.join(f'<div class="m"><span>{x}</span></div>' for x in w)+'</div>'
S=f'''
<section id="s1" class="gelap"><div class="lantai"></div>{pintu(1,mata('m1'))}<div id="sinar1"></div>{HP('p1')}{daun(1,handuk('h1'))}
 {kt('k1','Ilham.')}{kt('k3a','Ilham Nur Fauzan!')}{kt('k3b','Pasti belum','mandi.')}{kt('k4','Kali ini buat','undangan','khitanannya.')}<div class="label" id="lb">Contoh<br>tampilan</div></section>
<section id="s2" class="gelap"><div class="nama" id="n0" style="top:285px;font-size:350px">Ilham</div><div class="nama" id="n1" style="top:690px;font-size:316px">Nur</div>{mata('m2')}<div class="nama" id="n2" style="top:1060px;font-size:250px">Fauzan!</div></section>
<section id="s5" class="muda">{HP('p5')}
 <div class="papan ki" id="q0" style="top:750px">Nama anak</div><div class="papan ka" id="q1" style="top:885px">Jadwal</div><div class="papan ki" id="q2" style="top:1020px">Doa</div><div class="papan ka" id="q3" style="top:1155px">Lokasi</div>{kt('k5','Satu halaman.')}<div class="label">Contoh<br>tampilan</div></section>
<section id="s6" class="gading"><div class="lantai koral"></div>{pintu(6,'','tua')}{HP('p6')}<div id="kertas"><small>Nama anak</small><b>Ilham Nur Fauzan</b><u></u><u style="width:62%"></u></div>{daun(6,'<em id="plat">Admin</em>','tua')}
 {kt('k6','Kirim datanya,','admin yang buatkan.')}<div class="label" id="lb6">Contoh tampilan</div></section>
<section id="s7" class="gading">{HP('p7')}<div class="label" id="lb7">Contoh<br>tampilan</div><div class="nama" id="c0" style="top:255px;font-size:300px">Cek</div>{mata('m7')}<div class="nama" id="c1" style="top:565px;font-size:300px">dulu,</div>
 <div id="bawah"><div class="nama" id="c2" style="top:40px;font-size:270px">baru</div><div class="nama" id="c3" style="top:315px;font-size:270px">bayar.</div></div></section>
<section id="s8" class="gelap"><div class="lantai"></div><div class="label">Contoh<br>tampilan</div>{pintu(8)}<div id="sinar8"></div>{HP('p8')}{daun(8,handuk('h8'))}
 <img id="logo" src="a/invitwed-logo-utama.webp">{kt('k8','WhatsApp admin,')}<div class="kt" id="ketik"><div class="m"><span>ketik</span></div></div><div id="kolom">{''.join(f'<s>{c}</s>' for c in 'KHITANAN')}<i id="kursor"></i><div id="kirimb"><svg viewBox="0 0 100 100"><path d="M50 20V80M24 46L50 20 76 46" fill="none" stroke="#17121A" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/></svg></div></div></section>
'''
CSS='''
@font-face{font-family:Ubuntu;font-weight:500;src:url(a/ubuntu-500.woff2)}@font-face{font-family:Ubuntu;font-weight:700;src:url(a/ubuntu-700.woff2)}
*{box-sizing:border-box;margin:0}body{background:#4B132B;font-family:Ubuntu}
#root{position:relative;width:1080px;height:1920px;overflow:hidden}
section{position:absolute;inset:0;overflow:hidden;visibility:hidden;perspective:2200px;perspective-origin:50% 58%}section>*{position:absolute}#s1{visibility:visible}
.gelap{background:#4B132B;color:#fff}.muda{background:#FCEDEF;color:#4B132B}.gading{background:#FAF8F7;color:#4B132B}
.lantai{left:0;top:1700px;width:1080px;height:220px;background:#17121A}.lantai.koral{background:#F16464}
.kusen{left:264px;top:671px;width:552px;height:1029px;background:#FAF8F7}.kusen.tua{background:#FBDDE1}
.lubang{left:290px;top:697px;width:500px;height:1003px;background:#17121A;overflow:hidden}
.daun{left:290px;top:697px;width:500px;height:1003px;background:#FBDDE1;transform-origin:100% 50%;transform-style:preserve-3d}
.daun.tua{background:#4B132B;transform-origin:0 50%}
.pn{position:absolute;left:60px;right:60px;border:12px solid #EFC0C7}.tua .pn{border-color:#6B2A45}
.gagang{position:absolute;left:18px;top:470px;width:30px;height:110px;border-radius:15px;background:#4B132B}.tua .gagang{left:auto;right:18px;background:#F16464}
.handuk{position:absolute;left:95px;top:-6px;width:330px;transform-origin:50% 0}
.hp{width:520px;left:280px;top:677px;transform-origin:50% 100%}
#p7{width:640px;left:264px;top:930px}#p5{width:640px;left:264px;top:470px}
.mata{width:210px;height:112px}.lubang .mata{position:absolute;left:12px;top:336px;width:172px;height:96px}
.bola{position:absolute;top:0;left:0;width:48%;height:100%;border-radius:50%;background:#fff}.bola+.bola{left:52%}
.bola i{position:absolute;left:50%;top:50%;width:46%;height:46%;margin:-23% 0 0 -23%;border-radius:50%;background:#17121A}
#m2{left:666px;top:772px;width:280px;height:172px}#m7{left:650px;top:330px;width:306px;height:170px}#m7 .bola{border:12px solid #4B132B}#m7 .bola i{background:#4B132B}
.kt{left:96px;font-weight:700;line-height:1.1;letter-spacing:-.03em}.kt .m{perspective:900px}.kt span{display:inline-block;white-space:nowrap;transform-origin:50% 0}
#k1{top:330px;font-size:250px}#k3a{top:258px;font-size:84px}#k3b{top:358px;font-size:120px}#k4{top:258px;font-size:108px}#k5{top:278px;font-size:136px}#k6{top:264px;font-size:93px;line-height:1.2}
.nama{position:absolute;left:96px;font-weight:700;line-height:1;letter-spacing:-.035em;white-space:nowrap;transform-origin:50% 0}
.label{left:92px;top:1400px;font-size:37px;font-weight:500;line-height:1.2}
.label#lb6{left:96px;top:528px}
.papan{height:132px;line-height:128px;font-size:84px;font-weight:700;letter-spacing:-.02em;white-space:nowrap}
.ki{left:0;min-width:400px;padding:0 44px 0 96px;transform-origin:0 50%;background:#4B132B;color:#fff}.ka{right:0;padding:0 130px 0 44px;transform-origin:100% 50%;background:#F16464;color:#17121A}
#kertas{left:310px;top:1090px;width:460px;height:330px;background:#FCEDEF;border:6px solid #4B132B;color:#4B132B;padding:34px 30px;transform-origin:50% 100%}#kertas small{font-size:40px;font-weight:500;display:block}#kertas b{font-size:47px;letter-spacing:-.02em;white-space:nowrap;display:block;margin:8px 0 34px}#kertas u{display:block;height:14px;background:#EFC0C7;margin-top:22px}
#plat{position:absolute;backface-visibility:hidden;left:110px;top:170px;width:280px;height:120px;background:#FAF8F7;color:#4B132B;font-style:normal;font-weight:700;font-size:72px;line-height:114px;text-align:center}
#bawah{left:0;top:900px;width:1080px;height:1020px;background:#4B132B;color:#fff;transform-origin:50% 0}
#logo{left:96px;top:260px;width:250px;filter:brightness(0) invert(1)}
#k8{top:328px;font-size:109px}#ketik{top:466px;font-size:104px}
#kolom{left:372px;top:459px;width:588px;height:130px;border-radius:65px;background:#FAF8F7;color:#17121A;padding-left:42px;font-size:72px;font-weight:700;line-height:128px;white-space:nowrap}#kolom s{text-decoration:none}
#kursor{display:inline-block;width:6px;height:72px;background:#F16464;vertical-align:-12px;margin-left:4px}
#kirimb{position:absolute;right:10px;top:10px;width:110px;height:110px;border-radius:50%;background:#F16464}#kirimb svg{width:74px;margin:18px;display:block}
#sinar1,#sinar8{left:130px;top:1700px;width:820px;height:220px;background:#FCEDEF;clip-path:polygon(19.5% 0,80.5% 0,100% 100%,0 100%);transform-origin:50% 0}
'''
JS='''
const tl=gsap.timeline({paused:true}),$=(q)=>document.querySelectorAll(q);
const tampil=(id,t,akhir)=>{tl.set(id,{visibility:'visible'},t);if(akhir)tl.set(id,{visibility:'hidden'},akhir)};
// satu gerakan dasar: ayun(elemen, sumbu, sudut awal, sudut akhir, waktu)
const ayun=(e,ax,a,b,t,d=.55,ease='back.out(1.7)')=>tl.fromTo(e,{[ax]:a,autoAlpha:1},{[ax]:b,duration:d,ease,immediateRender:false},t);
const teks=(id,waktu)=>$(id+' span').forEach((e,i)=>{gsap.set(e,{autoAlpha:0});ayun(e,'rotationX',-95,0,Array.isArray(waktu)?waktu[i]:waktu+i*.12,.5)});
const kedip=(id,t)=>{tl.to(id+' .bola',{scaleY:.06,duration:.07,yoyo:true,repeat:1,ease:'none'},t)};
const lirik=(id,x,y,t,d=.14)=>tl.to(id+' i',{x:id=='#m1'?x*.5:x,y:id=='#m1'?y*.6:y,duration:d,ease:'power2.out'},t);
const hilang=(id,t)=>t?tl.set(id,{autoAlpha:0},t):gsap.set(id,{autoAlpha:0});
['#lb','#p1','#h1','#sinar1'].forEach(q=>hilang(q,0));

// 1. "Ilham." pintu terbuka sedikit, ada yang mengintip
tampil('#s1',0,T.lengkap-.04);
tl.fromTo('#d1',{rotationY:24},{rotationY:60,duration:.75,ease:'back.out(1.5)'},0);
tl.fromTo('#m1',{x:-230},{x:0,duration:.35,ease:'back.out(1.6)'},.38);
tl.fromTo('#k1 span',{rotationX:-42},{rotationX:0,duration:.45,ease:'back.out(2.4)'},.05);
lirik('#m1',6,-26,.8);kedip('#m1',1.08);tl.to('#d1',{rotationY:57,duration:.5,ease:'sine.inOut'},.95);
// 2. nama lengkap jatuh satu per satu
const b=T.lengkap;tampil('#s2',b-.04,T.mandi-.06);
[[0,b-.02],[1,b+.57],[2,b+.84]].forEach(([i,t])=>{hilang('#n'+i,0);ayun('#n'+i,'rotationX',-88,0,t,.4,'back.out(2.4)')});
hilang('#m2',0);tl.fromTo('#m2',{autoAlpha:1,scale:0},{scale:1,duration:.3,ease:'back.out(2.5)',immediateRender:false},b+.7);
lirik('#m2',0,-34,b+.78);lirik('#m2',0,34,b+1.0);
tl.to('#m2 .bola',{scale:1.06,duration:.12,ease:'power2.out'},b+1.05);kedip('#m2',b+1.42);kedip('#m2',b+1.62);lirik('#m2',-34,20,b+1.75);
tl.to('#s2',{scale:1.02,transformOrigin:'0 40%',duration:.9,ease:'none'},b+1.15);
// 3. "Pasti belum mandi." handuk dilempar ke pintu
const m=T.mandi;tampil('#s1',m-.06,T.isi-.02);hilang('#k1',m-.06);
tl.set('#d1',{rotationY:58},m-.06);teks('#k3a',m-.04);
lirik('#m1',0,-30,m,.01);tl.to('#d1',{rotationY:61,duration:1.3,ease:'sine.inOut'},m+.1);kedip('#m1',m+.38);lirik('#m1',30,0,m+.75);lirik('#m1',-26,6,m+1.05);
teks('#k3b',[m+1.4,m+2.02]);
ayun('#h1','rotationX',172,0,m+2.08,.62,'bounce.out');
tl.to('#d1',{rotationY:70,duration:.14,ease:'power2.out'},m+2.3);tl.to('#d1',{rotationY:56,duration:.4,ease:'back.out(2)'},m+2.44);
lirik('#m1',26,-22,m+2.3);kedip('#m1',m+2.62);
// 4. "Tenang." pintu dibuka lebar, undangannya ada di sana
const n=T.tenang;
$('#k3a span,#k3b span').forEach((e,i)=>tl.to(e,{rotationX:95,duration:.2,ease:'power2.in'},n-.25+i*.03));$('#k3a span,#k3b span').forEach(e=>tl.set(e,{autoAlpha:0},n+.02));
tl.to('#m1',{x:-260,duration:.22,ease:'power2.in'},n-.12);
tl.to('#d1',{rotationY:116,duration:.8,ease:'back.out(1.3)'},n+.02);
tl.to('#l1',{backgroundColor:'#FCEDEF',duration:.25},n+.05);
tl.set('#sinar1',{autoAlpha:1,scaleY:0},n+.05);tl.to('#sinar1',{scaleY:1,duration:.5,ease:'power3.out'},n+.08);
ayun('#p1','rotationY',-88,0,n+.1,.75,'back.out(1.4)');
teks('#k4',[n+.78,n+1.5,n+2.05]);
tl.to('#p1',{scale:1.02,duration:.45,ease:'back.out(1.6)'},n+.95);
tl.set('#lb',{autoAlpha:1},n+.35);tl.fromTo('#lb',{rotationY:-90,transformOrigin:'0 50%'},{rotationY:0,duration:.4,ease:'back.out(1.6)',immediateRender:false},n+.35);
tl.to('#p1',{rotationY:-13,duration:.6,ease:'sine.inOut'},n+1.75);tl.to('#p1',{rotationY:9,duration:1.1,ease:'sine.inOut'},n+2.35);
tl.to('#d1',{rotationY:108,duration:1.6,ease:'sine.inOut'},n+1.2);
// 5. empat papan berayun dari tepi, lalu tertutup menjadi satu halaman
const s=T.isi;tampil('#s5',s-.02,T.kirim-.02);
tl.fromTo('#p5',{rotationY:42,scale:.96,y:-160},{rotationY:0,scale:1,duration:.7,ease:'back.out(1.5)',immediateRender:false},s-.02);
[0,.88,1.45,2.1].forEach((d,i)=>{hilang('#q'+i,0);ayun('#q'+i,'rotationY',i%2?100:-100,0,s+d,.5,'back.out(1.9)');
 tl.to('#p5',{rotationY:i%2?-7:7,duration:.5,ease:'sine.out'},s+d+(i?0:.7))});
[3,2,1,0].forEach((i,k)=>tl.to('#q'+i,{rotationY:i%2?100:-100,duration:.26,ease:'power2.in'},s+2.9+k*.07));
tl.to('#p5',{rotationY:0,y:0,duration:.5,ease:'back.out(2)'},s+3.2);teks('#k5',s+3.3);tl.to('#p5',{rotationY:-13,duration:.55,ease:'sine.inOut'},s+3.72);tl.to('#p5',{rotationY:8,duration:.6,ease:'sine.inOut'},s+4.27);
// 6. data diselipkan ke bawah pintu admin, undangannya keluar
const k=T.kirim;tampil('#s6',k-.02,T.cek-.02);hilang('#p6',0);hilang('#lb6',0);ayun('#lb6','rotationX',-90,0,k+1.7,.4,'back.out(1.6)');
gsap.set('#k6 .m:nth-child(2)',{autoAlpha:0});tl.set('#k6 .m:nth-child(2)',{autoAlpha:1},k+1.25);teks('#k6',[k,k+1.25]);
tl.fromTo('#kertas',{y:900,rotation:-14},{y:0,rotation:-4,duration:.4,ease:'back.out(1.3)',immediateRender:false},k-.02);
tl.to('#kertas',{y:460,rotation:0,rotationX:72,duration:.3,ease:'power2.in'},k+.68);
tl.set('#kertas',{zIndex:0},k+.98);gsap.set('#d6',{zIndex:2});gsap.set('#kertas',{zIndex:3});gsap.set('#k6',{zIndex:4});
tl.to('#kertas',{y:140,duration:.26,ease:'power2.in'},k+1.0);hilang('#kertas',k+1.27);
tl.to('#d6',{rotationY:-7,duration:.08,yoyo:true,repeat:1},k+1.25);
tl.set('#p6',{autoAlpha:1},k+1.5);tl.to('#l6',{backgroundColor:'#FBDDE1',duration:.2},k+1.55);
tl.to('#d6',{rotationY:-112,duration:.7,ease:'back.out(1.3)'},k+1.52);
tl.fromTo('#p6',{rotationY:70,scale:.9},{rotationY:0,scale:1.04,duration:.72,ease:'back.out(1.5)',immediateRender:false},k+1.62);
tl.set('#p6',{zIndex:3},k+1.95);tl.to('#p6',{rotationY:-14,duration:.8,ease:'sine.inOut'},k+2.35);
// 7. "Cek dulu, baru bayar."
const c=T.cek;tampil('#s7',c-.02,T.wa-.02);
[[0,0],[1,.36]].forEach(([i,d])=>{hilang('#c'+i,0);ayun('#c'+i,'rotationX',-88,0,c+d-.02,.4,'back.out(2)')});
tl.fromTo('#m7',{scale:0},{scale:1,duration:.3,ease:'back.out(2.4)',immediateRender:false},c+.08);
ayun('#p7','rotationX',-80,0,c+.02,.6,'back.out(1.3)');hilang('#p7',c+1.35);hilang('#lb7',0);ayun('#lb7','rotationY',-90,0,c+.4,.35,'back.out(1.6)');hilang('#lb7',c+1.35);
[[-24,24,.32],[24,24,.56],[0,-26,1.0],[0,28,1.3]].forEach(([x,y,d])=>lirik('#m7',x,y,c+d));
hilang('#bawah',0);ayun('#bawah','rotationX',-92,0,c+.82,.5,'back.out(1.25)');
[[2,.95],[3,1.28]].forEach(([i,d])=>{hilang('#c'+i,0);ayun('#c'+i,'rotationX',-88,0,c+d,.4,'back.out(2)')});
kedip('#m7',c+1.62);tl.to('#c3',{rotationX:-24,duration:.12,ease:'power2.out'},c+1.78);tl.to('#c3',{rotationX:0,duration:.4,ease:'back.out(3)'},c+1.9);
// 8. ajakan, di depan pintu yang sama
const w=T.wa;tampil('#s8',w-.02);gsap.set('#l8',{backgroundColor:'#FCEDEF'});
tl.fromTo('#d8',{rotationY:50},{rotationY:112,duration:.7,ease:'back.out(1.4)',immediateRender:false},w-.02);
tl.fromTo('#p8',{rotationY:-70},{rotationY:0,duration:.75,ease:'back.out(1.4)',immediateRender:false},w);
tl.fromTo('#sinar8',{scaleY:0},{scaleY:1,duration:.5,ease:'power3.out',immediateRender:false},w);
teks('#k8',w+.02);teks('#ketik',w+1.35);hilang('#kolom',0);
tl.set('#kolom',{autoAlpha:1},w+1.4);tl.fromTo('#kolom',{rotationX:-95,transformOrigin:'50% 0'},{rotationX:0,duration:.45,ease:'back.out(1.7)',immediateRender:false},w+1.4);
gsap.set('#kolom s',{display:'none'});$('#kolom s').forEach((e,i)=>tl.set(e,{display:'inline'},w+1.72+i*.06));
tl.to('#kirimb',{scale:.8,duration:.1,yoyo:true,repeat:1},w+2.4);hilang('#kursor',w+2.4);
tl.to('#p8',{rotationY:-14,duration:.22,ease:'power2.out'},w+2.5);tl.to('#p8',{rotationY:0,duration:.7,ease:'back.out(2.6)'},w+2.72);
tl.to('#p8',{rotationY:11,duration:1.0,ease:'sine.inOut'},w+.78);tl.to('#p8',{rotationY:4,duration:.7,ease:'sine.inOut'},w+1.8);tl.to('#d8',{rotationY:106,duration:2,ease:'sine.inOut'},w+1.1);
tl.set({},{},DUR);window.__timelines=window.__timelines||{};window.__timelines.root=tl;
'''
aud=''.join(f'<audio id="v{i}" src="suara/{c["f"]}" data-start="{c["t"]}" data-duration="{c["d"]}" data-track-index="{10+i}" data-volume="1"></audio>' for i,c in enumerate(CUE))
open('index.html','w').write(f'''<!doctype html><html lang="id"><head><meta charset="utf-8"><title>Undangan khitanan</title><style>{CSS}</style></head><body><div id="root" data-composition-id="root" data-start="0" data-width="1080" data-height="1920" data-duration="{DUR}" data-motion-blur="on" data-motion-blur-samples="8">{S}{aud}</div>
<script src="a/gsap.min.js"></script><script>const T={json.dumps(T)},DUR={DUR};{JS}</script></body></html>''')
