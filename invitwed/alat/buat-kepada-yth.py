import sys,os;sys.path.insert(0,os.path.dirname(__file__))
from amplop import *
K=os.path.join(os.path.dirname(__file__),'../konten/')
N=[('burgundy','kabar',['Teman yang','bilang “kabarin','ya kalau nikah”'],1),('muda','tanya',['Tante yang','selalu tanya','“kapan nyusul?”'],2),('gading','makan',['Sepupu yang','datangnya pas','jam makan'],2),('burgundy','rumah',['Mantan','Tetangga','sebelah rumah'],1)]
# carousel
o=''
for i,(w,j,t,_) in enumerate(N):
    p=w=='burgundy'
    isi=''.join(f'<span class="{"coret" if i==3 and n==0 else ""}">{x}</span>' for n,x in enumerate(t))
    o+=f'<section class="slide"><div class="surat a-{w}">{perangko(j)}{cap()}<div class="kepada" style="top:570px">Kepada Yth.</div><div class="nama" style="top:650px">{isi}</div><div class="dari">{logo(p)}</div>{"<div class=ket>Geser, masih ada lagi</div>" if i==0 else ""}</div></section>'
o+=f'<section class="slide" style="background:#FCEDEF"><div class="buka a-burgundy"><div class="tutup" style="top:260px;height:441px"></div><div style="left:0;width:100%;top:700px;height:170px;background:var(--gelap2)"></div><img class="hp" src="{A}undangan-digital-invitwed-cinematic.webp" style="width:760px;top:104px"><div class="saku" style="height:650px"><h2 style="left:96px;top:186px;font-size:80px;width:888px">Tiap tamu dapat<br>undangan dengan<br>namanya sendiri</h2>{logo(1,"left:96px;bottom:96px;height:40px")}<p style="right:96px;bottom:84px;font-size:40px;font-weight:500">WhatsApp, ketik NIKAH</p></div></div></section>'
open(K+'kepada-yth/konten.html','w').write(hal(o,'.coret{position:relative;width:max-content}.coret:after{content:"";position:absolute;left:-10px;right:-10px;top:56%;height:14px;background:#F16464}'))
# gambar per acara
o=''
for w,bg,j,f,t,k in [('gading','#4B132B','khitanan','khitanan','Geng main sepeda tiap sore','KHITANAN'),('muda','#FAF8F7','aqiqah','aqiqah','Nenek yang paling semangat usul nama','AQIQAH'),('koral','#FCEDEF','ultah','ulang-tahun','Teman sekelas yang paling suka kue','ULTAH')]:
    o+=f'<section class="slide" style="background:{bg}"><div class="buka a-{w}"><div class="tutup" style="top:260px;height:441px"></div><div style="left:0;width:100%;top:700px;height:170px;background:var(--gelap2)"></div><img class="hp" src="{A}undangan-digital-invitwed-{f}.webp" style="width:600px;top:72px"><div class="saku" style="height:650px"><p style="left:96px;top:176px;font-size:44px;font-weight:500">Kepada Yth.</p><h2 style="left:96px;top:240px;font-size:92px;width:888px">{t}</h2>{logo(0,"left:96px;bottom:96px;height:40px")}<p style="right:96px;bottom:84px;font-size:40px;font-weight:500">WhatsApp, ketik {k}</p></div></div></section>'
open(K+'kepada-yth-acara/konten.html','w').write(hal(o))
# video: ketukan 0,6 detik, amplop baru tiap 2,4 detik
css='''.surat{animation:naik .42s cubic-bezier(.2,.8,.2,1) both}
@keyframes naik{from{transform:translateY(1920px)}to{transform:none}}
.surat .perangko{top:270px;animation:tempel .22s cubic-bezier(.3,0,.2,1) both}
@keyframes tempel{from{transform:scale(1.7);opacity:0}to{transform:none;opacity:1}}
.surat .cap{top:380px;animation:tempel .18s both}
.pukul{animation:muncul .16s both}@keyframes muncul{from{opacity:0;transform:translateY(24px)}to{opacity:1;transform:none}}
.coret{position:relative;width:max-content}.coret:after{content:"";position:absolute;left:-10px;right:-10px;top:56%;height:14px;background:#F16464;transform-origin:left;animation:coret .25s both}
@keyframes coret{from{transform:scaleX(0)}to{transform:none}}
.dari{bottom:420px!important}.nama{font-size:120px}
#akhir{animation:naik .42s cubic-bezier(.2,.8,.2,1) 9.6s both;background:#FCEDEF}
.t1{background:#5E1D38;clip-path:polygon(0 0,50% 100%,100% 0);transform-origin:top;animation:lipat .25s ease-in 10.2s both}@keyframes lipat{from{transform:scaleY(1)}to{transform:scaleY(0)}}
.t2{transform-origin:bottom;animation:lipat2 .25s ease-out 10.45s both}@keyframes lipat2{from{transform:scaleY(0)}to{transform:scaleY(1)}}
.hpv{left:50%;margin-left:-380px;width:760px;top:352px;animation:keluar 1.1s cubic-bezier(.2,.8,.2,1) 10.6s both}@keyframes keluar{from{transform:translateY(900px)}to{transform:none}}'''
o='<section class="slide" data-durasi="14.4" style="background:#4B132B">'
for i,(w,j,t,n) in enumerate(N):
    d=i*2.4;p=w=='burgundy'
    # surat pertama sudah lengkap sejak frame pertama
    dl=lambda x:f'animation-delay:{d+x if i else -5:.2f}s'
    if i==3: css+=f'.coret:after{{animation-delay:{d+.9:.2f}s!important}}'
    m=1.2 if i==3 else .9
    isi=''.join(f'<span class="{"coret" if i==3 and q==0 else "pukul" if q>=n else ""}" style="{dl(m) if q>=n else ""}">{x}</span>' for q,x in enumerate(t))
    o+=f'<div class="surat a-{w}" style="{dl(0)}">{perangko(j,dl(.3))}{cap(st=dl(.6) if i else "animation-delay:.6s")}<div class="kepada" style="top:740px">Kepada Yth.</div><div class="nama" style="top:824px">{isi}</div><div class="dari">{logo(p)}</div></div>'
o+=f'<div class="buka a-burgundy" id="akhir"><div class="tutup t2" style="top:500px;height:461px"></div><div style="left:0;width:100%;top:960px;height:170px;background:var(--gelap2)"></div><img class="hpv" src="{A}undangan-digital-invitwed-cinematic.webp"><div class="saku" style="height:960px"><h2 class="pukul" style="left:96px;top:210px;font-size:100px;width:900px;animation-delay:10.8s">Tiap tamu dapat<br>undangan dengan<br>namanya sendiri</h2><p class="pukul" style="left:96px;top:580px;font-size:52px;font-weight:500;animation-delay:12s">WhatsApp admin, ketik NIKAH</p></div><div class="t1" style="left:0;width:100%;top:960px;height:460px"></div><div style="left:96px;top:190px">{logo(0,"height:44px")}</div></div></section>'
open(K+'kepada-yth-video/konten.html','w').write(hal(o,css,'video'))
