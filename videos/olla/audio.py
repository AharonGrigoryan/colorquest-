import numpy as np, wave, subprocess, os, sys
from timing import *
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
# ---- music: light pizzicato, C - Am - F - G
B=60/116; bars=[(48,(60,64,67)),(45,(60,64,69)),(41,(60,65,69)),(43,(59,62,67))]; cache={}
def pl(m,d=.5,damp=.35,br=.5):
    k=(m,d,damp,br)
    if k not in cache: cache[k]=ks(M(m),d,damp,br)
    return cache[k]
mel=[(0,76),(.75,79),(1.5,76),(2,72),(3,74), (4,76),(4.75,72),(5.5,69),(6,72),(7.5,71), (8,72),(8.75,77),(9.5,76),(10,72),(11,69), (12,74),(12.75,79),(13.5,77),(14,74),(15,71)]
quiet=lambda t: LS[6]-.05<=t<LS[7]-.05 or w(13,'dig')-.1<t<LS[14]-.05
t=0; bar=0
while t<DUR-1.2:
    root,ch=bars[bar%4]
    for q in range(8):
        tt=t+q*B/2
        if quiet(tt) or tt>DUR-1.3: continue
        if q in (0,4): add(mus,pl(root if q==0 else root+7,.7,.5,.35),tt,.50)
        if q%2==1: [add(mus,pl(m,.35,.2,.45),tt+i*.006,.15,(-.35,0,.35)[i]) for i,m in enumerate(ch)]
        n=int(.05*SR); add(mus,bp(nz(.05),5000,12000)*np.exp(-np.arange(n)/SR*90),tt,.05*(1 if q%2 else .5),.3)
    for (b,m) in mel:
        if int(b//4)==bar%4 and bar%8<8:
            tt=t+(b%4)*B
            if not quiet(tt) and tt<DUR-1.3: x=X(.9); add(mus,(np.sin(2*np.pi*M(m)*x)+.35*np.sin(2*np.pi*M(m)*4*x)*np.exp(-x*14))*np.exp(-x*6.5)*np.minimum(1,x/.002),tt,.085,.2); add(mus,pl(m,.4,.3,.6),tt,.16,-.15)
    t+=4*B; bar+=1
for i,m in enumerate((62,64,67,69,74,69,67,64,62,67,69,74)): # guqin-like pluck for the old-China scene
    tt=LS[6]+.02+i*B*.5
    if tt<LS[7]-.15: add(mus,pl(m,1.5,.72,.8),tt,.26,(-1)**i*.25); (i%4==0) and add(mus,pl(m-24,1.8,.75,.5),tt,.30)
for i,m in enumerate((60,64,67,72,76,79,84)): x=X(1.6); add(mus,(np.sin(2*np.pi*M(m)*x)+.3*np.sin(2*np.pi*M(m)*2.01*x))*np.exp(-x*3),DUR-1.75+i*.055,.10,-.3+.1*i); add(mus,pl(m,1.2,.6,.6),DUR-1.75+i*.055,.2)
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
def buzzer(t): x=X(.36); add(fx,bp(np.sign(np.sin(2*np.pi*150*x))+np.sign(np.sin(2*np.pi*159*x)),80,1800)*env(.36,.005,.05),t,.18)
for i in range(1,15): whoosh(LS[i]-.17,.30,.8)
whoosh(0,.4,.7,0); thud(.42); dirt(.44); clay_(.42,.35,520)
f=w(0,'fill'); wa=w(0,'walk'); pourn(f+.08,wa-.12); [dirt(wa+.10+k*.42,.45) for k in range(4) if wa+.1+k*.42<LS[1]]
pop(LS[1]+.12,300); ding(LS[1]+.3,86); [pop(w(1,'tiny')+k*.07,500+k*70,.25) for k in range(6)]; drips(w(1,'tiny')+.3,LS[2]-.1,9,.5)
noise(LS[2]+.1,w(2,'pulls')+.2,2200,6000,.020); [dirt(LS[2]+.3+k*.23,.22) for k in range(4)]; pop(w(2,'pulls'),260); drips(w(2,'pulls'),LS[3],13,.55)
noise(LS[3],LS[4]+.05,700,7500,.085,.25,.15); drips(LS[3]+.2,LS[4],10,.3); x=X(2.0); add(fx,bp(nz(2.0),25,220)*np.exp(-x*1.7)*np.minimum(1,x/.05),LS[3]+.15,.30); ding(w(3,'stays')-.05,79,.8)
[ding(LS[4]+.12+k*(w(4,'roots')+.5-LS[4]-.1)/3,81+2*k,.6) for k in range(3)]
t=w(4,'roots')
while t<LS[5]-.3: x=X(.13); f0=rg.uniform(180,420); add(fx,np.sin(2*np.pi*np.cumsum(f0*(1+x*rg.uniform(1,5)))/SR)*bp(nz(.13),100,2500)*np.sin(np.pi*x/.13),t,.30,rg.uniform(-.5,.5)); t+=rg.uniform(.05,.11)
pop(LS[5]+.08,240,1.1); [ding(w(5,'olla')+k*.06,84+(0,4,7,12)[k],.7) for k in range(4)]
drips(LS[6]+.1,LS[7]-.2,8,.6); [clay_(w(6,'wrote')-.12+k*.05,.10,1500+80*k) for k in range(9)]
t=LS[7]+.05
while t<LS[8]-.05: x=X(.03); add(fx,bp(nz(.03),1800,7000)*np.exp(-x*110),t+.4,.075,rg.uniform(-.5,.4)); t+=rg.uniform(.02,.055)
whoosh(LS[7]-.02,.3,.5); clay_(LS[7]+.28,.18,900); noise(LS[7]+.35,LS[8]+.05,900,6500,.045,.2,.2); noise(w(7,'wind')-.2,LS[8]+.05,250,1100,.18,.3,.2)
pop(LS[8]+.2,260); pop(LS[8]+.28,330); n7=w(8,'70%'); x=X(1.2); add(fx,np.sin(2*np.pi*np.cumsum(620-380*x/1.2+30*np.sin(2*np.pi*13*x))/SR)*env(1.2,.05,.2),n7-.45,.10); [ding(n7+k*.05,84+(0,4,7)[k],.7) for k in range(3)]
o=w(9,'one'); buzzer(o-.08); whoosh(o+.12,.3,1.1); pl_=w(9,'Plug'); thud(pl_,.6); clay_(pl_,.7,700); h=w(9,'hole'); pop(h+.19,190,1.5); clay_(h+.19,.35,1100); l=w(9,'bury')+.30; whoosh(l-.4,.4,.8,0); thud(l); dirt(l); clay_(l,.35,520); ding(w(9,'rim')-.1,83)
co=w(10,'Cover'); mo=w(10,'mosquitoes'); l=co+.42
for k,f0 in enumerate((610,655,540,700)):
    d=mo+.5-LS[10]+.1; x=X(d); fr=f0*(1+.05*np.sin(2*np.pi*(1.7+k*.4)*x+k)+.03*np.sin(2*np.pi*5.1*x+k)); s=bp(2*((np.cumsum(fr)/SR)%1)-1,400,5000)*env(d,.1,.15)*(.6+.4*np.sin(2*np.pi*(.9+.3*k)*x+k)); add(fx,s,LS[10]-.05,.050,(-.6,-.2,.2,.6)[k])
thud(l,.55); clay_(l,1.2,760); clay_(l+.09,.4,820)
for i in range(7): t=mo+.10+i*.09; x=X(.12); add(fx,np.sin(2*np.pi*(330+i*35)*x)*np.exp(-x*38),t,.30,-.6+.2*i); clay_(t,.18,1300+60*i)
g=w(11,'glazed'); thud(LS[11]+.22,.6); clay_(LS[11]+.22,.6,1500); buzzer(g-.05); ca=w(11,"can't"); t=ca-.4
while t<LS[12]-.1: x=X(.12); add(fx,np.sin(2*np.pi*rg.uniform(1900,2600)*x)*np.exp(-x*45),t,.09,rg.uniform(-.5,.5)); t+=rg.uniform(.06,.13)
for k,wd in enumerate(('tomatoes','peppers','squash')): t=w(12,wd)-.06; pop(t,330+90*k,1.2); dirt(t,.5); ding(t+.04,(79,83,86)[k],.6)
drips(w(12,'squash')+.3,LS[13],7,.4)
clay_(LS[13]+.1,.5,900); dg=w(13,'dig'); pourn(LS[13]+.38,dg-.4); x=X(.4); add(fx,bp(nz(.4),900,6500)*np.exp(-x*8)*np.minimum(1,x/.02),dg-.04,.32); dirt(dg+.15); whoosh(dg+.18,.45,.9); pop(dg+.24,170,1.0)
cr=w(13,'crack'); noise(dg,LS[14],220,900,.12,.6,.25,.35); noise(cr-.62,cr,3500,9000,.03); [clay_(cr-.5+k*.11,.16,2100+200*k) for k in range(4)]; x=X(.6); add(fx,bp(nz(.6),500,9000)*np.exp(-x*26)+.6*bp(nz(.6),100,900)*np.exp(-x*12),cr-.01,.85); [clay_(cr+.02+rg.random()*.45,.35,rg.uniform(1200,2600)) for _ in range(9)]
thud(LS[14]+.24-.06); clay_(LS[14]+.18,.4,520); L=w(14,'lid'); clay_(L+.02,1.2,760); thud(L+.02,.4); g=w(14,'garden'); [pop(g-.1+k*.09,300+80*k,.8) for k in range(4)]; whoosh(g-.2,.7,.8); drips(g,DUR-.6,8,.35)
# ---- voice, ducking, mix
def norm(a): return a/(np.abs(a).max()+1e-9)
v=np.zeros(N)
if os.path.exists('voice.mp3'):
    r=np.frombuffer(subprocess.run('ffmpeg -loglevel error -i voice.mp3 -af highpass=f=75,acompressor=threshold=-20dB:ratio=2.5:attack=6:release=120:makeup=3 -f f32le -ac 1 -ar 48000 -'.split(),capture_output=True).stdout,np.float32); m=min(N,len(r)); v[:m]=norm(r[:m])*.9
e=np.convolve(np.abs(v),np.hanning(9600)/np.hanning(9600).sum(),'same'); duck=1-.45*np.clip(e/.08,0,1)
L=int(.35*SR); ir=np.stack([rg.standard_normal(L)*np.exp(-np.arange(L)/SR*13) for _ in (0,1)]); ir/=np.sqrt((ir**2).sum(1,keepdims=True)); F=lambda a,b:np.fft.irfft(np.fft.rfft(a,N+L)*np.fft.rfft(b,N+L),N+L)[:N]
mus=np.stack([mus[c]+.16*F(mus[c],ir[c]) for c in (0,1)])*.52*duck; fx=np.stack([fx[c]+.10*F(fx[c],ir[c]) for c in (0,1)])*.74*(1-.25*np.clip(e/.08,0,1)); out=mus+fx+v*1.0
n=int(DUR*SR); out=out[:,:n]; out[:,-int(.35*SR):]*=np.linspace(1,0,int(.35*SR)); out=np.tanh(out*1.1); out*=.9/np.abs(out).max()
wv=wave.open('audio.wav','wb'); wv.setnchannels(2); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((out.T*32767).astype('<i2').tobytes()); wv.close()
db=lambda a:round(20*np.log10(np.sqrt((a**2).mean())+1e-9),1); print('voice',db(v[:n]),'music',db(mus),'fx',db(fx),'mix',db(out),'clipped',int((np.abs(out)>.999).sum()))
