def chime(t,g=1): [ding(t+k*.16,(79,76,72)[k],.5*g) for k in range(3)]
def babble(a,b,g=1): noise(a,b,250,900,.018*g,.4,.4,.5)
[babble(LS[i],LS[i+1]) for i in (0,3,5,8,10)]; chime(.12,.8)
g=w(0,'gone'); steps(.5,g-.2,.33,.7,0); pop(g-.02,300,1.0); f=w(1,'stay'); thud(LS[1]+.02,.35); ding(LS[1]+.10,91,.7); whoosh(f-.18,.25,.8); pop(f+.1,260,.7)
for k in range(12): t=LS[2]+.1+k*.27; t<LS[3]-.2 and pop(t,(330,250)[k%2],.35)
buzzer(w(2,'missing')+.05)
lo=w(3,'look'); [whoosh(lo+k*.6,.2,.4) for k in range(2)]; mo=w(3,'mom'); [pop(mo+.35+k*.08,330+60*k,.7) for k in range(3)]; h=w(3,'her',1); [ding(h+.30+k*.06,84+(0,4,7)[k],.6) for k in range(3)]
f=w(4,'find'); steps(f-.05,f+.5,.13,.9,0); n=w(4,'name'); pop(n-.12,430,1); ding(n+.35,86,.6)
p=w(5,'perfect'); steps(LS[5]+.05,p,.15,.9,0); [ding(p+k*.07,81+(0,5)[k],.6) for k in range(2)]; [tone(w(5,'because')-.28+k*.0,(1050,),.09,.03) for k in range(1)]; pop(w(5,'stay')-.03,360,.8)
lo=w(6,"i'm"); [pop(x-.05,300+60*k,.8) for k,x in enumerate((lo,w(6,'this'),w(6,'and')))]; chime(w(6,'and')+1.15,.8) if w(6,'and')+1.6<LS[7] else ding(w(6,'and')+.7,84,.5)
nv=w(7,'never'); pop(LS[7]+.18,340,.9); whoosh(LS[7]+.15,.4,.7); buzzer(w(7,'car')+.30); noise(LS[7],LS[8],60,300,.05,.3,.3)
pop(LS[8]+.08,280,.9); buzzer(w(8,'anyone')+.35); pop(w(8,'even'),420,1.0)
p=w(9,'phone'); pop(w(9,'full')-.03,330,.9); [ding(p-.05+k*.09,(72,74,76,79,76,79,81,84)[k],.6) for k in range(8)]
p=w(10,'pick'); steps(LS[10]+.05,p-.05,.17,.8,0); m=w(10,'meeting'); pop(m-.03,360,1); [ding(m+.5+k*.07,84+(0,4,7)[k],.6) for k in range(3)]
c1,c2=w(11,'call')-.12,w(11,'ask')-.12; [whoosh(z-.16,.28,.8) for z in (c1,c2)]; [thud(z,.25) for z in (LS[11]+.02,c1,c2)]; steps(c2+.5,c2+1.05,.13,.9,0); [ding(c2+1.05+k*.07,79+(0,4,7,12)[k],.8) for k in range(4)]; pop(END+.42,330,1.0)
