# «One mistake. Two moms.»՝ Լեո, կտրած թղթի ոճ, առանց դիկտորի
from cine import *
import sys,subprocess
DUR=39.6; IF=skia.ImageFilters
EX.update(angry=(-11,-6,.95,-9,.8),sad=(11,4,.8,-9,0),warm=(3,4,.95,12,.1),flat=(0,0,.6,-1,0),hurt=(12,6,1.05,-9,0))
PW,PH=1000,640; FY=570; Y1,Y2=300,980; SC=2.62; NV='#33425c'; CR='#fffaf0'; RED='#d9503f'
MOMP={k:v for k,v in MOM.items() if k!='bag'}
AGE={6:(116,15.5),8:(127,15.5),10:(139,15.2),13:(146,14.6),16:(152,14.2)}
kid=lambda a:{**LEO,'H':AGE[a][0],'r':AGE[a][1]}
T8,T10,T13,T16,TE=8.4,14.1,18.4,26.9,34.1; SPL=3.6
q12=lambda t:math.floor(t*12+1e-6)/12
# ---------- paper
def rawdrop(c,fn,dx=0,dy=5,b=6,a=.33,B=None): c.saveLayer(B,skia.Paint(ImageFilter=IF.DropShadow(dx,dy,b,b,C('#1c1420',a)))); fn(c); c.restore()
def cut(c,fn,B,r=7):
    f=IF.ColorFilter(skia.ColorFilters.Blend(C(CR),skia.BlendMode.kSrcIn),IF.Dilate(r,r))
    def g(c): c.saveLayer(B,skia.Paint(ImageFilter=f)); fn(c); c.restore(); fn(c)
    rawdrop(c,g,5,8,8,.40,B)
def sh(c,p,col,z=8,a=.32): rawdrop(c,lambda c:c.drawPath(p,F(col)),0,z*.7,z,a,p.getBounds().makeOutset(4*z,4*z))
_r=np.random.default_rng(4); _n=np.clip(_r.normal(0,1,(960,540)),-3,3); _n=(_n+np.roll(_n,1,0)+np.roll(_n,1,1))/1.7; _p=np.clip(128+_n*20,0,255).astype(np.uint8)
PAP=skia.Image.fromarray(np.dstack([_p,_p,_p,np.full_like(_p,255)]).copy(),skia.kRGBA_8888_ColorType)
def grainp(c): c.save(); c.scale(2,2); c.drawImage(PAP,0,0,SAMP,skia.Paint(BlendMode=skia.BlendMode.kSoftLight,Alphaf=.5)); c.restore()
def ff(z,f='montserrat'): q=skia.Font(FONT[f],z); q.setEdging(skia.Font.Edging.kAntiAlias); return q
def bub(c,L,x,y,tip,u,d=9,z=50,bg=CR,fg=NV,jag=0,th=0):
    if u<0 or u>d: return
    k=back(u/.26,1.7) if u<.3 else 1-ein((u-d+.14)/.14) if u>d-.14 else 1
    if k<=.03: return
    f=ff(z); w_=max(f.measureText(s) for s in L)+z*1.15; h=len(L)*z*1.12+z*.72; l=x-w_/2; t=y-h/2
    if jag:
        n=26; P=[]
        for i in range(n):
            a=i/n*2*math.pi; e=1.0 if i%2 else 1.19; ca,sa=math.cos(a),math.sin(a); g=(abs(ca)**5+abs(sa)**5)**(-1/5); P.append((x+ca*g*(w_/2+4)*(1+(e-1)*.55),y+sa*g*(h/2+4)*e))
        p=poly(P)
    else: p=rr(l,t,w_,h,min(h/2,z*.72))
    if not th:
        dx,dy=tip[0]-x,tip[1]-y; ca=math.hypot(dx,dy); nx,ny=-dy/ca*20,dx/ca*20; bx=x+max(-w_/2+50,min(w_/2-50,dx*.75)); by=y+max(-h/2+30,min(h/2-30,dy*.4)); p=skia.Op(p,poly([(bx+nx,by+ny),tip,(bx-nx,by-ny)]),skia.PathOp.kUnion_PathOp)
    ox,oy=tip; rot=.7*math.sin(q12(u)*9)*(1 if jag else .35)
    c.save(); c.translate(ox,oy); c.scale(k,k); c.rotate(rot); c.translate(-ox,-oy)
    def g(c):
        c.drawPath(p,F(bg))
        if th: [c.drawPath(ell(lerp(x,tip[0],m),lerp(y+h/2,tip[1],n),r,r*.85),F(bg)) for m,n,r in ((.45,.32,17),(.75,.68,11))]
    rawdrop(c,g,0,5,6,.38,p.getBounds().makeOutset(120,120)); [c.drawTextBlob(skia.TextBlob(s,f),x-f.measureText(s)/2,t+z*(1.12*i+1.18),F(fg)) for i,s in enumerate(L)]; c.restore()
# ---------- room, cup and the plant that grows in it
def cupw(c,x,y,mend=1,s=1):
    c.save(); c.translate(x,y); c.scale(s,s); c.drawPath(ell(29,-26,15,16),S('#ffffff',8)); c.drawPath(sm([(-27,-52),(27,-52),(22,-3),(-22,-3)],True,.2),F('#ffffff')); c.drawPath(sm([(0,-15),(-17,-31),(-9,-40),(0,-33),(9,-40),(17,-31)],True,.4),F(RED))
    if mend: [c.drawPath(sm(p,k=.1),S('#e9a92c',4)) for p in ([(-26,-40),(-12,-28),(-16,-14),(-6,-3)],[(-12,-28),(4,-22),(12,-44),(24,-50)])]
    c.restore()
def plant(c,x,y,g,s=1):
    if g<=.02: return
    c.save(); c.translate(x,y); c.scale(s,s); h=26+92*g; G='#4f9a63'; c.drawPath(sm([(0,0),(-5,-h*.5),(3,-h)]),S(G,6))
    for i,(k,sg) in enumerate(((.95,1),(.95,-1),(.62,1),(.45,-1),(.30,1))):
        if i<2 or g>.2+i*.13: L=20+13*g; yy=-h*k; c.drawPath(sm([(0,yy),(sg*L*.5,yy-L*.55),(sg*L,yy-L*.35),(sg*L*.55,yy+2)],True),F(mix(G,'#a8d08a',.15*i)))
    if g>.9: [c.drawPath(ell(3+math.cos(a*1.257)*16,-h-6+math.sin(a*1.257)*16,12,12),F('#f2776a')) for a in range(5)]; c.drawPath(ell(3,-h-6,10,10),F('#ffd873'))
    c.restore()
PALA=[('#c3cfdb','#a9bacb','#8fa4b9','#6d8299'),('#b8c5d3','#9dafc2','#8398ae','#62778f'),('#a9b7c8','#8d9fb4','#73879f','#54687f'),('#8b9ab0','#70819a','#586a84','#3f5069')]
PALB=[('#fbdcb0','#f7c78f','#f1ae78','#d98a5e'),('#fcdfa9','#f8cb84','#f2b36d','#d98d58'),('#fde3a4','#fad07b','#f4b964','#da9352'),('#ffe9ad','#ffd780','#f8c067','#de9a55')]
MIDP=('#e6dccb','#d8cab4','#c9b79d','#a89378')
def room(c,p,sky,sun,table=1):
    w1,w2,w3,fl=p; c.drawRect(skia.Rect.MakeWH(PW,PH),F(w1)); sh(c,sm([(-60,PH+40),(-60,250),(180,120),(420,210),(700,110),(1060,230),(1060,PH+40)],True),w2,12); sh(c,sm([(-60,PH+40),(-60,400),(260,330),(560,390),(820,320),(1060,380),(1060,PH+40)],True),w3,12)
    sh(c,rr(45,108,150,196,10),CR); c.drawPath(rr(58,121,124,170,6),F(sky)); c.drawCircle(146,163,22,F(sun)); c.drawLine(120,121,120,291,S(CR,9)); c.drawLine(58,206,182,206,S(CR,9)); sh(c,rr(-20,FY-4,PW+40,120,2),fl,10)
    if table: sh(c,rr(24,FY-128,150,18,6),'#a86f4c'); [sh(c,rr(x,FY-112,16,114,4),'#a86f4c') for x in (40,142)]
    sh(c,rr(806,330,176,14,4),'#a86f4c'); [sh(c,rr(x,330-h,w_,h,5),mix(k,w3,.25)) for x,w_,h,k in ((822,36,58,'#e2735f'),(864,32,76,'#4f9a8a'),(902,46,46,'#5f7fb0'))]
def mkroom(p,sky,sun): q=skia.Surface(PW,PH); room(q.getCanvas(),p,sky,sun); return q.makeImageSnapshot()
SKA=['#bcd0dd','#a9bdd0','#8fa3bd','#3d4a6b']; RA=[mkroom(p,s,m) for p,s,m in zip(PALA,SKA,('#e8eef2','#dfe6ec','#d5dde6','#e9e4cf'))]; RB=[mkroom(p,'#bcdfe6' if i<3 else '#5a6fa0','#ffd873' if i<3 else '#fff0c0') for i,p in enumerate(PALB)]; RM=mkroom(MIDP,'#cfe3e6','#ffd873')
def shards(c,u=9,x0=505):
    e=eout(u/.32)
    def g(c):
        for i,(x,p,r) in enumerate(((-52,[(-12,0),(-6,-26),(12,0)],-20),(-20,[(-20,0),(-14,-36),(4,-22),(16,0)],8),(22,[(-16,0),(-8,-24),(10,-40),(20,0)],-6),(60,[(-14,0),(0,-20),(14,0)],14),(88,[(-9,0),(0,-13),(9,0)],0))):
            c.save(); c.translate(x0+x*e,FY-1-70*math.sin(math.pi*min(1,u/.32))*(.5+.2*i)); c.rotate(r*3*(1-e)); c.drawPath(poly(p),F('#ffffff')); i==1 and c.drawPath(ell(-4,-12,7,7),F(RED)); c.restore()
    rawdrop(c,g,2,3,3,.4)
# ---------- people
def pose(a,b,k): return {n:lerp(a.get(n,0),b.get(n,0),k) for n in set(a)|set(b)}
def who(c,x,sp,P,ex='calm',v='s',fl=1,ph=0,wk=0,y=FY,seed=0,t=0,bl=0,mo=None,lx=0,ly=0,held=None,r=7,behind=None):
    w_=250; h=sp['H']*SC+60; B=skia.Rect.MakeLTRB(x-w_-20,y-h,x+w_+20,y+50); j=.35*math.sin(q12(t)*37+seed*2)
    def fn(c):
        if behind: behind(c)
        fig(c,x,y,SC,sp,v=v,fl=fl,P=P,ex=ex,ph=ph,wk=wk,rim=.35,sh=0,bl=bl,mo=mo,lx=lx,ly=ly); held and held(c,HP.get('n' if v=='s' else 1,(x,y)))
    c.save(); c.translate(x,y); c.rotate(j); c.translate(-x,-y); cut(c,fn,B,r); c.restore()
def talkm(u,d): return .15+.6*abs(math.sin(q12(u)*13)) if 0<u<d else None
STAND=dict(na=5,ne=12,fa=-6,fe=14,nh=4,fh=-6); POINT=dict(na=74,ne=12,fa=-34,fe=78,lean=6,hd=7,nh=7,fh=-9); KNEEL=dict(nh=80,nk=80,fh=0,fk=92,ff=176,na=72,ne=14,fa=62,fe=26,lean=8,hd=4); HIP=dict(na=-34,ne=82,fa=-30,fe=80,nh=6,fh=-7,lean=2,hd=6)
SIT=dict(nh=84,nk=84,fh=78,fk=80)
bk=lambda t,s=0:(t+s)%2.9<.11
def phone(c,p,s=1): c.save(); c.translate(*p); c.rotate(12); c.drawPath(rr(-13*s,-24*s,26*s,44*s,5*s),F('#22304a')); c.drawPath(rr(-9*s,-19*s,18*s,33*s,3*s),F('#bfe4ff')); c.restore()
def test(c,p): c.save(); c.translate(p[0],p[1]-34); c.rotate(-6); c.drawPath(rr(-34,-46,68,88,4),F('#ffffff')); [c.drawLine(-22,y,22,y,S('#b9c4d2',4)) for y in (12,24)]; text(c,'F',0,2,52,RED); c.restore()
def stool(c,x,h=112): sh(c,rr(x-46,FY-h,92,16,6),'#8a5a3e'); [sh(c,rr(x+q,FY-h+14,13,h-14,3),'#8a5a3e') for q in (-38,25)]
def desk(c): sh(c,rr(395,FY-158,280,18,6),'#a86f4c'); [sh(c,rr(x,FY-142,17,144,4),'#a86f4c') for x in (416,638)]
def hearts(c,x,y,u,n=3):
    for i in range(n):
        v=u-.28*i
        if 0<v<1.5: a=min(1,(1.5-v)*3); heart_(c,x+(-34,30,0)[i%3]+10*math.sin(v*4+i),y-85*eout(v/1.5),back(min(1,v/.3))*(.9,.7,1.05)[i%3],a)
def heart_(c,x,y,s,a=1):
    p=skia.Path(); p.moveTo(0,24); p.cubicTo(-46,-8,-26,-40,0,-14); p.cubicTo(26,-40,46,-8,0,24); c.save(); c.translate(x,y); c.scale(max(.01,s),max(.01,s)); rawdrop(c,lambda c:c.drawPath(p,F(RED,a)),0,3,3,.3*a); c.restore()
# ---------- scenes in panel coordinates, t absolute
def intro(c,t):
    c.drawImage(RM,0,0); tn=ss(.45,.8,q12(t)); F_=1 if q12(t)>.62 else -1
    who(c,300,MOMP,pose(dict(na=48,ne=40,fa=30,fe=40,lean=6),dict(STAND,hd=5),tn),'calm' if t<.62 else ('scared' if t<2.1 else 'calm'),fl=F_,t=t,seed=1,bl=bk(t,.4))
    k=ss(.3,.55,q12(t)); who(c,690,kid(6),pose(dict(la=30,ra=26,le=40,re=36),dict(la=5,ra=5,hd=-5),k),'scared' if t<1 else 'sad',v='f',t=t,seed=2,lx=-.6,ly=.7 if t<1 else (.1 if t<2.6 else .5),mo=talkm(t-1.05,1.3) if t<2.4 else None)
    if t<.30: v=t/.30; rawdrop(c,lambda c:(c.save(),c.translate(lerp(585,520,v),lerp(395,FY-4,v*v)),c.rotate(12-55*v),c.translate(0,26),cupw(c,0,0,0),c.restore()),3,5,4,.35)
    else: shards(c,t-.30)
    bub(c,('Mom…','I broke','your cup.'),528,122,(645,258),t-.95,SPL-.95+.05,z=46)
def a6(c,t):
    u=t-SPL; c.drawImage(RA[0],0,0); k=ss(.25,.5,q12(u)); s_=5*math.sin(t*50)*(1 if .5<u<1.1 else 0); c.save(); c.translate(s_,0)
    who(c,300,MOMP,pose(dict(STAND,hd=5),POINT,k),'angry' if u>.3 else 'calm',t=t,seed=1,mo=talkm(u-.45,2.0) or (.1 if u>.3 else None)); q=ss(.55,.9,q12(u)); who(c,690+16*q,kid(6),dict(la=4-6*q,ra=4-6*q,hd=-5-8*q),'hurt' if q<1 else 'sad',v='f',t=t,seed=2,lx=-.5*(1-q),ly=.5+.5*q,bl=bk(t)); shards(c); c.restore()
    bub(c,('What is WRONG','with you?!'),735,112,(398,186),u-.45,9,z=50,jag=1,bg=RED,fg='#ffffff')
def b6(c,t):
    u=t-SPL; c.drawImage(RB[0],0,0); k=ss(.9,1.4,q12(u)); who(c,652+38*(1-k),kid(6),dict(na=lerp(6,14,k),ne=20,fa=8,fe=18,hd=lerp(8,-6,k)),'happy' if u>2.1 else 'sad',fl=-1,t=t,seed=2,bl=bk(t)); who(c,lerp(300,418,k),MOMP,pose(dict(STAND,hd=5),KNEEL,k),'warm' if u>.8 else 'calm',t=t,seed=1,mo=talkm(u-1.7,1.5)); shards(c,x0=838)
    bub(c,('Thank you','for telling me.'),505,122,(462,262),u-1.65,9,z=52); hearts(c,800,205,u-2.5)
def a8(c,t):
    u=t-T8; c.drawImage(RA[1],0,0); who(c,300,MOMP,HIP,'flat',t=t,seed=1,mo=talkm(u-.3,.8)); 
    who(c,690,kid(8),dict(la=-10,le=-30,ra=-12,re=-34,hd=4*math.sin(q12(t)*3)),'worry',v='f',t=t,seed=2,lx=-.8 if u<1.6 else .9,ly=.2,mo=talkm(u-1.25,.5),bl=bk(t),behind=lambda c:(c.save(),c.translate(742,FY-150),c.rotate(18),c.drawPath(rr(-34,-46,68,88,4),F('#ffffff')),text(c,'F',8,14,50,RED),c.restore()))
    bub(c,('What’s that?',),420,76,(368,170),u-.25,9,z=48); bub(c,('Nothing.',),800,160,(730,232),u-1.2,9,z=48)
def b8(c,t):
    u=t-T8; c.drawImage(RB[1],0,0); tablecup(c,.12); k=ss(3.3,3.7,q12(u)); g=ss(.9,1.3,q12(u)); who(c,lerp(690,640,k),kid(8),dict(na=lerp(8,64,g),ne=20,fa=6,fe=16,hd=lerp(8,-3,k)),'sad' if u<3.6 else 'happy',fl=-1,t=t,seed=2,bl=bk(t),held=test,mo=talkm(u-1.6,.9)); who(c,lerp(320,372,k),MOMP,pose(dict(STAND,hd=6),dict(na=60,ne=22,fa=20,fe=24,lean=9,hd=9,nh=8,fh=-8),k),'warm' if u>3.2 else 'calm',t=t,seed=1,mo=talkm(u-3.4,1.1))
    bub(c,('I failed my test.',),660,120,(655,226),u-1.6,1.75,z=50); bub(c,('Let’s fix it','together.'),600,112,(446,186),u-3.4,9,z=50)
def tablecup(c,g,x=98,dy=0): rawdrop(c,lambda c:(plant(c,x,FY-176+dy,g),cupw(c,x,FY-126+dy)),2,4,4,.35)
BP=lambda x,s:(lambda c:c.drawPath(rr(x-s*44-28,FY-292,56,92,16),F('#d9604c')))
def a10(c,t):
    u=t-T10; c.drawImage(RA[2],0,0); stool(c,330); who(c,330,MOMP,dict(SIT,na=38,ne=66,fa=34,fe=66,hd=16),'flat',t=t,seed=1,held=lambda c,p:phone(c,p),mo=talkm(u-.3,.9),y=FY); x=640+max(0,u-.5)*150
    if x<1250: who(c,x,kid(10),dict(lean=5,hd=12),'flat',ph=q12(t)*7,wk=.7 if u>.5 else 0,t=t,seed=2,mo=talkm(u-1.45,.4),behind=BP(x,1))
    bub(c,('How was school?',),470,92,(420,248),u-.25,9,z=48); bub(c,('Fine.',),865,132,(min(900,x+20),205),u-1.4,1.5,z=48)
def b10(c,t):
    u=t-T10; c.drawImage(RB[2],0,0); tablecup(c,.5); stool(c,330); stool(c,745,104); b=abs(math.sin(q12(t)*8)); jm=back(min(1,max(0,u-1.9)/.3)) if u>1.9 else 0
    who(c,330,MOMP,dict(SIT,na=46,ne=50,fa=40,fe=40,hd=-4-5*jm*b,lean=4),'joy' if u>2.1 else 'warm',t=t,seed=1); who(c,745,kid(10),dict(SIT,na=lerp(50,112,jm)+8*b,ne=30,fa=lerp(40,100,jm)-8*b,fe=30,hd=-4),'joy' if u>1.9 else 'happy',fl=-1,t=t,seed=2,mo=talkm(u-1.2,1.8)); desk(c); rawdrop(c,lambda c:[(c.drawPath(rr(x,FY-196,34,38,6),F(k)),c.drawPath(ell(x+(36 if x<520 else -2),FY-178,9,10),S(k,6))) for x,k in ((470,'#e2735f'),(570,'#5f7fb0'))],2,3,3,.35)
    bub(c,('…and then the frog','JUMPED!'),600,100,(690,232),u-1.15,9,z=48)
def base13(c,t,A): c.drawImage((RA if A else RB)[3],0,0); A or tablecup(c,1.0)
def a13(c,t):
    u=t-T13; base13(c,t,1); q=ss(3.4,4.0,q12(u)); sad=u>1.0; stool(c,270); who(c,270,MOMP,dict(SIT,na=38,ne=66,fa=34,fe=66,hd=16),'flat',t=t,seed=1,fl=-1,held=lambda c,p:phone(c,p)); who(c,700,kid(13),dict(na=34,ne=72,fa=26,fe=70,hd=10+8*q,lean=3+4*q),'worry' if sad else 'calm',fl=1 if u>3.2 else -1,t=t,seed=2,held=lambda c,p:phone(c,p),bl=bk(t))
    if q>0: c.drawRect(skia.Rect.MakeWH(PW,PH),skia.Paint(Shader=radial(700,330,620,('#141c30',0),('#141c30',.62*q))))
    bub(c,('What is WRONG','with you?!'),540,84,(664,222),u-3.7,9,z=42,bg='#e9edf3',fg=RED,th=1)
def b13(c,t):
    u=t-T13; base13(c,t,0); m=ss(4.3,5.2,q12(u)); wkk=1 if 4.3<u<5.15 else 0; g=ss(6.3,6.8,q12(u)); x=lerp(700,560,m)-34*g
    who(c,x,kid(13),pose(dict(na=34,ne=72,fa=26,fe=70,hd=10),dict(na=58,ne=30,fa=8,fe=16,hd=2),m),('worry' if u>1 else 'calm') if u<6.9 else 'happy',fl=-1,t=t,seed=2,ph=q12(t)*8,wk=.6*wkk,held=lambda c,p:phone(c,p),mo=talkm(u-5.2,1.1),bl=bk(t)); who(c,300,MOMP,pose(dict(na=-4,ne=10,fa=-6,fe=14,nh=4,fh=-6,hd=6),dict(na=70,ne=8,fa=58,fe=26,lean=7,hd=5,nh=7,fh=-8),g),'calm' if u<6.4 else 'warm',fl=1 if u>4.9 else -1,t=t,seed=1,mo=talkm(u-6.7,1.2))
    bub(c,('Mom… someone','wrote to me.'),690,84,(x+4,196),u-5.15,1.5,z=48); bub(c,('Thank you','for telling me.'),620,84,(384,180),u-6.65,9,z=50); hearts(c,922,225,u-7.2)
# 16 տարեկան. գիշեր, փողոց
def street(c,A):
    sk=('#26304a','#35425f','#1d2538','#4b5670','#f0c96a') if A else ('#3c4a86','#5866a4','#2c3766','#7a6a86','#ffd873'); c.drawRect(skia.Rect.MakeWH(PW,PH),F(sk[0])); r=random.Random(5); [c.drawCircle(r.uniform(0,PW),r.uniform(0,250),r.uniform(1.5,3.5),F('#fff6d8',.8)) for _ in range(34)]; sh(c,ell(80,150,34,34),'#fff0c0',8)
    sh(c,sm([(-60,PH),(-60,330),(200,270),(480,330),(760,260),(1060,320),(1060,PH)],True),sk[1],12)
    for x,w_,h in ((-30,210,210),(215,190,150),(470,230,190),(745,190,140),(960,160,200)):
        y=FY-20-h; sh(c,poly([(x,FY+10),(x,y),(x+w_/2,y-62),(x+w_,y),(x+w_,FY+10)]),sk[2],9)
        for i in (0,1): c.drawPath(rr(x+w_*(.2+.38*i),y+38,34,42,4),F(sk[4],.95 if (i+int(x))%3 else .25))
    sh(c,rr(-20,FY-26,PW+40,200,2),sk[3],10); c.drawRect(skia.Rect.MakeXYWH(0,FY+34,PW,4),F('#ffffff',.18))
def mkst(A): q=skia.Surface(PW,PH); street(q.getCanvas(),A); return q.makeImageSnapshot()
STA,STB=mkst(1),mkst(0)
def carp(c,x,fl,col,drv,ex,t,v=0):
    B=skia.Rect.MakeLTRB(x-300,FY-300,x+300,FY+60); gl='#cfe6f2'
    def fn(c):
        c.save(); c.translate(x,FY+8-abs(math.sin(q12(t)*20))*3*v); c.scale(fl,1); c.drawPath(sm([(-232,-48),(-230,-118),(-160,-134),(-100,-226),(66,-228),(138,-136),(214,-116),(234,-84),(232,-48)],True,.18),F(col))
        c.drawPath(poly([(-134,-138),(-86,-208),(-14,-208),(-14,-138)]),F(gl)); w=poly([(2,-138),(2,-208),(58,-208),(112,-138)]); c.drawPath(w,F(gl)); c.save(); c.clipPath(w,skia.ClipOp.kIntersect,True); c.translate(40,-174); c.scale(.34,.34); c.drawPath(ell(0,170,130,80),F(drv['top'])); head(c,drv,'s' if ex!='joy' else 'f',ex); c.restore()
        c.drawLine(-6,-134,-6,-56,S(mix(col,'#000000',.25),4)); c.drawLine(20,-112,46,-112,S(mix(col,'#000000',.35),7)); c.drawPath(ell(222,-94,12,15),F('#fff0b8')); c.drawPath(rr(-236,-112,14,28,4),F('#b8322a')); c.restore()
        for q in (-136,140): c.drawPath(ell(x+fl*q,FY-28,42,42),F('#262c3a')); c.drawPath(ell(x+fl*q,FY-28,19,19),F('#cfd6df')); an=x/42; [c.drawLine(x+fl*q,FY-28,x+fl*q+math.cos(an+k*2.09)*17,FY-28+math.sin(an+k*2.09)*17,S('#7d8797',4)) for k in range(3)]
    c.drawPath(poly([(x+fl*224,FY-96),(x+fl*520,FY-150),(x+fl*520,FY+20)]),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear(points=[skia.Point(x+fl*224,0),skia.Point(x+fl*520,0)],colors=[C('#fff0b8',.55),C('#fff0b8',0)]),MaskFilter=blur(6))); cut(c,fn,B,6)
PAL=dict(skin='#d9a27c',hair='#23181a',hs='cap',top='#4f8f7a')
def a16(c,t):
    u=t-T16; c.drawImage(STA,0,0); q=ss(4.6,6.6,q12(u)); d=ss(2.7,3.4,u); wk_=4.6<u<6.6; x=lerp(285,440,q); carp(c,742,-1,'#6f7f96',PAL,'talk' if .5<u<2.4 else 'calm',t); who(c,x,kid(16),dict(na=8,ne=14,fa=-4,fe=14,lean=3+3*d,hd=4+16*d),'worry' if u<5 else 'sad',t=t,seed=2,ph=q12(t)*5,wk=.45 if wk_ else 0,bl=bk(t))
    if d>0: c.drawRect(skia.Rect.MakeWH(PW,PH),skia.Paint(Shader=radial(x,340,640,('#0e1424',0),('#0e1424',.6*d))))
    bub(c,('I only had 2 beers.','Get in!'),680,96,(705,345),u-.45,2.35,z=48); bub(c,('If I call Mom,','she’ll scream.'),525+x-285,90,(x+48,196),u-2.9,9,z=46,bg='#e9edf3',fg=RED,th=1)
def b16(c,t):
    u=t-T16; c.drawImage(STB,0,0); e=eout((u-4.5)/1.0); g=ss(4.5,4.9,q12(u))
    if u>4.5: carp(c,lerp(-330,275,e),1,'#d9604c',MOMP,'happy',t,1-e)
    who(c,735,kid(16),pose(dict(na=52,ne=112,fa=4,fe=14,hd=4),dict(na=14,ne=20,fa=6,fe=16,hd=-3),g),'worry' if u<3.4 else 'happy',fl=-1,t=t,seed=2,mo=talkm(u-1.6,1.3),bl=bk(t),held=(lambda c,p:phone(c,p)) if u<4.7 else None)
    bub(c,('Mom… can you','come get me?'),640,88,(718,186),u-1.55,1.6,z=50); bub(c,('On my way.',),330,150,(650,262),u-3.2,1.5,z=52,bg='#4f9a63',fg=CR); bub(c,('I’m so glad','you called.'),470,96,(330,330),u-5.4,9,z=50); hearts(c,880,190,u-5.8)
SCN=[(SPL,a6,b6,6),(T8,a8,b8,8),(T10,a10,b10,10),(T13,a13,b13,13),(T16,a16,b16,16)]
# ---------- page
def _pg(c): c.drawPaint(F('#f3e7d3')); r=random.Random(2); [sh(c,sm([(-80,y),(300,y+r.uniform(-50,50)),(760,y+r.uniform(-50,50)),(1160,y),(1160,2100),(-80,2100)],True),k,14,.16) for y,k in ((1500,'#efdfc6'),(1720,'#ead6b8'))]
PAGE=surf(W,H,_pg)
def title(c,t): f=ff(63); s='ONE MISTAKE. TWO MOMS.'; f=ff(63*960/f.measureText(s)); b=skia.TextBlob(s,f); rawdrop(c,lambda c:c.drawTextBlob(b,540-f.measureText(s)/2,238,F(NV)),0,3,3,.25)
FR=surf(PW+120,PH+120,lambda c:sh(c,rr(60,60,PW,PH,26),'#ffffff',12))
def panel(c,x,y,fn,t,tag=None,col=NV,a=1):
    c.drawImage(FR,x-60,y-60); c.save(); c.translate(x,y); c.clipPath(rr(0,0,PW,PH,26),skia.ClipOp.kIntersect,True); fn(c,t)
    if tag: w_=ff(34).measureText(tag); sh(c,rr(20,20,w_+36,54,12),col,4); text(c,tag,38,59,34,CR,'montserrat',al='l')
    c.restore()
def panelz(c,y,h,z,fn,t):
    sh(c,rr(40,y,PW,h,26),'#ffffff',12); c.save(); c.translate(40,y); c.clipPath(rr(0,0,PW,h,26),skia.ClipOp.kIntersect,True); c.scale(z,z); c.translate(-(500-500/z)-0*z,0); fn(c,t); c.restore()
def pill(c,n,u):
    k=back(u/.3) if u<.35 else 1
    if k>.02: c.save(); c.translate(540,Y2-20); c.scale(k,k); c.rotate(-1.5); sh(c,rr(-112,-37,224,74,37),RED,6); text(c,f'AGE {n}',0,15,42,CR,'montserrat'); c.restore()
def card(c,u):
    if u<0 or u>2.85: return
    e=back(u/.4,1.3); o=ein((u-2.6)/.25); c.drawRect(skia.Rect.MakeWH(W,H),F('#141c30',.55*min(1,u/.2)*(1-o))); b=6*math.sin(u*60)*(1 if u<.5 or 1.2<u<1.45 else 0); c.save(); c.translate(540+b,lerp(-400,940,e)); k=1-.92*o; c.scale(k,k); c.rotate(-1.5)
    def g(c): c.drawPath(rr(-440,-230,880,460,46),F('#22304a')); c.drawPath(rr(-412,-202,824,404,30),F('#f4f7fb'))
    rawdrop(c,g,0,16,20,.5); c.drawCircle(-340,-134,38,F('#8b97ab')); c.drawCircle(-340,-146,13,F('#f4f7fb')); c.drawPath(sm([(-364,-108),(-352,-124),(-328,-124),(-316,-108)],True),F('#f4f7fb')); text(c,'Unknown',-284,-120,44,NV,'montserrat',al='l'); c.drawCircle(350,-134,24,F(RED)); text(c,'1',350,-121,34,'#ffffff','montserrat')
    for i,(s,w0) in enumerate((('Send me a photo.',.35),('Don’t tell your mom.',1.2))):
        k=back((u-w0)/.25,1.5) if u>w0 else 0
        if k>.02: f=ff(54 if i==0 else 58); w_=f.measureText(s)+60; y=-22+i*118; c.save(); c.translate(-380,y); c.scale(k,k); c.drawPath(rr(0,-52,w_,96,30),F('#dbe3ee' if i==0 else RED)); c.drawTextBlob(skia.TextBlob(s,f),30,16,F(NV if i==0 else '#ffffff')); c.restore()
    c.restore()
LN=[(('How you react',),NV,.25),(('to the',' small things'),NV,.75),(('decides if they',),NV,1.45),(('tell you the',),NV,1.95),(('BIG ones.',),RED,2.45)]
def outro(c,u):
    y0=lerp(2050,0,eout(u/.45)); c.save(); c.translate(0,y0); p=sm([(-40,60)]+[(x,30+22*math.sin(x*.021)+12*math.sin(x*.057)) for x in range(0,1081,60)]+[(1120,60),(1120,2100),(-40,2100)],True,.3); rawdrop(c,lambda c:c.drawPath(p,F('#fbf1de')),0,-8,14,.4)
    y=470
    for i,(L,col,t0) in enumerate(LN):
        k=eout((u-t0)/.25); s=''.join(L); z=(104,104,104,104,150)[i]; f=ff(z); z=min(z,z*900/f.measureText(s)); y+=z*1.22 if i else 0
        if u>t0: c.save(); c.translate(540,y+26*(1-k)); s_=back((u-t0)/.3,2) if i==4 else 1; c.scale(s_,s_); c.saveLayerAlpha(None,int(255*k)); text(c,s,0,0,z,col,'montserrat'); (i==1) and c.drawPath(sm([(-20,22),(150,30),(400,20)]),S('#f7b93c',10)); c.restore(); c.restore()
    k=back((u-.35)/.45,1.4) if u>.35 else 0
    if k>.02: c.save(); c.translate(540,1510); c.scale(2.0*k,2.0*k); c.rotate(1.2*math.sin(q12(u)*3)); rawdrop(c,lambda c:(plant(c,0,-48,1),cupw(c,0,0)),2,4,4,.3); c.restore(); text(c,'Leo & Mia Know',540,1590,44,'#8a7a66','montserrat')
    c.restore()
def frame(c,t):
    c.drawImage(PAGE,0,0)
    if t<TE+.5:
        if t<SPL: title(c,t); panelz(c,372,960,1.5+.03*ss(0,3,t),intro,t)
        else:
            n=max(i for i,s in enumerate(SCN) if s[0]<=t); t0,fa,fb,ag=SCN[n]; e=back((t-SPL)/.45,1.1) if t<SPL+.5 else 1; title(c,t); u=t-t0
            ya,yb=Y1,Y2; d=1-eout(u/.38) if n else 0
            if d>0: p0,pa,pb,_=SCN[n-1]; o=eout(u/.38); panel(c,40-1120*o,ya,pa,t0-.01,'MOM A','#5b6f8a'); panel(c,40-1120*o,yb,pb,t0-.01,'MOM B','#d98a3e')
            if t<SPL+.5: [panelz(c,lerp(372,y,e),lerp(960,PH,e),max(1,lerp(1.53,1,e)),g,t) for y,g in ((ya,fa),(yb,fb))]; pill(c,ag,u-.35); grainp(c); return
            panel(c,40+1120*d,yb,fb,t,'MOM B','#d98a3e'); panel(c,40+1120*d,ya,fa,t,'MOM A','#5b6f8a'); pill(c,ag,u-(.35 if n==0 else .12)); n==3 and card(c,u-.75)
    if t>=TE: outro(c,t-TE)
    grainp(c)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='st':
        from PIL import Image; ts=[float(x) for x in sys.argv[3:]]; o=Image.new('RGB',(432*len(ts),768))
        for k,t in enumerate(ts): q=skia.Surface(W,H); frame(q.getCanvas(),t); o.paste(Image.fromarray(q.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).convert('RGB').resize((432,768),Image.LANCZOS),(432*k,0))
        o.save(sys.argv[2])
    else:
        a_,b_,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgba -s {W}x{H} -r 30 -i - -c:v libx264 -preset fast -crf 20 -maxrate 10M -bufsize 16M -pix_fmt yuv420p -profile:v high -threads 1 {out}'.split(),stdin=subprocess.PIPE); q=skia.Surface(W,H); c=q.getCanvas()
        for f in range(a_,b_): c.save(); c.clear(0xFF000000); frame(c,f/30); c.restore(); p.stdin.write(q.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
        p.stdin.close(); sys.exit(p.wait())
