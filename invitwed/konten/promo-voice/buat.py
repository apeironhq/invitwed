# Membuat index.html. Waktu tiap potongan suara ada di CUE (detik).
import json,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
CUE=json.load(open('cue.json'))
P=lambda n,s='',i='':f'<img class="hp" id="{i}" src="a/undangan-digital-invitwed-{n}.webp" style="{s}">'
def amp(i,x,y,w,c,r):
    k={'g':('#FAF8F7','#E6DEDC','#4B132B'),'k':('#F16464','#CF4A4E','#4B132B'),'m':('#FBDDE1','#EFC0C7','#4B132B')}[c]
    return f'<svg class="amp" id="am{i}" viewBox="0 0 300 200" style="left:{x}px;top:{y}px;width:{w}px;rotate:{r}deg"><rect width="300" height="200" rx="10" fill="{k[0]}"/><path d="M0 8L150 118 300 8V0H0z" fill="{k[1]}"/><circle cx="150" cy="112" r="20" fill="{k[2]}"/></svg>'
kt=lambda i,*w:f'<div class="kt" id="{i}">'+''.join(f'<div class="m"><span>{x}</span></div>' for x in w)+'</div>'
A=[(60,250,300,'g',-14),(700,180,260,'k',12),(420,420,200,'m',6),(90,1500,240,'k',16),(640,1540,330,'g',-9),(380,1760,260,'m',10),(830,1480,190,'m',-18),(-60,1720,280,'g',8),(800,1790,230,'k',14)]
s1='<section id="s1" style="background:#4B132B;color:#fff">'+''.join(amp(i,*a) for i,a in enumerate(A))+kt('k1','Siapa yang','lagi butuh','undangan?')+'</section>'
s2=''
for i,(n,w,bg,c,t) in enumerate([('cinematic','Nikahan','#FAF8F7','#4B132B',380),('khitanan','Khitanan','#4B132B','#fff',300),('aqiqah','Aqiqah','#FBDDE1','#4B132B',300),('ulang-tahun','Ulang tahun','#F16464','#17121A',300)]):
    s2+=f'<section id="s2{i}" style="background:{bg};color:{c}">{P(n,f"width:760px;left:160px;top:{t}px",f"p2{i}")}<div class="lantai" style="background:{bg}"></div><div class="kata" id="w2{i}">{w}</div></section>'
s3='<section id="s3" style="background:#FCEDEF;color:#4B132B">'+kt('k3a','Kamu kirim','datanya')+kt('k3b','Admin yang','buatkan')+''.join(f'<div class="bub" id="b{i}" style="top:{760+i*170}px">{t}</div>' for i,t in enumerate(['Undangan ulang tahun','Nama: Raka','Umur: 5 tahun','Tema: hutan']))+'<div class="sinar" id="sinar"></div>'+P('ulang-tahun','width:560px;left:260px;top:600px','p3')+'</section>'
nm=['Bapak Hendra','Tante Rina','Om Dedi sekeluarga','Teman kantor','Bude Sri','Kamu']
kc=[('#FAF8F7','#17121A','#4B132B'),('#FBDDE1','#4B132B','#4B132B'),('#F16464','#17121A','#FAF8F7')]
s4='<section id="s4" style="background:#4B132B;color:#fff">'+kt('k4','Tiap tamu,','namanya sendiri')+''.join(f'<div class="kartu" id="c{i}" style="z-index:{20-i};--k:{kc[i%3][0]};--t:{kc[i%3][1]};--g:{kc[i%3][2]}"><div class="isi"><small>Kepada Yth.</small><b>{n}</b></div></div>' for i,n in enumerate(nm))+'</section>'
s5='<section id="s5" style="background:#FAF8F7;color:#4B132B">'+P('khitanan','width:760px;left:160px;top:300px','p5a')+P('khitanan','width:760px;left:160px;top:300px','p5b')+'<div class="lantai" style="background:#FAF8F7"></div><svg id="cek" viewBox="0 0 200 200"><circle cx="100" cy="100" r="92" fill="#F16464"/><path d="M56 104l30 30 60-66" fill="none" stroke="#fff" stroke-width="20" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1 1.3" stroke-dashoffset="1.15"/></svg><div class="kata" id="w50">Cek dulu</div><div class="kata" id="w51">Revisi sepuasnya</div><div class="kata" id="w52">Baru bayar</div></section>'
s6='<section id="s6" style="background:#4B132B;color:#fff">'+P('cinematic','','f0')+P('ulang-tahun','','f3')+P('aqiqah','','f2')+P('khitanan','','f1')+'<div class="lantai" style="background:#4B132B;top:1010px;height:910px"></div><img id="logo" src="a/invitwed-logo-utama.webp">'+kt('k6','Lagi butuh','undangan?')+'<div id="tombol">WhatsApp admin</div></section>'
aud=''.join(f'<audio id="v{i}" src="suara/{c["f"]}" data-start="{c["t"]}" data-duration="{c["d"]}" data-track-index="{10+i}" data-volume="1"></audio>' for i,c in enumerate(CUE))
T={c['k']:c['t'] for c in CUE}
html=f'''<!doctype html><html lang="id"><head><meta charset="utf-8"><title>Promo Invitwed</title><style>
@font-face{{font-family:Ubuntu;font-weight:500;src:url(a/ubuntu-500.woff2)}}@font-face{{font-family:Ubuntu;font-weight:700;src:url(a/ubuntu-700.woff2)}}
*{{box-sizing:border-box;margin:0}}body{{background:#4B132B;font-family:Ubuntu}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden}}
section{{position:absolute;inset:0;overflow:hidden;visibility:hidden;perspective:1800px}}section>*{{position:absolute}}
#s1{{visibility:visible}}
.kt{{left:96px;font-weight:700;font-size:150px;line-height:1.08;letter-spacing:-.035em}}.kt .m{{overflow:hidden;padding:0 .08em .16em 0;margin-bottom:-.16em}}.kt span{{display:inline-block;white-space:nowrap}}
#k1{{top:720px;font-size:172px}}#k3a,#k3b,#k4{{top:270px;font-size:126px}}#k6{{top:1040px;font-size:130px}}
.lantai{{left:0;width:1080px;top:1200px;height:720px}}
.kata{{left:0;width:1080px;text-align:center;top:1250px;font-weight:700;font-size:160px;line-height:1.05;letter-spacing:-.035em;white-space:nowrap}}#w51{{font-size:120px;top:1275px}}
.bub{{right:120px;background:#4B132B;color:#fff;font-size:58px;font-weight:500;padding:32px 46px;border-radius:44px 44px 10px 44px;white-space:nowrap}}
.sinar{{left:540px;top:1180px;width:0;height:0}}.sinar i{{position:absolute;width:16px;height:120px;left:-8px;top:-60px;border-radius:8px;background:#F16464}}
.kartu{{left:100px;top:700px;width:880px;height:600px;padding:26px;background:repeating-linear-gradient(135deg,var(--g) 0 40px,var(--k) 40px 80px);color:var(--t)}}
.kartu .isi{{height:100%;background:var(--k);padding:120px 56px 0}}.kartu small{{font-size:52px;font-weight:500;display:block;margin-bottom:22px}}.kartu b{{font-size:112px;line-height:1.05;letter-spacing:-.03em;display:block}}
#cek{{left:740px;top:950px;width:260px}}
#s6 .hp{{width:430px;left:325px;top:330px;transform-origin:50% 130%}}
#logo{{left:96px;top:200px;height:52px;filter:brightness(0) invert(1)}}
#tombol{{left:96px;top:1370px;background:#F16464;color:#17121A;font-size:68px;font-weight:700;padding:36px 60px;border-radius:28px}}
</style></head><body><div id="root" data-composition-id="root" data-start="0" data-width="1080" data-height="1920" data-duration="25" data-motion-blur="on" data-motion-blur-samples="8">
{s1}{s2}{s3}{s4}{s5}{s6}
<audio id="musik" src="suara/musik.wav" data-start="0" data-duration="25" data-track-index="1" data-volume="0.5"></audio>{aud}</div>
<script src="a/gsap.min.js"></script><script>
const T={json.dumps(T)},tl=gsap.timeline({{paused:true}});
const teks=(id,t,st=.13)=>tl.fromTo(id+' span',{{yPercent:115,rotation:5}},{{yPercent:0,rotation:0,duration:.5,ease:'power4.out',stagger:st}},t);
const layar=(id,t,dir='y')=>{{tl.set(id,{{visibility:'visible'}},t);tl.fromTo(id,{{[dir+'Percent']:100}},{{[dir+'Percent']:0,duration:.42,ease:'power3.inOut'}},t)}};
// 1 amplop beterbangan
document.querySelectorAll('.amp').forEach((e,i)=>tl.fromTo(e,{{y:140,rotation:-8}},{{y:i<3?-420-i*120:-90-(i%3)*60,rotation:i%2?26:-30,duration:3.2,ease:'none'}},0));
teks('#k1',Math.max(0,T.siapa-.15),.28);
tl.to('#k1',{{scale:1.06,transformOrigin:'0 50%',duration:1.6,ease:'none'}},1.2);
// 2 jenis acara
['nikahan','khitanan','aqiqah','ultah'].forEach((k,i)=>{{const t=T[k]-.2+(i==3?.3:0);layar('#s2'+i,t,i%2?'x':'y');
 tl.fromTo('#p2'+i,{{rotationY:i%2?-75:75,z:-500,y:260}},{{rotationY:i%2?12:-12,z:0,y:0,duration:.75,ease:'back.out(1.3)'}},t+.12);
 tl.to('#p2'+i,{{rotationY:i%2?-6:6,duration:1.2,ease:'none'}},t+.87);
 tl.fromTo('#w2'+i,{{y:180,opacity:0,scale:.7}},{{y:0,opacity:1,scale:1,duration:.4,ease:'back.out(1.8)'}},t+.22)}});
// 3 data jadi undangan
const a=T.kirim-.25,b=T.admin-.1;layar('#s3',a);teks('#k3a',a+.3);
[0,1,2,3].forEach(i=>tl.fromTo('#b'+i,{{x:500,scale:.5,rotation:8}},{{x:0,scale:1,rotation:0,duration:.45,ease:'back.out(1.6)'}},a+.55+i*.42));
tl.set('#k3a',{{opacity:0}},b);tl.set('#k3b',{{opacity:0}},0);tl.set('#k3b',{{opacity:1}},b);teks('#k3b',b);
[0,1,2,3].forEach(i=>tl.to('#b'+i,{{x:-260,y:(1.5-i)*170,scale:.05,rotation:-40,opacity:0,duration:.35,ease:'power3.in'}},b-.05+i*.03));
document.querySelector('#sinar').innerHTML=Array.from({{length:12}},(_,i)=>`<i style="rotate:${{i*30}}deg"></i>`).join('');
document.querySelectorAll('#sinar i').forEach((e,i)=>{{const r=i*30*Math.PI/180;tl.fromTo(e,{{x:0,y:0,opacity:0}},{{x:Math.sin(r)*760,y:-Math.cos(r)*860,opacity:1,duration:.4,ease:'power3.out'}},b+.28);tl.to(e,{{opacity:0,scaleY:.1,duration:.25}},b+.7)}});
tl.fromTo('#p3',{{scale:0,rotationY:-200}},{{scale:1,rotationY:-10,duration:.85,ease:'back.out(1.25)'}},b+.24);tl.to('#p3',{{rotationY:12,y:-24,duration:1.8,ease:'sine.inOut'}},b+1.09);
// 4 kartu nama
const c=T.tamu-.25;layar('#s4',c,'x');teks('#k4',c+.25,.4);
for(let i=0;i<6;i++)tl.fromTo('#c'+i,{{y:900+i*60,rotation:0}},{{y:i*22,rotation:[-3,4,-5,3,-2,0][i],duration:.55,ease:'power3.out'}},c+.2+i*.03);
for(let i=0;i<5;i++)tl.to('#c'+i,{{x:i%2?1250:-1250,y:-260,rotation:i%2?38:-38,duration:.5,ease:'power2.in'}},c+1.05+i*.48);
tl.to('#c5',{{y:0,scale:1.08,duration:.4,ease:'back.out(2)'}},c+3.3);
// 5 cek, revisi, bayar
const d=T.cek-.25;layar('#s5',d);const kt2=(id,t)=>tl.fromTo(id,{{scale:1.8,opacity:0}},{{scale:1,opacity:1,duration:.28,ease:'power3.out'}},t);
tl.fromTo('#p5a',{{rotationX:50,y:500}},{{rotationX:0,y:0,duration:.6,ease:'power3.out'}},d+.1);tl.to('#p5a',{{scale:1.22,transformOrigin:'50% 20%',duration:.75,ease:'power2.inOut'}},d+.6);
kt2('#w50',T.cek);tl.set('#w50',{{opacity:0}},T.revisi);kt2('#w51',T.revisi);tl.set('#w51',{{opacity:0}},T.bayar);kt2('#w52',T.bayar);
tl.set('#p5b',{{opacity:0}},0);tl.to('#p5a',{{rotationY:90,scale:1,duration:.25,ease:'power2.in'}},T.revisi);tl.set('#p5a',{{opacity:0}},T.revisi+.25);tl.set('#p5b',{{opacity:1}},T.revisi+.25);
tl.fromTo('#p5b',{{rotationY:-90}},{{rotationY:8,duration:.5,ease:'back.out(1.5)'}},T.revisi+.25);tl.to('#p5b',{{rotationY:-8,duration:1.8,ease:'sine.inOut'}},T.revisi+.75);
tl.fromTo('#cek',{{scale:0,rotation:-60}},{{scale:1,rotation:0,duration:.45,ease:'back.out(2.2)'}},T.bayar+.1);tl.to('#cek path',{{strokeDashoffset:0,duration:.3}},T.bayar+.3);
// 6 ajakan
const e=T.butuh-.3;layar('#s6',e);
[[0,-24,-250],[1,-8,-85],[2,8,85],[3,24,250]].forEach(([i,r,x],n)=>{{tl.fromTo('#f'+i,{{y:800,rotation:0,x:0}},{{y:Math.abs(x)>99?230:20,rotation:r,x:x,duration:.8,ease:'back.out(1.3)'}},e+.2+n*.05);tl.to('#f'+i,{{y:Math.abs(x)>99?204:-6,duration:1.2,ease:'sine.inOut',yoyo:true,repeat:1}},e+1.15+n*.05)}});
tl.fromTo('#logo',{{opacity:0,x:-60}},{{opacity:1,x:0,duration:.4}},e+.35);teks('#k6',T.butuh-.05);
tl.fromTo('#tombol',{{scale:0}},{{scale:1,duration:.45,ease:'back.out(2)'}},T.wa-.1);tl.to('#tombol',{{scale:.92,duration:.12,yoyo:true,repeat:1}},T.wa+.9);tl.to('#tombol',{{scale:1.05,duration:.4,yoyo:true,repeat:1,ease:'sine.inOut'}},T.wa+1.15);
tl.set({{}},{{}},25);window.__timelines=window.__timelines||{{}};window.__timelines.root=tl;
</script></body></html>'''
open('index.html','w').write(html)
