def paper(t,g=1): d=.34; x=X(d); add(fx,bp(nz(d),900,6500)*np.sin(np.pi*x/d)**1.5*(.6+.4*rg.random(len(x))),t,.16*g)
def low(t,g=1): x=X(.9); add(fx,np.sin(2*np.pi*np.cumsum(38+60*np.exp(-x*16))/SR)*np.exp(-x*5),t,.55*g)
def crash(t):
    x=X(.5); add(fx,bp(nz(.5),1500,9000)*np.exp(-x*26),t,.42); thud(t,.45)
    for i in range(9): f=rg.uniform(2100,5200); y=X(.35); add(fx,np.sin(2*np.pi*f*y)*np.exp(-y*rg.uniform(14,30)),t+i*.028*rg.uniform(.6,1.4),.10*rg.uniform(.4,1),rg.uniform(-.4,.4))
for _q in ('paper','low','pop','thud','tone','ding','whoosh'): globals()[_q]=(lambda g:lambda t,*k:g(R(t),*k))(globals()[_q])
_st=steps; steps=lambda a,b,*k:_st(R(a),R(b),*k)
_pp,_pd,_pl,_pt=paper,pop,low,ding
crash(.30); pop(.95,380,.8); paper(3.15,1.2); pop(3.55,300,.7); thud(3.65,.8); low(3.66,.6); [pop(k,460,.7) for k in (4.85,)]; [ding(5.7+i*.28,84+(0,4,7)[i],.35) for i in range(3)]
for k in (7.4,12.3,16.1): paper(k-.02,1.3); pop(k+.13,300,.6)
[pop(k,f,.7) for k,f in ((7.65,420),(8.6,340),(9.0,460),(10.8,500),(12.55,420),(13.7,320),(13.45,500),(14.2,620))]; steps(12.8,14.6,.45,.4,1); [ding(10.9+i*.07,79+(0,5,9)[i],.4) for i in range(3)]
[tone(16.85+i*.17,(175,),.13,.16) for i in (0,1)]; ding(16.9,91,.5); low(17.2,.4); pop(17.2,520,.6); low(18.05,.9); [tone(18.05+i*.15,(175,),.11,.14) for i in (0,1)]; whoosh(19.4,.4,.8,0)
[low(k,.35) for k in (19.8,20.0,20.6,20.8)]; pop(19.8,260,.6); steps(20.45,21.2,.26,.5,1); pop(21.25,460,.7); pop(22.75,520,.7); [ding(23.3+i*.28,84+(0,4,7)[i],.4) for i in range(3)]
paper(24.35,1.6); [pop(24.4+k,380,.35) for k in (.25,.75,1.45,1.95)]; thud(26.85,.5)
# 16 տարեկան (նոր ժամանակներով)
N16=lambda t:t-34.1+24.4 if t>=33.7 else t-18.4+16.1
paper(N16(26.88),1.3); pop(N16(27.03),300,.6); pop(N16(27.35),420,.7); pop(N16(28.45),500,.7); pop(N16(29.8),260,.6); [low(N16(k),.35) for k in (29.8,30.0,30.6,30.8)]; pop(N16(30.1),620,.7); [ding(N16(30.1+i*.09),88+(0,3)[i],.3) for i in (0,1)]
noise(31.3,32.6,60,380,.10,.5,.5); pop(N16(32.3),520,.7); [ding(N16(32.8+i*.28),84+(0,4,7)[i],.4) for i in range(3)]; crickets(27.3,33.8,.5)
