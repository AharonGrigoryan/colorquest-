import os
from cine import *
import sys,subprocess
Y_,G_,R_='#f7b93c','#5fe3a1','#ff7a66'
KEY.update({(0,'eight'):Y_,(0,'behind'):Y_,(1,'gone'):R_,(1,'exit'):R_,(2,'first'):Y_,(3,'more'):R_,(3,'lost'):R_,(4,'stops'):Y_,(4,'inside'):G_,(4,'look'):Y_,(5,'stranger'):R_,(5,"don't"):R_,(6,'lost'):R_,(6,'right'):G_,(7,'name'):G_,(7,'tag'):G_,(7,'mom'):G_,(7,'kids'):G_,(8,'full'):Y_,(8,'name'):Y_,(8,'phone'):Y_,(8,'number'):Y_,(9,'register'):Y_,(9,'one'):Y_,(10,'holding'):G_,(11,'one'):Y_,(11,'question'):Y_})
import cine; cine.norm=norm
T=dict(gone=LS[1],walk=w(1,'and')-.15,face=LS[2],mapp=LS[3],feet=LS[4],door=w(4,'and')-.12,mom=w(4,'because')-.10,ring=LS[5],home=w(5,'and')-.10,crowd=LS[6],right=w(6,'he')-.10,tag=LS[7],kids=w(7,'or')-.10,tell=LS[8],num=w(8,'and')-.10,spk=LS[9],run=w(9,'please')-.06,hug=LS[10],home2=LS[11])
KEYS=['a']+list(T); ST0=[0]+list(T.values()); EDGE=ST0+[DUR]
for _i,(_a,_b,_w,_l) in enumerate(cine.CH): _q=[x for x in ST0 if x>_a+.2 and x>=_w[-1][2]-.18 and x<_b]; cine.CH[_i]=(_a,_q[0] if _q else _b,_w,_l)
GP=lambda K,r=(3,):{i for i in range(int(K.z//SG),int(K.z//SG)+16) if i%5 in r}
i0=lambda K:int(K.z//SG)
def bgspr(fn,b,k=.5): return Spr(W+240,H+200,120,100,fn,k,b)
def _bk(c,warm=0,seed=3):
    K=Cam(0,1.05,0,1000,800); aisle(c,K,12,gaps={4},lights=1); r=random.Random(seed)
    if warm: c.drawRect(skia.Rect.MakeLTRB(-200,-200,1400,2200),skia.Paint(Color=C('#ff9a4a',.30),BlendMode=skia.BlendMode.kSoftLight)); c.drawRect(skia.Rect.MakeLTRB(-200,-200,1400,2200),skia.Paint(Color=C('#ffb060',.16)))
BGC=bgspr(lambda c:_bk(c),16); BGW=bgspr(lambda c:_bk(c,1),16)
SIL=[Spr(260,240,130,215,lambda c,s=s,p=p:fig(c,0,0,1,s,v='s',ph=p,k=.97,sh=0,rim=.7),5,1.5) for s,p in ((ST[0],1.1),(ST[1],2.6),(ST[4],.5))]
def bokeh(c,t,warm=0,n=16,seed=4):
    r=random.Random(seed)
    for i in range(n): x,y,R=r.uniform(0,1080),r.uniform(120,1250),r.uniform(26,78); c.drawCircle(x+18*math.sin(t*.5+i),y,R,FB('#ffcf8a' if warm or i%4==0 else '#a9dbe4',.10+.09*math.sin(t*1.1+i*2)**2,3))
# ---------- shots: (c, t, u seconds in, d length)
def a(c,t,u,d):
    z=30-1.05*t; K=Cam(.05*math.sin(t*.7),1.02,z-1.95,1000,770); aisle(c,K,14,GP(K),i0=i0(K),t=t); 
    at(c,K,.95,z+7.2-.9*t,ST[0],v='f',ph=t*5.2,k=.9); at(c,K,-1.0,z+4.4+.7*t,ST[1],v='b',ph=t*5,k=.9); x=-2.6+1.0*t; at(c,K,x,z+5.6,ST[4],v='s',ph=t*5.2,k=.9)
    m0=w(0,'minute'); m1=w(0,'him',0,1); m=ss(m0-.15,m0+.45,t)*(1-ss(m1-.05,m1+.42,t)); dis=ss(m1-.05,m1+.42,t)
    if m>0:
        x,y=K.p(-.52,0,z+.85); glow(c,x,y-330,520,.42*m,'#ff9a5a'); at(c,K,-.52,z+.85+dis*.5,MOM,v='f',ph=t*5.6+1,ex='happy',a=m,warm=.6,fog=0,P=dict(ra=22,re=14))
    if dis>0:
        r=random.Random(9); x,y=K.p(-.52,0,z+.85); [c.drawCircle(x+r.uniform(-90,90)+60*dis*r.uniform(-1,1),y-r.uniform(30,560)-190*dis*r.uniform(.3,1),r.uniform(3,8),FB('#ffb27a',.9*(1-dis),2)) for _ in range(70)]
    at(c,K,.12,z,LEO,v='f',ph=t*6.4,ex='calm' if t<m1 else 'worry',lx=-.5*ss(m1-.2,m1+.1,t),fog=0,bl=2.2<t<2.32)
def gone(c,t,u,d):
    q=eout(u/d*1.05); dd=lerp(3.7,1.12,q); K=Cam(0,1.02,30-1.05*LS[1]-dd,1000*dd/1.95,770); z=K.z+dd; aisle(c,K,14,GP(K),i0=i0(K),t=t); at(c,K,-1.1,z+9,ST[1],v='b',ph=t*3,k=.9); at(c,K,1.05,z+7,ST[3],v='b',ph=t*3+1,k=.9)
    lx=-1 if u<.42 else (1 if u<.95 else 0); at(c,K,.12,z,LEO,v='f',wk=0,ex='scared',lx=lx,fog=0,P=dict(hd=3*lx,la=10,ra=10))
def walk(c,t,u,d):
    z=2+1.15*u; K=Cam(.04*math.sin(t),1.12,z-2.25,1000,800); aisle(c,K,5,{2,3,4,5},hw=1.75,i0=0,end='exit',ez=11.6,open_=ss(.9,2,u),t=t); x,y=K.p(0,1.3,11.6); glow(c,x,y,760,.30+.22*ss(.8,2,u),'#ffc98a')
    X0,Y0=K.p(-.9,0,11.5); X1,_=K.p(.9,0,11.5); c.drawPath(poly([(X0,Y0),(X1,Y0),(1000,1920),(80,1920)]),skia.Paint(Shader=grad(Y0,1700,('#ffcf90',.34),('#ffcf90',0)),MaskFilter=blur(24),AntiAlias=True))
    at(c,K,-1.15,8.6-.8*u,ST[0],v='f',ph=t*5,k=.93,fog=.05); at(c,K,1.2,6.4+.9*u,ST[1],v='b',ph=t*5.4,k=.93,fog=.05); at(c,K,-.75,5.2+1.0*u,ST[2],v='b',ph=t*5.2+1,k=.93,fog=.02); at(c,K,.10,z,LEO,v='b',ph=t*6.6,fog=0,rim=1)
def close(c,t,ex,lx,ly,z,y=790,bl=0,mo=None,warm=0,x=540,hd=0,bg=None):
    (bg or (BGW if warm else BGC)).draw(c,540-540*1.12-20*math.sin(t*.4),960-960*1.08,1.12); bokeh(c,t,warm); s=17.5*z; fig(c,x,y+(LEO['H']-LEO['r']*1.06)*s,s,LEO,v='f',wk=0,ex=ex,lx=lx,ly=ly,bl=bl,mo=mo,sh=0,rim=.9,warm=warm*.7,P=dict(hd=hd))
def face(c,t,u,d):
    k=w(2,'would')-LS[2]; lx=-.9 if u<.55 else (.95 if u<1.15 else (-.3 if u<k-.1 else 0)); lx+=.03*math.sin(t*9); close(c,t,'worry' if u<k else 'scared',lx,.05,1+.05*u,bl=.52<u<.60 or 1.13<u<1.21 or k-.12<u<k-.03,hd=lx*2.5)
    for i,(t0,v,s) in enumerate(((.05,2300,0),(.95,-2100,1),(1.9,2200,2))):
        q=u-t0
        if 0<q<1: x=(-420 if v>0 else 1500)+v*q; SIL[s].draw(c,x,2050,9.5*(1 if v>0 else -1),9.5)
PL=[(225,1190),(225,900),(225,630),(225,420),(225,100),(435,100),(645,100),(645,330),(645,630),(855,630),(855,900)]; PM=[(855,470),(855,128),(645,128),(435,128),(435,420),(435,640),(435,900),(435,1215),(225,1215),(110,1215),(110,900)]
def trail(c,P,g,col,who,t,al=1):
    L=[0]; [L.append(L[-1]+math.hypot(b[0]-a_[0],b[1]-a_[1])) for a_,b in zip(P,P[1:])]; D=L[-1]*cl(g); q=[P[0]]; e=P[0]
    for i in range(1,len(P)):
        if L[i]<=D: q.append(P[i]); e=P[i]
        else: f=(D-L[i-1])/(L[i]-L[i-1]); e=(lerp(P[i-1][0],P[i][0],f),lerp(P[i-1][1],P[i][1],f)); q.append(e); break
    p=poly(q,False); g_=S(col,26,.30); g_.setMaskFilter(blur(9)); c.drawPath(p,g_); s=S(col,9); s.setPathEffect(skia.DashPathEffect.Make([20,20],-t*70)); c.drawPath(p,s); r=(t*1.4)%1; c.drawCircle(*e,34+44*r,S(col,5,1-r)); c.drawCircle(*e,17,F(col)); return e
def mapp(c,t,u,d):
    c.drawPaint(F('#071219')); n=w(3,'no')-LS[3]; g=u/d; m=skia.Matrix(); q=.05*g; m.setPolyToPoly([skia.Point(0,0),skia.Point(1000,0),skia.Point(1000,1300),skia.Point(0,1300)],[skia.Point(130-40*g,535-15*g),skia.Point(950+40*g,535-15*g),skia.Point(1055+45*g,1345+10*g),skia.Point(25-45*g,1345+10*g)]); c.save(); c.concat(m)
    c.drawPath(rr(-30,-30,1060,1360,26),F('#5d8591')); c.drawRect(skia.Rect.MakeLTRB(0,0,1000,1300),F('#1d3a45')); [c.drawLine(x,0,x,1300,S('#2b4e5a',3)) for x in range(0,1001,100)]; [c.drawLine(0,y,1000,y,S('#2b4e5a',3)) for y in range(0,1301,100)]
    def blocks(sh):
        r=random.Random(4)
        for x in (285,495,705):
            for y0,y1 in ((170,560),(700,1130)):
                if sh: c.drawRect(skia.Rect.MakeLTRB(x+16,y0+22,x+118,y1+40),FB('#000000',.6,14)); continue
                c.drawRect(skia.Rect.MakeLTRB(x,y0,x+90,y1+30),F('#0c2029')); c.drawRect(skia.Rect.MakeLTRB(x,y0-6,x+90,y1),F('#3b6472')); y=y0+4
                while y<y1-24: h=r.randint(18,40); [c.drawRect(skia.Rect.MakeXYWH(x+6+40*k,y,37,min(h,y1-6-y)),F(mix(r.choice(PC),'#1b3a46',.42))) for k in (0,1)]; y+=h+4
    blocks(1); bad=ss(n,n+.25,u); lc=mix('#f7b93c','#ff5a47',bad); gl=lin(.05,d-.15,u); e1=trail(c,PL,gl*.98+.02,lc,LEO,t); e2=trail(c,PM,gl*.9+.02,'#ff9d86',MOM,t); blocks(0)
    if bad>0:
        s=S('#ffffff',5,.55*bad); s.setPathEffect(skia.DashPathEffect.Make([6,18],0)); c.drawLine(*e1,*e2,s)
    c.restore(); f=skia.Font(FONT['montserrat'],34); pts=[]
    for s_,e,col,sp in (('MOM',e2,'#ff9d86',MOM),('LEO',e1,lc,LEO)):
        q=m.mapXY(*map(float,e)); x,y=q.x(),q.y(); x=cl(x,95,985); pts.append((x,y)); by=y-104+4*math.sin(t*5+(s_=='LEO')); c.drawPath(poly([(x-24,by+44),(x+24,by+44),(x,y-6)]),F(col)); c.drawCircle(x,by,64,FB('#000000',.5,12)); c.drawCircle(x,by,62,F(col)); c.drawCircle(x,by,53,F('#173440')); c.save(); c.clipPath(ell(x,by,53,53),skia.ClipOp.kIntersect,True); c.translate(x,by+6); c.scale(.40,.40); c.drawPath(ell(0,170,120,70),F(sp['top'])); head(c,sp,'f','worry' if bad<.5 or s_=='MOM' else 'scared',.8*math.sin(t*3),0); c.restore()
    if u>n: X,Y=pts[1]; k=back((u-n)/.22,2.2)*(1-ss(n+.62,n+.85,u)); s=92*k; k>.02 and [c.drawLine(X-s*g_,Y-104-s,X+s*g_,Y-104+s,S(cc,ww)) for cc,ww in (('#050d12',62),('#ff5a47',38)) for g_ in (1,-1)]
def wall(c,x,y1,s,off=0): # flat shelf wall, floor line y1, s px per metre
    for i in range(-1,int(1080/(2.5*s))+2):
        X=i*2.5*s-(off%(2.5*s)); c.save(); c.translate(X,y1-2.2*s); c.scale(2.5*s/1000,2.2*s/900); c.drawImage(SHF[int(i+off//(2.5*s))%4],0,0,SAMP); c.restore()
def _ft(c): c.drawPaint(F('#0a1820')); wall(c,0,1180,760); c.drawRect(skia.Rect.MakeLTRB(-200,1180,1400,2200),F('#2b4a55'))
FTB=bgspr(_ft,13)
def feet(c,t,u,d):
    st=w(4,'stops')-LS[4]; FTB.draw(c,-60-30*u,-40,1.08); c.drawRect(skia.Rect.MakeLTRB(0,1215,1080,1920),skia.Paint(Shader=grad(1215,1920,'#3a5c67','#101f28'))); [c.drawLine(540+(x-540)*.8,1216,540+(x-540)*2.4,1920,S('#1a323c',4,.8)) for x in range(-500,1700,190)]; [c.drawLine(0,y,1080,y,S('#1a323c',4,.8)) for y in (1262,1330,1440,1620)]
    c.drawPath(poly([(1080,1216),(1080,1920),(520,1920),(760,1216)]),skia.Paint(Shader=grad(420,1080,('#ffcf90',0),('#ffcf90',.62),h=True),MaskFilter=blur(20),AntiAlias=True)); c.drawPath(poly([(800,1216),(866,1216),(980,1920),(850,1920)]),F('#f7b93c',.95)); [c.drawPath(poly([(802+i*9,1216+i*88),(868+i*12,1216+i*88+8),(872+i*14,1216+i*88+44),(808+i*11,1216+i*88+30)]),F('#10202a',.9)) for i in range(0,8)]
    q=min(u,st); g=1-ss(st-.28,st,u); x=-60+q*830-0*u; x=min(x,x); xs=560-(st-q)*720; fig(c,xs,1300,15.0,LEO,v='s',ph=1.25+(st-q)*-6.6 if u<st else 1.25*(1-ss(st,st+.22,u)),wk=max(.0,1-ss(st,st+.22,u)),rim=1,P=dict(lean=0))
    if u>st: k=lin(st,st+.5,u); [c.drawCircle(560+140+90*k*a_+0,1292-26*k*abs(b),13*(1-k)+2,FB('#cfe3e8',.4*(1-k),5)) for a_,b in ((1,.4),(.5,1),(-1.6,.6),(-2.1,1))]
def door(c,t,u,d):
    z=2.4; K=Cam(0,1.12+.02*u,z-2.42+.22*u,1000,800); op=1-ss(.05,.85,u); aisle(c,K,3,{0,1,2,3},hw=2.2,i0=0,end='exit',ez=5.6,open_=op,t=t,fogk=.6,lights=0); x,y=K.p(0,1.3,5.6); glow(c,x,y,800,.16+.22*op,'#ffc98a'); X0,Y0=K.p(-1.0,0,5.6); X1,_=K.p(1.0,0,5.6); c.drawPath(poly([(X0,Y0),(X1,Y0),(1050,1920),(30,1920)]),skia.Paint(Shader=grad(Y0,1700,('#ffcf90',.22+.25*op),('#ffcf90',0)),MaskFilter=blur(24),AntiAlias=True))
    tn=w(4,'inside')-LS[4]-(T['door']-LS[4]); v='b' if u<tn else ('s' if u<tn+.16 else 'f'); at(c,K,0,z,LEO,v=v,fl=-1,wk=0,fog=0,rim=1,ex='think' if u>tn+.16 else 'worry',lx=.0,bl=tn+.16<u<tn+.26)
def mom(c,t,u,d):
    z=40-2.0*u; K=Cam(.05*math.sin(t*3),1.25,z-2.35,1050,760); K.y+=.02*math.sin(t*11); aisle(c,K,14,GP(K),i0=i0(K),t=t); at(c,K,-1.0,z+3.0,ST[2],v='b',ph=t*2,wk=.3,k=.92); at(c,K,1.05,z+4.6,ST[3],v='s',wk=0,k=.92); at(c,K,-.9,z+6.5,ST[0],v='f',ph=t*4,k=.92)
    lx=-1 if u<.45 else (1 if u<1.0 else -.2); at(c,K,0,z,MOM,v='f',ph=t*8.6,wk=1.15,ex='talkw' if u>.9 else 'scared',lx=lx,fog=0,rim=.9,warm=.35,P=dict(hd=5*lx,la=20,le=22,ra=20,re=22))
def ring(c,t,u,d):
    K=Cam(.07*math.sin(t*.8),.40,8-.10*u,1000,1130); aisle(c,K,4,GP(K,(0,1,2,3,4)),hw=3.4,i0=i0(K),t=t,fogk=1.15); z=K.z+2.7; e=w(5,'everyone')-LS[5]; s_=w(5,'stranger')-LS[5]
    for i,(x,dz,st,v,t0) in enumerate(((.16,2.2,3,'f',e-.1),(-1.45,1.7,1,'f',.0),(1.5,1.6,0,'f',.1),(-.70,.85,4,'f',e),(.74,.75,2,'f',e+.28),(-.93,-1.0,0,'f',e+.62),(.98,-1.05,1,'f',s_))):
        q=eout((u-t0)/.55); i==5 and at(c,K,0,z,LEO,v='f',wk=0,ex='worry' if u<e else 'scared',lx=[-.9,.9,-.5][int(u*1.5)%3],ly=-.8,fog=0,rim=1,P=dict(la=8,ra=8,le=-12,re=-12)); q>.0 and at(c,K,x*(1.18-.18*q),z+dz+.9*(1-q),ST[st],v=v,ph=t*4+i,wk=.5*(1-q),k=.95,fog=(.16,.12,.10,.04,.04,0,0)[i],a=min(1,q*1.6),rim=1.2)
    
def _hm(c):
    c.drawRect(skia.Rect.MakeLTRB(-200,-200,1400,2200),skia.Paint(Shader=grad(0,1400,'#c98a52','#e8b77c'))); c.drawRect(skia.Rect.MakeLTRB(-200,1330,1400,2200),F('#8a5432')); c.drawPath(rr(610,330,330,430,10),F('#fff0cf')); [c.drawLine(*p,S('#a86a3c',14)) for p in ((775,330,775,760),(610,545,940,545))]; c.drawPath(rr(610,330,330,430,10),S('#a86a3c',20)); c.drawPath(poly([(170,520),(330,520),(370,700),(130,700)]),F('#fff3d4')); c.drawLine(250,700,250,1330,S('#7a4a2c',14)); glow(c,250,650,420,.35,'#ffd08a'); c.drawPath(rr(560,1060,420,270,24),F('#a8593c')); c.drawPath(rr(530,1140,480,190,30),F('#b9684a'))
HMB=bgspr(_hm,7)
def home(c,t,u,d):
    z=1+.035*u; c.save(); c.translate(540,980); c.scale(z,z); c.translate(-540,-980); HMB.draw(c,-120*.0-40,-30,1.06); fig(c,365,1345,6.5,MOM,v='s',wk=0,ex='talk',warm=.9,mo=.15+.5*abs(math.sin(t*9)),P=dict(nh=88,nk=88,fh=2,fk=92,ff=176,na=72,ne=52+11*math.sin(t*8.5),fa=24,fe=30,lean=5)); fig(c,760,1345,6.5,LEO,v='s',fl=-1,wk=0,ex='calm',warm=.9,P=dict(hd=5+3*math.sin(t*5))); c.restore()
    c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Color=C('#ffb566',.16))); c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=skia.GradientShader.MakeRadial(center=(540,900),radius=1150,colors=[C('#fff1d6',0),C('#fff1d6',0),C('#fff1d6',.42)],positions=[0,.5,1])))
    if u<.16: c.drawPaint(F('#fff1d6',1-u/.16))
def crowd(c,t,u,d):
    K=Cam(0,1.35,8,1000,760); aisle(c,K,4,GP(K,(0,1,2,3,4)),hw=3.4,i0=i0(K),t=t); z=K.z+2.55; r=random.Random(12); P_=[]
    for i in range(13): P_.append((r.choice((-1,1)),r.uniform(3.2,6.8) if i<11 else r.uniform(1.35,1.95),r.uniform(3.6,6.2),r.uniform(0,7),r.randrange(5)))
    P_.sort(key=lambda p:-p[1]); done=0; x,y=K.p(0,0,z); 
    def leo_(): glow(c,x,y-300,420,.30,'#ffd28a'); at(c,K,0,z,LEO,v='f',wk=0,ex='worry',ly=.5,fog=0,rim=.8,P=dict(hd=2*math.sin(t)))
    for g,dz,v,o,s_ in P_:
        if dz<2.55 and not done: leo_(); done=1
        wd=1.1*dz*.54+1.2; sp_=2*wd; q=(o+u*v)%(sp_)-wd
        for j in range(3): X=g*(q-j*.13*v/5); at(c,K,X,K.z+dz,ST[s_],v='s',fl=g,ph=(u*v-j*.13)*4.2+o,k=.95,a=(.72,.36,.18)[j]*(1 if dz>2.55 else .8),sh=j==0)
    if not done: leo_()
def right(c,t,u,d):
    g=ss(w(6,'right')-T['right']-.12,w(6,'right')-T['right']+.45,u); K=Cam(.12*g,1.25+.05*g,8+.5*eout(u/d),1000,770); aisle(c,K,5,GP(K,(0,1,2,3,4)),hw=3.0,i0=i0(K),t=t); z0=8
    for x,dz,s_,v in ((-1.7,8.6,1,'b'),(1.9,8.0,2,'f'),(-1.25,6.3,0,'f'),(1.72,5.6,3,'b'),(-.42,7.2,4,'b')): at(c,K,x,z0+dz,ST[s_],v=v,ph=t*3+dz,wk=.35*(1-g),k=.95,rim=1)
    x,y=K.p(.50,0,z0+5.0); s=K.sc(z0+5.0)
    if g>0: c.drawPath(poly([(x-60,-40),(x+60,-40),(x+95*s,y+6*s),(x-95*s,y+6*s)]),skia.Paint(Shader=grad(0,y,('#fff3cf',.34*g),('#ffe2a0',.10*g)),MaskFilter=blur(26),BlendMode=PLUS,AntiAlias=True)); c.drawPath(ell(x,y+2*s,70*s,13*s),FB('#ffe2a0',.45*g,14)); glow(c,x,y-90*s,150*s,.34*g,'#ffd28a')
    at(c,K,.50,z0+5.0,ANN,v='f',wk=0,k=.95*(1-g),ex='happy',lx=-.3,fog=.1*(1-g),P=dict(la=8,ra=lerp(7,34,g),re=lerp(-4,96,g)*(1)+6*g*math.sin(t*11))); at(c,K,-.40,z0+2.75,LEO,v='b',wk=0,fog=0,rim=1,P=dict(hd=-2))
def tag(c,t,u,d):
    z=1.0+.06*u; c.save(); c.translate(540,860); c.rotate(-3+1.2*u); c.scale(z,z); c.translate(-540,-860); c.drawRect(skia.Rect.MakeLTRB(-400,-400,1500,2400),skia.Paint(Shader=grad(-100,1180,'#1d7a5e','#2fae86','#1f8264',h=True))); r=random.Random(3)
    for x0,x1 in ((-60,40),(250,190),(930,1010),(1120,1050)): c.drawPath(sm([(x0,-200),((x0+x1)/2+30,900),(x1,2200)]),FB('#0b3a2c',.45,1) if False else skia.Paint(AntiAlias=True,Color=C('#0b3a2c',.40),Style=skia.Paint.kStroke_Style,StrokeWidth=34,MaskFilter=blur(16)))
    c.drawLine(1010,-300,1040,2400,S('#0e4a38',10)); [c.drawLine(x,-300,x+20,2400,S('#8fe0c2',3,.25)) for x in (985,1068)]
    c.drawPath(rr(170,610,740,470,34),FB('#02110c',.65,26)); c.drawPath(rr(170,590,740,470,34),F('#fbfdfb')); c.save(); c.clipPath(rr(170,590,740,470,34),skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect.MakeLTRB(170,590,910,730),F('#f7b93c')); text(c,'STORE STAFF',540,688,74,'#10202a','montserrat'); text(c,'Anna',540,945,196,'#10202a','montserrat'); x=lerp(-200,1500,lin(.35,1.0,u)); c.drawPath(poly([(x,560),(x+120,560),(x-60,1090),(x-180,1090)]),F('#ffffff',.65)); c.restore(); c.drawPath(rr(170,590,740,470,34),S('#cfd9d4',5)); c.drawPath(rr(480,556,120,48,14),F('#9fb0b2')); c.drawPath(rr(480,556,120,16,8),F('#dbe6e7')); c.restore()
    c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=grad(0,1920,('#06121a',.42),('#06121a',0),('#06121a',.5))))
def kids(c,t,u,d):
    a0=w(7,'mom')-T['kids']; k0=w(7,'kids')-T['kids']; g=ss(a0-.12,a0+.3,u); g2=ss(k0-.12,k0+.25,u); K=Cam(-.06*u,1.12,8+.35*u,1000,780); aisle(c,K,5,GP(K,(0,1,2,3,4)),hw=3.0,i0=i0(K),t=t); z=11.0
    for x,dz,s_,v in ((-1.5,3.4,0,'b'),(1.55,3.0,2,'f'),(-1.35,.7,1,'f'),(1.5,.4,4,'b')): at(c,K,x,z+dz,ST[s_],v=v,wk=0,k=.95,rim=1)
    x,y=K.p(0,0,z); s=K.sc(z); c.drawPath(poly([(x-90,-40),(x+90,-40),(x+120*s,y+6*s),(x-120*s,y+6*s)]),skia.Paint(Shader=grad(0,y,('#fff3cf',.34*g),('#ffe2a0',.10*g)),MaskFilter=blur(28),BlendMode=PLUS,AntiAlias=True)); c.drawPath(ell(x,y+2*s,95*s,14*s),FB('#ffe2a0',.42*g,14)); glow(c,x,y-90*s,170*s,.30*g,'#ffd28a')
    at(c,K,0,z,MO2,v='f',wk=0,k=.95*(1-g),ex='happy',fog=0,P=dict(la=17,le=2,ra=17,re=2)); at(c,K,-.52,z-.12,K1,v='f',wk=0,k=.95*(1-g2),ex='happy',lx=.3,fog=0,P=dict(ra=26,re=8)); at(c,K,.50,z-.12,K2,v='f',wk=0,k=.95*(1-g2),ex='joy',lx=-.3,fog=0,P=dict(la=32,le=8,ra=12))
def _ck(c): c.drawPaint(F('#12262f')); wall(c,0,1290,470); c.drawRect(skia.Rect.MakeLTRB(-200,1290,1400,2200),F('#35545f')); [c.drawRect(skia.Rect.MakeXYWH(x,120,260,34),FB('#e8fbff',.9,14)) for x in (-60,380,820)]; c.drawPaint(F('#ffb060',.08))
CKB=bgspr(_ck,9)
def counter(c): 
    c.drawRect(skia.Rect.MakeLTRB(-200,960,300,1330),skia.Paint(Shader=grad(960,1330,'#2f6a7a','#18404c'))); c.drawRect(skia.Rect.MakeLTRB(-200,930,322,966),F('#a9c4ca')); c.drawRect(skia.Rect.MakeLTRB(-200,930,322,940),F('#e6f4f6')); c.drawPath(rr(40,760,190,150,12),F('#1a2c35')); c.drawPath(rr(54,774,162,104,6),F('#8fe0c2')); c.drawRect(skia.Rect.MakeLTRB(118,908,150,934),F('#1a2c35')); c.drawLine(262,930,262,470,S('#7f9aa2',14)); c.drawPath(rr(186,370,152,152,20),FB('#f7b93c',.5,14)); c.drawPath(rr(186,370,152,152,20),F('#f7b93c')); text(c,'1',262,486,120,'#10202a','montserrat')
def tell(c,t,u,d):
    z=1.0+.05*u; c.save(); c.translate(600,1000); c.scale(z,z); c.translate(-600,-1000); CKB.draw(c,-50,-30,1.06); c.drawRect(skia.Rect.MakeLTRB(-100,1290,1300,2100),skia.Paint(Shader=grad(1290,1900,'#3d606b','#0e1c24'))); counter(c); glow(c,640,900,620,.22,'#ffd28a')
    fig(c,425,1345,5.75,ANN,v='s',wk=0,ex='happy',warm=.35,P=dict(nh=88,nk=88,fh=2,fk=92,ff=176,na=26,ne=38,fa=30,fe=40,lean=6)); fig(c,820,1345,5.75,LEO,v='s',fl=-1,wk=0,ex='talk',warm=.35,mo=.1+.55*abs(math.sin(t*8.5)) if u>.3 else 0,P=dict(na=20,ne=78+14*math.sin(t*3),hd=-3)); c.restore()
    k=w(8,'full')-LS[8]-.06
    if u>k: q=back((u-k)/.28,1.8); card(c,'Leo Carter',690,475,q,92)
def card(c,s,x,y,q,size,cols=None):
    f=skia.Font(FONT['montserrat'],size); wd=f.measureText(s); c.save(); c.translate(x,y); c.scale(q,q); c.drawPath(rr(-wd/2-44,-size*.95,wd+88,size*1.62,30),FB('#000000',.5,18)); c.drawPath(rr(-wd/2-44,-size*.95,wd+88,size*1.62,30),F('#f8fbfa')); c.drawPath(poly([(70,size*.6),(170,size*.6),(190,size*1.25)]),F('#f8fbfa')); c.drawTextBlob(skia.TextBlob(s,f),-wd/2,size*.24,F('#10202a')); c.restore()
def num(c,t,u,d):
    p=w(8,'phone')-T['num']; close(c,t,'talk',0,0,.80+.03*u,y=790,warm=.55,mo=.12+.6*abs(math.sin(t*9.5))); s='555-0142'; f=skia.Font(FONT['montserrat'],150); wd=sum(f.measureText(q) for q in s)+7*8; x=540-wd/2; y=1262
    z=pop1(u,p-.24,.2)
    if z>.02: c.save(); c.translate(540,y-45); c.scale(z,z); c.translate(-540,45-y); c.drawPath(rr(x-44,y-138,wd+88,186,40),FB('#02080c',.6,16)); c.drawPath(rr(x-44,y-138,wd+88,186,40),F('#071219',.80)); c.restore()
    for i,q in enumerate(s): k=pop1(u,p-.12+i*.085); w1=f.measureText(q); c.save(); c.translate(x+w1/2,y-54); c.scale(k,k); c.drawTextBlob(skia.TextBlob(q,f),-w1/2,54,F('#f7b93c' if i<3 else '#ffffff')); c.restore(); x+=w1+8
def pop1(u,t0,d=.24): return max(0,back((u-t0)/d,2.2)) if u>t0 else 0
def spk(c,t,u,d):
    c.drawPaint(skia.Paint(Shader=grad(0,1920,'#0a1a23','#1c3a46'))); m=skia.Matrix(); c.save(); c.translate(540,820); c.rotate(-8); [c.drawRect(skia.Rect.MakeXYWH(i*330-1160,j*330-1160,322,322),F('#234653' if (i+j)%2 else '#20414d')) for i in range(8) for j in range(8)]; c.drawPath(rr(-820,-900,300,640,10),FB('#dff8fc',.9,16)); c.restore(); z=1+.02*math.sin(t*46)*(.4+.6*talk_(t)); c.save(); c.translate(540,820); c.scale(z,z)
    for i in range(4): r=(u*1.15+i/4)%1; c.drawCircle(0,0,300+520*r,S('#f7b93c',16*(1-r)+2,(1-r)*.85))
    c.drawCircle(0,24,306,FB('#000000',.6,26)); c.drawCircle(0,0,300,F('#dfeaec')); c.drawCircle(0,0,300,S('#9fb8be',8)); c.drawCircle(0,0,246,F('#12242d'))
    for r in range(1,10): [c.drawCircle(r*25*math.cos(q),r*25*math.sin(q),6.4,F('#5d7f8a')) for q in [2*math.pi*i/(r*6) for i in range(r*6)]]
    c.drawCircle(0,0,8,F('#5d7f8a')); c.restore(); glow(c,540,820,640,.18+.2*talk_(t),'#ffd28a')
import soundfile as sf
_v,_sr=sf.read(EP+'/voice.wav') if os.path.exists(EP+'/voice.wav') else (np.zeros(48000),48000); _h=_sr//30; ENV=np.array([np.sqrt((_v[i:i+_h]**2).mean()) if i<len(_v) else 0 for i in range(0,int(DUR*_sr)+_sr,_h)]); ENV=np.clip(ENV/.13,0,1); talk_=lambda t:float(ENV[min(int(t*30),len(ENV)-1)])
def run_(c,t,u,d):
    g=ss(.62,.95,u); v=max(0,u-.72); off=560*v*v*.9+260*v; off=min(off,2600); c.drawPaint(F('#0a1820')); wall(c,0,1330,560,off+200); c.drawRect(skia.Rect.MakeLTRB(0,0,1080,1330-2.2*560),F('#0b1c26')); c.drawRect(skia.Rect.MakeLTRB(0,0,1080,1330),F('#0b1a24',.34)); c.drawRect(skia.Rect.MakeLTRB(0,1330,1080,1920),skia.Paint(Shader=grad(1330,1920,'#40636f','#0e1c24'))); [c.drawLine(x*150-(off%150)*1.0,1330,540+(x*150-(off%150)-540)*2.6,1920,S('#1a323c',4,.7)) for x in range(-2,11)]; glow(c,540,760,640,.20,'#ffb27a')
    x=520+60*g; fig(c,x,1390,6.1,MOM,v='s',ph=1.2+v*12.5,wk=1.25*g,ex='scared' if u<.62 else 'talkw',warm=.5,rim=.9,ly=-1 if u<.62 else 0,P=dict(hd=lerp(-14,2,g),lean=lerp(-2,11,g),**({} if g>.4 else dict(na=6,ne=10,fa=-4,fe=10))))
    if u<.75: [c.drawCircle(900,330,60+230*r,S('#f7b93c',9*(1-r),(1-r)*.8)) for r in [((u*1.4+i/3)%1) for i in range(3)]]
def hug(c,t,u,d):
    z=1.0+.055*u; c.save(); c.translate(560,900); c.scale(z,z); c.translate(-560,-900); BGW.draw(c,-70,-40,1.1); bokeh(c,t,1,20,8); c.drawRect(skia.Rect.MakeLTRB(-100,1330,1300,2100),skia.Paint(Shader=grad(1330,1900,('#c98f5a',.75),('#1a1512',.95)))); glow(c,560,860,760,.40,'#ffb566'); fig(c,150,1300,4.6,ANN,v='f',wk=0,ex='happy',lx=.6,fog=.30,fogc='#e0b98a',warm=.8,P=dict(la=12,ra=-14,re=-60,af=1) if 0 else dict(la=10,ra=10))
    a0=lerp(.7,1,eout(u/.5)); x1=lerp(688,682,eout(u/.5)); br=math.sin(t*2.2)*.8
    fig(c,x1,1385,7.4,LEO,v='s',fl=-1,wk=0,ex='happy',bl=1,warm=.9,rim=.9,P=dict(fa=60,fe=70,na=60,ne=70,lean=12,hd=20+br,nh=-6,fh=2)); fig(c,430,1385,7.4,MOM,v='s',wk=0,ex='happy',bl=1,warm=.9,rim=.6,P=dict(nh=80,nk=80,fh=0,fk=92,ff=176,na=lerp(70,52,a0),ne=lerp(20,90,a0),fa=6,fe=6,lean=11,hd=8+br)); c.restore()
STARS=[(random.Random(i).uniform(0,1080),random.Random(i+99).uniform(0,900),random.Random(i+7).uniform(1.2,3.6)) for i in range(90)]
def home2(c,t,u,d):
    q=w(11,'if')-LS[11]; g=ss(q-.35,q+.35,u); c.drawPaint(skia.Paint(Shader=grad(0,1500,'#0a1630','#1d2f56','#3a4a74'))); [c.drawCircle(x,y,r,F('#ffffff',.35+.5*math.sin(t*1.7+i)**2)) for i,(x,y,r) in enumerate(STARS)]; z=1+.03*u+.10*g; c.save(); c.translate(540,1130); c.scale(z,z); c.translate(-540,-1130)
    c.drawCircle(880,330,74,F('#f7eccb',1-.85*g)); glow(c,880,330,300,.35*(1-g),'#cfd8ff'); c.drawPath(sm([(-200,1500),(100,1390),(500,1440),(900,1380),(1300,1480),(1300,2200),(-200,2200)],True),F('#101c33')); c.drawPath(poly([(120,2000),(120,900),(540,640),(960,900),(960,2000)]),F('#18243f')); c.drawPath(poly([(60,940),(540,625),(1020,940),(1020,890),(540,570),(60,890)]),F('#0f182c')); c.drawPath(rr(780,640,70,150),F('#0f182c')); glow(c,540,1130,640,.42,'#ffb45a')
    c.save(); c.clipRect(skia.Rect.MakeLTRB(280,900,800,1330),skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect.MakeLTRB(280,900,800,1330),skia.Paint(Shader=grad(900,1330,'#ffd58c','#f7a94a'))); c.drawLine(540,900,540,985,S('#8a5226',7)); c.drawPath(poly([(490,1020),(590,1020),(565,980),(515,980)]),F('#8a5226')); glow(c,540,1040,220,.5,'#fff0c0'); nod=3*math.sin(t*2.6)
    fig(c,404,1530,2.75,MOM,v='s',wk=0,ex='talk',warm=1,rim=.3,sh=0,mo=.1+.5*talk_(t),P=dict(na=52,ne=34,fa=30,fe=40,hd=4)); fig(c,676,1465,2.75,LEO,v='s',fl=-1,wk=0,ex='happy',warm=1,rim=.3,sh=0,P=dict(na=48,ne=40,hd=nod)); c.drawRect(skia.Rect.MakeLTRB(260,1258,820,1340),F('#7a4522')); c.drawRect(skia.Rect.MakeLTRB(260,1250,820,1264),F('#a8673a')); [c.drawPath(rr(x,1218,34,34,5),F('#f8efe0')) for x in (500,556)]; c.restore()
    c.drawRect(skia.Rect.MakeLTRB(280,900,800,1330),S('#2a3a5e',22)); c.drawLine(540,900,540,1330,S('#2a3a5e',10)); c.drawRect(skia.Rect.MakeLTRB(256,1336,824,1366),F('#33456d')); c.restore()
    if g>0:
        c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=grad(0,1000,('#050b1a',.80*g),('#050b1a',.55*g),('#050b1a',0)))); L=[('If you lost me',('if','you','lost','me')),('in a store,',('in','a','store')),('what would you',('what','would','you')),('do first?',('do','first'))]; n={}; y=360
        for j,(s,ws) in enumerate(L):
            f=skia.Font(FONT['montserrat'],104 if j<3 else 150); x=540-f.measureText(s)/2
            for wd,tk in zip(s.split(),ws):
                m=n.get(tk,0); n[tk]=m+1; ta=w(11,tk,m)-LS[11]-.05; k=eout((u-ta)/.18); w1=f.measureText(wd)
                if k>0: b=skia.TextBlob(wd,f); yy=y+(24*(1-k)); c.drawTextBlob(b,x,yy+6,FB('#000000',.8*k,12)); c.drawTextBlob(b,x,yy,F('#f7b93c' if j==3 else '#ffffff',k))
                x+=w1+f.measureText(' ')
            y+=134 if j<2 else 168
FN=dict(a=a,gone=gone,walk=walk,face=face,mapp=mapp,feet=feet,door=door,mom=mom,ring=ring,home=home,crowd=crowd,right=right,tag=tag,kids=kids,tell=tell,num=num,spk=spk,run=run_,hug=hug,home2=home2)
def secs(t):
    s=60+t; c0,c1=T['crowd'],T['right']; s+=52*ss(c0,c1,t); a_=w(10,'two')-.05; b_=w(10,"she's")+.02; s0=s; 
    if t>a_: s=60+a_+52+120*ss(a_,b_,t)
    return s
def frame(c,t):
    i=max(k for k in range(len(ST0)) if ST0[k]<=t+1e-6); n=KEYS[i]; u=t-ST0[i]; d=EDGE[i+1]-ST0[i]; c.save(); FN[n](c,t,u,d); c.restore(); post(c,t,v=.55 if n in('home','hug') else 1)
    if n=='home2' and u<.35: c.drawPaint(F('#050b1a',1-u/.35))
    fd=w(10,"she's")+.02; A=0 if n in('home','home2') else 1; k=1+.18*max(0,1-abs(t-fd-.08)/.16) if t>fd-.1 else 1; timer(c,secs(t),A,t>=fd,k)
    if not(n=='home2' and t>w(11,'if')-.08): subs(c,t)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='st':
        from PIL import Image; ts=[float(x) for x in sys.argv[3:]]; o=Image.new('RGB',(432*len(ts),768))
        for k,t in enumerate(ts): q=skia.Surface(W,H); frame(q.getCanvas(),t); o.paste(Image.fromarray(q.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).convert('RGB').resize((432,768),Image.LANCZOS),(432*k,0))
        o.save(sys.argv[2])
    elif m=='T': print({k:round(v,2) for k,v in T.items()},'DUR',round(DUR,2))
    else:
        a_,b_,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgba -s {W}x{H} -r 30 -i - -c:v libx264 -preset fast -crf 21 -maxrate 9M -bufsize 16M -pix_fmt yuv420p -profile:v high -threads 1 {out}'.split(),stdin=subprocess.PIPE); q=skia.Surface(W,H); c=q.getCanvas()
        for f in range(a_,b_): c.save(); c.clear(0xFF000000); frame(c,f/30); c.restore(); p.stdin.write(q.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
        p.stdin.close(); sys.exit(p.wait())
