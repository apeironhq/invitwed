# Efek suara buatan sendiri mengikuti gerakan di buat.py, lalu mencampur suara, musik, dan efek ke video.mp4
import json,os,wave,subprocess as sp
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
C=json.load(open('cue.json'));T={c['k']:c['t'] for c in C};DUR=24.5
R=44100;N=int(DUR*R);S=np.zeros((N+3*R,2));rg=np.random.default_rng(11);X=lambda d:np.arange(int(d*R))/R
def taruh(t,y,v=1,p=0,p2=None):
    s=max(0,int(t*R));pan=np.linspace(p,p if p2 is None else p2,len(y));S[s:s+len(y),0]+=v*y*np.sqrt((1-pan)/2);S[s:s+len(y),1]+=v*y*np.sqrt((1+pan)/2)
def saring(y,f,q=1.2):
    f=np.broadcast_to(f,y.shape);g=2*np.sin(np.pi*np.minimum(f,7000)/R);lo=b=0.;o=np.empty(len(y))
    for i in range(len(y)):
        h=y[i]-lo-b/q;b+=g[i]*h;lo+=g[i]*b;o[i]=b
    return o/(np.abs(o).max()+1e-9)
def desir(d,f0,f1,pk=.5):
    x=X(d)/d;return saring(rg.normal(0,1,len(x)),f0*(f1/f0)**x)*np.where(x<pk,x/pk,(1-x)/(1-pk))**1.6
def derit(d,f0,f1,kasar=26):            # engsel pintu: gesekan putus-putus melalui dua resonansi
    x=X(d);n=x/d;f=f0*(f1/f0)**n*(1+.05*np.sin(2*np.pi*5*x));ph=np.cumsum(f)/R
    y=np.clip(((ph%1)*2-1)*3,-1,1)*(.45+.55*np.abs(np.sin(np.pi*kasar*x*(1+.5*n))));return (saring(y,900+500*n,3)+.6*saring(y,2300-600*n,4))/1.6*np.sin(np.pi*n)**.6
def debam(f=62,d=.4,klik=.25):
    x=X(d);return np.sin(2*np.pi*(f*x+3*(1-np.exp(-32*x))))*np.exp(-11*x)+klik*rg.normal(0,1,len(x))*np.exp(-110*x)
def kayu(f=320,d=.16):
    x=X(d);return (np.sin(2*np.pi*f*x)+.6*np.sin(2*np.pi*f*2.42*x)*np.exp(-30*x))*np.exp(-34*x)+.35*rg.normal(0,1,len(x))*np.exp(-160*x)
def pop(f,d=.13):
    x=X(d);return np.sin(2*np.pi*np.cumsum(f*(1+.9*np.exp(-45*x)))/R)*np.exp(-26*x)*np.minimum(1,x/.002)
def pegas(d=.62):                        # bunyi lucu: penggaris dipentalkan di meja
    x=X(d);f=95+150*(x/d)**1.4;y=np.sin(2*np.pi*np.cumsum(f)/R);return np.tanh(3.2*y)*(.5+.5*np.sin(2*np.pi*np.cumsum(18+26*x/d)/R))*np.exp(-4.2*x)*np.minimum(1,x/.004)
def kain(d=.22):
    x=X(d);return saring(rg.normal(0,1,len(x)),1100,.7)*np.exp(-16*x)*np.minimum(1,x/.004)
def kertas(d=.28):
    x=X(d);return saring(rg.normal(0,1,len(x)),4200,.8)*np.sin(np.pi*x/d)**.7*(.55+.45*np.sin(2*np.pi*37*x))
def lonceng(f,d=1.1):
    x=X(d);return sum(a*np.sin(2*np.pi*f*r*x)*np.exp(-k*x) for r,a,k in((1,1,4),(2.76,.45,7),(5.4,.2,12)))*np.minimum(1,x/.002)/1.6
def ketik(f):
    x=X(.05);return (np.sin(2*np.pi*f*x)+.7*rg.normal(0,1,len(x)))*np.exp(-140*x)
# 1 pintu berderit, mata muncul, mata berkedip
taruh(0,derit(.6,240,390),.30,-.1,.25);taruh(.42,pop(520),.26,-.35);taruh(1.08,pop(1150,.06),.14,-.35)
# 2 tiga kata jatuh, makin berat
b=T['lengkap']
for d,f,v in((.05,88,.42),(.64,74,.50),(.91,56,.74)):taruh(b+d,debam(f,.45,.4),v)
taruh(b+.76,pop(700,.09),.2,.4);taruh(b+1.62,pop(1250,.05),.16,.4);taruh(b+1.44,pop(1100,.05),.16,.4)
# 3 handuk dilempar ke pintu
m=T['mandi'];taruh(m+1.98,desir(.3,700,2600,.7),.22,-.2,.4);taruh(m+2.32,kain(),.42,.3);taruh(m+2.36,debam(105,.18,.2),.22,.3);taruh(m+2.58,pegas(),.30,.15)
# 4 pintu terbuka, undangan muncul
n=T['tenang'];taruh(n-.02,derit(.42,300,560,34),.20,0,.5);taruh(n+.05,desir(.55,400,3800,.6),.26,-.3,.5)
for i,f in enumerate((784,988,1175,1568)):taruh(n+.42+i*.075,lonceng(f,1.0),.10,-.4+i*.25)
taruh(n+.95,kayu(520,.1),.18,-.5)
# 5 empat papan, tiap papan bernada kayu berbeda, lalu tertutup beruntun
s=T['isi'];taruh(s-.04,desir(.35,500,1700),.2)
for i,(d,f) in enumerate(((0,262),(.88,330),(1.45,392),(2.1,523))):taruh(s+d+.12,kayu(f,.22),.42,.7 if i%2 else -.7);taruh(s+d-.02,desir(.2,900,2200),.12,.8 if i%2 else -.8)
for q in range(4):taruh(s+3.1+q*.07,kayu(620-q*70,.09),.26,-.6 if q%2 else .6)
taruh(s+3.42,debam(70,.35,.25),.40)
# 6 kertas diselipkan, pintu admin diketuk dari dalam lalu terbuka
k=T['kirim'];taruh(k,kertas(.26),.30,.2,0);taruh(k+.72,kertas(.2),.24);taruh(k+.96,desir(.32,2600,900,.4),.30)
taruh(k+1.25,kayu(210),.40,-.1);taruh(k+1.37,kayu(200),.34,-.1);taruh(k+1.52,derit(.36,420,270,30),.13,0,-.6);taruh(k+1.58,desir(.5,500,2800,.5),.22,.3,-.5)
for i,f in enumerate((1047,1319)):taruh(k+1.98+i*.08,lonceng(f,.8),.10,.1)
# 7 mata melirik, papan "baru bayar" jatuh
c=T['cek'];taruh(c+.04,kayu(240,.2),.36,-.3);taruh(c+.12,pop(620,.1),.2,.4)
taruh(c+.34,pop(900,.05),.14,-.1);taruh(c+.57,pop(1050,.05),.14,.5);taruh(c+.80,desir(.3,1800,500,.6),.26)
taruh(c+1.05,debam(60,.45,.45),.66);taruh(c+1.42,debam(92,.2,.3),.34)
for i,f in enumerate((1976,2637)):taruh(c+1.84+i*.08,lonceng(f,1.0),.13,.2)
# 8 pintu sekali lagi, kata KHITANAN diketik, terkirim
w=T['wa'];taruh(w-.02,derit(.4,260,430),.14,0,.5);taruh(w,desir(.45,450,2400),.22,-.3,.4);taruh(w+1.47,kayu(440,.12),.24)
for i in range(8):taruh(w+1.72+i*.06,ketik(1500+rg.uniform(-250,250)),.20,-.2+i*.05)
taruh(w+2.41,pop(480,.12),.30,.4);taruh(w+2.5,desir(.32,900,4600,.4),.24,.3,.9);taruh(w+2.62,lonceng(1568,1.0),.12,.3)
S=np.tanh(S[:N]*1.15);S*=np.minimum(1,(N-np.arange(N))/(R*.15))[:,None]
o=wave.open('suara/sfx.wav','wb');o.setnchannels(2);o.setsampwidth(2);o.setframerate(R);o.writeframes((S*.9*32767).astype('<i2').tobytes())
# musik benar-benar diam saat nama lengkap dipanggil (naskah kalimat 2) dan sebentar sebelum "baru bayar"
j='+'.join(f'between(t,{p:.2f},{q:.2f})' for p,q in((b-.08,m-.05),(c+.8,c+1.05)))
inp=['-i','video-tanpa-sfx.mp4','-i','suara/musik.wav','-i','suara/sfx.wav'];f=v=''
for i,q in enumerate(C):inp+=['-i','suara/'+q['f']];f+=f"[{i+3}]adelay={int(q['t']*1000)}:all=1[a{i}];";v+=f'[a{i}]'
f+=f"{v}amix=inputs={len(C)}:normalize=0:duration=longest,apad=whole_dur={DUR},asplit=3[v][k][k2];[1]volume='if({j},0,0.42)':eval=frame[m];[m][k]sidechaincompress=threshold=0.02:ratio=5:attack=30:release=350[d];[2]volume=0.8[s];[s][k2]sidechaincompress=threshold=0.05:ratio=2:attack=10:release=150[s2];[v]aformat=channel_layouts=stereo[v2];[d][v2][s2]amix=inputs=3:normalize=0,loudnorm=I=-15:TP=-1.5,atrim=0:{DUR}[o]"
sp.run(['ffmpeg','-y','-v','error',*inp,'-filter_complex',f,'-map','0:v','-map','[o]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','44100','-movflags','+faststart','video.mp4'],check=True)
rms=lambda y:20*np.log10(np.sqrt((y**2).mean())+1e-9)
baca=lambda n:np.frombuffer(wave.open(n).readframes(10**9),'<i2')/32768
M=baca('suara/musik.wav').reshape(-1,2).mean(1)
for q in C:
    y=baca('suara/'+q['f']);a=int(q['t']*R);g=S[a:a+len(y)].mean(1)*.72;mm=M[a:a+len(y)]*.42
    print(f"{q['k']:8} suara lebih keras dari efek {rms(y)-rms(g):5.1f} dB, dari musik sebelum diredam {rms(y)-rms(mm):5.1f} dB")
