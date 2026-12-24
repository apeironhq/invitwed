# Suara: python3 buat-suara.py <espeak|piper> ; merapikan potongan suara, membuat cue.json dan musik.wav
import subprocess as sp,sys,os,json,wave
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs('suara',exist_ok=True)
NASKAH=[('siapa','Siapa yang lagi butuh undangan?',.25),('nikahan','Nikahan?',3.05),('khitanan','Khitanan?',4.1),('aqiqah','Akikah?',5.15),('ultah','Atau ulang tahun?',6.2),('kirim','Di Invitwed, kamu tinggal kirim datanya.',8.0),('admin','Admin yang buatkan.',10.9),('tamu','Tiap tamu dapat undangan dengan namanya sendiri.',13.0),('cek','Cek dulu.',16.75),('revisi','Revisi sepuasnya.',17.85),('bayar','Baru bayar.',19.55),('butuh','Lagi butuh undangan?',20.95),('wa','WhatsApp admin Invitwed sekarang.',22.6)]
mode=sys.argv[1];cue=[]
for i,(k,t,m) in enumerate(NASKAH if mode!='musik' else []):
    f=f'suara/{k}.wav';r='suara/_.wav'
    u=t.replace('Invitwed','Invitwed' if mode=='rekaman' else 'Infitwed').replace('WhatsApp','Wotsap')
    if mode=='espeak': sp.run(['espeak-ng','-v','mb-id1','-s','155','-p','45','-w',r,u],check=True)
    elif mode=='piper': sp.run([sys.executable,'-m','piper','-m',sys.argv[2],'--length-scale',sys.argv[3] if len(sys.argv)>3 else '1.0','-f',r,'--',u],check=True)
    else: r=f'rekaman/{k}.wav'
    sp.run(['ffmpeg','-y','-v','error','-i',r,'-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,highpass=f=80,acompressor=threshold=-20dB:ratio=3,loudnorm=I=-16:TP=-2,apad=pad_dur=0.08','-ar','44100','-ac','1',f],check=True)
    d=wave.open(f).getnframes()/44100;cue.append(dict(k=k,f=f'{k}.wav',t=m,d=round(d,3)))
if os.path.exists('suara/_.wav'):os.remove('suara/_.wav')
if mode=='musik': cue=json.load(open('cue.json'))
json.dump(cue,open('cue.json','w'),indent=1)
for a,b in zip(cue,cue[1:]+[dict(t=25,k='akhir')]):print(a['k'],a['d'],'sisa',round(b['t']-a['t']-a['d'],2))
# musik asli 120 bpm, tanpa sampel
R=44100;N=25*R;L=np.zeros((N+R*3,2));rng=np.random.default_rng(3);B=.5
def tambah(t,y,p=0):
    s=int(t*R);L[s:s+len(y),0]+=y*(1-p);L[s:s+len(y),1]+=y*(1+p)
def petik(m,v,d=.7):
    x=np.arange(int(d*R))/R;w=2*np.pi*440*2**((m-69)/12)*x
    return v*np.minimum(1,x/.004)*np.exp(-6*x)*(np.sin(w)+.5*np.sin(2*w)*np.exp(-5*x)+.2*np.sin(4*w)*np.exp(-12*x))
def bas(m,v,d=.4):
    x=np.arange(int(d*R))/R;w=2*np.pi*440*2**((m-69)/12)*x
    return v*np.minimum(1,x/.006)*np.minimum(1,(d-x)/.05)*(np.sin(w)+.3*np.sin(2*w))
x=np.arange(int(.25*R))/R;kick=.55*np.sin(2*np.pi*(46*x+4*(1-np.exp(-30*x))))*np.exp(-13*x)
x=np.arange(int(.16*R))/R;clap=.13*np.diff(rng.normal(0,1,len(x)+1))*np.exp(-28*x)
x=np.arange(int(.04*R))/R;hat=.035*np.diff(rng.normal(0,1,len(x)+1))*np.exp(-90*x)
AK=[[48,64,67,71],[45,60,64,67],[41,60,65,69],[43,59,62,67]]
for b in range(12):
    c=AK[b%4];t=b*4*B
    for q in range(8):
        if q in(0,3,4,6):tambah(t+q*B/2,bas(c[0]-(0 if q!=6 else -7),.2))
        tambah(t+q*B/2,petik(c[1+[0,2,1,2,0,1,2,1][q]]+12,.09),.4 if q%2 else -.4)
        if b>0 or q>3:tambah(t+q*B/2+B/4,hat,.2)
    for m in c[1:]:tambah(t+B/2,petik(m,.05,.5));tambah(t+2.5*B,petik(m,.05,.5))
    if b>0:
        for q in range(4):
            tambah(t+q*B,kick)
            if q%2:tambah(t+q*B,clap)
for m in(60,64,67,72):tambah(24,petik(m,.12,1.0))
L=L[:N];L*=np.minimum(1,(N-np.arange(N))/(R*.5))[:,None];L*=.8/np.abs(L).max()
w=wave.open('suara/musik.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((L*32767).astype('<i2').tobytes())
