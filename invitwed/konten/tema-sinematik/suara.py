import numpy as np,subprocess as sp
R=44100;D=18.5;n=int(R*D);t=np.arange(n)/R;r=np.random.default_rng(3);M=np.zeros((n+R*4,2))
f=lambda m:440*2**((m-69)/12)
def taruh(s,a,v,p=0):
    i=int(a*R);s=s[:len(M)-i];M[i:i+len(s),0]+=s*v*(1-p*.5);M[i:i+len(s),1]+=s*v*(1+p*.5)
def piano(m,d=3.2):
    x=np.arange(int(R*d))/R;F=f(m);s=sum(np.sin(2*np.pi*F*h*np.sqrt(1+.0004*h*h)*x)*np.exp(-x*(1.1+.75*h))/h**1.55 for h in range(1,9));return s*np.minimum(1,x/.006)*np.minimum(1,(d-x)/.3)
def pad(ms,d):
    x=np.arange(int(R*d))/R;s=sum(np.sin(2*np.pi*f(m)*(1+k)*x+k*900)+.35*np.sin(4*np.pi*f(m)*(1+k)*x) for m in ms for k in(-.0016,0,.0017));return s*np.minimum(1,x/1.1)*np.minimum(1,(d-x)/1.2)
B=60/76
C=[([50,57,62,66],[74,69,66,69,73,69]),([47,54,62,66],[74,66,71,66,78,74]),([43,55,59,66],[74,71,67,71,78,76]),([45,57,61,64],[76,73,69,73,81,76])]
for b in range(6):
    a=b*3.158;ch,ar=C[b%4] if b<5 else C[0];taruh(pad(ch,4.3),a,.018);taruh(piano(ch[0]-0,4),a,.16)
    for j,m in enumerate(ar):
        if b==0 and j<2:continue
        taruh(piano(m),a+j*3.158/6+r.uniform(0,.012),.10+.035*(j%3==0)+.02*(b>1),r.uniform(-.7,.7))
taruh(piano(62,5),17.0,.12);taruh(piano(74,5),17.05,.1);taruh(piano(78,5),17.1,.08)
w=r.normal(size=(n,2));W=np.fft.rfft(w,axis=0);q=np.fft.rfftfreq(n,1/R)[:,None];W*=1/(1+(q/650)**2)*(q>60);w=np.fft.irfft(W,n,axis=0);w/=np.abs(w).max()
e=(.35+.65*np.clip(np.sin(2*np.pi*t/6.2-.9),0,1)**1.6)[:,None];g=np.interp(t,[0,2.6,4.2,13.8,15.2,17.5,18.5],[.34,.34,.10,.09,.28,.24,0])[:,None]
ir=r.normal(size=(int(R*2.6),2))*np.exp(-np.arange(int(R*2.6))/R*2.6)[:,None];L=len(M)+len(ir);wet=np.fft.irfft(np.fft.rfft(M,L,axis=0)*np.fft.rfft(ir,L,axis=0),L,axis=0)[:len(M)];wet*=np.abs(M).max()/np.abs(wet).max()
M=M+wet*.42;M=M[:n]/np.abs(M).max()*.72
def klik(a,v=.3):
    x=np.arange(int(R*.09))/R;s=(np.sin(2*np.pi*(1500-5000*x)*x)*.6+np.sin(2*np.pi*420*x))*np.exp(-x*75);i=int(a*R);M[i:i+len(s)]+=(s*v)[:,None]
def desir(a,d,v):
    m=int(R*d);z=r.normal(size=m);Z=np.fft.rfft(z);k=np.fft.rfftfreq(m,1/R);Z*=np.exp(-((k-900)/900)**2);z=np.fft.irfft(Z,m);z=z/np.abs(z).max()*np.sin(np.linspace(0,np.pi,m))**2;i=int(a*R);M[i:i+m]+=(z*v)[:,None]
klik(5.38);klik(12.78);desir(2.8,1.1,.16);desir(14.1,1.1,.15)
for a in(7.25,9.0,10.6):desir(a+.2,.8,.06)
for i in range(19):klik(11.79+i/26,.05)
M+=w*e*g;M*=np.interp(t,[0,.25,17.3,18.5],[0,1,1,0])[:,None]
sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(R),'-ac','2','-i','-','-af','loudnorm=I=-15.5:TP=-3:LRA=11','-ar','44100','suara.wav'],input=M.astype(np.float32).tobytes())
