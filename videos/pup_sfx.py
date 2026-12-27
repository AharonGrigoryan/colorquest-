Q=T
tick=lambda t,g=1: tone(t,(2100,3300),.018,.030*g)
def low(t,g=1): x=X(.9); add(fx,np.sin(2*np.pi*np.cumsum(38+60*np.exp(-x*16))/SR)*np.exp(-x*5),t,.55*g)
def heart(t,g=1): low(t,.42*g); low(t+.17,.28*g)
def jing(t,g=1,n=5): [add(fx,(np.sin(2*np.pi*f*X(.25))+.5*np.sin(2*np.pi*f*1.51*X(.25)))*np.exp(-X(.25)*26),t+rg.uniform(0,.09)+i*.035,.045*g*rg.uniform(.5,1),rg.uniform(-.3,.4)) for i,f in enumerate(rg.uniform(3200,5600,n))]
def bird(t,g=1,p=0): [add(fx,np.sin(2*np.pi*np.cumsum(f0+f1*np.sin(np.pi*X(.09)/.09))/SR)*np.sin(np.pi*X(.09)/.09)**2,t+i*.12,.020*g,p) for i,(f0,f1) in enumerate(((3300,900),(3700,700),(3100,1100))[:rg.integers(2,4)])]
def growl(a,b,g): d=b-a; x=X(d); f=np.cumsum(62+10*np.sin(2*np.pi*1.7*x))/SR; add(fx,bp(np.sign(np.sin(2*np.pi*f))*(.6+.4*np.sin(2*np.pi*23*x))+.5*rg.standard_normal(len(x)),45,420)*env(d,.10,.12),a,g)
def snap(t,g=1): x=X(.12); add(fx,bp(nz(.12),900,9000)*np.exp(-x*75),t,.50*g); thud(t,.35*g)
# evening park
noise(0,Q['trick'],300,1800,.016,.05,.10,.5); [bird(t,g,p) for t,g,p in ((.35,.8,-.6),(2.05,.9,.6),(3.5,1,-.5),(5.7,.8,.5),(8.0,.9,-.6))]
jing(.02,1.0); jing(.95,.7); jing(Q['two']+.15,.8); jing(Q['two']+.95,.5); whoosh(Q['go']-.12,.24,.45); whoosh(Q['two']-.12,.26,.5); whoosh(Q['sad']-.1,.22,.4); drip(Q['sad']+.42,.9); whoosh(Q['photo']-.12,.30,.75); pop(Q['photo']+.06,520,.45); ding(Q['photo']+.62,91,.35); pop(w(3,'little')-.05,600,.35)
whoosh(Q['love']-.1,.24,.4); [pop(w(4,'loves')-.04+i*.09,480+70*i,.36) for i in range(5)]; [heart(Q['reach']+.08+i*g_,.42+.22*i) for i,g_ in ((0,0),(1,.52),(2,.47))]; noise(Q['reach'],Q['trick']-.02,200,1200,.030,.9,.02)
# colour drains
low(Q['trick']-.10,.62); thud(Q['trick']-.10,.35); whoosh(Q['trick']-.12,.60,.50,0); tone(Q['trick']-.08,(116,123),.40,.025); low(w(5,'trick',0,1),.45); noise(Q['trick'],Q['grown'],90,520,.045,.15,.15,.4); noise(Q['trick'],Q['grown'],700,2200,.010,.3,.15,.5)
fr=w(6,'fear'); growl(Q['fear'],fr+.22,.20); low(Q['fear']-.05,.4); whoosh(fr+.05,.6,.95); noise(fr+.10,fr+.60,250,2600,.075,.08,.40)
kd=w(6,'kindness'); whoosh(Q['kind']+.05,.42,.6); clay_(kd-.03,.45,1900); jing(kd-.02,1.2,6); low(kd-.05,.22); creak(kd+.55,kd+1.05); [heart(kd+.62+i*.40,.6) for i in range(2)]
k1=w(7,'one'); heart(Q['rule']-.02,.35); snap(k1-.05,.60); jing(k1+.02,.8,7); whoosh(k1+.02,.45,.35,0); [ding(k1+.03+i*.07,79+(0,5,9)[i],.45) for i in range(3)]
g2=w(8,'grownups',1); whoosh(Q['grown']-.12,.28,.6); noise(Q['grown'],Q['back'],300,1800,.014,.05,.15,.5); bird(Q['grown']+.5,.8,.5); pop(Q['grown']+.12,430,.7); whoosh(g2-.30,.42,.55); pop(g2+.08,560,.5); [ding(w(8,'help')-.04+i*.07,84+(0,7)[i],.6) for i in range(2)]
whoosh(Q['kids']-.1,.26,.6); buzzer(w(8,'kids',0,1)-.12); thud(w(8,'kids')-.04,.3)
noise(Q['back'],Q['run']+.3,90,520,.045,.1,.3,.4); steps(w(9,'steps'),w(9,'back',0,1),.24,.95,0); heart(Q['back']-.05,.35); heart(Q['back']+.98,.55)
kn=w(9,'no'); low(kn-.09,.55); thud(kn-.09,.55); whoosh(kn+.18,.5,.8,0)
steps(Q['run']+.03,Q['hug']-.04,.118,.45,0); whoosh(Q['run']-.05,.95,.25); noise(Q['run']+.2,Q['home2'],300,1800,.016,.4,.2,.5); thud(Q['hug']+.04,.2); [ding(Q['hug']+.05+i*.06,76+(0,3,8,12)[i],.55) for i in range(4)]; bird(Q['hug']+.7,.9,-.4)
crickets(Q['home2']+.2,DUR-.3,.7); noise(Q['home2'],DUR,100,500,.014,.3,.3); pop(w(11,'help')-.05,430,.35)
