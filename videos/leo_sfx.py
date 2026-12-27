Q=TT; tick=lambda t,g=1: tone(t,(2100,3300),.018,.030*g)
def low(t,g=1): x=X(.9); add(fx,np.sin(2*np.pi*np.cumsum(38+60*np.exp(-x*16))/SR)*np.exp(-x*5),t,.55*g)
def heart(t,g=1): low(t,.42*g); low(t+.19,.28*g)
noise(0,Q['home'],70,420,.030,.05,.3,.3); noise(0,Q['mapp'],250,900,.014,.4,.4,.5); noise(Q['crowd'],Q['hug'],250,900,.018,.2,.4,.5); noise(Q['crowd'],Q['hug'],70,420,.026,.1,.4,.3)
t=0
while t<Q['home']: (tick(t,1.0) if not Q['stop']<t<Q['stop']+.6 else 0); t+=1
steps(.12,Q['gone']-.1,.49,.42,0); low(Q['gone'],.75); whoosh(Q['gone']-.05,.9,.45,0); steps(Q['walk']+.1,Q['face']-.1,.476,.42,0); noise(Q['walk']+1.0,Q['walk']+1.9,300,2200,.05,.25,.4)
[whoosh(Q['face']+k,.42,.5) for k in (.03,.93,1.88)]; [heart(Q['face']+.1+k*.72,.75) for k in range(4)]
whoosh(Q['mapp']-.1,.3,.7); [pop(Q['mapp']+.12+k*.14,380+90*k,.5) for k in range(2)]; thud(Q['no'],.6); tone(Q['no'],(116,123),.42,.055)
steps(Q['feet']+.02,Q['stop']-.08,.17,1.2,0); thud(Q['stop'],.5); noise(Q['stop'],Q['stop']+.16,1800,5200,.05,.01,.1); noise(Q['door']+.05,Q['door']+.9,280,2400,.10,.12,.2); thud(Q['door']+.88,.5)
steps(Q['mom'],Q['ring']-.1,.365,.8,0); e_=w(5,'everyone'); [low(k,.30) for k in (Q['ring']+.03,e_,e_+.28,e_+.62,w(5,'stranger'))]
[ding(Q['home']+.02+k*.07,84+(0,3,7)[k],.35) for k in range(3)]; whoosh(Q['crowd']-.12,.3,.8); [whoosh(Q['crowd']+k*.36,.36,.55) for k in range(6)]; steps(Q['crowd'],Q['right'],.105,.55,1); [tick(Q['crowd']+k*.09,.9) for k in range(int((Q['right']-Q['crowd'])/.09))]
low(Q['rs'],.32); [ding(Q['rs']+k*.06,79+(0,5,9,12)[k],.38) for k in range(4)]; pop(Q['tag']+.05,420,.5); ding(Q['tag']+.62,96,.4); [ding(w(7,'mom')-.05+k*.07,79+(0,5)[k],.5) for k in range(2)]; [ding(w(7,'kids')-.05+k*.07,84+(0,4)[k],.5) for k in range(2)]
pop(w(8,'full')-.06,340,.9); p=w(8,'phone'); [clay_(p-.12+k*.085,.16,1300+80*k) for k in range(8)]
[ding(Q['spk']-.42+k*.24,(79,72)[k],1.0) for k in range(2)]; noise(Q['spk'],Q['hug']-.2,900,3000,.010,.05,.2); steps(Q['run']+.75,Q['hug'],.25,1.1,0); [tick(k) for k in np.arange(Q['right'],Q['hug'],1.0)]
[tick(Q['hug']+k*.045,.8) for k in range(int((Q['found']-Q['hug'])/.045))]; thud(Q['hug']+.3,.4); [ding(Q['found']+k*.06,76+(0,3,8,12)[k],.6) for k in range(4)]
crickets(Q['home2']+.2,DUR-.4,.7); noise(Q['home2'],DUR,100,500,.014,.4,.6)
