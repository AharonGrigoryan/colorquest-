from cast2 import *
import random as R_
def swing(c,x,t,a=0):
    for q in (-190,190): c.drawLine(x+q,-470,x+q-60,0,S(INK,28)); c.drawLine(x+q,-470,x+q+60,0,S(INK,28)); c.drawLine(x+q,-470,x+q-60,0,S('#e0533a',16)); c.drawLine(x+q,-470,x+q+60,0,S('#e0533a',16))
    c.drawLine(x-200,-470,x+200,-470,S(INK,30)); c.drawLine(x-200,-470,x+200,-470,S('#ffd23f',18))
    for i,q in enumerate((-90,90)): g=a*math.sin(t*2.2+i*1.3)*60; [c.drawLine(x+q+e,-468,x+q+e+g,-120,S(INK,8)) for e in (-34,34)]; shp(c,rr(x+q-46+g,-126,92,16,5),'#4b8fd0',6,.15)
def play_(c):
    r=R_.Random(5); shp(c,sm([(330,0),(340,-40),(480,-70),(700,-300),(770,-330),(800,-300),(700,-190),(560,-30),(520,0)],True),'#ffd23f',9,.16,.12,(-8,-14)); [c.drawLine(x,-330,x,0,S(INK,24)) or c.drawLine(x,-330,x,0,S('#3fa35a',13)) for x in (790,880)]; [c.drawLine(790,-60-k*62,880,-60-k*62,S(INK,18)) or c.drawLine(790,-60-k*62,880,-60-k*62,S('#3fa35a',9)) for k in range(5)]; shp(c,rr(740,-346,170,22,5),'#e0533a',7,.15)
    # bench
    shp(c,rr(-1010,-130,320,20,5),'#b9763f',7,.15,0,(0,-6),T_WOOD); [shp(c,rr(-1010,-230+k*38,320,22,5),'#b9763f',7,.15,0,(0,-6),T_WOOD) for k in range(2)]; [shp(c,rr(q,-210,18,210,3),'#5a6b78',6,.15) for q in (-990,-728)]
    for _ in range(120): tuft(c,r.uniform(-1500,1500),r.uniform(-4,4),r.uniform(.35,.6),r,['#5fae4f','#4b9a44','#74c05c'])
PLY=Spr(3000,520,1500,470,play_,1.0)
def park(c,t,cx,cy,z,chars=None,top_=None,over=None,back=None,gray=0,sw=.5):
    c.drawRect(skia.Rect.MakeWH(W,H),F('#58b4e6')); c.save(); cam(c,cx,cy,z); c.drawRect(skia.Rect.MakeLTRB(-6000,-4000,6000,60),skia.Paint(Shader=grad(-1780,-280,'#58b4e6','#a9dcf1','#e6f5ee'))); BGD.draw(c,cx*.25,20,1.2,1.2); CLD.draw(c,cx*.5-260+t*13,-1500,1.2); CLD.draw(c,cx*.5+420+t*9,-1720,.9); SO.draw(c,0,20,1.4,1.3); TREE.draw(c,-1330,14,.95); back and back(c); swing(c,-330,t,sw); PLY.draw(c); ED.draw(c,0,26,1.2)
    if gray: c.drawRect(skia.Rect.MakeLTRB(-6000,-4000,6000,40),F('#23204a',gray))
    chars and chars(c); top_ and top_(c); c.restore(); over and over(c)
IDLE=dict(na=10,na2=24,fa=-8,fa2=10)
def puppy(c,x,y,s,t=0):
    c.save(); c.translate(x,y); c.scale(s,s); limb(c,[(-60,-60),(-92,-92+10*math.sin(t*12))],16,'#c98a4a',5); [shp(c,rr(q,-46,24,48,9),'#c98a4a',6,.1) for q in (-56,24)]; shp(c,sm([(-70,-30),(-66,-84),(0,-96),(54,-80),(56,-30)],True),'#d99a58',6,.18,.12,(-8,-8)); shp(c,ell(62,-122,48,42),'#d99a58',6,.16,.1,(-7,-6)); shp(c,sm([(26,-156),(4,-140),(8,-88),(30,-94),(38,-130)],True),'#8a5a34',6,.15); [c.drawOval(skia.Rect.MakeLTRB(q-5,-136,q+5,-118),F(INK)) for q in (56,86)]; shp(c,ell(98,-108,12,9),INK,0,0); c.drawPath(sm([(72,-94),(84,-88),(96,-94)]),S(INK,5)); c.restore()
def leash(c,h): c.drawPath(sm([(h[0],h[1]),(h[0]+26,h[1]+90),(h[0]-10,h[1]+150),(h[0]+30,h[1]+190)]),S(INK,16)); c.drawPath(sm([(h[0],h[1]),(h[0]+26,h[1]+90),(h[0]-10,h[1]+150),(h[0]+30,h[1]+190)]),S('#e0533a',7)); c.drawCircle(h[0]+34,h[1]+206,18,S(INK,14)); c.drawCircle(h[0]+34,h[1]+206,18,S('#e0533a',6))
def beepf(c,x,y,s,t,tk,al=0,k=1):
    if k>.02: beep(c,x,y+10*math.sin(t*3.4),s*k,t,tk,al,.3)
BAD=lambda t,**k:dict(na=58+5*math.sin(t*4),na2=78+6*math.sin(t*4),fa=-8,fa2=8,**k)
def s0(c,t):
    h=w(0,'help'); q=w(0,'do'); X=lerp(560,250,ss(0,.7,t))
    def chars(c): man(c,-260,0,dict(tor=3,na=40,na2=84,fa=30,fa2=80) if t<q else dict(tor=-5,na=20,na2=70,fa=-12,fa2=6),DAYK,t=t,face='smile' if t<w(0,'lost') else 'o' if t<q else 'flat'); shp(c,ell(-150,-44,42,42),'#ff6a3a',7,.15,.15,(-6,-6)); man(c,X,0,walk(t,9) if t<.7 else dict(na=52,na2=86,fa=20,fa2=30),MANN,t=t,face='worry' if t<h-.2 else 'smile',fl=-1,hold=leash)
    def top_(c):
        if t<h-.3: k=pop_(t,w(0,'i')-.1); bubble(c,60,-700,"I lost my puppy!",k,64,tail=(140,180)); k>.3 and (shp(c,ell(-150,-905,128*k,128*k),'#fff4d6',12,.07,0,(-9,-12)),puppy(c,-162,-850,.92*k,t))
        elif t<q-.3: bubble(c,40,-690,"Will you help me?",pop_(t,h-.3),64,tail=(150,170))
        k=pop_(t,q); k>0 and (c.save(),c.translate(-240,-575),c.rotate(8*math.sin(t*6)),c.scale(k,k),text(c,'?',0,90,280,'#ffd83a','luckiest-guy',out=44,ink=INK),c.restore())
    park(c,t,20,-350,1.02,chars,top_)
def s1(c,t):
    a=LS[1]; st=w(1,'time'); al=1-ss(st-.15,st,t); k=pop_(t,a+.02)
    def chars(c): man(c,350,0,dict(na=52,na2=86,fa=20,fa2=30),MANN,t=0,face='smile',fl=-1,hold=leash); c.drawRect(skia.Rect.MakeLTRB(-6000,-4000,6000,40),F('#23204a',.38)); spot(c,-230,t); man(c,-230,0,dict(na=24,na2=8,fa=-24,fa2=-8),DAYK,t=t,face='o' if t<st else 'flat')
    dx=6*math.sin(t*50)*al; park(c,t,-60+dx,-345,1.1,chars,lambda c:(beepf(c,-230,-800,1.5,t,talk(t),al,k),[c.drawCircle(-150+i*34,-478-i*26,9+i*5,F('#ffffff')) or c.drawCircle(-150+i*34,-478-i*26,9+i*5,S(INK,6)) for i in range(3)] if t>st else None,bubble(c,130,-640,'Hmm...',pop_(t,st+.35),74,tail=(-40,10)) if t>st+.3 else None),gray=.38,sw=0)
def spot(c,x,t,k=1): u=.5+.5*math.sin(t*7); c.drawOval(skia.Rect.MakeLTRB(x-120*k,-20*k,x+120*k,20*k),S(INK,20)); c.drawOval(skia.Rect.MakeLTRB(x-120*k,-20*k,x+120*k,20*k),S(mix('#ffd83a','#fff6c0',u),11))
def s2(c,t):
    n=w(2,'they'); a=LS[2]
    if t<n-.12: park(c,t,30,-360,1.05,lambda c:(man(c,-210,0,dict(na=60,na2=84,fa=10,fa2=20),MANN,t=t,face='worry',hold=None),man(c,190,0,dict(na=60,na2=130,fa=-6,fa2=10),L3,t=t,face='smile',fl=-1)),lambda c:(bubble(c,-105,-690,"Can you help me?",pop_(t,w(2,'ask')-.4),60,tail=(-50,150)),check(c,330,-560,88*pop_(t,w(2,'grownups',1)))),lambda c:pill(c,'GROWN-UP ASKS GROWN-UP',540,220,50,'#b9f5b0',k=pop_(t,w(2,'other')-.05)))
    else: park(c,t,30,-360,1.05,lambda c:(man(c,250,0,BAD(t),MANN,t=t,face='smile',fl=-1),man(c,-170,0,dict(tor=-4,na=20,na2=60,fa=-12,fa2=4),DAYK,t=t,face='flat')),lambda c:(bubble(c,130,-690,"Help me, kid!",pop_(t,n-.05),60,tail=(110,150)),xmark(c,40,-330,120*pop_(t,w(2,'not',0)))),lambda c:pill(c,'GROWN-UP ASKS A KID',540,220,50,'#ff9a7a',k=pop_(t,w(2,'ask',1)-.05)))
CUTS=[w(2,'they')-.12]
def candy(c): [shp(c,poly([(s_*34,0),(s_*78,-30),(s_*78,30)]),'#ffd23f',7,.1) for s_ in (-1,1)]; shp(c,ell(0,0,46,40),'#ff5a8a',8,.15,.15,(-7,-7)); c.drawPath(sm([(-30,-14),(0,6),(30,-14)]),S('#ffffff',9))
def gift(c): shp(c,rr(-62,-44,124,100,6),'#7a5fc0',8,.15,.12,(-8,-8)); c.drawRect(skia.Rect.MakeLTRB(-12,-44,12,56),F('#ffd23f')); shp(c,rr(-72,-66,144,32,6),'#8f74d8',8,.12); c.drawRect(skia.Rect.MakeLTRB(-12,-66,12,-34),F('#ffd23f')); [shp(c,ell(s_*28,-84,27,17),'#ffd23f',7,.12) for s_ in (-1,1)]
def s3(c,t):
    n=w(3,'nice'); X=[(w(3,'candy'),-330,candy),(w(3,'gift'),0,gift),(w(3,'ride'),330,lambda c:car(c,0,60,.46,'#3fa35a',0))]
    def top_(c):
        for i,(t0,x,f) in enumerate(X):
            k=pop_(t,t0-.08)
            if k>.02: c.save(); c.translate(x*1.0,-700+12*math.sin(t*4+i)); c.scale(k,k); shp(c,ell(0,0,140,140),'#fff4d6',12,.07,0,(-9,-12)); f(c); c.restore(); xmark(c,x+86,-800+12*math.sin(t*4+i),44*pop_(t,t0+.35))
        if t<X[0][0]-.3: heart(c,120,-560,1.0*pop_(t,n-.05)*0); [c.drawLine(math.cos(q)*r0,-370+math.sin(q)*r0,math.cos(q)*(r0+44),-370+math.sin(q)*(r0+44),S('#ffd83a',13)) for q in [i*math.pi/4+t for i in range(8)] for r0 in [150] if n-.1<t]
    park(c,t,0,-370,1.0,lambda c:man(c,0,0,dict(na=60,na2=100+16*math.sin(t*9),fa=-50,fa2=-90) if t<X[0][0]-.3 else dict(na=70,na2=95,fa=-60,fa2=-100),MANN,t=t,face='happy'),top_)
def foot(c,x,y,k): 
    if k>.02: c.save(); c.translate(x,y); c.scale(k,k); shp(c,ell(0,0,54,54),'#ffd83a',9,.08); c.restore()
def s4(c,t):
    a=LS[4]; th=w(4,'three'); T3=[w(4,'three'),w(4,'big'),w(4,'steps')]; T3=[th-.02,th+.36,th+.72]; n=sum(t>=x for x in T3); f=0 if n==0 else ss(T3[n-1],T3[n-1]+.22,t); X=60-(max(0,n-1)+f if n else 0)*170; hop=0 if n==0 else 40*math.sin(math.pi*min(1,(t-T3[n-1])/.22))
    def top_(c):
        for i in range(3):
            k=pop_(t,T3[i]); k>0 and (c.save(),c.translate(60-170*(i+1),-510),c.scale(k,k),shp(c,ell(0,0,66,66),'#ffd83a',10,.08),text(c,str(i+1),0,33,92,INK,'montserrat'),c.restore())
        arrow(c,[(10,-650),(-180,-690),(-420,-650)],lin(a+.15,a+.6,t)); beepf(c,-20,-985,1.05,t,talk(t))
    park(c,t,-60,-360,1.02,lambda c:(man(c,360,0,BAD(t),MANN,t=t,face='flat',fl=-1),man(c,X,-hop,dict(tor=-6,na=56,na2=118,fa=48,fa2=110,nl=12,fl=-14),DAYK,t=t,face='flat')),top_,sw=.2)
def s5(c,t):
    n=w(5,'no'); i_=w(5,'i')
    def top_(c):
        if t<i_-.1: k=pop_(t,n-.05); k>0 and [c.drawLine(-150+math.cos(q)*350,-690+math.sin(q)*225,-150+math.cos(q)*450,-690+math.sin(q)*300,S('#ff6a4a',18)) for q in [j*math.pi/6 for j in range(12)]]; bubble(c,-150,-690,'NO!',k*(1+.05*math.sin(t*30)*(t<n+.4)),170,'#ffd9cf',tail=(-50,120))
        else: bubble(c,-10,-700,'',pop_(t,i_-.1),74,'#d6f7cd',tail=(-150,200),lines=["I have to ask","my mom first!"])
    sh=8*math.sin(t*55)*(1 if n<t<n+.3 else 0); park(c,t,-10+sh,-360,1.06,lambda c:(man(c,330,0,BAD(t) if t<n else dict(tor=-8,na=30,na2=110,fa=20,fa2=100),MANN,t=t,face='smile' if t<n else 'o',fl=-1),man(c,-230,0,dict(tor=-3,na=74,na2=96) if t>n-.1 else IDLE,DAYK,t=t,face='yell' if t>n-.1 and (t<n+.6 or t>i_-.1) else 'flat')),top_,sw=.2)
def s6(c,t):
    y=w(6,'your'); ck=w(6,'check'); ev=w(6,'every')
    if t<ck-.12: park(c,t,30,-360,1.05,lambda c:(man(c,280,0,BAD(t),MANN,t=t,face='happy',fl=-1),man(c,-200,0,dict(tor=-3,na=20,na2=60,fa=-10,fa2=6),DAYK,t=t,face='flat')),lambda c:(bubble(c,100,-690,"Your mom sent me!",pop_(t,y-.05),62,tail=(140,160)),(lambda k:k>0 and (c.save(),c.translate(-190,-520),c.scale(k,k),text(c,'?',0,60,190,'#ffd83a','luckiest-guy',out=36,ink=INK),c.restore()))(pop_(t,y+.6))))
    else:
        k=pop_(t,ck+.05)
        def over(c): lens2(c,800,560,215,pop_(t,ck+.25),lambda c:(c.translate(-10,28),c.scale(1.5,1.5),head(c,MOM,'happy' if talk(t)>.2 else 'smile',t)),'#e3c9ef'); pill(c,'CHECK FIRST',540,220,64,'#b9f5b0',k=k); check(c,940,720,70*pop_(t,ev))
        def ph(c,h): c.save(); c.translate(h[0]-4,h[1]-30); c.rotate(-14); shp(c,rr(-24,-46,48,92,9),'#33363c',6,.1); c.restore()
        park(c,t,-60,-345,1.12,lambda c:man(c,-220,0,dict(na=70,na2=142),DAYK,t=t,face='o' if t<ev else 'happy',hold=ph),lambda c:[c.drawArc(skia.Rect.MakeLTRB(-90-r,-370-r,-90+r,-370+r),-70,80,False,S('#ffd83a',13,1-u)) for i in range(3) for u in [((t*1.5+i/3)%1)] for r in [40+120*u]],over)
CUTS.append(w(6,'check')-.12)
def s7(c,t):
    a=LS[7]; nv=w(7,'never'); ca=w(7,'car'); no=w(7,'not')
    def back(c): pass
    def chars(c): shp(c,rr(-1600,-26,3200,56,0),'#8a8276',8,.1); car(c,250,8,1.12,'#3fa35a',0,-1,drv=(MANN,'smile')); man(c,-330 if t<ca else lerp(-330,-430,ss(ca,ca+.4,t)),0,dict(tor=-6,na=80,na2=92,fa=70,fa2=88,nl=8,fl=-12),DAYK,t=t,face='flat' if t<no else 'yell')
    park(c,t,-40,-350,.98,chars,lambda c:(bubble(c,170,-540,"Hop in!",pop_(t,a+.05)*(1-ss(ca-.1,ca,t)),64,tail=(20,90)),xmark(c,250,-130,190*pop_(t,ca-.05)),beepf(c,-330,-840,1.35,t,talk(t))))
def s8(c,t):
    a=LS[8]; tr=w(8,'trust'); tl=w(8,'tell'); u=ss(a,tr-.1,t); X=lerp(-420,40,u)
    def chars(c): man(c,300,0,dict(tor=6,na=66,na2=96,fa=56,fa2=88) if t>tr-.2 else dict(na=30,na2=70),MOM,t=t,face='smile' if t<tl else 'worry' if t<tl+.8 else 'smile',fl=-1); man(c,X,0,walk(t,15) if u<.98 else dict(tor=3,na=74,na2=100,fa=60,fa2=88),DAYK,t=t,face='o' if t<tl else 'yell' if talk(t)>.25 else 'flat'); u<.95 and [c.drawLine(X-130-i*20,-120-i*60,X-230-i*20,-120-i*60,S('#ffffff',9,.8)) for i in range(3)]
    def top_(c):
        k=pop_(t,tl-.05)
        if k>.02:
            c.save(); c.translate(-90,-640); c.scale(k,k); [shp(c,ell(60+q*26,170+q*34,20-q*4,18-q*4),'#ffffff',7,.05) for q in range(2)]; shp(c,rr(-240,-140,480,280,70),'#ffffff',10,.06,0,(0,-10)); c.save(); c.translate(-120,14); c.scale(1.05,1.05); head(c,MANN,'smile',t); c.restore(); puppy(c,96,76,.95,t); c.restore()
        heart(c,190,-560,1.3*pop_(t,tr)*(1 if t<tl-.1 else 0))
    park(c,t,40,-355,1.05,chars,top_)
def s9(c,t):
    a=LS[9]; k0=w(9,'keep'); se=w(9,'secret'); tl=w(9,'tell')
    if t<tl-.12: park(c,t,30,-360,1.05,lambda c:(man(c,260,0,dict(na=96,na2=172,fa=-6,fa2=8),MANN,t=t,face='flat',fl=-1),man(c,-200,0,dict(tor=-3,na=20,na2=60,fa=-10,fa2=6),DAYK,t=t,face='flat' if t<se else 'worry')),lambda c:(bubble(c,60,-700,"It's our secret...",pop_(t,k0-.05),62,tail=(150,170)),xmark(c,60,-700,120*pop_(t,se+.1))))
    else: park(c,t,20,-360,1.02,lambda c:(man(c,385,0,dict(na=30,na2=60),DAD,t=t,face='smile',fl=-1),man(c,170,0,dict(tor=5,na=60,na2=92,fa=50,fa2=84),MOM,t=t,face='smile',fl=-1),man(c,-110,0,dict(na=72,na2=104,fa=60,fa2=90),DAYK,t=t,face='yell' if talk(t)>.25 else 'smile')),lambda c:(bubble(c,-130,-600,"I have to tell you...",pop_(t,tl),58,'#d6f7cd',tail=(10,150)),check(c,330,-640,84*pop_(t,w(9,'away')))))
CUTS.append(w(9,'tell')-.12)
def s10(c,t):
    a=LS[10]; f=w(10,'for')
    def top_(c): [heart(c,20+90*math.sin(i*2.1+t),-520-((t*.35+i/5)%1)*420,(.9+.4*(i%2))*math.sin(math.pi*((t*.35+i/5)%1)),1) for i in range(5)]
    park(c,t,20,-300,lerp(1.2,1.34,ss(a,LS[11],t)),lambda c:(man(c,140,0,dict(tor=13,na=58,na2=104,fa=48,fa2=96),MOM,t=t,face='happy',fl=-1),man(c,-60,0,dict(tor=4,na=74,na2=108,fa=62,fa2=98),DAYK,t=t,face='happy')),top_)
def s11(c,t):
    a=LS[11]; nm=w(11,'name'); fv=w(11,'five'); al=w(11,'always'); c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=grad(0,H,'#5ec6b8','#3f9fc4')))
    for i in range(16): c.save(); c.translate(540,760); c.rotate(i*22.5+t*8); c.drawPath(poly([(0,0),(-120,-1700),(120,-1700)]),F('#ffffff',.12)); c.restore()
    GR={**L4,'top':'#d2698a'}
    P=[(MOM,'MOM',270,560),(DAD,'DAD',540,500),(GR,'GRANDMA',810,560),(L2,'TEACHER',390,960),(L3,'AUNT',690,960)]
    for i,(st,nm_,x,y) in enumerate(P):
        k=pop_(t,fv-.25+i*.24)
        if k>.02: c.save(); c.translate(x,y+8*math.sin(t*3+i)); c.scale(k,k); shp(c,ell(0,0,138,138),'#fff4d6',12,.07,0,(-9,-12)); c.save(); c.translate(-6,12); c.scale(1.12,1.12); head(c,st,'happy' if t>al else 'smile',t+i); c.restore(); shp(c,ell(-104,-104,42,42),'#ffd83a',8,.08); text(c,str(i+1),-104,-83,58,INK,'montserrat'); c.restore(); pill(c,nm_,x,y+172+8*math.sin(t*3+i),36,'#ffffff',k=k)
    k=pop_(t,a+.02); c.save(); c.translate(540,150); c.scale(.92,.92); beepf(c,0,0,1.0,t,talk(t),0,k); c.restore()
CUTS+=[w(12,'say')-.12,w(12,'go')-.12]
def s12(c,t):
    if t<CUTS[-2]: park(c,t,-60,-330,1.2,lambda c:man(c,-140,0,dict(na=70,na2=142),DAYK,t=t,face='o',hold=lambda c,h:(c.save(),c.translate(h[0]-4,h[1]-30),c.rotate(-14),shp(c,rr(-24,-46,48,92,9),'#33363c',6,.1),c.restore())))
    elif t<CUTS[-1]: park(c,t,-60,-350,1.12,lambda c:man(c,-190,0,dict(tor=-3,na=74,na2=96),DAYK,t=t,face='yell'),lambda c:bubble(c,-60,-640,'NO!',pop_(t,CUTS[-2]+.05),160,'#ffd9cf',tail=(-70,90)))
    else:
        u=ss(CUTS[-1],CUTS[-1]+.75,t); X=lerp(-460,-60,u); park(c,t,40,-350,1.04,lambda c:(man(c,330,0,dict(na=70,na2=100,fa=-10,fa2=10),DAD,t=t,face='happy',fl=-1),man(c,170,0,dict(tor=10,na=60,na2=96,fa=50,fa2=88),MOM,t=t,face='happy',fl=-1),man(c,X,0,walk(t,15) if u<.98 else dict(tor=4,na=74,na2=106,fa=62,fa2=96),DAYK,t=t,face='happy')),lambda c:(heart(c,60,-520-20*math.sin(t*4),1.6*pop_(t,CUTS[-1]+.8)),),lambda c:pill(c,'NAME YOUR 5 GROWN-UPS',540,1440,54,'#ffd83a',k=pop_(t,END+.42)))
if __name__=='__main__': run([s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12],CUTS)
