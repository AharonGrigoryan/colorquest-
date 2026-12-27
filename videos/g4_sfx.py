def chime(t,g=1): [ding(t+k*.16,(79,76,72)[k],.5*g) for k in range(3)]
def babble(a,b,g=1): noise(a,b,250,900,.018*g,.4,.4,.5)
babble(0,3.3,1.3); babble(w(1,'he'),LS[2]); babble(w(2,'one'),LS[5]); thud(0,.55); chime(.75,.55); steps(0,.75,.17,.8,0); steps(.2,2.6,.36,.35)
k=w(0,'know'); [pop(k-.05+i*.13,300+70*i,.9) for i in range(2)]
pop(LS[1]+.02,300,.9); buzzer(w(1,'help')+.30); thud(w(1,"won't"),.28); c1=w(1,'he')-.12; whoosh(c1-.16,.28,.8); a=w(1,'ask'); [pop(a-.1+i*.09,330+60*i,.8) for i in range(2)]; pop(w(1,'someone')+.12,260,1.1)
[(pop(LS[2]+.10+i*.30,300+70*i,1.0),thud(LS[2]+.12+i*.30,.22)) for i in range(3)]; c2=w(2,'one')-.14; whoosh(c2-.16,.28,.8); steps(c2,w(2,'stop')-.05,.12,.9,0); thud(w(2,'stop'),.28); ding(w(2,'stop')+.05,91,.35); n=w(2,'inside'); whoosh(n-.28,.4,.8); buzzer(n+.12)
wk=w(3,'worker'); steps(LS[3]+.05,wk,.13,.8,0); [ding(wk+k*.07,81+(0,5)[k],.6) for k in range(2)]; pop(w(3,'name')-.1,430,.5); c3=w(3,'or')-.12; whoosh(c3-.16,.28,.8); m=w(3,'mom'); steps(c3+.05,m,.12,.8,0); [ding(m+k*.07,81+(0,5)[k],.6) for k in range(2)]
pop(w(4,'full')-.12,330,.9); p=w(4,'phone'); pop(p-.10,360,.8); [ding(p-.02+k*.075,(72,74,76,79,76,79,81,84)[k],.45) for k in range(8)]
thud(LS[5]+.02,.5); [ding(w(5,'101')+k*.07,79+(0,4,7,12)[k],.7) for k in range(4)]; c5=w(5,'comment')-.14; whoosh(c5-.16,.28,.8); pop(c5+.02,300,.8); g=w(5,'guide'); [clay_(g+k*.084,.20,1500+90*k) for k in range(5)]; pop(g+.6,520,.9); s_=w(5,'send'); whoosh(s_-.2,.22,.6); [ding(s_+k*.07,84+(0,4,7)[k],.6) for k in range(3)]; pop(END+.42,330,1.0)
