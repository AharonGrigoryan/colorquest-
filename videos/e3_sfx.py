def birds(a,b,g=1):
    t=a+.1
    while t<b: x=X(.09); add(fx,np.sin(2*np.pi*np.cumsum(rg.uniform(2600,3600)*(1+.25*np.sin(2*np.pi*11*x)))/SR)*np.sin(np.pi*x/.09),t,.024*g,rg.uniform(-.6,.6)); t+=rg.uniform(.3,.8)
[birds(LS[a],LS[b]) for a,b in ((0,1),(2,5),(8,11))]; birds(LS[12],DUR-.3)
x=X(.12); [add(fx,bp(nz(.12),300,2200)*np.exp(-x*30),t0,g_) for t0,g_ in ()]
steps(.05,.7,.2,.8,0); pop(w(0,'i')-.08,300,.8); pop(w(0,'help')-.28,340,.8); pop(w(0,'do')-.02,420,1)
st=w(1,'time'); [alarm(LS[1]+.02+k*.33,.2) for k in range(6) if LS[1]+.02+k*.33<st-.18]; whoosh(st-.2,.3,.7,0); thud(st+.02,.25); pop(st+.37,300,.7)
pop(w(2,'ask')-.38,320,.8); [ding(w(2,'grownups',1)+.06+k*.07,81+(0,5)[k],.6) for k in range(2)]; n=w(2,'they'); whoosh(n-.28,.28,.7); pop(n-.02,250,.8); buzzer(w(2,'kids')+.35)
[pop(w(3,q)-.06,300+80*k,.9) for k,q in enumerate(('candy','gift','ride'))]; [ding(w(3,'nice')+k*.05,88+k*3,.4) for k in range(3)]; buzzer(w(3,'ride')+.45)
th=w(4,'three'); [thud(th+.16+k*.36,.28) or pop(th+k*.36,280+60*k,.8) for k in range(3)]
n=w(5,'no'); whoosh(n-.25,.25,1.0); thud(n-.03,.35); pop(w(5,'i')-.08,340,.8)
y=w(6,'your'); pop(y-.04,300,.8); pop(y+.62,420,.7); ck=w(6,'check'); [tone(ck-.10+k*.5,(440,480),.32,.022) for k in range(2)]; pop(ck+.27,360,.8); [ding(w(6,'every')+.05+k*.07,81+(0,5,9)[k],.6) for k in range(3)]
nv=w(7,'never'); noise(LS[7],LS[8],50,240,.09,.2,.3,.3); [tone(LS[7]+.06+k*.17,(410,520),.11,.030) for k in range(2)]; buzzer(w(7,'car')+.36)
tr=w(8,'trust'); steps(LS[8]+.05,tr-.12,.14,1,0); [ding(tr+.05+k*.07,79+(0,4,7)[k],.6) for k in range(3)]; pop(w(8,'tell')-.03,330,.8)
pop(w(9,'keep')-.04,240,.8); buzzer(w(9,'secret')+.45); tl=w(9,'tell'); whoosh(tl-.26,.26,.7); pop(tl,340,.8); ding(w(9,'away')+.1,88,.7)
[ding(LS[10]+.1+k*.28,(76,79,84,79,83,88,84)[k],.38) for k in range(7) if LS[10]+.1+k*.28<LS[11]-.1]
fv=w(11,'five'); [pop(fv-.25+k*.24,300+55*k,.8) or ding(fv-.2+k*.24,76+(0,2,4,7,9)[k],.45) for k in range(5)]
g1,g2=w(12,'say')-.12,w(12,'go')-.12; [whoosh(z-.16,.28,.8) for z in (g1,g2)]; [thud(z,.25) for z in (LS[12]+.02,g1,g2)]; steps(g2+.05,g2+.75,.14,1,0); [ding(g2+.85+k*.07,79+(0,4,7,12)[k],.8) for k in range(4)]; pop(END+.42,330,1.0)
