exec(open('leo_t.py').read())
def pad(t0,t1,ms,g=.05,at=.5,rl=.6,br=.5):
    d=t1-t0; x=np.arange(int(d*SR))/SR; e=np.minimum(1,x/at)*np.minimum(1,np.maximum(0,(d-x))/rl)
    for i,m in enumerate(ms):
        f=M(m); s=sum(np.sin(2*np.pi*f*h*(1+dt)*x+i*1.7+h)*(br**(h-1)) for h in (1,2,3,4) for dt in (-.0021,.0023)); add(mus,s*e*(.85+.15*np.sin(2*np.pi*.21*x+i)),t0,g*(1.25 if m<50 else 1)/2,(-.45,.45,-.2,.2,0,.3)[i%6])
def pno(t,m,g=.2,d=2.2): x=np.arange(int(d*SR))/SR; f=M(m); add(mus,sum(np.sin(2*np.pi*f*h*(1+.0004*h*h)*x)*a*np.exp(-x*(1.5+1.1*h)) for h,a in ((1,1),(2,.45),(3,.22),(4,.12),(5,.06)))*np.minimum(1,x/.004),t,g,(m-66)/60)
def ost(t0,t1,ms,st=.18,g=.16,gr=0):
    t=t0; i=0
    while t<t1-.05: add(mus,pl(ms[i%len(ms)],.3,.2,.45),t,g*(1+gr*(t-t0)/(t1-t0))*(1.25 if i%4==0 else .8),(-.25,.25)[i%2]); t+=st; i+=1
def rise(t0,t1,g=.1): d=t1-t0; x=np.arange(int(d*SR))/SR; u=x/d; add(mus,(bp(nz(d),500,5000)[:len(x)]*.5+np.sin(2*np.pi*np.cumsum(90+260*u*u)/SR)*.4)*u**2.4*np.minimum(1,(d-x)/.02),t0,g*.55)
pad(0,TT['gone']+.1,(45,57,64,71),.05); [pno(t,m,.17) for t,m in ((.1,76),(1.35,72),(2.2,71),(3.2,69))]; rise(TT['gone']-.7,TT['gone'],.12)
pad(TT['gone'],TT['walk']+.2,(33,45,52,58),.075,.05,.4); pad(TT['walk'],TT['face']+.1,(45,53,60,64),.055,.3); [pno(TT['walk']+t,m,.13) for t,m in ((.2,72),(1.1,71))]
pad(TT['face'],TT['mapp']+.05,(33,45,52),.07,.2,.3); [pno(TT['face']+t,m,.12) for t,m in ((.1,77),(1.7,76))]
ost(TT['mapp'],TT['no'],(57,60,64,69,64,60),.155,.17,.5); pad(TT['mapp'],TT['no'],(45,52),.05); ost(TT['no'],TT['stop']-.15,(57,58,64,70,64,58),.14,.18,.5); pad(TT['no'],TT['stop']-.1,(33,46,52),.08,.05,.05); rise(TT['feet']-.5,TT['stop'],.12)
pad(TT['door'],TT['mom']+.1,(41,53,57,64),.05,.4); pno(TT['door']+.3,72,.14); ost(TT['mom'],TT['ring']-.1,(53,57,60,65,60,57),.16,.15,.4); pad(TT['mom'],TT['ring'],(41,53,60),.05,.2,.2)
pad(TT['ring'],TT['home']+.05,(33,45,52,58),.075,.8,.12); rise(TT['home']-1.2,TT['home'],.10)
pad(TT['home'],TT['crowd'],(48,55,64),.035,.2,.3); [pno(TT['home']+.05+i*.36,m,.13,1.6) for i,m in enumerate((79,76,72,74,76,72,67,71))]
ost(TT['crowd'],TT['right'],(57,60,64,69,71,69,64,60),.115,.17,.6); pad(TT['crowd'],TT['right'],(33,45,52),.07,.1,.3); rise(TT['rs']-1.2,TT['rs'],.14)
pad(TT['rs'],TT['kids']+.1,(48,55,60,64,67),.055,.12,.4); [pno(TT['rs']+i*.09,m,.13) for i,m in enumerate((72,76,79,84))]; ost(TT['tag'],TT['kids'],(60,64,67,72,67,64),.18,.13); pad(TT['kids'],TT['tell']+.1,(43,55,59,62,67),.05,.15,.4); ost(TT['kids'],TT['tell'],(59,62,67,71,67,62),.18,.13); pad(TT['tell'],TT['num']+.1,(45,57,60,64),.045,.2,.4); [pno(TT['tell']+t,m,.12) for t,m in ((.1,72),(1.0,76),(1.9,74))]; pad(TT['num'],TT['spk']-.1,(41,53,57,60),.045,.2,.3)
ost(TT['run'],TT['hug']-.05,(55,59,62,67,71,67,62,59),.125,.16,.8); pad(TT['run'],TT['hug'],(43,55,62),.055,.3,.05); rise(TT['hug']-1.0,TT['hug'],.12)
pad(TT['hug'],TT['home2']+.4,(36,48,55,64,67,72),.066,.10,.7); [pno(TT['hug']+t,m,.19) for t,m in ((.02,76),(.38,79),(.76,84),(1.3,83),(1.7,79))]
pad(TT['home2'],TT['q']+.1,(41,53,60,64),.045,.3,.5); [pno(TT['home2']+t,m,.13) for t,m in ((.15,72),(.75,76),(1.4,77))]; pad(TT['q'],DUR,(43,55,59,62,67),.05,.3,.6); [pno(TT['q']+t,m,.14) for t,m in ((.1,74),(.9,79),(1.7,77),(2.4,74))]
