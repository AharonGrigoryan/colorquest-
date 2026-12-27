def vroom(t,d=1.0,g=1,f0=95):
    x=X(d); u=x/d; f=f0*(1.25-.45*u); s=bp(2*((np.cumsum(f)/SR)%1)-1,60,900)+.8*bp(nz(d),200,1800); add(fx,s*np.sin(np.pi*u)**2,t,.13*g,.6*0)
def screech(t,d=.9,g=1): x=X(d); f=1150+260*np.sin(2*np.pi*1.1*x)+60*rg.standard_normal(len(x)); s=np.sin(2*np.pi*np.cumsum(f)/SR)*.6+.5*bp(nz(d),900,3200); add(fx,s*env(d,.03,.35),t,.060*g)
def bell(t,g=1): [ding(t+k*.11,88,.5*g) for k in range(2)]
noise(0,DUR-.3,80,500,.035,.6,.6,.35)
tb=w(0,'even'); x=X(tb+.2); add(fx,bp(2*((np.cumsum(110+8*np.sin(2*np.pi*3*x))/SR)%1)-1,60,700)*env(tb+.2,.3,.15),0,.045); screech(tb+.05,1.25,.8); pop(tb+.02,420,.8)
sx=w(1,'six'); pop(LS[1]+.25,300,.8); [ding(sx-.3+i*.13,72+(0,2,4,5,7,9)[i],.55) for i in range(6)]; pop(sx+.62,380,.7)
h=w(2,'hold'); steps(LS[2]+.05,h,.17,.8,0); ding(h,86,.7); ding(h+.08,91,.5); pop(w(2,'ten')-.33,340,.8); vroom(LS[2]+.8,1.2,.5)
nv=w(3,'never'); ding(w(3,'crosswalk'),86,.7); whoosh(nv-.15,.35,.8); buzzer(w(3,'cars')+.38); pop(w(3,'drivers')+.05,300,.8); pop(w(3,'see')-.08,240,.9)
steps(LS[4]+.05,LS[4]+.45,.15,.9,0); thud(LS[4]+.48,.25); pop(w(4,'phone')-.1,400,.8); pop(w(4,'headphones')-.1,460,.8); buzzer(w(4,'away')+.32); 
l1,r1,l2=w(5,'left'),w(5,'right'),w(5,'left',1); vroom(LS[5]+.75,1.1,.8); vroom(r1+.05,1.1,.7,110); [whoosh(z-.12,.22,.6) for z in (l1,r1,l2)]; ding(l2+.48,86,.8)
ck=w(6,'check'); so=w(6,'stopped'); [tone(LS[6]+.05+k*.42,(880,),.06,.022) for k in range(9)]; pop(ck-.05,420,.8); vroom(ck-.1,1.6,.6); screech(so-.75,.45,.45); ding(w(6,'make')+.12,84,.6); ding(so+.30,89,.7)
se=w(7,'see'); pop(w(7,'does')-.03,300,.9); [ding(se+.25+k*.07,81+(0,5,9)[k],.7) for k in range(3)]
[tone(LS[8]+.05+k*.42,(880,),.06,.018) for k in range(8)]; steps(LS[8]+.05,LS[9]-.1,.35,.9,0); pop(w(8,'never')-.08,340,.8); pop(w(8,'looking')-.08,400,.7)
le=w(9,'let'); [pop(LS[9]+.05+k*.42,190+20*k,.8*(1-.2*k)) for k in range(4)]; vroom(le-.1,1.1,.8); buzzer(le+.95); pop(w(9,'call')-.04,430,.9)
[thud(z,.25) for z in (LS[10]+.02,w(10,'look')-.1,w(10,'then')-.1)]; steps(w(10,'then'),END+.3,.34,.9,0); [ding(END+.2+k*.07,79+(0,4,7,12)[k],.8) for k in range(4)]; pop(END+.42,330,1.0)
