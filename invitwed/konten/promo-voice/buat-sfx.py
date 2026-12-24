# Efek suara buatan sendiri, mengikuti gerakan di buat.py. Lalu mencampur suara, musik, dan efek ke video.mp4
import json,os,wave,subprocess as sp,sys
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
R=44100;N=25*R;S=np.zeros((N+3*R,2));rg=np.random.default_rng(7);C=json.load(open('cue.json'));T={c['k']:c['t'] for c in C}
X=lambda d:np.arange(int(d*R))/R
def taruh(t,y,v=1,p=0,p2=None):
    s=max(0,int(t*R));pan=np.linspace(p,p if p2 is None else p2,len(y));S[s:s+len(y),0]+=v*y*np.sqrt((1-pan)/2);S[s:s+len(y),1]+=v*y*np.sqrt((1+pan)/2)
def saring(y,f,q=1.2):  # penyaring pita yang frekuensinya bergerak
    f=np.broadcast_to(f,y.shape);g=2*np.sin(np.pi*np.minimum(f,7000)/R);lo=b=0.;o=np.empty(len(y))
    for i in range(len(y)):
        h=y[i]-lo-b/q;b+=g[i]*h;lo+=g[i]*b;o[i]=b
    return o/(np.abs(o).max()+1e-9)
def desir(d,f0,f1,pk=.5):
    x=X(d)/d;return saring(rg.normal(0,1,len(x)),f0*(f1/f0)**x)*np.where(x<pk,x/pk,(1-x)/(1-pk))**1.6
def kertas(d=.28):
    x=X(d);y=saring(rg.normal(0,1,len(x)),rg.uniform(3200,5200),.8);return y*np.sin(np.pi*np.minimum(1,x/d))**.7*(.55+.45*np.sin(2*np.pi*rg.uniform(28,45)*x))*np.exp(-5*x)
def pop(f,d=.13):
    x=X(d);return np.sin(2*np.pi*np.cumsum(f*(1+.9*np.exp(-45*x)))/R)*np.exp(-26*x)*np.minimum(1,x/.002)
def debam(f=62,d=.4,klik=.25):
    x=X(d);y=np.sin(2*np.pi*(f*x+3*(1-np.exp(-32*x))))*np.exp(-11*x);return y+klik*rg.normal(0,1,len(x))*np.exp(-110*x)
def lonceng(f,d=1.1):
    x=X(d);return sum(a*np.sin(2*np.pi*f*r*x)*np.exp(-k*x) for r,a,k in((1,1,4),(2.76,.45,7),(5.4,.2,12)))*np.minimum(1,x/.002)/1.6
def klik():
    x=X(.05);return (np.sin(2*np.pi*1900*x)+.6*rg.normal(0,1,len(x)))*np.exp(-150*x)
# 1 amplop dan kata
for i in range(6):taruh(.02+i*.3+rg.uniform(0,.08),kertas(.32),.20,rg.uniform(-.7,.7))
for i in range(3):taruh(T['siapa']-.1+i*.28,debam(70+i*8,.25,.12),.30)
# 2 pindah acara: tiap acara punya bunyi sendiri
t0=[T['nikahan']-.2,T['khitanan']-.2,T['aqiqah']-.2,T['ultah']+.1]
for i,t in enumerate(t0):taruh(t-.05,desir(.5,500+i*150,2600+i*500,.6),.34,-.6 if i%2 else .6,.4 if i%2 else -.4)
for k,f in enumerate((1047,1319)):taruh(t0[0]+.5+k*.09,lonceng(f,.9),.13)                 # nikah: lonceng
for k,f in enumerate((392,523)):taruh(t0[1]+.48+k*.1,debam(f/4,.3,.5),.34)               # khitanan: tabuhan
for k,f in enumerate((1568,1319,1047,1319)):taruh(t0[2]+.42+k*.11,lonceng(f,.5),.10,-.3+k*.2) # aqiqah: kotak musik
x=X(.5);tr=np.sign(np.sin(2*np.pi*(430+130*np.sin(np.pi*x/.5))*x))*np.sin(np.pi*x/.5)**.5
taruh(t0[3]+.45,saring(tr,900.,1.),.17)                                                  # ulang tahun: terompet kecil
for k in range(5):taruh(t0[3]+.62+k*.05,pop(rg.uniform(700,1500),.07),.13,rg.uniform(-.8,.8))
# 3 chat menjadi undangan
a=T['kirim']-.25;b=T['admin']-.1;taruh(a-.05,desir(.45,700,1800),.26)
for i in range(4):taruh(a+.6+i*.42,pop(420*2**([0,2,4,7][i]/12),.16),.36,.35)
n=desir(.55,350,5200,.96);taruh(b-.28,n,.38);taruh(b+.28,debam(48,.8,.3),.62)
for k,m in enumerate((84,88,91,96,100)):taruh(b+.32+k*.055,lonceng(440*2**((m-69)/12),.9),.10,-.6+k*.3)
# 4 kartu nama
c=T['tamu']-.25;taruh(c-.05,desir(.42,600,2000),.24,.6,-.4);taruh(c+.5,debam(85,.2,.5),.32)
for i in range(5):taruh(c+1.08+i*.48,kertas(.3),.40,0,.9 if i%2 else -.9)
taruh(c+3.32,pop(620,.2),.34);taruh(c+3.4,lonceng(1568,.7),.09)
# 5 cek, revisi, bayar
d=T['cek']-.25;taruh(d-.05,desir(.42,500,1700),.24);taruh(T['cek']+.2,debam(75,.3,.35),.42)
taruh(T['revisi']+.02,desir(.55,900,3600,.5),.30,-.8,.8);taruh(T['revisi']+.24,debam(82,.25,.3),.34)
taruh(T['bayar']+.2,debam(58,.45,.4),.55)
for k,f in enumerate((1976,2637)):taruh(T['bayar']+.36+k*.08,lonceng(f,1.0),.17)
# 6 ajakan
e=T['butuh']-.3;taruh(e-.05,desir(.5,450,2400),.30)
for i in range(4):taruh(e+.42+i*.06,kertas(.14),.26,-.7+i*.45)
taruh(T['wa'],pop(520,.18),.38);taruh(T['wa']+.92,klik(),.36);taruh(T['wa']+1.0,lonceng(1319,1.1),.13);taruh(T['wa']+1.1,lonceng(1760,1.1),.13)
S=np.tanh(S[:N]*1.15);S*=np.minimum(1,(N-np.arange(N))/(R*.2))[:,None]
w=wave.open('suara/sfx.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((S*.9*32767).astype('<i2').tobytes())
# musik berhenti sebentar sebelum undangan muncul dan sebelum "Baru bayar"
j1=(b-.25,b+.28);j2=(T['bayar']-.12,T['bayar']+.2)
inp=['-i','video-tanpa-sfx.mp4','-i','suara/musik.wav','-i','suara/sfx.wav'];f=n=''
for i,q in enumerate(C):inp+=['-i','suara/'+q['f']];f+=f"[{i+3}]adelay={int(q['t']*1000)}:all=1[a{i}];";n+=f'[a{i}]'
jd='+'.join(f'between(t,{p:.2f},{q:.2f})' for p,q in(j1,j2))
f+=f"{n}amix=inputs={len(C)}:normalize=0:duration=longest,apad=whole_dur=25,asplit=3[v][k][k2];[1]volume='if({jd},0.03,0.42)':eval=frame[m];[m][k]sidechaincompress=threshold=0.02:ratio=5:attack=30:release=350[d];[2]volume=0.8[s];[s][k2]sidechaincompress=threshold=0.05:ratio=2:attack=10:release=150[s2];[v]aformat=channel_layouts=stereo[v2];[d][v2][s2]amix=inputs=3:normalize=0,loudnorm=I=-15:TP=-1.5,atrim=0:25[o]"
sp.run(['ffmpeg','-y','-v','error',*inp,'-filter_complex',f,'-map','0:v','-map','[o]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','44100','-movflags','+faststart','video.mp4'],check=True)
# cek: suara tetap lebih keras daripada efek saat berbicara
for q in C:
    v=np.frombuffer(wave.open('suara/'+q['f']).readframes(10**9),'<i2')/32768;s=int(q['t']*R);g=S[s:s+len(v)].mean(1)*.72
    print(q['k'],'suara lebih keras',round(20*np.log10(np.sqrt((v**2).mean())/np.sqrt((g**2).mean())),1),'dB')
