# a small tune made from scratch: soft keys, a round bass, light clicks, and a pop on each touch
import numpy as np,json,wave
B=json.load(open('vid/beats.json'));SR=48000;D=B['len'];n=int(D*SR);L=np.zeros(n+SR*3);Rr=np.zeros(n+SR*3);rng=np.random.default_rng(3)
f=lambda m:440*2**((m-69)/12)
def add(x,t,pan=0,g=1):
    i=int(t*SR)
    if i<0 or i>=n:return
    x=x[:len(L)-i];L[i:i+len(x)]+=x*g*np.cos((pan+1)*np.pi/4);Rr[i:i+len(x)]+=x*g*np.sin((pan+1)*np.pi/4)
def key(m,d=1.1):
    t=np.arange(int(d*SR))/SR;w=f(m);return (np.sin(2*np.pi*w*t+1.6*np.exp(-t*9)*np.sin(2*np.pi*w*2*t))*np.exp(-t*4.2)+.25*np.sin(2*np.pi*w*3*t)*np.exp(-t*11))*np.minimum(1,t/.004)
def bass(m,d=.5):
    t=np.arange(int(d*SR))/SR;return np.tanh(1.5*np.sin(2*np.pi*f(m)*t))*np.exp(-t*4)*np.minimum(1,t/.008)
def kick():
    t=np.arange(int(.22*SR))/SR;return np.sin(2*np.pi*(48*t+26*(1-np.exp(-t*34))/34*2.6))*np.exp(-t*15)
def hat(d=.05):
    x=rng.normal(size=int(d*SR));x=np.diff(x,prepend=0);return x*np.exp(-np.arange(len(x))/SR*70)
def clap():
    x=rng.normal(size=int(.14*SR));x=np.convolve(x,np.ones(5)/5,'same');x-=np.convolve(x,np.ones(60)/60,'same');return x*np.exp(-np.arange(len(x))/SR*30)
def pop():
    t=np.arange(int(.09*SR))/SR;return np.sin(2*np.pi*(520*t+1900*t*t))*np.exp(-t*46)
bpm=104;b=60/bpm;CH=[(48,[64,67,71,74]),(45,[64,67,69,72]),(41,[65,69,72,76]),(43,[62,67,71,74])];PAT=[0,2,3,1,2,3,0,2];MEL={0:[(0,79),(1.5,76),(2.5,74)],1:[(0,76),(1.5,72),(3,74)],2:[(0,77),(1,76),(2.5,72)],3:[(0,74),(1.5,79),(2.5,83)]}
bars=int(D/(4*b))+1
for k in range(bars):
    r,c=CH[k%4];T=k*4*b
    for j in range(8):add(key(c[PAT[j]]),T+j*b/2,(-.45,.45)[j%2],.14)
    for m in c:add(key(m-12,2.2),T,0,.06)
    if k>=1:
        for o in(0,1.5,2.5):add(bass(r-12 if r>44 else r),T+o*b,0,.26)
        for o in(0,2):add(kick(),T+o*b,0,.5)
        for o in(1,3):add(clap(),T+o*b,0,.2)
        for j in range(8):add(hat(),T+j*b/2,.2,.035 if j%2 else .02)
    if k>=2:
        for o,m in MEL[k%4]:add(key(m,1.4),T+o*b,.1,.17)
for h in B['hits']:add(pop(),h,0,.16)
# a small room around it
m=int(1.1*SR);e=np.exp(-np.arange(m)/SR*5.5)
def rev(x,s):
    h=np.random.default_rng(s).normal(size=m)*e;h=np.convolve(h,np.ones(6)/6,'same');h/=np.sqrt((h**2).sum());N=len(x)+m;return np.fft.irfft(np.fft.rfft(x,N)*np.fft.rfft(h,N),N)[:len(x)]
l=(L+.16*rev(L,1))[:n];q=(Rr+.16*rev(Rr,2))[:n];x=np.stack([l,q],1);x=np.tanh(x*1.15);x/=np.abs(x).max()/.8
fo=int(1.4*SR);x[-fo:]*=np.linspace(1,0,fo)[:,None]**1.5
w=wave.open('vid/tune.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype(np.int16).tobytes());w.close();print('tune',D)
