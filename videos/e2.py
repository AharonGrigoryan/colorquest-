from cast2 import *
import random as R_
def bld(c,x,wd,h_,col,r,shop_=0):
    shp(c,rr(x,-380-h_,wd,h_,4),col,8,.12,.06,(-14,-10)); shp(c,rr(x-12,-380-h_-26,wd+24,34,4),mix(col,'#ffffff',.35),7,.12); y=-380-h_+50
    while y<-380-(230 if shop_ else 110):
        n=max(2,int(wd/120)); [shp(c,rr(x+wd*(k+.5)/n-34,y,68,88,3),r.choice(['#bfe6f5','#9fd2ea','#ffe9a8']),6,.12) for k in range(n)]; y+=140
    if shop_: shp(c,rr(x+24,-540,wd-48,160,4),'#bfe6f5',7,.12); a=shop_; m=6; [shp(c,poly([(x+10+(wd-20)*k/m,-610),(x+10+(wd-20)*(k+1)/m,-610),(x+(wd)*(k+1)/m,-530),(x+(wd)*k/m,-530)]),a if k%2 else '#ffffff',6,.1) for k in range(m)]; shp(c,rr(x+wd/2-36,-520,72,140,3),'#8a5a34',6,.15)
    else: shp(c,rr(x+wd/2-36,-500,72,120,3),'#8a5a34',6,.15)
def street(c):
    r=R_.Random(4); X=-1200; cols=['#e8a36b','#d9796a','#8fb8c9','#e9cf8a','#a9c48f','#c9a0c4']; i=0
    for wd,h_,s_ in ((380,620,'#e0533a'),(300,820,0),(420,540,'#3fa35a'),(330,740,0),(380,600,'#4b8fd0'),(300,860,0),(290,560,0)): bld(c,X,wd-14,h_,cols[i%6],r,s_); X+=wd; i+=1
    c.drawRect(skia.Rect.MakeLTRB(-1200,-384,1200,-330),F('#c9c2b4')); c.drawLine(-1200,-384,1200,-384,S(INK,6)); [c.drawLine(x,-380,x-16,-342,S('#a79f90',4)) for x in range(-1200,1200,120)]; c.drawRect(skia.Rect.MakeLTRB(-1200,-342,1200,-326),F('#e6dfd0')); c.drawLine(-1200,-326,1200,-326,S(INK,7))
    c.drawRect(skia.Rect.MakeLTRB(-1200,-322,1200,-60),skia.Paint(Shader=grad(-322,-60,'#5a6068','#6b727b'))); [c.drawRect(skia.Rect.MakeLTRB(x,-202,x+110,-190),F('#ffe27a')) for x in range(-1190,1200,240)]
    [c.drawOval(skia.Rect.MakeLTRB(x,y,x+r.uniform(8,26),y+5),F('#4d535b')) for x,y in ((r.uniform(-1200,1180),r.uniform(-310,-70)) for _ in range(60))]
    c.drawLine(-1200,-60,1200,-60,S(INK,7)); c.drawRect(skia.Rect.MakeLTRB(-1200,-57,1200,0),F('#d8d1c2')); [c.drawLine(x,-54,x-22,-2,S('#b3ab9b',5)) for x in range(-1180,1200,120)]; c.drawRect(skia.Rect.MakeLTRB(-1200,-57,1200,-44),F('#efe8d9'))
    c.drawLine(-1200,0,1200,0,S(INK,8)); c.drawRect(skia.Rect.MakeLTRB(-1200,3,1200,52),F('#b9b2a4')); [c.drawLine(x,4,x,52,S('#8d8678',5)) for x in range(-1140,1200,240)]; c.drawLine(-1200,52,1200,52,S(INK,6)); c.drawRect(skia.Rect.MakeLTRB(-1200,55,1200,120),F('#8a8276')); [c.drawOval(skia.Rect.MakeLTRB(x,y,x+w_,y+w_*.7),F(r.choice(['#a59c8d','#6f685d','#beb5a4']))) for x,y,w_ in ((r.uniform(-1200,1170),r.uniform(58,102),r.uniform(12,28)) for _ in range(260))]; c.drawLine(-1200,120,1200,120,S(INK,6))
STR=Spr(2400,1500,1200,1370,street,1.0)
def zebra(c,x=0): [c.drawPath(poly([(x-130+k*2,y),(x+130-k*2,y),(x+130-k*2-3,y-26),(x-130+k*2+3,y-26)]),F('#f7f5ee')) for k,y in enumerate(range(-72,-300,-50))]
def lamp(c,x): c.drawLine(x,-50,x,-560,S(INK,24)); c.drawLine(x,-50,x,-560,S('#5a6b78',13)); c.drawLine(x,-560,x+80,-580,S(INK,20)); c.drawLine(x,-560,x+80,-580,S('#5a6b78',10)); shp(c,rr(x+50,-592,80,26,10),'#ffe9a8',6,.1)
PIPE=lambda c:(c.drawLine(-9000,300,5000,300,S(INK,62)),c.drawLine(-9000,300,5000,300,S('#6fa3b8',46)),c.drawLine(-9000,288,5000,288,S('#a9d0df',9)),[shp(c,rr(x,262,44,76,6),'#4f8196',6,.15) for x in range(-8940,5000,560)])
def out(c,t,cx,cy,z,back=None,chars=None,top_=None,over=None,zeb=1,front=None):
    c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=grad(0,1300,'#58b4e6','#d6f0f7'))); c.save(); cam(c,cx,cy,z); CLD.draw(c,cx*.7-300+t*14,-1650,1.4); CLD.draw(c,cx*.7+420+t*10,-1900,1.1); c.save(); c.translate(cx*.0,96); SO.draw(c,cx,0,1.8,1.3); c.restore(); PIPE(c)
    a,b=int(math.floor((cx-540/z+1200)/2400)),int(math.floor((cx+540/z+1200)/2400)); [STR.draw(c,k*2400) for k in range(a,b+1)]; zeb and zebra(c)
    back and back(c); chars and chars(c); top_ and top_(c); c.restore(); over and over(c)
def blink(c,x,y,s,t,tk=0,st='r',look=0,mood=0):
    c.save(); c.translate(x,y); c.scale(s,s); c.rotate(1.6*math.sin(t*4)); c.drawLine(0,0,0,-150,S(INK,40)); c.drawLine(0,0,0,-150,S('#5a6b78',26)); shp(c,rr(-70,-22,140,26,8),'#5a6b78',7,.15); shp(c,rr(-104,-640,208,500,44),'#ffcf3a',10,.14,.14,(-14,-12)); shp(c,rr(-80,-440,160,284,34),'#2c3138',7,.0); eyes(c,0,-560,1.12,look,mood,tk,58,38)
    for i,(k,on,off) in enumerate((('r','#ff3b2f','#5a2320'),('y','#ffd23f','#5a4c1c'),('g','#3fe06a','#1f4a2c'))):
        yy=-394+i*88
        if k==st: c.drawCircle(0,yy,62,F(on,.30))
        shp(c,ell(0,yy,36,36),on if k==st else off,6,.10,.0,(-5,-5)); c.drawOval(skia.Rect.MakeLTRB(-20,yy-26,0,yy-12),F('#ffffff',.6 if k==st else .15))
    c.restore()
def carf(c,x,y,s,col,drv=None,face='smile',t=0,look=0,stop=1):
    c.save(); c.translate(x,y+(0 if stop else 3*math.sin(t*40))); c.scale(s,s); c.drawOval(skia.Rect.MakeLTRB(-190,-16,190,18),F('#000000',.22)); [shp(c,rr(q-34,-66,68,70,14),'#33363c',7,.1) for q in (-132,132)]
    shp(c,poly([(-120,-200),(-96,-318),(96,-318),(120,-200)]),col,9,.14,.12,(-8,-14)); shp(c,poly([(-104,-204),(-84,-302),(84,-302),(104,-204)]),'#bfe6f5',7,.06)
    if drv: c.save(); c.clipPath(poly([(-104,-204),(-84,-302),(84,-302),(104,-204)]),skia.ClipOp.kIntersect,True); c.translate(38,-236); c.scale(-.62 if look<0 else .62,.62); head(c,drv,face,t); c.restore(); c.drawLine(8,-206,68,-206,S(INK,12))
    shp(c,sm([(-176,-40),(-182,-150),(-150,-204),(0,-214),(150,-204),(182,-150),(176,-40),(0,-32)],True),col,10,.16,.16,(-12,-16)); shp(c,rr(-86,-138,172,44,12),'#33363c',7,.0); [c.drawLine(q,-130,q,-102,S('#8a949c',6)) for q in range(-64,65,32)]
    for q in (-134,134): shp(c,ell(q,-134,32,30),'#fff6c0',7,.06); 
    shp(c,rr(-186,-74,372,34,12),'#d6dce0',8,.15); shp(c,rr(-48,-76,96,32,4),'#ffffff',5,0); c.restore()
def xbg(c):
    r=R_.Random(9); c.drawRect(skia.Rect.MakeLTRB(-1600,-1500,1600,40),skia.Paint(Shader=grad(-1500,-380,'#58b4e6','#dff3fa'))); 
    for sd in (-1,1):
        for k,(a,b,h_,col) in enumerate(((86,140,250,'#c9a0c4'),(140,240,380,'#e9cf8a'),(240,410,560,'#8fb8c9'),(410,760,820,'#d9796a'),(760,1500,1080,'#e8a36b'))):
            ya=-400+(a-60)*.52; yb=-400+(b-60)*.52; shp(c,poly([(sd*a,ya),(sd*b,yb),(sd*b,yb-h_*1.25),(sd*a,ya-h_*.86)]),col,7,.0); shp(c,poly([(sd*b,yb),(sd*(b+(b-a)*.10),yb+2),(sd*(b+(b-a)*.10),yb-h_*1.25),(sd*b,yb-h_*1.25)]),mix(col,'#000000',.2),5,0)
            for i in range(3):
                for j in range(max(2,int(h_/170))): u0,u1=.12+i*.29,.30+i*.29; f=lambda u,v:(sd*lerp(a,b,u),lerp(lerp(ya,yb,u),lerp(ya-h_*.86,yb-h_*1.25,u),v)); v0=.22+j*.72/max(2,int(h_/170)); v1=v0+.42/max(2,int(h_/170)); shp(c,poly([f(u0,v0),f(u1,v0),f(u1,v1),f(u0,v1)]),r.choice(['#bfe6f5','#9fd2ea','#ffe9a8']),4,0)
    c.drawPath(poly([(-60,-400),(60,-400),(1700,0),(1700,40),(-1700,40),(-1700,0)]),F('#cfc7b8')); [c.drawLine(sd*(60+i*120),-400+i*14,sd*(470+i*300),30,S('#aea696',5)) for sd in (-1,1) for i in range(1,5)]
    shp(c,poly([(-58,-400),(58,-400),(470,38),(-470,38)]),'#626972',8,0); [c.drawPath(poly([(-w0,y0),(w0,y0),(w1,y1),(-w1,y1)]),F('#ffe27a')) for y0,y1,w0,w1 in ((-380,-350,1.5,2.5),(-325,-280,3,4.5),(-245,-185,5,7))]
    for k in range(-4,5): x0=k*98; f=lambda x,y:(x*(.13+.87*(y+400)/438),y); c.drawPath(poly([f(x0-30,-70),f(x0+30,-70),f(x0+30,30),f(x0-30,30)]),F('#f7f5ee'))
    # cross-section
    shp(c,rr(-1700,0,1230,60,0),'#d8d1c2',8,.12,0,(0,-14)); shp(c,rr(470,0,1230,60,0),'#d8d1c2',8,.12,0,(0,-14)); shp(c,rr(-470,36,940,44,0),'#4d535b',8,.0); shp(c,rr(-520,-4,56,84,8),'#efe8d9',8,.12); shp(c,rr(464,-4,56,84,8),'#efe8d9',8,.12); shp(c,rr(-1700,80,3400,64,0),'#8a8276',7,.0); [c.drawOval(skia.Rect.MakeLTRB(x,y,x+w_,y+w_*.7),F(r.choice(['#a59c8d','#6f685d','#beb5a4']))) for x,y,w_ in ((r.uniform(-1600,1570),r.uniform(86,124),r.uniform(12,28)) for _ in range(340))]
XB=Spr(3200,1720,1600,1560,xbg,1.0)
def crs(c,t,cx,cy,z,cars=None,chars=None,top_=None,over=None):
    c.drawRect(skia.Rect.MakeWH(W,H),F('#58b4e6')); c.save(); cam(c,cx,cy,z); SO.draw(c,0,110,1.4,1.3); PIPE(c); XB.draw(c); cars and cars(c); chars and chars(c); top_ and top_(c); c.restore(); over and over(c)
def pair(c,x,y,t,mv=0,s=1,face='smile',kh=None,fl=1,mf='smile',sp=9):
    P=walk(t,sp) if mv else dict(nl=3,fl=-3); Q=walk(t+.15,sp+2) if mv else dict(nl=3,fl=-4); c.save(); c.translate(x,y); c.scale(s*fl,s); man(c,0,0,{**P,'na':14,'na2':24,'fa':-20,'fa2':-12},MOM,t=t,face=mf); man(c,-166,0,{**Q,'na':80,'na2':97,'fa':-10,'fa2':8,**(kh or {})},DAYK,t=t+.4,face=face); c.restore()
def psig(c,x,y,s,walk_,t,tm=''):
    c.save(); c.translate(x,y); c.scale(s,s); c.drawLine(0,0,0,-420,S(INK,30)); c.drawLine(0,0,0,-420,S('#5a6b78',17)); shp(c,rr(-84,-600,168,190,22),'#2c3138',9,.08); 
    if walk_: g='#f5fff5'; c.drawCircle(4,-568,15,F(g)); [c.drawLine(*q,S(g,14)) for q in ((2,-546,0,-500),(0,-500,-24,-452),(0,-500,24,-456),(2,-540,-26,-512),(2,-540,30,-518))]
    else: c.drawPath(poly([(-32,-520),(-32,-556),(32,-556),(32,-520),(20,-460),(-20,-460)]),F('#ff5a3c'))
    c.restore()
def mark(c,x,y,k,col='#ff5a3c'): 
    if k>.02: c.save(); c.translate(x,y); c.scale(k,k); text(c,'!',0,60,210,col,'luckiest-guy',out=36,ink=INK); c.restore()
def skid(c,x0,x1,y,a=.8): 
    if x1>x0: [c.drawLine(x0,y+q,x1,y+q,S('#2b2f35',13,a)) for q in (-6,14)]
def s0(c,t):
    tb=w(0,'even'); v=1050; T=1.75; x=lambda t: 0 if t<tb else v*T*(u-u*u/2) if (u:=min(1,(t-tb)/T))<=1 else 0
    X=-700+(v*(t-tb) if t<tb else x(t)); k=ss(tb+.1,tb+T,t)
    def back(c): skid(c,-880,X-120,-92); car(c,2300-t*420,-214,.72,'#8f5fb0',t,-1,1); car(c,X,-84,.92,'#e0533a',X/1.0,1,1 if t<tb+T else 0,drv=(MANN,'smile' if t<tb+.05 else 'o')); [c.drawCircle(X-250-i*46,-96-i*12*math.sin(i),26+i*10,F('#d9d4c8',.6*(1-i/5)*(1 if tb<t<tb+T else 0))) for i in range(5)]; mark(c,X+30,-400,pop_(t,tb+.02)*(1-ss(tb+1.2,tb+1.5,t)))
    def chars(c): lamp(c,1000); pair(c,640,-16,t,0,face='o' if t>tb else 'smile',mf='o' if t>tb+.3 else 'smile',fl=-1)
    out(c,t,lerp(X+140,330,ss(tb-.1,tb+1.2,t)),-520,lerp(.74,.72,k),back,chars,zeb=0)
def s1(c,t):
    a=LS[1]; sx=w(1,'six'); L_=418; x0=-1250; kk=pop_(t,w(1,'needs'))
    def back(c):
        [car(c,x0+(i+1)*L_,-84,.86,'#ffd9cf',0,1,a=.62*min(1,pop_(t,sx-.35+i*.13))) for i in range(6) if t>sx-.35+i*.13]; skid(c,x0-160,x0+6*L_*ss(sx-.35,sx+.4,t),-92,.5); car(c,x0,-84,.86,'#e0533a',0,drv=(MANN,'o'))
    def top_(c):
        for i in range(6): k=pop_(t,sx-.3+i*.13); k>0 and (c.save(),c.translate(x0+(i+1)*L_,-430),c.scale(k,k),shp(c,ell(0,0,92,92),'#ffd83a',12,.08),text(c,str(i+1),0,46,130,INK,'montserrat'),c.restore())
        g=ss(sx+.45,sx+.75,t); g>0 and (c.drawLine(x0,-620,x0+6*L_*g+L_/2*g,-620,S(INK,34)),c.drawLine(x0,-620,x0+6*L_*g+L_/2*g,-620,S('#46c35a',18)))
    out(c,t,0,-1000,.37,back,lambda c:lamp(c,1300) if 0 else None,top_,lambda c:(pill(c,'30 mph = 50 km/h',540,250,58,'#fff4d6',k=pop_(t,a+.25)),pill(c,'about 23 m / 75 ft',540,640,60,'#b9f5b0',k=pop_(t,sx+.6))),zeb=0)
def s2(c,t):
    a=LS[2]; h=w(2,'hold'); te=w(2,'ten'); X=lerp(-190,-60,ss(a,h,t))
    def top_(c): blink(c,300,-12,.92,t,talk(t),'y',-.7); q=pop_(t,h-.05); heart(c,X-150,-450-14*math.sin(t*5),1.1*q)
    out(c,t,60,-350,1.08,lambda c:car(c,1500-((t-a)*500),-214,.72,'#4b8fd0',t,-1,1),lambda c:pair(c,X,-16,t,t<h,face='happy',mf='happy'),top_,lambda c:pill(c,'UNDER 10? HOLD HANDS',540,250,54,'#b9f5b0',k=pop_(t,te-.35)))
def tcar(c,x,y,col,ang=0,s=1,look=1):
    c.save(); c.translate(x,y); c.rotate(ang); c.scale(s,s); [shp(c,rr(a,b,50,20,6),'#2b2f35',4,0) for a in (-96,48) for b in (-76,56)]; shp(c,rr(-140,-68,280,136,42),col,9,.14,.12,(-10,-12)); shp(c,rr(-70,-54,122,108,20),mix(col,'#ffffff',.25),6,.08); shp(c,poly([(56,-50),(88,-40),(88,40),(56,50)]),'#bfe6f5',6,0); shp(c,poly([(-76,-48),(-98,-38),(-98,38),(-76,48)]),'#bfe6f5',5,0); [shp(c,ell(134,q,8,14),'#fff6c0',4,0) for q in (-44,44)]; c.restore()
def topv(c,t):
    a=w(3,'drivers')-.12; c.drawRect(skia.Rect.MakeWH(W,H),F('#7dae5c')); c.drawRect(skia.Rect.MakeLTRB(0,430,W,1120),F('#626972')); [c.drawRect(skia.Rect.MakeLTRB(x,770,x+110,784),F('#ffe27a')) for x in range(-60,1100,220)]; c.drawRect(skia.Rect.MakeLTRB(0,1120,W,1270),F('#d8d1c2')); c.drawRect(skia.Rect.MakeLTRB(0,300,W,430),F('#d8d1c2')); [c.drawLine(x,1126,x,1268,S('#b3ab9b',5)) for x in range(40,1080,130)]; [c.drawLine(0,y,W,y,S(INK,8)) for y in (300,430,1120,1270)]
    X=lerp(60,210,ss(a,LS[4],t)); ex,ey=X+40,880; kx=700; corner=(604,974); sl=(corner[1]-ey)/(corner[0]-ex); g=ss(a+.05,a+.4,t)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0,430,ex+1100*g,1120)); c.drawPath(poly([(ex,ey),(1080,ey-330),(1080,min(975,ey+(1080-ex)*sl)),corner]),F('#fff27a',.55)); c.restore()
    tcar(c,464,1046,'#4b8fd0'); tcar(c,936,1046,'#3fa35a'); tcar(c,X,880,'#e0533a')
    k=1+.06*math.sin(t*10); shp(c,ell(kx,1050,64*k,64*k),'#38a89d',9,0); c.save(); c.translate(kx,1054); c.scale(.58,.58); head(c,DAYK,'worry',t); c.restore(); bubble(c,X+150,600,"Is the road clear?",pop_(t,a+.15),50,tail=(-80,150)); pill(c,'HIDDEN!',700,1200,54,'#ff9a7a',k=pop_(t,w(3,'see')-.1))
def s3(c,t):
    nv=w(3,'never'); dr=w(3,'drivers')-.12
    if t>=dr: topv(c,t); return
    v=ss(nv-.15,nv+.3,t)
    def back(c): car(c,650,-84,.86,'#4b8fd0'); man(c,960,-54,dict(tor=8,na=30,na2=50,nl=16,fl=-16),DAYK,t=t,face='o',fl=-1) if v>.05 else None; car(c,1270,-84,.86,'#3fa35a')
    def top_(c): check(c,280,-360,90*pop_(t,w(3,'crosswalk')-.05)); xmark(c,960,-250,130*pop_(t,w(3,'parked')-.1))
    out(c,t,lerp(-40,960,v),-355,lerp(1.02,1.06,v),back,lambda c:pair(c,60,-16,t,0,face='smile') if v<1 else None,top_)
def ic(c,x,y,k,kind,xk):
    if k<=.02: return
    c.save(); c.translate(x,y); c.scale(k,k); shp(c,ell(0,0,150,150),'#fff4d6',13,.07,0,(-10,-14))
    if kind=='ph': c.rotate(-10); shp(c,rr(-48,-92,96,184,18),'#33363c',8,.1); shp(c,rr(-38,-74,76,138,8),'#7fd0ea',5,0); c.drawCircle(0,78,7,F('#ffffff'))
    else: c.drawArc(skia.Rect.MakeLTRB(-76,-84,76,78),180,180,False,S(INK,34)); c.drawArc(skia.Rect.MakeLTRB(-76,-84,76,78),180,180,False,S('#e0533a',19)); [shp(c,rr(q-24,-20,48,86,18),'#e0533a',8,.15) for q in (-76,76)]
    c.restore(); xmark(c,x,y,100*xk)
def s4(c,t):
    a=LS[4]; ph=w(4,'phone'); hp=w(4,'headphones'); st=pop_(t,a+.1); X=lerp(-760,-580,ss(a,a+.45,t))
    def top_(c): k=.5+.5*math.sin(t*9); c.drawLine(-492,-8,-492,-300,S(INK,24,st if st<1 else 1)); c.drawLine(-492,-8,-492,-300,S(mix('#e0372b','#ff9a7a',k),13,st if st<1 else 1)); blink(c,-990,-2,.86,t,talk(t),'r',.7,.5)
    crs(c,t,-620,-350,1.05,lambda c:carf(c,-200,24,.62,'#4b8fd0',MANN,'smile',t),lambda c:pair(c,X,0,t,t<a+.45,face='flat'),top_,lambda c:(ic(c,740,420,pop_(t,ph-.1),'ph',pop_(t,w(4,'away')-.05)),ic(c,920,700,pop_(t,hp-.1),'hp',pop_(t,w(4,'off')-.05))))
def s5(c,t):
    l1,r1,l2=w(5,'left'),w(5,'right'),w(5,'left',1); T2=w(5,'then'); d=-1 if t<r1-.25 or t>T2-.02 else 1; p=lerp(lerp(-110,110,ss(r1-.3,r1,t)),-110,ss(T2-.05,T2+.25,t))
    def back(c): X=-1500+(t-LS[5])*1150; X<1600 and car(c,X,-84,.86,'#e0533a',X,1,1,drv=(L2,'smile')); Y=1500-(t-r1+.45)*1250; t>r1-.5 and car(c,Y,-214,.74,'#8f5fb0',Y,-1,1,drv=(MANN,'smile'))
    def top_(c):
        for t0,t1,s_,x in ((l1,r1-.25,-1,-1),(r1,T2,1,1),(l2,99,-1,-1)):
            if t0-.12<=t<t1: arrow(c,[(p+s_*90,-520),(p+s_*200,-540),(p+s_*330,-520)],lin(t0-.12,t0+.18,t),'#ffd83a',56); pill(c,'LEFT' if s_<0 else 'RIGHT',p+s_*210,-670,70,'#ffffff',k=pop_(t,t0-.05))
        check(c,p+400,-560,76*pop_(t,l2+.45))
    out(c,t,p,-350,1.08,back,lambda c:(man(c,20,-30,dict(nl=3,fl=-3,na=14,na2=22,fa=-14,fa2=-4),MOM,t=t,face='smile',fl=d),man(c,20-166*d if 0 else -160,-10,dict(nl=3,fl=-4,na=16,na2=30),DAYK,t=t+.4,face='flat' if t<l2+.4 else 'smile',fl=d)),top_)
def s6(c,t):
    a=LS[6]; ck=w(6,'check'); mk=w(6,'make'); so=w(6,'stopped'); u=eout(lin(ck-.2,so-.1,t)); y2=lerp(-330,30,u); s2_=lerp(.16,.92,u)
    def cars(c): carf(c,178,y2,s2_,'#e0533a',L2,'smile',t,stop=u>=1) if u<.35 else None; carf(c,-205,30,.92,'#4b8fd0',MANN,'smile',t); carf(c,lerp(28,205,u),y2,s2_,'#e0533a',L2,'smile',t,stop=u>=1) if u>=.35 else None
    def top_(c): blink(c,-905,-2,.90,t,talk(t),'g',.7,.2); check(c,-205,-420,64*pop_(t,mk+.1)); check(c,205,-420,64*pop_(t,so-.05)); (ck<t<so-.1) and mark(c,lerp(28,205,u),y2-330*s2_-90,.9)
    crs(c,t,-300,-430,.78,cars,lambda c:(psig(c,640,0,1.05,1,t),pair(c,-570,0,t,0,face='flat',fl=1)),top_)
def s7(c,t):
    d=w(7,'does'); se=w(7,'see'); ok=t>se-.05; k=pop_(t,se)
    def cars(c): carf(c,-90,40,1.32,'#4b8fd0',MANN,'happy' if ok else 'flat',t,look=-1 if ok else 1)
    def top_(c):
        if ok: n=9; [c.drawCircle(lerp(-600,-190,i/n),lerp(-300,-300,i/n)-26*math.sin(math.pi*i/n),11,F('#ffd83a',1)) or c.drawCircle(lerp(-600,-190,i/n),-300-26*math.sin(math.pi*i/n),11,S(INK,4)) for i in range(1,n) if i/n<=ss(se-.05,se+.25,t)]; check(c,-90,-560,86*k)
        elif t>d-.1: q=pop_(t,d-.05); c.save(); c.translate(-90,-540); c.scale(q,q); text(c,'?',0,60,210,'#ffd83a','luckiest-guy',out=36,ink=INK); c.restore()
    crs(c,t,-370,-330,1.16,cars,lambda c:pair(c,-690+166,0,t,0,face='happy' if ok else 'flat',kh=dict(na=80,na2=97) if 0 else None),top_,lambda c:pill(c,'EYE CONTACT',540,250,58,'#b9f5b0',k=k))
def s8(c,t):
    a=LS[8]; nv=w(8,'never'); X=-440+(t-a)*250; 
    def cars(c): carf(c,-205,30,.92,'#4b8fd0',MANN,'smile',t); carf(c,205,30,.92,'#e0533a',L2,'smile',t)
    def top_(c): t>w(8,'keep')-.05 and arrow(c,[(X+30,-560),(X+120,-590),(X+230,-560)],lin(w(8,'keep')-.05,w(8,'keep')+.25,t)*(1 if math.sin(t*5)>0 else 0) if 0 else 0)
    crs(c,t,lerp(-260,260,ss(a,LS[9],t)),-355,1.0,cars,lambda c:(psig(c,640,0,1.0,1,t),pair(c,X,34 if -470<X-80<470 else 0,t,1,face='happy' if t>w(8,'keep') else 'smile',mf='smile',sp=8)),top_,lambda c:(pill(c,"WALK, DON'T RUN",540,250,58,'#b9f5b0',k=pop_(t,nv-.1)*(1-ss(w(8,'keep')-.2,w(8,'keep'),t))),pill(c,'KEEP LOOKING',540,250,58,'#fff4d6',k=pop_(t,w(8,'looking')-.1))))
def s9(c,t):
    a=LS[9]; le=w(9,'let'); ca=w(9,'call'); u=min(1.25,(t-a+.1)*1.15); bx,by=lerp(40,330,u),lerp(-30,-175,min(1,u))-abs(math.sin(u*7))*60*max(0,1-u/1.25)
    def back(c): Y=1400-(t-le+.55)*1200; t>le-.6 and car(c,Y,-214,.74,'#8f5fb0',Y,-1,1); Z=-1500+(t-le+.05)*1300; c.save(); c.translate(bx,by); c.rotate(u*300); shp(c,ell(0,0,38,38),'#ff6a3a',7,.15,.15,(-6,-6)); c.drawPath(sm([(-34,-10),(0,10),(34,-10)]),S('#ffffff',8)); c.restore(); -1400<Z<1500 and car(c,Z,-78,.86,'#3fa35a',Z,1,1)
    def chars(c): man(c,-90,-12,dict(tor=16,na=70,na2=88,fa=-30,fa2=-10,nl=26,nl2=10,fl=-20,fl2=-40) if t<le else dict(tor=-4,na=20,na2=60,fa=-12,fa2=4) if t<ca else dict(na=60,na2=112,fa=54,fa2=106),DAYK,t=t,face='o' if t<le else 'flat' if t<ca else 'yell',fl=1 if t<ca else -1)
    def top_(c): blink(c,-370,-12,.84,t,talk(t),'r',.7,.6); t>le and xmark(c,bx,by-6,84*pop_(t,le)); bubble(c,30,-560,"Mom!",pop_(t,ca-.05),92,tail=(-90,120))
    out(c,t,10,-350,1.05,back,chars,top_,zeb=0)
CUT=[w(10,'look')-.12,w(10,'then')-.12]
def s10(c,t):
    if t<CUT[0]: crs(c,t,-560,-330,1.2,lambda c:carf(c,-180,26,.7,'#4b8fd0',MANN,'smile',t,stop=0),lambda c:pair(c,-580,0,t,0,face='flat'),lambda c:(c.drawLine(-492,-8,-492,-300,S(INK,24)),c.drawLine(-492,-8,-492,-300,S('#e0372b',13))))
    elif t<CUT[1]:
        d=-1 if math.sin((t-CUT[0])*8)>=0 else 1; out(c,t,-60,-340,1.12,None,lambda c:(man(c,20,-30,dict(nl=3,fl=-3,na=14,na2=22,fa=-14),MOM,t=t,fl=d),man(c,-160,-10,dict(nl=3,fl=-4,na=16,na2=30),DAYK,t=t+.4,face='flat',fl=d)),lambda c:[arrow(c,[(-60+q*90,-540),(-60+q*180,-560),(-60+q*300,-540)],1,'#ffd83a',50) for q in (d,)])
    else:
        X=min(700,-330+(t-CUT[1])*330); dn=X>=700; crs(c,t,lerp(-60,330,ss(CUT[1],DUR-.6,t)),-360,.95,lambda c:(carf(c,-205,30,.92,'#4b8fd0',MANN,'smile',t),carf(c,205,30,.92,'#e0533a',L2,'smile',t)),lambda c:(psig(c,860,0,1.0,1,t),pair(c,X,34 if -470<X-80<470 else 0,t,not dn,face='happy',mf='happy')),lambda c:check(c,620,-600,90*pop_(t,END+.2)),lambda c:pill(c,'PRACTICE ON YOUR NEXT WALK',540,1440,50,'#ffd83a',k=pop_(t,END+.42)))
CUT.append(w(3,'drivers')-.12)
if __name__=='__main__': run([s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10],CUT)
