# Musik asli, tanpa sampel: 100 bpm. Bagian 1 mengendap-endap, bagian 2 ceria dengan tabuhan rebana. Ketukan 0 bagian 2 = kalimat "Tenang".
import json,os,wave
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
T={c['k']:c['t'] for c in json.load(open('cue.json'))};DUR=24.5
R=44100;N=int(DUR*R);L=np.zeros((N+R*3,2));rg=np.random.default_rng(5);B=.6
def tambah(t,y,p=0,v=1):
    s=int(t*R)
    if s<0 or s>=N:return
    L[s:s+len(y),0]+=v*y*(1-p);L[s:s+len(y),1]+=v*y*(1+p)
X=lambda d:np.arange(int(d*R))/R
F=lambda m:440*2**((m-69)/12)
def petik(m,d=.35,k=11):      # senar dipetik pendek
    x=X(d);w=2*np.pi*F(m)*x;return np.minimum(1,x/.003)*np.exp(-k*x)*(np.sin(w)+.45*np.sin(2*w)*np.exp(-8*x)+.22*np.sin(3*w)*np.exp(-14*x))
def marimba(m,d=.6):
    x=X(d);w=2*np.pi*F(m)*x;return np.minimum(1,x/.002)*(np.sin(w)*np.exp(-7*x)+.35*np.sin(3.93*w)*np.exp(-22*x)+.1*np.sin(9.5*w)*np.exp(-50*x))
def bas(m,d=.42):
    x=X(d);w=2*np.pi*F(m)*x;return np.minimum(1,x/.006)*np.minimum(1,(d-x)/.06)*(np.sin(w)+.35*np.sin(2*w)+.1*np.sin(3*w))
def dung():x=X(.35);return np.sin(2*np.pi*(88*x+1.6*(1-np.exp(-40*x))))*np.exp(-12*x)+.12*rg.normal(0,1,len(x))*np.exp(-90*x)
def tak():x=X(.12);return .5*np.sin(2*np.pi*410*x)*np.exp(-45*x)+.5*np.diff(rg.normal(0,1,len(x)+1))*np.exp(-55*x)
def cring():x=X(.09);return np.diff(rg.normal(0,1,len(x)+1),n=1)*np.exp(-45*x)
# 1 mengendap-endap: hanya pada "Ilham." dan sesudah nama lengkap
for i,m in enumerate((57,60,59,56)):tambah(.02+i*.36,petik(m),-.2,.34);tambah(.02+i*.36,bas(m-12,.2),0,.2)
z=T['mandi']
for i,m in enumerate((57,None,60,59,None,57,56,None,52)):
    if m:tambah(z+.05+i*.3,petik(m),.25*(-1)**i,.32);tambah(z+.05+i*.3,bas(m-12,.18),0,.18)
# 2 ceria
t0=T['tenang'];AK=[(48,64,67,72),(53,65,69,72),(55,62,67,71),(48,64,67,72)]
LAGU=[(0,76),(.5,79),(1,81),(1.5,79),(2,76),(3,72),(3.5,74), (4,77),(4.5,76),(5,77),(6,81),(7,79), (8,74),(8.5,76),(9,79),(10,83),(11,81),(11.5,79), (12,76),(12.5,79),(13,84),(14,79),(15,76)]
jml=int((DUR-t0)/B)+1;akhir=int((DUR-.75-t0)/B)
for b in range(akhir):
    t=t0+b*B;c=AK[(b//4)%4];q=b%4;isi=b>=2
    tambah(t,bas(c[0] if q%2==0 else c[0]-5),0,.26)
    if isi:
        for m in c[1:]:tambah(t+B/2,petik(m,.25,14),.3,.09)
        tambah(t,dung(),-.1,.42 if q%2==0 else .16);tambah(t+B/2,tak(),.2,.12);tambah(t+B*.75,tak(),.25,.08 if q%2 else .15)
        for k in(0,.5):tambah(t+k*B,cring(),.35,.035 if k else .06)
        if q==3:tambah(t+B*.75,dung(),-.1,.2)
for a in(0,16):
    for d,m in LAGU:
        if a+d<akhir:tambah(t0+(a+d)*B,marimba(m),-.25,.17)
for i,m in enumerate((48,60,64,67,72,84)):tambah(t0+akhir*B+i*.02,marimba(m,1.2),(-.3+i*.12),.22)
L=L[:N];L*=np.minimum(1,(N-np.arange(N))/(R*.25))[:,None];L=np.tanh(L*1.2);L*=.8/np.abs(L).max()
w=wave.open('suara/musik.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((L*32767).astype('<i2').tobytes())
print('ketukan akhir',round(t0+akhir*B,2),'| ganti adegan jatuh di ketukan ke',{k:round((v-t0)/B,2) for k,v in T.items() if v>=t0})
