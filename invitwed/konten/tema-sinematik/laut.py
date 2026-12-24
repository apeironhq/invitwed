"""Laut saat matahari terbenam, dihitung sendiri (tanpa video orang). Berulang mulus tiap 8 detik."""
import numpy as np,sys
from PIL import Image,ImageFilter
from multiprocessing import Pool
W,H,N,T=810,1440,240,8.0;hz=int(H*.575)
r=np.random.default_rng(7)
Y,X=np.mgrid[0:H,0:W].astype(np.float32);u=(X-W/2)/W;sx,sy=.0,hz-26
# langit
def langit(u,e):  # e = tinggi di atas cakrawala 0..1
    e=np.clip(e,0,1)[...,None];a=np.array([[255,150,58],[240,96,26],[176,58,20],[92,32,20],[40,17,18]],np.float32);p=np.array([0,.14,.38,.68,1.])
    return np.stack([np.interp(e[...,0],p,a[:,c]) for c in range(3)],-1).astype(np.float32)
def awan():
    im=np.zeros((H,W),np.float32)
    for k,(a,b) in enumerate([(5,26),(9,60),(17,130),(30,260)]):
        n=Image.fromarray((r.random((b,a))*255).astype('uint8')).resize((W,H),Image.BICUBIC);im+=np.asarray(n,np.float32)/255/(1.7**k)
    im=(im-im.min())/(im.max()-im.min());return np.clip((im-.52)*3.2,0,1)
A=awan();e=(hz-Y)/hz;S=langit(u,e);d2=np.hypot(X-W/2-sx*W,(Y-sy)*1.0)
S+= (np.exp(-d2/60)*120+np.exp(-d2/230)*70)[...,None]*np.array([1,.72,.36],np.float32)
S=S*(1-.42*A*np.clip(e*3,0,1))[...,None]+(A*np.exp(-d2/330)*46)[...,None]*np.array([1,.5,.25],np.float32)
disk=np.clip((46-d2)/2.2,0,1)[...,None];S=S*(1-disk)+disk*np.array([255,226,150],np.float32)
# gelombang
G=[];
for i in range(46):
    L=.35*1.115**i;k=2*np.pi/L;th=r.normal(0,.55)+np.pi/2;w=max(1,round(np.sqrt(9.8*k)*.62*T/2/np.pi))*2*np.pi/T;G.append((k*np.cos(th),k*np.sin(th),w,r.uniform(0,6.28),.0125*L**.95/ (1+L/14),L))
yy=(Y[hz:]-hz+1.2)/H;D=1.55/yy*.62;PX=u[hz:]*D*1.25;foot=D*D/1100+D*.0012
def frame(n):
    t=n/N*T;nx=np.zeros_like(D);ny=np.zeros_like(D)
    for kx,ky,w,p,a,L in G:
        c=np.cos(kx*PX+ky*D-w*t+p)*a*np.exp(-(foot/L*2.2)**2);nx+=c*kx;ny+=c*ky
    # arah pantul
    g=yy*1.6;ry=np.clip(g+2*np.clip(-ny*.55,-.2,.9)*.55,0.004,1);rx=u[hz:]+nx*.42
    F=.05+.95*(1-np.clip(g*1.05-ny*.35,0,1))**3.2
    R=langit(rx,ry*1.15);sea=R*np.clip(F,0,1)[...,None]*.80+np.array([15,9,13],np.float32)
    gl=np.exp(-(rx/(.052+.10*yy*1.6))**2)*np.exp(-((ry-.05)/.23)**2);sea+=(gl*(.35+.65*F)*225)[...,None]*np.array([1,.63,.27],np.float32)
    I=S.copy();h=np.clip((Y[hz:]-hz)/5,0,1)[...,None];I[hz:]=sea*h+S[hz-1:hz]*(1-h)*.8
    I*=(1-.33*np.clip(np.hypot(u*1.5,(Y/H-.5)*1.25)-.32,0,1))[...,None]
    I=255*(1-np.exp(-np.clip(I,0,None)/255*1.55))/(1-np.exp(-1.55))
    im=Image.fromarray(np.clip(I,0,255).astype('uint8'));b=np.asarray(im.filter(ImageFilter.GaussianBlur(16)),np.float32)
    J=np.asarray(im,np.float32);J=255-(255-J)*(255-b*.22)/255+np.random.default_rng(n).normal(0,2.6,(H,W,1))
    Image.fromarray(np.clip(J,0,255).astype('uint8')).save(f'laut/{n:03d}.jpg',quality=90)
if __name__=='__main__':
    L=[int(x) for x in sys.argv[1:]] or range(N)
    with Pool() as p:p.map(frame,L,4)
