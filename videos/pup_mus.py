exec(open('pup_t.py').read())
def pad(t0,t1,ms,g=.05,at=.5,rl=.6,br=.5):
    d=t1-t0; x=np.arange(int(d*SR))/SR; e=np.minimum(1,x/at)*np.minimum(1,np.maximum(0,(d-x))/rl)
    for i,m in enumerate(ms):
        f=M(m); s=sum(np.sin(2*np.pi*f*h*(1+dt)*x+i*1.7+h)*(br**(h-1)) for h in (1,2,3,4) for dt in (-.0021,.0023)); add(mus,s*e*(.85+.15*np.sin(2*np.pi*.21*x+i)),t0,g*(1.25 if m<50 else 1)/2,(-.45,.45,-.2,.2,0,.3)[i%6])
def pno(t,m,g=.2,d=2.2): x=np.arange(int(d*SR))/SR; f=M(m); add(mus,sum(np.sin(2*np.pi*f*h*(1+.0004*h*h)*x)*a*np.exp(-x*(1.5+1.1*h)) for h,a in ((1,1),(2,.45),(3,.22),(4,.12),(5,.06)))*np.minimum(1,x/.004),t,g,(m-66)/60)
def ost(t0,t1,ms,st=.18,g=.16,gr=0):
    t=t0; i=0
    while t<t1-.05: add(mus,pl(ms[i%len(ms)],.3,.2,.45),t,g*(1+gr*(t-t0)/(t1-t0))*(1.25 if i%4==0 else .8),(-.25,.25)[i%2]); t+=st; i+=1
def rise(t0,t1,g=.1): d=t1-t0; x=np.arange(int(d*SR))/SR; u=x/d; add(mus,(bp(nz(d),500,5000)[:len(x)]*.5+np.sin(2*np.pi*np.cumsum(90+260*u*u)/SR)*.4)*u**2.4*np.minimum(1,(d-x)/.02),t0,g*.55)
Q=T
# warm and gentle, a little too nice
for a,b,ms in ((0,Q['two'],(48,55,64,67,71)),(Q['two'],Q['photo'],(45,52,60,64,67)),(Q['photo'],Q['love'],(41,53,57,60,64)),(Q['love'],Q['trick']-.02,(43,55,59,62,67))): pad(a,b+.25,ms,.046,.12 if a==0 else .3,.35,.45)
[pno(t,m,.15) for t,m in ((.06,76),(.62,79),(1.18,83),(1.9,79),(2.5,76),(3.1,74),(3.5,72),(4.1,76),(4.7,79),(5.3,76),(6.0,77),(6.55,81),(7.1,84),(7.65,81),(8.25,83),(8.75,86),(9.25,91))]
ost(Q['two'],Q['love'],(60,64,67,72,67,64),.28,.09); ost(Q['love'],Q['reach'],(62,67,71,74,79,74,71,67),.14,.13,.5)
rise(Q['reach']+.3,Q['trick']-.04,.13); [pno(Q['reach']+.1+i*.36,m,.10,1.2) for i,m in enumerate((79,78,77,76))]
# the turn
pad(Q['trick'],Q['fear']+.1,(33,45,52,58),.052,.02,.15,.42); pad(Q['fear'],Q['kind']+.05,(32,44,51,56,62),.075,.1,.2,.42); ost(Q['kind'],Q['rule'],(57,58,64,70,64,58),.15,.13,.6); pad(Q['kind'],Q['rule']+.05,(33,46,52),.08,.05,.1,.4)
k1=w(7,'one'); rise(Q['rule']+.05,k1,.07); pad(Q['rule'],k1,(33,45,52),.06,.05,.05,.3); pad(k1-.02,Q['grown']+.15,(41,53,60,65,69),.062,.02,.3); [pno(k1+i*.09,m,.15) for i,m in enumerate((72,77,81,84))]
# the rule
pad(Q['grown'],Q['kids']+.05,(48,55,60,64,67),.045,.08,.15); ost(Q['grown'],Q['kids'],(60,64,67,72,76,72,67,64),.17,.15,.2); pad(Q['kids'],w(8,'kids'),(43,55,59,65),.045,.05,.05); pad(w(8,'kids'),Q['back']+.05,(33,45,51),.065,.02,.3,.35)
ost(Q['back'],Q['no']-.05,(57,60,64,69,64,60),.14,.15,.7); pad(Q['back'],w(9,'no')-.05,(33,45,52),.045,.1,.05,.35); rise(Q['no']-.25,w(9,'no')-.03,.07)
kn=w(9,'no'); pad(kn,Q['run']+.05,(36,48,55,60),.04,.05,.25); ost(Q['run'],Q['hug'],(60,64,67,72,76,79,76,72),.105,.11,.5); pad(Q['run'],Q['hug']+.05,(43,55,59,62,67),.06,.1,.1); rise(Q['run']+.1,Q['hug'],.04)
pad(Q['hug'],Q['home2']+.3,(36,48,55,64,67,72),.055,.06,.5); [pno(Q['hug']+t,m,.20) for t,m in ((.02,76),(.30,79),(.60,84),(1.0,83),(1.3,79))]
q=w(11,'would'); pad(Q['home2'],q+.1,(41,53,60,64),.045,.25,.4); [pno(Q['home2']+t,m,.13) for t,m in ((.15,72),(.75,76),(1.4,77))]; pad(q,DUR,(43,55,59,62,65),.05,.2,.3); [pno(q+t,m,.14) for t,m in ((.02,74),(.35,77),(.7,79))]
