# Salinan alat/buat-musik.py dengan akor, melodi, dan petikan baru untuk video ini.
# python3 buat-musik.py <folder> : musik asli sederhana, 100 bpm, 14,4 detik. Dibuat dari nol, tanpa sampel.
import sys,wave,array,math,random
R=44100;B=.6;N=int(14.4*R);L=[0.0]*N;Rr=[0.0]*N;random.seed(4)
f=lambda m:440*2**((m-69)/12)
def nada(t,m,v,d,pan=0,lembut=False):
    s=int(t*R);w=2*math.pi*f(m)/R
    for i in range(min(int(d*R),N-s)):
        x=i/R
        if lembut: a=v*min(1,x/.5)*min(1,(d-x)/.5);y=math.sin(w*i)+.4*math.sin(w*1.003*i)+.15*math.sin(2*w*i)
        else: a=v*min(1,x/.004)*math.exp(-3.2*x);y=math.sin(w*i)+.45*math.sin(2*w*i)*math.exp(-4*x)+.18*math.sin(3*w*i)*math.exp(-7*x)
        L[s+i]+=a*y*(1-pan);Rr[s+i]+=a*y*(1+pan)
ak=[[41,60,65,69],[38,62,65,69],[46,62,65,70],[48,60,64,67],[46,58,65,70],[41,60,65,69]]
mel=[[(0,72),(1.5,74),(2,77),(3,76)],[(0,77),(1,74),(2.5,72),(3,74)],[(0,70),(1,74),(2,79),(3.5,77)],[(0,76),(1.5,72),(2,74),(3,76)],[(0,77),(1,74),(2,70),(3,72)]]
for b,c in enumerate(ak):
    t=b*4*B
    for m in c: nada(t,m,.045,4*B,0,True)
    nada(t,c[0],.22,2.2);
    if b<5:
        nada(t+2*B,c[0]+7,.13,1.1)
        for k,j in enumerate([1,3,2,3,1,2,3,2]): nada(t+k*B/2,c[j],.07,1.1,.35 if k%2 else -.35)
        for q,m in mel[b]: nada(t+q*B,m,.17,1.8)
    else:
        for k,m in enumerate([72,77,81]): nada(t+k*B/2,m,.14,2.2,(k-1)*.3)
if True:
    for q in range(4,20): # ketukan halus mulai layar kedua
        s=int(q*B*R)
        for i in range(int(.16*R)):
            x=i/R;y=.26*math.sin(2*math.pi*(48*x+3.2*(1-math.exp(-28*x))))*math.exp(-20*x);L[s+i]+=y;Rr[s+i]+=y
        s+=int(B/2*R)
        for i in range(int(.05*R)):
            y=.022*random.uniform(-1,1)*math.exp(-80*i/R);L[s+i]+=y;Rr[s+i]+=y
p=max(max(map(abs,L)),max(map(abs,Rr)));o=array.array('h')
for i in range(N):
    g=.8/p*min(1,(N-i)/(R*.9));o.append(int(L[i]*g*32767));o.append(int(Rr[i]*g*32767))
w=wave.open(sys.argv[1]+'/musik.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes(o.tobytes());w.close()
