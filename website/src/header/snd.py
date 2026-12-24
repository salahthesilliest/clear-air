# soft sound for the banner: rain, one breath, a happy little tune, the storm again. The end meets the start
import numpy as np,wave
SR=48000;D=14;n=SR*D;rng=np.random.default_rng(4);t=np.arange(n)/SR;out=np.zeros((n,2))
def st(a,b,x):u=np.clip((x-a)/(b-a),0,1);return u*u*(3-2*u)
def band(lo,hi,seed):
    r=np.random.default_rng(seed);X=np.fft.rfft(r.normal(size=n));f=np.fft.rfftfreq(n,1/SR);g=1/(1+(lo/np.maximum(f,1))**4)/(1+(f/hi)**4);x=np.fft.irfft(X*g,n);return x/np.abs(x).std()/4
def add(x,at,g=1,pan=0):
    i=int(at*SR);k=(np.arange(len(x))+i)%n;np.add.at(out[:,0],k,x*g*np.cos((pan+1)*np.pi/4));np.add.at(out[:,1],k,x*g*np.sin((pan+1)*np.pi/4))
rain=1-st(3.95,4.7,t)+st(12.7,13.7,t)
for c in(0,1):out[:,c]+=band(900,7000,10+c)*.085*rain+band(120,500,20+c)*.05*rain
for _ in range(150):
    a=rng.uniform(0,D)
    if rain[int(a*SR)]>.6:
        q=np.arange(int(.03*SR))/SR;add(np.sin(2*np.pi*(rng.uniform(1100,2600)*q+9000*q*q))*np.exp(-q*160),a,.035,rng.uniform(-.8,.8))
q=np.arange(int(2.2*SR))/SR;th=band(30,130,31)[:len(q)]*np.exp(-q*1.7)*np.minimum(1,q/.12);add(th,1.0,.3)
inn=band(500,2200,40)*st(2.2,3.6,t)*(1-st(3.6,3.8,t))*.16;ex=band(250,1500,41)*st(3.92,4.1,t)*(1-st(4.3,5.2,t))*.2;gu=band(200,1300,42)*st(12.1,12.6,t)*(1-st(12.8,13.8,t))*.17
out+=(inn+ex+gu)[:,None]
f=lambda m:440*2**((m-69)/12)
def mar(m,d=1.2):q=np.arange(int(d*SR))/SR;w=2*np.pi*f(m);return(np.sin(w*q)*np.exp(-q*5.5)+.32*np.sin(3.93*w*q)*np.exp(-q*20)+.14*np.sin(9.6*w*q)*np.exp(-q*50))*np.minimum(1,q/.002)
def pad(m,d):q=np.arange(int(d*SR))/SR;return sum(np.sin(2*np.pi*f(m)*(1+x)*q) for x in(-.002,0,.002))/3*np.minimum(1,q/.25)*np.minimum(1,(d-q)/.5)
def bass(m):q=np.arange(int(.5*SR))/SR;return np.tanh(1.4*np.sin(2*np.pi*f(m)*q))*np.exp(-q*4.5)*np.minimum(1,q/.006)
def shk():q=np.arange(int(.06*SR))/SR;x=np.diff(rng.normal(size=len(q)),prepend=0);return x*np.exp(-q*75)*np.minimum(1,q/.006)
def snap():q=np.arange(int(.12*SR))/SR;x=rng.normal(size=len(q));x=np.convolve(x,np.ones(4)/4,'same');x-=np.convolve(x,np.ones(40)/40,'same');return x*np.exp(-q*42)
b=(12.22-5.42)/12;T0=5.42
for k,(r,c) in enumerate([(48,[60,64,67,71]),(53,[60,65,69,72]),(43,[62,67,71,74])]):
    T=T0+k*4*b
    for m in c:add(pad(m,4*b+.5),T,.03)
    for o in(0,1.5,3):add(bass(r-12 if r>50 else r),T+o*b,.2)
    for o in(1,3):add(snap(),T+o*b,.16)
    for j in range(8):add(shk(),T+j*b/2,.05 if j%2 else .025,.3)
    for j,i in enumerate([0,2,3,2,1,3,2,3]):add(mar(c[i]+0),T+j*b/2,.12,(-.4,.4)[j%2])
for o,m in[(0,79),(.5,84),(1.5,83),(2.5,79),(3,76),(4,77),(4.5,81),(5.5,84),(6.5,81),(7,77),(8,79),(8.5,83),(9.5,86),(10.5,83),(11,79)]:add(mar(m,1.6),T0+o*b,.2,.08)
for i,m in enumerate([72,76,79,84]):add(mar(m,1.8),4.72+i*.12,.12,-.3+.2*i)
q=np.arange(int(.1*SR))/SR;pop=lambda a:np.sin(2*np.pi*(a*q+2100*q*q))*np.exp(-q*44)
add(pop(420),7.0,.3);add(mar(96,1.4),7.08,.09,.4);add(mar(91,1.4),7.0,.07,-.4);add(pop(500),7.95,.16,.3)
for i in range(9):add(pop(300+30*i)[:int(.05*SR)],8.9+i*.095,.09,.15)
m=int(.9*SR);e=np.exp(-np.arange(m)/SR*7)
for c in(0,1):
    h=np.random.default_rng(60+c).normal(size=m)*e;h=np.convolve(h,np.ones(5)/5,'same');h/=np.sqrt((h**2).sum());out[:,c]+=.13*np.fft.irfft(np.fft.rfft(out[:,c])*np.fft.rfft(h,n),n)
out=np.tanh(out*1.25);out/=np.abs(out).max()/.7
w=wave.open('snd.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype('<i2').tobytes());w.close()
r=[round(float(np.sqrt((out[i*SR:(i+1)*SR]**2).mean())),3) for i in range(D)];print('loud per second',r,'join',abs(out[0]-out[-1]))
