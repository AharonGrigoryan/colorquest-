import numpy as np, wave, subprocess, os, sys
from ktiming import *
SR=48000; N=int(DUR*SR)+SR; rg=np.random.default_rng(3); mus=np.zeros((2,N)); fx=np.zeros((2,N))
def add(b,s,t,g=1,p=0):
    i=int(max(0,t)*SR); m=min(len(s),N-i)
    if m>0: b[0,i:i+m]+=s[:m]*g*min(1,1-p); b[1,i:i+m]+=s[:m]*g*min(1,1+p)
X=lambda d: np.arange(int(d*SR))/SR
def bp(x,lo,hi):
    F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); F*=1/(1+(lo/np.maximum(f,1))**4)*1/(1+(f/hi)**4); y=np.fft.irfft(F,len(x)); return y/(np.abs(y).max()+1e-9)
nz=lambda d: rg.standard_normal(int(d*SR))
def ks(f,d=.6,damp=.5,br=.6):
    n=int(d*SR); L=max(2,int(SR/f)); b=bp(rg.standard_normal(L*2),60,9000*br)[:L]; out=np.zeros(n); buf=b.copy(); k=0
    while k<n: m=min(L,n-k); out[k:k+m]=buf[:m]; buf=damp**(L/SR*8)*(.5*buf+.5*np.roll(buf,1)); k+=L
    fr=SR/L; x=np.arange(n)*f/fr; out=np.interp(x,np.arange(n),out,right=0); out*=np.minimum(1,(d-X(d)[:n])/.03); return out/(np.abs(out).max()+1e-9)
M=lambda m:440*2**((m-69)/12)
# ---- music
B=60/112; cache={}; OUT=0
def pl(m,d=.5,damp=.35,br=.5):
    k=(m,d,damp,br)
    if k not in cache: cache[k]=ks(M(m),d,damp,br)
    return cache[k]
A=[(45,(57,60,64)),(41,(57,60,65)),(48,(55,60,64)),(43,(55,59,62))]; C_=[(48,(60,64,67)),(41,(60,65,69)),(45,(60,64,69)),(43,(59,62,67))]
mA=[(0,69),(1,72),(1.5,71),(2,69),(3,64),(4,65),(5,69),(5.5,67),(6,65),(7,60),(8,64),(9,67),(9.5,65),(10,64),(11,60),(12,62),(13,67),(13.5,65),(14,62),(15,59)]
mC=[(0,72),(.5,76),(1,79),(2,76),(3,74),(4,77),(5,76),(5.5,74),(6,72),(7,69),(8,72),(8.5,74),(9,76),(10,72),(11,69),(12,71),(13,74),(13.5,76),(14,79),(15,74)]
def play(t0,t1,bars,mel,bright):
    t=t0; bar=0
    while t<t1:
        root,ch=bars[bar%4]
        for q in range(8):
            tt=t+q*B/2
            if tt>=t1-.05: break
            if q in (0,3,4,6): add(mus,pl({0:root,3:root+7,4:root+12,6:root+7}[q],.6,.45,.35),tt,.46 if q in(0,4) else .28)
            if q%2==1: [add(mus,pl(m,.35,.2,.45),tt+i*.006,.12+.04*bright,(-.35,0,.35)[i]) for i,m in enumerate(ch)]
            n=int(.05*SR); add(mus,bp(nz(.05),5000,12000)*np.exp(-np.arange(n)/SR*90),tt,.045*(1 if q%2 else .5),.3)
        for (b,m) in mel:
            tt=t+(b%4)*B
            if int(b//4)==bar%4 and tt<t1-.1:
                add(mus,pl(m,.4,.3,.6),tt,.17,-.15)
                if bright: x=X(.9); add(mus,(np.sin(2*np.pi*M(m)*x)+.35*np.sin(2*np.pi*M(m)*4*x)*np.exp(-x*14))*np.exp(-x*6.5)*np.minimum(1,x/.002),tt,.08,.2)
        t+=4*B; bar+=1
exec(open(EP+'_mus.py').read()) if os.path.exists(EP+'_mus.py') else play(.05,END+.35,C_,mC,1)
for i,m in enumerate((60,64,67,72,76,79,84) if EP not in('pup','call') else ()): x=X(1.8); add(mus,(np.sin(2*np.pi*M(m)*x)+.3*np.sin(2*np.pi*M(m)*2.01*x))*np.exp(-x*3),END+.42+i*.055,.10,-.3+.1*i); add(mus,pl(m,1.2,.6,.6),END+.42+i*.055,.2)
# ---- effects
def env(d,a,r): x=X(d); return np.minimum(1,x/a)*np.minimum(1,(d-x)/r)
def thud(t,g=1): x=X(.5); add(fx,np.sin(2*np.pi*np.cumsum(48+90*np.exp(-x*28))/SR)*np.exp(-x*11)+.5*bp(nz(.5),80,1400)*np.exp(-x*20),t,.75*g)
def clay_(t,g=1,f=900): x=X(.6); add(fx,sum(np.sin(2*np.pi*f*q*x)*np.exp(-x*d)*a for q,d,a in ((1,13,1),(1.62,17,.7),(2.41,24,.5),(3.7,34,.3)))*.5+.5*bp(nz(.6),300,5000)*np.exp(-x*70),t,.38*g)
def whoosh(t,d=.32,g=1,up=1): n=len(X(d)); u=np.arange(n)/n; a=bp(nz(d),300,1600); b=bp(nz(d),1500,8000); u=u if up else 1-u; add(fx,(a*(1-u)+b*u)*np.sin(np.pi*np.arange(n)/n)**2,t,.20*g)
def pop(t,f=420,g=1): x=X(.14); add(fx,np.sin(2*np.pi*np.cumsum(f*(1+1.4*np.minimum(1,x/.06)))/SR)*np.exp(-x*30)*np.minimum(1,x/.003),t,.40*g)
def ding(t,m=88,g=1): x=X(1.0); add(fx,(np.sin(2*np.pi*M(m)*x)+.4*np.sin(2*np.pi*M(m)*2.76*x)*np.exp(-x*9))*np.exp(-x*5.5),t,.16*g)
def drip(t,g=1,p=0): f=rg.uniform(700,1500); x=X(.09); add(fx,np.sin(2*np.pi*np.cumsum(f*(1+x*9))/SR)*np.exp(-x*42)*np.minimum(1,x/.002),t,.16*g,p)
def pourn(a,b,g=1):
    d=b-a
    if d<=.1: return
    add(fx,bp(nz(d),400,3600)*env(d,.12,.18)*(.75+.25*np.sin(2*np.pi*7*X(d))),a,.13*g); t=a
    while t<b: drip(t,rg.uniform(.3,1)*g,rg.uniform(-.3,.3)); t+=rg.uniform(.015,.05)
def drips(a,b,rate,g=.6):
    t=a
    while t<b: drip(t,g*rg.uniform(.4,1),rg.uniform(-.6,.6)); t+=rg.exponential(1/rate)+.02
def noise(a,b,lo,hi,g,at=.2,rl=.3,trem=0): d=b-a; x=X(d); add(fx,bp(nz(d),lo,hi)*env(d,at,rl)*(1-trem+trem*np.sin(2*np.pi*.8*x)),a,g)
def dirt(t,g=1): x=X(.35); add(fx,bp(nz(.35),200,2600)*np.exp(-x*13)*(.5+.5*rg.random(len(x))),t,.30*g)
def buzzer(t): x=X(.36); add(fx,bp(np.sign(np.sin(2*np.pi*150*x))+np.sign(np.sin(2*np.pi*159*x)),80,1800)*env(.36,.005,.05),t,.095)
def steps(a,b,per=.2,g=1,soft=1):
    t=a
    while t<b: x=X(.12); add(fx,bp(nz(.12),90 if soft else 200,900 if soft else 2600)*np.exp(-x*34)*np.minimum(1,x/.004),t,.26*g*rg.uniform(.7,1),rg.uniform(-.25,.25)); t+=per
def crackle(a,b,g=1):
    noise(a,b,60,420,.05*g,.25,.3); t=a
    while t<b: x=X(.03); add(fx,bp(nz(.03),900,7000)*np.exp(-x*160),t,g*rg.uniform(.03,.16),rg.uniform(-.6,.6)); t+=rg.exponential(.055)+.006
def alarm(t,d=.26,g=1): x=X(d); add(fx,(np.sin(2*np.pi*2900*x)+.25*np.sin(2*np.pi*5800*x))*env(d,.006,.02),t,.050*g)
def crickets(a,b,g=1):
    t=a
    while t<b-.2:
        for k in range(3): x=X(.035); add(fx,np.sin(2*np.pi*4300*x)*np.sin(np.pi*x/.035),t+k*.055,.030*g,.5)
        t+=rg.uniform(.42,.62)
def tone(t,fs,d,g): x=X(d); add(fx,sum(np.sin(2*np.pi*f*x) for f in fs)*env(d,.005,.01),t,g)
def creak(a,b): d=b-a; x=X(d); f=np.cumsum(70+40*np.sin(2*np.pi*.9*x)+rg.standard_normal(len(x))*6)/SR; s=bp(2*(f%1)-1,350,2600)*env(d,.08,.12)*(.6+.4*np.sin(2*np.pi*3.3*x)); add(fx,s,a,.11)
def siren(a,b,g): d=b-a; x=X(d); f=np.cumsum(640+260*np.sin(2*np.pi*.55*x-1.2))/SR; add(fx,bp(np.sin(2*np.pi*f)+.4*np.sin(4*np.pi*f),300,2200)*env(d,.6,.5),a,g)
if EP not in('leo','pup','two','call'): [whoosh(LS[i]-.17,.30,.75) for i in range(1,len(ROW))]; EP not in('pup','two','call') and whoosh(0,.4,.6,0)
exec(open(EP+'_sfx.py').read())
# ---- voice, ducking, mix
def norm(a): return a/(np.abs(a).max()+1e-9)
v=np.zeros(N)
if os.path.exists(EP+'/voice.wav'):
    r=np.frombuffer(subprocess.run(f'ffmpeg -loglevel error -i {EP}/voice.wav -af highpass=f=75,acompressor=threshold=-20dB:ratio=2.5:attack=6:release=120:makeup=3 -f f32le -ac 1 -ar 48000 -'.split(),capture_output=True).stdout,np.float32); m=min(N,len(r)); v[:m]=norm(r[:m])*.9
exec(open(EP+'_vox.py').read()) if os.path.exists(EP+'_vox.py') else None
e=np.convolve(np.abs(v),np.hanning(9600)/np.hanning(9600).sum(),'same'); duck=1-.45*np.clip(e/.08,0,1)
L=int(.35*SR); ir=np.stack([rg.standard_normal(L)*np.exp(-np.arange(L)/SR*13) for _ in (0,1)]); ir/=np.sqrt((ir**2).sum(1,keepdims=True)); F=lambda a,b:np.fft.irfft(np.fft.rfft(a,N+L)*np.fft.rfft(b,N+L),N+L)[:N]
mus=np.stack([mus[c]+.16*F(mus[c],ir[c]) for c in (0,1)])*.43*duck; fx=np.stack([fx[c]+.10*F(fx[c],ir[c]) for c in (0,1)])*.74*(1-.25*np.clip(e/.08,0,1)); (mus,fx)=(mus*.82,fx*.82) if EP=='pup' else (mus,fx); out=mus+fx+v*1.0
n=int(DUR*SR); out=out[:,:n]; out[:,-int(.35*SR):]*=np.linspace(1,0,int(.35*SR)); out=np.tanh(out*1.1); out*=.9/np.abs(out).max()
wv=wave.open(EP+'/audio.wav','wb'); wv.setnchannels(2); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((out.T*32767).astype('<i2').tobytes()); wv.close()
db=lambda a:round(20*np.log10(np.sqrt((a**2).mean())+1e-9),1); print('voice',db(v[:n]),'music',db(mus),'fx',db(fx),'mix',db(out),'clipped',int((np.abs(out)>.999).sum()))

S=lambda q,a,b: np.sqrt((q[...,int(a*SR):int(b*SR)]**2).mean())+1e-9
bad=[(ROW_[0],round(ROW_[1],2),round(20*np.log10(S(v,ROW_[1],ROW_[2])/S((mus+fx).mean(0),ROW_[1],ROW_[2])),1)) for r_ in ROW for ROW_ in r_['w']]; q=sorted(bad,key=lambda z:z[2]); print('voice minus bed, dB: median',np.median([z[2] for z in bad]),'worst',q[:14])
