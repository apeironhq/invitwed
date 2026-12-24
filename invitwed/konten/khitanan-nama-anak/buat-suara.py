# Suara: python3 buat-suara.py piper <model.onnx>  |  python3 buat-suara.py rekaman  (membaca rekaman/<kunci>.wav)
# Merapikan potongan suara, lalu menulis cue.json (mulai dan panjang tiap kalimat, serta jeda di dalamnya).
import subprocess as sp,sys,os,json,wave
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs('suara',exist_ok=True)
AKHIR=24.5
# kunci, kalimat (sama persis dengan 2-produk.md), mulai (detik), kecepatan suara sementara (kecil = cepat), keras (dB)
NASKAH=[('ilham','Ilham.',.3,1.0,-2),
('lengkap','Ilham Nur Fauzan!',1.6,1.12,2),
('mandi','Nama lengkap keluar. Pasti belum mandi.',3.7,.95,0),
('tenang','Tenang. Kali ini buat undangan khitanannya.',6.95,.98,0),
('isi','Nama anak, jadwal, doa, dan lokasi, jadi satu halaman.',10.6,.98,0),
('kirim','Kirim datanya, admin yang buatkan.',15.35,.98,0),
('cek','Cek dulu, baru bayar.',18.35,1.05,1),
('wa','WhatsApp admin Invitwed, ketik KHITANAN.',20.7,.98,0)]
mode=sys.argv[1];cue=[]
for k,t,m,ls,db in NASKAH:
    f=f'suara/{k}.wav';r='suara/_.wav'
    if mode=='piper':
        u=t.replace('Invitwed','Infitwed').replace('WhatsApp','Wotsap').replace('KHITANAN','khitanan')
        sp.run([sys.executable,'-W','ignore','-m','piper','-m',sys.argv[2],'--length-scale',str(ls),'-f',r,'--',u],check=True)
    else: r=f'rekaman/{k}.wav'
    sp.run(['ffmpeg','-y','-v','error','-i',r,'-af',f'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,highpass=f=80,acompressor=threshold=-20dB:ratio=3,loudnorm=I=-17:TP=-3,volume={db}dB,alimiter=limit=0.9,apad=pad_dur=0.08','-ar','44100','-ac','1',f],check=True)
    w=wave.open(f);y=np.frombuffer(w.readframes(10**9),'<i2')/32768;n=441;e=np.sqrt((y[:len(y)//n*n].reshape(-1,n)**2).mean(1));e/=e.max()
    j=[];a=None
    for i,q in enumerate(list(e<.05)+[False]):   # jeda di dalam kalimat, untuk mencocokkan gerakan
        if q and a is None:a=i
        if not q and a is not None:
            if i-a>=7 and a>5 and i<len(e)-3:j.append([round(a/100,2),round(i/100,2)])
            a=None
    cue.append(dict(k=k,f=f'{k}.wav',t=m,d=round(len(y)/44100,3),jeda=j))
if os.path.exists('suara/_.wav'):os.remove('suara/_.wav')
json.dump(cue,open('cue.json','w'),indent=1)
for a,b in zip(cue,cue[1:]+[dict(t=AKHIR)]):print(a['k'],a['d'],'sisa',round(b['t']-a['t']-a['d'],2),a['jeda'])
