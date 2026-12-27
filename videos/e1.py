from cast2 import *
import random as R_
def shelf(c,x,wd,seed,kind):
    r=R_.Random(seed); shp(c,rr(x,-560,wd,560,6),'#c9b18a',8,.10,0,(-10,0)); shp(c,rr(x+14,-546,wd-28,520,2),'#a88f66',5,.0); pal=['#e0533a','#ffd23f','#4b9bd8','#7a5fc0','#3fa35a','#f08a3c','#f4f1ea','#e97fa5']
    for y in (-420,-290,-160,-30):
        X=x+30
        while X<x+wd-66:
            q=r.choice(pal); k=r.choice(kind); h_=r.uniform(56,96); w_=r.uniform(44,74)
            if X+w_>x+wd-24: break
            if k=='box': shp(c,rr(X,y-h_,w_,h_,4),q,5,.16,.12,(-6,-6)); c.drawRect(skia.Rect.MakeLTRB(X+8,y-h_*.62,X+w_-8,y-h_*.34),F('#ffffff',.85))
            elif k=='bot': shp(c,sm([(X+4,y),(X+4,y-h_*.55),(X+w_*.32,y-h_*.78),(X+w_*.32,y-h_),(X+w_*.68,y-h_),(X+w_*.68,y-h_*.78),(X+w_-4,y-h_*.55),(X+w_-4,y)],True),q,5,.18,.15,(-6,-4)); shp(c,rr(X+w_*.28,y-h_-10,w_*.44,14,3),'#f4f1ea',4,0)
            elif k=='can': shp(c,rr(X,y-62,46,62,8),q,5,.18,.15,(-6,-4)); c.drawRect(skia.Rect.MakeLTRB(X+3,y-44,X+43,y-22),F('#ffffff',.85)); w_=46
            elif k=='fruit': [shp(c,ell(X+18+i*30,y-17-(24 if i==1 else 0),18,18),r.choice(['#e0533a','#f08a3c','#7dbb42','#ffd23f']),4,.2,.15,(-4,-4)) for i in (0,2,1)]; w_=84
            elif k=='ball': shp(c,ell(X+30,y-30,30,30),q,5,.2,.15,(-6,-6)); c.drawPath(sm([(X+4,y-38),(X+30,y-22),(X+56,y-38)]),S('#ffffff',7)); w_=62
            elif k=='bear': teddy(c,X+34,y-2,.52); w_=68
            X+=w_+r.uniform(6,16)
        shp(c,rr(x+4,y,wd-8,16,3),'#dcc7a0',5,.12,0,(0,-5))
def store(c):
    c.save(); c.clipRect(skia.Rect.MakeLTRB(-1800,-1010,1250,0)); c.drawRect(skia.Rect.MakeLTRB(-1800,-1010,1250,0),F('#f3ead6')); c.drawRect(skia.Rect.MakeLTRB(-1800,-760,1250,-700),F('#e8553f')); c.drawRect(skia.Rect.MakeLTRB(-1800,-694,1250,-682),F('#ffd23f')); c.drawRect(skia.Rect.MakeLTRB(-1800,-1010,1250,0),skia.Paint(Shader=grad(-1010,0,('#000000',.14),('#000000',0),('#000000',.05)))); c.restore()
    for x,wd,sd,k,nm,bg in ((-1700,560,1,('box','bot'),'SNACKS','#f08a3c'),(-1040,560,2,('bear','ball','box'),'TOYS','#7a5fc0'),(-380,560,3,('fruit','fruit','can'),'FRUIT','#3fa35a')):
        shelf(c,x,wd,sd,k); [c.drawLine(x+wd/2+q,-1000,x+wd/2+q,-880,S(INK,8)) for q in (-100,100)]; shp(c,rr(x+wd/2-170,-880,340,110,14),bg,8,.12,.1,(0,-12)); text(c,nm,x+wd/2,-804,66,'#ffffff','montserrat')
    for x in range(-1500,1200,420): shp(c,poly([(x-90,-990),(x+90,-990),(x+66,-958),(x-66,-958)]),'#fffbe0',6,0)
    # exterior + door
    shp(c,rr(1250,-1060,60,1062,0),'#d98d63',8,.12,0,(-10,0),T_CLAY); c.drawRect(skia.Rect.MakeLTRB(1240,-560,1322,0),F('#bfe6f5')); shp(c,rr(1236,-580,24,580,2),'#8a949c',6,.15); shp(c,rr(1300,-580,24,580,2),'#8a949c',6,.15); shp(c,rr(1180,-690,200,84,10),'#2f9e4f',8,.12); text(c,'EXIT',1280,-626,62,'#ffffff','montserrat')
    shp(c,rr(-1860,-1060,3180,54,0),'#d9d3c6',8,.12); shp(c,rr(-1860,-1110,3180,54,4),'#8a949c',8,.15); shp(c,rr(-900,-1210,260,104,8),'#c3cbd0',8,.15); [c.drawLine(-870+k*34,-1190,-870+k*34,-1126,S('#7d868d',8)) for k in range(6)]; shp(c,rr(-1860,-1060,60,1062,0),'#d98d63',8,.12,0,(-10,0),T_CLAY)
    shp(c,rr(300,-1330,700,190,22),'#e8553f',10,.14,.12,(0,-18)); text(c,'BIG STORE',650,-1204,112,'#ffffff','luckiest-guy',out=14,ink=INK); [c.drawLine(q,-1140,q,-1106,S(INK,20)) for q in (400,900)]
    [shp(c,rr(-1860+k*106,0,106,30,0),'#f4f1ea' if k%2 else '#cfd8dc',6,.10,0,(0,-8)) for k in range(30)]; shp(c,rr(-1860,30,3180,50,0),'#b9b2a4',8,.12,0,(0,-12)); shp(c,rr(1320,6,900,74,0),'#5a6068',8,.12,.08,(0,-14)); [c.drawLine(1420+k*330,12,1420+k*330,30,S('#ffffff',16)) for k in range(3)]
STO=Spr(4200,1600,2000,1440,store,1.0)
def counter(c,ph=0):
    shp(c,rr(620,-176,440,176,8),'#4b8fd0',8,.15,.12,(-10,-12)); shp(c,rr(600,-200,480,30,6),'#3b434a',7,.1); shp(c,rr(900,-300,130,100,8),'#d6dce0',7,.15,.15); shp(c,rr(916,-286,98,50,4),'#7fe08a',5,0); [shp(c,rr(660+k*66,-246,50,46,5),q,5,.15) for k,q in enumerate(('#ffd23f','#e0533a','#7a5fc0'))]; c.drawLine(1000,-300,1000,-470,S(INK,20)); c.drawLine(1000,-300,1000,-470,S('#8a949c',10)); shp(c,rr(956,-556,88,88,14),'#ffd23f',7,.12); text(c,'1',1000,-490,64,INK,'montserrat')
def shop(c,t,cx,cy,z,chars=None,top_=None,over=None,cash=None,dim=0):
    c.drawRect(skia.Rect.MakeWH(W,H),F('#58b4e6')); c.save(); cam(c,cx,cy,z); c.drawRect(skia.Rect.MakeLTRB(-6000,-4000,6000,60),skia.Paint(Shader=grad(-1780,-280,'#58b4e6','#a9dcf1','#e6f5ee'))); BGD.draw(c,3040,20,1.2,1.2); BGD.draw(c,-3660,20,1.2,1.2); CLD.draw(c,cx-300+t*12,-1700,1.2); SO.draw(c,0,40,1.6,1.3); STO.draw(c); car(c,1900,14,1.0,'#ffd23f',0); 
    cash and cash(c); counter(c)
    if dim: c.drawRect(skia.Rect.MakeLTRB(-1800,-1006,1250,0),F('#1a1030',dim))
    chars and chars(c); top_ and top_(c); c.restore(); over and over(c)
IDLE=dict(na=10,na2=24,fa=-8,fa2=10)
def cashier(c,t,face='smile',P=None): man(c,820,0,P or dict(na=40,na2=80,fa=30,fa2=80),STAFF,t=t,face=face,fl=-1)
def spot(c,x,t,k=1): u=.5+.5*math.sin(t*7); c.drawOval(skia.Rect.MakeLTRB(x-120*k,-20*k,x+120*k,20*k),S(INK,20)); c.drawOval(skia.Rect.MakeLTRB(x-120*k,-20*k,x+120*k,20*k),S(mix('#ffd83a','#fff6c0',u),11))
def s0(c,t):
    g=w(0,'and'); gg=w(0,'gone'); u=ss(.2,g+.2,t); v=ss(g-.1,g+.35,t)
    def chars(c):
        if t<gg+.2: X=-560+max(0,t-.5)*330; man(c,X,0,walk(t,9),MOM,t=t,face='smile'); 
        man(c,-800,0,dict(na=70,na2=130,fa=60,fa2=120,hd=-4) if t<g else dict(tor=-4,na=20,na2=60,fa=-16,fa2=0),DAYK,t=t+(.4 if t<g else 0),face='happy' if t<g else 'worry',fl=-1 if t<g else 1)
        if t<g: teddy(c,-880,-150,.7)
    q=pop_(t,gg-.05); shop(c,t,lerp(lerp(-520,-420,u),-700,v),lerp(-430,-340,v),lerp(.62,1.02,v),chars,lambda c:q>0 and (c.save(),c.translate(-590,-470),c.rotate(8*math.sin(t*6)),c.scale(q,q),text(c,'?',0,90,280,'#ffd83a','luckiest-guy',out=44,ink=INK),c.restore()))
def s1(c,t):
    a=LS[1]; f=w(1,'stay'); X=-800+min(1,(t-a)/.22)*70
    def chars(c): spot(c,-730,t,pop_(t,f-.1)); man(c,X,0,dict(tor=8,na=60,na2=110,fa=-50,fa2=-10,nl=34,nl2=6,fl=-24,fl2=-46) if t<f-.15 else dict(na=24,na2=8,fa=-24,fa2=-8),DAYK,t=t,face='o' if t<f+.2 else 'flat')
    def top_(c):
        k=pop_(t,a+.08); 
        if k>0: c.save(); c.translate(-730,-640); c.scale(k,k); c.rotate(3*math.sin(t*7)); oc=lambda r:poly([(math.cos(math.pi/8+i*math.pi/4)*r,math.sin(math.pi/8+i*math.pi/4)*r) for i in range(8)]); shp(c,oc(150),'#ffffff',10,0); c.drawPath(oc(132),F('#e0372b')); text(c,'STOP',0,28,78,'#ffffff','montserrat'); c.restore()
        carty(c,-420,0,1.05,t,talk(t),-.6,.6)
    shop(c,t,-590,-330,1.12,chars,top_)
def mapv(c,t,a,b):
    c.drawRect(skia.Rect.MakeWH(W,H),F('#3b6fa8')); [c.drawLine(x,0,x,H,S('#4a80ba',3)) for x in range(0,W,72)]; [c.drawLine(0,y,W,y,S('#4a80ba',3)) for y in range(0,H,72)]
    shp(c,rr(70,230,940,1040,30),'#f6efe0',12,.05,0,(0,-14)); text(c,'STORE MAP',540,330,70,INK,'montserrat')
    for i,(x,q) in enumerate(((190,'#f08a3c'),(460,'#7a5fc0'),(730,'#3fa35a'))): shp(c,rr(x,500,160,520,16),q,9,.14,.12,(-12,-12)); [c.drawLine(x+24,560+k*80,x+136,560+k*80,S('#ffffff',7,.6)) for k in range(6)]
    st=w(2,'you',1)-.05; sp=.30; L_=[(405,440),(675,440),(675,1090),(405,1090)]
    def at(u): u=(u%1)*4; i=int(u); f=u-i; p,q=L_[i],L_[(i+1)%4]; return (lerp(p[0],q[0],f),lerp(p[1],q[1],f))
    tt=t-a; 
    for ph,col,st_ in ((.0,'#38a89d',DAYK),(.5,'#8f5fb0',MOM)):
        for k in range(14): p=at(ph+(tt-k*.05)*sp); c.drawCircle(p[0],p[1],11,F(col,.6*(1-k/14)))
        p=at(ph+tt*sp); shp(c,ell(p[0],p[1],62,62),col,9,.0); c.save(); c.translate(p[0],p[1]+4); c.scale(.55,.55); head(c,st_,'worry',t); c.restore()
    k=pop_(t,w(2,'missing')-.05); xmark(c,540,760,110*k)
def s2(c,t): mapv(c,t,LS[2],LS[3])
def s3(c,t):
    lo=w(3,'look'); ca=w(3,'call'); n=w(3,'not'); mo=w(3,'mom'); re_=w(3,'her',1); v=ss(n-.2,n+.25,t); h=re_-.05
    def chars(c):
        for i,(x,st) in enumerate(((-1010,L2),(-560,L3),(-380,L4))):
            k=ss(n-.15,n+.1,t) if 0 else (1 if t>n-.2 else 0)
            if k: tn=t>mo+.05 and t<h; man(c,x,0,dict(na=40,na2=100) if tn else IDLE,st,t=t+i,face='o' if tn else 'smile',fl=(1 if x<-780 else -1)*(1 if tn or i==1 else -1)); tn and (c.save(),c.translate(x,-500),c.scale(pop_(t,mo+.08+i*.07),pop_(t,mo+.08+i*.07)),text(c,'?',0,40,150,'#ffd83a','luckiest-guy',out=30,ink=INK),c.restore())
        d=(1 if math.sin((t-lo)*5.2)>0 else -1) if t<ca-.1 else 1; spot(c,-780,t); man(c,-780,0,dict(na=20,na2=40) if t<ca-.1 else dict(tor=-5,na=68,na2=116,fa=60,fa2=108),DAYK,t=t,face='flat' if t<ca-.1 else 'yell',fl=d)
    def top_(c):
        if t<n-.15: bubble(c,-640,-520,'Mom!',pop_(t,ca-.05),84,tail=(-60,70))
        elif t<h: bubble(c,-740,-690,'MOM!',pop_(t,mo-.1),96,'#ffd9cf',tail=(-30,260))
        else: k=pop_(t,h); bubble(c,-740,-690,'ANNA LEE!',k,104,'#d6f7cd',tail=(-30,250)); check(c,-440,-790,62*pop_(t,h+.3))
    shop(c,t,lerp(-780,-730,v),lerp(-340,-400,v),lerp(1.1,.92,v),chars,top_)
def s4(c,t):
    a=LS[4]; f=w(4,'find'); wk=w(4,'worker'); nt=w(4,'name'); v=ss(f-.1,f+.5,t)
    def chars(c): man(c,-90,0,dict(na=100+8*math.sin(t*5),na2=120,fa=60,fa2=100),STAFM,t=t,face='smile',fl=-1); man(c,lerp(-760,-440,v) if t<f+.5 else -440,0,walk(t,12) if f-.1<t<f+.5 else dict(na=70,na2=95) if t>f else IDLE,DAYK,t=t,face='worry' if t<f else 'o')
    def tag(c): c.save(); c.scale(2.6,2.6); shp(c,rr(-120,-160,240,320,20),'#3fa35a',4,.1); c.translate(0,6); shp(c,rr(-62,-38,124,80,9),'#ffffff',4,.06,0,(0,-5)); c.drawRect(skia.Rect.MakeLTRB(-59,-35,59,-12),F('#3f7fd0')); text(c,'HELLO',0,-16,18,'#ffffff','montserrat'); text(c,'SAM',0,28,34,INK,'montserrat'); c.restore()
    k=pop_(t,nt-.1); shop(c,t,lerp(-640,-250,v),-335,1.1,chars,lambda c:(carty(c,lerp(-1000,-700,v)+0,0,.95,t,talk(t),.7,-.3)),lambda c:(lens2(c,760,520,210,k,tag,'#3fa35a'),pill(c,'NAME TAG',760,775,44,k=k)))
def s5(c,t):
    p=w(5,'perfect'); st=w(5,'stay'); X=lerp(300,520,ss(LS[5],p,t)); k=pop_(t,p-.05)
    def top_(c): spot(c,820,t,1.1*pop_(t,st-.1)) if 0 else None; check(c,820,-610,80*k); pill(c,'STAYS IN ONE PLACE',760,-800,56,'#b9f5b0',k=pop_(t,st-.05))
    shop(c,t,710,-350,1.05,lambda c:man(c,X,0,walk(t,12) if t<p else dict(na=80,na2=120),DAYK,t=t,face='worry' if t<p else 'smile'),top_,cash=lambda c:cashier(c,t))
def s6(c,t):
    lo=w(6,"i'm"); n1=w(6,'this'); n2=w(6,'and'); 
    def top_(c):
        if t<n1-.05: bubble(c,620,-670,"I'm lost.",pop_(t,lo-.05),92,tail=(-70,230))
        elif t<n2-.05: bubble(c,640,-690,'',pop_(t,n1-.05),80,tail=(-90,210),lines=["My name","is Leo."])
        else: bubble(c,660,-690,'',pop_(t,n2-.05),80,tail=(-110,210),lines=["My mom is","Anna Lee."])
        if t>n2+.7: [c.drawArc(skia.Rect.MakeLTRB(930-r,-420-r,930+r,-420+r),-60,120,False,S('#ffd83a',14,1-((t*1.6+i/3)%1))) for i in range(3) for r in [60+110*((t*1.6+i/3)%1)]]
    shop(c,t,700,-340,1.16,lambda c:man(c,520,0,dict(tor=-3,na=60+10*math.sin(t*9),na2=110+14*math.sin(t*9)),DAYK,t=t,face='o' if talk(t)>.25 else 'smile'),top_,cash=lambda c:cashier(c,t,'smile',dict(na=70,na2=150,fa=30,fa2=80) if t>n2+.5 else None))
def s7(c,t):
    a=LS[7]; nv=w(7,'never'); k=pop_(t,nv-.05); v=ss(nv-.2,nv+.3,t)
    def top_(c):
        carty(c,1140,0,1.0,t,talk(t),-.7,.8); 
        if t<nv-.1: arrow(c,[(1040,-560),(880,-600),(720,-560)],lin(a+.15,a+.55,t)); pill(c,'STAY INSIDE',860,-720,60,'#b9f5b0',k=pop_(t,a+.2))
        else: xmark(c,1290,-330,130*k); arrow(c,[(1420,-480),(1600,-560),(1800,-340)],lin(nv+.1,nv+.6,t),'#e63a2e'); xmark(c,1900,-120,100*pop_(t,w(7,'car')-.05))
    shop(c,t,lerp(1000,1400,v),lerp(-340,-420,v),lerp(1.05,.78,v),lambda c:man(c,790,0,IDLE if t<nv else dict(tor=-4,na=90,na2=100,fa=80,fa2=95),DAYK,t=t,face='flat' if t<nv else 'o'),top_,cash=None)
def s8(c,t):
    a=LS[8]; e=w(8,'even'); nv=w(8,'never'); k=pop_(t,w(8,'leave')-.05)
    def chars(c): man(c,-330,0,dict(na=62+6*math.sin(t*5),na2=80+8*math.sin(t*5),fa=-6,fa2=10),MANN,t=t,face='happy',fl=-1); man(c,-740,0,dict(tor=-6,na=70,na2=150,fa=60,fa2=140,nl=-6,fl=14),DAYK,t=t,face='flat' if t<e else 'yell',fl=1)
    def top_(c): bubble(c,-390,-640,"Come with me!",pop_(t,a+.1)*(1 if t<e-.05 else 0),62,tail=(50,90)); xmark(c,-535,-330,110*k); bubble(c,-720,-560,"No!",pop_(t,e),110,'#ffd9cf',tail=(-20,120))
    shop(c,t,-540,-350,1.1,chars,top_)
def s9(c,t):
    a=LS[9]; f=w(9,'full'); p=w(9,'phone'); k=min(1,pop_(t,a,.4,1.2)); c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=grad(0,H,'#ffcf6b','#ff9f5a'))); 
    for i in range(16): c.save(); c.translate(540,760); c.rotate(i*22.5+t*8); c.drawPath(poly([(0,0),(-120,-1700),(120,-1700)]),F('#ffffff',.13)); c.restore()
    c.save(); c.translate(540,720+900*(1-k)); c.rotate(-2+1.5*math.sin(t*2)); shp(c,rr(-420,-460,840,820,46),'#fffaf0',13,.07,0,(0,-20)); shp(c,rr(-420,-460,840,130,46),'#8f5fb0',11,.0); text(c,'MY MOM',0,-368,84,'#ffffff','montserrat'); c.save(); c.translate(-240,-160); c.scale(1.35,1.35); head(c,MOM,'happy',t); c.restore(); kk=pop_(t,f-.05); c.save(); c.translate(130,-150); c.scale(kk,kk); kk>0 and (text(c,'ANNA',0,-14,104,INK,'montserrat'),text(c,'LEE',0,94,104,INK,'montserrat')); c.restore()
    c.drawLine(-350,30,350,30,S('#d9cdb8',7)); s='555-0142'; g=(t-p+.1)/.09
    for i,ch in enumerate(s):
        q=max(0,min(1,g-i)); q>0 and text(c,ch,-322+i*92,190-26*math.sin(min(1,max(0,(g-i)/3))*math.pi),128*q+.1,['#e0533a','#f08a3c','#3fa35a','#4b8fd0','#7a5fc0'][i%5],'montserrat')
    c.restore(); t>p and notes(c,250,1300,t,3); t>p and notes(c,730,1300,t+.5,3); man(c,540,1290,dict(na=100,na2=150+10*math.sin(t*12),fa=-90,fa2=-140+10*math.sin(t*12)),DAYK,1.0,t=t,face='happy') if 0 else None
def clockp(c,x):
    c.drawLine(x,0,x,-520,S(INK,38)); c.drawLine(x,0,x,-520,S('#3f7fd0',22)); shp(c,rr(x-70,-24,140,26,8),'#3f7fd0',7,.15); shp(c,ell(x,-600,110,110),'#ffffff',12,.08,0,(-10,-10)); c.drawCircle(x,-600,96,S('#3f7fd0',14)); [c.drawLine(x+math.cos(i*math.pi/6)*70,-600+math.sin(i*math.pi/6)*70,x+math.cos(i*math.pi/6)*80,-600+math.sin(i*math.pi/6)*80,S(INK,6)) for i in range(12)]; c.drawLine(x,-600,x+40,-630,S(INK,12)); c.drawLine(x,-600,x,-662,S(INK,9))
def s10(c,t):
    a=LS[10]; p=w(10,'pick'); m=w(10,'meeting'); u=ss(a,p,t); k=pop_(t,m-.05)
    def chars(c): clockp(c,330); man(c,lerp(-420,60,u),0,walk(t,9) if u<.98 else dict(na=100,na2=120,fa=-10,fa2=10),MOM,t=t,face='happy'); man(c,lerp(-560,-90,u),0,walk(t+.2,11) if u<.98 else dict(na=100,na2=130+14*math.sin(t*9)),DAYK,t=t,face='happy')
    def top_(c): carty(c,lerp(-820,-330,u),0,.95,t,talk(t),.7); pill(c,'MEET HERE',330,-800,66,'#b9f5b0',k=k); arrow(c,[(170,-520),(210,-560),(260,-580)],lin(p,p+.4,t)) if 0 else None; spot(c,330,t,1.2*k)
    shop(c,t,lerp(-260,80,u),-360,.96,chars,top_)
CUT=[w(11,'call')-.12,w(11,'ask')-.12]
def s11(c,t):
    if t<CUT[0]: shop(c,t,-740,-300,1.3,lambda c:(spot(c,-740,t),man(c,-740,0,dict(na=24,na2=8,fa=-24,fa2=-8),DAYK,t=t,face='flat')))
    elif t<CUT[1]: shop(c,t,-740,-370,1.08,lambda c:(spot(c,-780,t),man(c,-780,0,dict(tor=-5,na=68,na2=116,fa=60,fa2=108),DAYK,t=t,face='yell')),lambda c:bubble(c,-700,-560,'ANNA LEE!',pop_(t,CUT[0]+.05),92,'#d6f7cd',tail=(-50,110)))
    else:
        u=ss(CUT[1]+.5,CUT[1]+1.1,t)
        def chars(c): man(c,lerp(-60,330,u),0,walk(t,12) if u<.98 else dict(tor=8,na=60,na2=90,fa=50,fa2=80),MOM,t=t,face='happy'); man(c,500,0,dict(na=80,na2=120) if u<.5 else dict(na=70,na2=100,fa=60,fa2=90),DAYK,t=t,face='smile' if u<.5 else 'happy',fl=1 if u<.5 else -1)
        shop(c,t,610,-360,.98,chars,lambda c:(heart(c,420,-520-30*math.sin(t*4),1.6*pop_(t,CUT[1]+1.05)),check(c,820,-610,80*pop_(t,CUT[1]+.15))),lambda c:pill(c,"LEARN MOM'S NUMBER TODAY",540,1440,54,'#ffd83a',k=pop_(t,END+.42)),cash=lambda c:cashier(c,t,'happy'))
if __name__=='__main__': run([s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11],CUT)
