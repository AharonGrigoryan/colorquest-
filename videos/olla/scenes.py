import os,sys; sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from art import *; from timing import *
BG=Spr(3000,1760,1500,1700,backdrop,1.0,2.2); BGB=Spr(3000,1760,1500,1700,backdrop,.6,9)
SO=Spr(3000,1640,1500,40,soil,1.15); SOD=Spr(3000,1640,1500,40,lambda c:soil(c,'#6d4d30',5,1),1.0); ED=Spr(3000,120,1500,90,edge,1.2); CAN=Spr(700,520,400,340,can); LID=Spr(520,170,260,120,lid_draw); CLD=Spr(500,300,250,150,cloud)
def _halo(c): c.drawPath(body(),skia.Paint(AntiAlias=True,Color=C('#160a06'),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=250,StrokeJoin=skia.Paint.kRound_Join))
HALO=Spr(1300,1200,650,270,_halo,.5,42)
def _sun(c): [ (c.save(),c.rotate(a),shp(c,poly([(-26,-128),(0,-196),(26,-128)]),'#ffc52e',5,0,ink='#b5701a'),c.restore()) for a in range(0,360,30)]; shp(c,ell(0,0,112,112),'#ffd84a',7,.16,.3,(-16,-14),ink='#b5701a')
SUN=Spr(420,420,210,210,_sun)
RL,RR=roots(-1,1),roots(1,2)
def _leg(c): leg(c,0,0)
LEG=Spr(300,1000,120,960,_leg,1.0)
def _mosq(c):
    for a in (-1,0,1): c.drawPath(sm([(a*16,14),(a*34-14,52),(a*46+8,92)]),S('#2b2320',5))
    c.drawLine(-52,4,-104,34,S('#2b2320',6)); shp(c,sm([(-14,-12),(40,-14),(112,8),(120,18),(40,24),(-10,18)],True,1),'#8c7566',5,.25,.1,(-3,-8)); [c.drawLine(q,-10,q-5,20,S('#4b3a31',6)) for q in (30,56,82)]; shp(c,ell(-14,0,30,26),'#77614f',5,.2,.15,(-6,-6)); shp(c,ell(-46,2,20,19),'#6a5443',5,0); shp(c,ell(-52,-4,9,10),'#d9342b',3,0)
MOSQ=Spr(280,150,120,45,_mosq)
def mosq(c,x,y,s,t,fl=1,rot=0):
    c.save(); c.translate(x,y); c.scale(s*fl,s); c.rotate(rot)
    for k in (0,1): c.save(); c.rotate(-60-28*math.sin(t*70+k)+k*34); p=sm([(0,0),(50,-20),(108,-10),(112,8),(50,14)],True,1); c.drawPath(p,F('#d9eef7',.72)); c.drawPath(p,S('#4f6a78',4)); c.restore()
    MOSQ.draw(c); c.restore()
def cam(c,cx,cy,z): c.translate(540,960); c.scale(z,z); c.translate(-cx,-cy)
def shake(t,t0,a,d=.35): u=(t-t0)/d; return (0,0) if u<0 or u>1 else (a*(1-u)*math.sin(u*31),a*(1-u)*math.cos(u*27))
_r=random.Random(21); EM=[(_r.choice((-1,1)),_r.uniform(70,500),_r.random(),_r.uniform(.28,.5),_r.uniform(8,13)) for _ in range(54)]
def drops(c,t,rate,lv,reach=230):
    yw=488-430*lv
    for i,(s,y,ph,sp,r) in enumerate(EM):
        if i/len(EM)>rate or y<yw+10: continue
        u=(t*sp+ph)%1; X=wx(y,-30)+u*reach; drop(c,s*X,y+u*u*70,r*(.7+.4*u),-90*s+math.degrees(u*.5)*s,ss(0,.1,u)*(1-ss(.72,1,u)))
    for k in range(7):
        u=(t*.33+k*.29)%1
        if k/7<rate: drop(c,-90+k*30,492+u*170,11,180,ss(0,.12,u)*(1-ss(.7,1,u)))
def pour(c,x,y0,y1,t,a,w=34):
    if a<=0: return
    y1=lerp(y0,y1,cl(a*1.6)); L=[(x-8+math.sin(t*22+k)*3,lerp(y0,y1,k/6)) for k in range(7)]; p=poly([(q[0]-w*(.35+.10*k/6),q[1]) for k,q in enumerate(L)]+[(q[0]+w*(.35+.10*(6-k)/6),q[1]) for k,q in enumerate(L[::-1])]); c.drawPath(p,S('#0f3c5e',7)); c.drawPath(p,F('#54bdf0')); c.drawPath(poly([(q[0]-4,q[1]) for q in L],False),S('#d3f3ff',6,.8))
    for k in range(7): u=(t*2.4+k*.143)%1; ang=-150+k*20; drop(c,x+math.cos(math.radians(ang))*u*80,y1-math.sin(math.radians(-ang))*u*70*-1+u*u*70-20,6+k%3*2,ang+90,(1-u)*.95)
def dust(c,t,t0,x,y,n=16,s=1,cols=('#7a5135','#5b3823','#96694a')):
    u=(t-t0)/.75
    if not 0<u<1: return
    r=random.Random(int(t0*97)); 
    for i in range(n): a=r.uniform(-168,-12); v=r.uniform(260,680)*s; X=x+math.cos(math.radians(a))*v*u*.75+r.uniform(-150,150)*s; Y=y+math.sin(math.radians(a))*v*u+760*s*u*u; c.save(); c.translate(X,Y); c.rotate(u*r.uniform(-400,400)); shp(c,blob(0,0,r.uniform(9,24)*s*(1-u*.4),7,.25,.8,random.Random(i)),r.choice(cols),4*s,.2,0,(-4,-4)); c.restore()
def stars(c,t,t0,x,y,col='#ffd83a',n=8,R0=150):
    u=(t-t0)/.5
    if 0<u<1:
        for i in range(n): a=i*2*math.pi/n+.3; q=eout(u)*R0; c.save(); c.translate(x+math.cos(a)*q,y+math.sin(a)*q); c.rotate(math.degrees(a)); c.drawLine(-28*(1-u),0,28*(1-u),0,S(INK,18)); c.drawLine(-28*(1-u),0,28*(1-u),0,S(col,10)); c.restore()
def cracks(c,a,seed=3):
    r=random.Random(seed)
    for i in range(16):
        x=-820+i*110+r.uniform(-30,30); P=[(x,6)]; [P.append((P[-1][0]+r.uniform(-34,34),P[-1][1]+r.uniform(34,64))) for _ in range(r.randint(2,5))]; p=ribbon(P,17*a,2,a)
        if p: c.drawPath(p,F('#3c2413',.85*a))
def garden(c,t,cx=0,cy=150,z=1,plants=(),pots=(),lid=None,rg=0,halo=0,dry=0,hole=None,rate=0,wet=0,mood=None,back_=None,mid=None,over=None,blur=0,sun=None,cl_=1,snow=0):
    c.save(); cam(c,cx,cy,z); c.save(); c.translate(cx*.25,0); (BGB if blur else BG).draw(c); c.restore()
    if sun: SUN.draw(c,sun[0],sun[1],sun[2]*(1+.03*math.sin(t*5)),None,t*22)
    if cl_: CLD.draw(c,((t*22+300)%2200)-1100,-810,.8); CLD.draw(c,((t*15+1500)%2200)-1100,-690,.55,None,0,.95)
    if mood: c.drawRect(skia.Rect.MakeLTRB(-2000,-2000,2000,40),F(*mood))
    if back_: back_(c)
    for f,x,k in plants: f(c,x,**{**dict(t=t),**k})
    SO.draw(c)
    if dry>0: SOD.draw(c,a=dry); cracks(c,dry)
    if wet>0: c.save(); c.clipRect(skia.Rect.MakeLTRB(-2000,8,2000,2000)); c.drawRect(skia.Rect.MakeLTRB(-2000,0,2000,1500),skia.Paint(Shader=grad(0,120+900*wet,('#120905',.62),('#120905',.55*wet),('#120905',0)))); c.restore()
    if snow>0: c.drawRect(skia.Rect.MakeLTRB(-2000,4,2000,1600),F('#9fc4dc',.22*snow))
    if halo>0: c.save(); c.clipRect(skia.Rect.MakeLTRB(-2000,8,2000,2000)); HALO.draw(c,0,0,.72+.36*halo,.86+.18*halo,0,.55*ss(0,.5,halo)); c.restore()
    if hole is not None and hole>0: h=body(26*hole,-4,PB); c.drawPath(h,skia.Paint(AntiAlias=True,Shader=grad(0,520,'#4a2d1c','#24130b'))); c.drawPath(h,S(INK,7)); c.drawLine(-wx(0,20),-4,wx(0,20),-4,S('#24130b',12))
    if not snow: ED.draw(c)
    else: ED.draw(c,a=1-snow); shp(c,sm([(-1500,30),(-1500,-14)]+[(-1500+i*110,-30-14*math.sin(i*1.7)) for i in range(1,28)]+[(1500,-14),(1500,30)]+[(1500-i*150,16+9*math.sin(i*2.1)) for i in range(20)],True,1),'#f4fbff',6,.10,0,(0,-18),ink='#5a7f98',a=snow)
    if rg>0: draw_roots(c,RL,rg); draw_roots(c,RR,rg)
    if mid: mid(c)
    for P_ in pots: pot(c,t,**P_)
    if rg>.55 and pots: draw_front(c,lin(.55,1,rg))
    if rate>0: drops(c,t,rate,pots[0].get('lv',.8))
    if lid is not None: LID.draw(c,lid[0],PT+lid[1],1,None,lid[2])
    if over: over(c)
    c.restore()
def pot(c,t,x=0,y=0,cut=1,lv=0,s=1,sy=None,g=None,rot=0,fz=0,amp=1):
    c.save(); c.translate(x,y+PB); c.rotate(rot); c.scale(s,s if sy is None else sy); c.translate(0,-PB)
    if cut<1: pot_front(c,g)
    if cut>0:
        yw=lerp(20,540,cut); c.save(); c.clipRect(skia.Rect.MakeLTRB(-300,-200,300,yw)); pot_cut_back(c,g); water(c,lv,t,frozen=fz,amp=amp); c.restore()
        if cut<1: c.drawLine(-wx(yw,-3),yw,wx(yw,-3),yw,S('#fff3d0',10))
    pot_rim(c,g); c.restore()
def tp(x,seed,**k): return (tomato_plant,x,dict(seed=seed,**k))
def fall(t,t0,h,d=.34): # returns dy, squash
    u=(t-t0)/d
    if u<0: return -h,1
    if u<1: return -h*(1-u*u),1.04
    v=(t-t0-d)/.32; return 0,1-.13*math.sin(math.pi*cl(v))*(1-cl(v)) if v<1 else 1
def pill(c,s,x,y,size,bg='#fff4d6',fg='#23150e',a=1,k=1):
    f=skia.Font(FONT['montserrat'],size); w=f.measureText(s); c.save(); c.translate(x,y); c.scale(k,k); shp(c,rr(-w/2-size*.7,-size*.95,w+size*1.4,size*1.75,size*.5),bg,7,.10,0,(0,-8),a=a); text(c,s,0,size*.30,size,fg,'montserrat',a=a); c.restore()
def xmark(c,x,y,s,a=1):
    for q,w in ((INK,66),('#e63a2e',42)): c.drawLine(x-s,y-s,x+s,y+s,S(q,w,a)); c.drawLine(x+s,y-s,x-s,y+s,S(q,w,a))
def rain(c,t,a,y1=0):
    for i in range(150): u=(t*1.9+i*.618)%1; x=-1000+((i*137)%2000)-60*u; y=-1000+u*(1000+y1); c.drawLine(x,y,x-9,y+62,S('#d8f2ff',5,.75*a)); (u>.95 and c.drawOval(skia.Rect.MakeLTRB(x-26,y1-8,x+14,y1+4),S('#d8f2ff',4,.8*a)))
# ================= scenes: f(c,t) with t = absolute time
def s0(c,t):
    f=w(0,'fill'); wa=w(0,'walk'); land=.42; y,q=fall(t,.02,760,.40); dx,dy=shake(t,land,16); pl=ss(f+.2,f+1.5,t); lv=.88*ss(f+.15,wa+.1,t); ca=ss(f-.25,f+.15,t)*(1-ss(wa-.15,wa+.25,t))
    def over(c):
        dust(c,t,land,0,-10,22)
        if ca>0: pour(c,30,-405,488-430*lv-10 if lv>.02 else 470,t,ss(f+.05,f+.25,t)*(1-ss(wa-.25,wa-.1,t)))
        if ca>0: CAN.draw(c,330+700*(1-ca),-430-120*(1-ca),.82,None,-34*ss(f-.05,f+.2,t)*(1-ss(wa-.3,wa,t)))
    def back_(c):
        if t>wa-.1:
            u=t-wa+.1; X=60+u*560
            for k in (0,1): a=26*math.sin(u*7.5+k*math.pi); LEG.draw(c,X+k*16,-8-26*max(0,math.cos(u*7.5+k*math.pi)),.92,None,-a*.8)
    garden(c,t,dx,150+dy,1.0+.05*ss(0,3.5,t),[tp(-400,1,dr=.85*(1-pl),ripe=.25,HH=560),tp(410,2,dr=.9*(1-pl),ripe=.2,HH=520)],[dict(y=y,s=2-q,sy=q,cut=ss(.75,f+.1,t),lv=lv)],hole=1-ss(land,land+.35,t),dry=.75*(1-ss(f+.6,wa+1,t)),over=over,back_=back_,sun=(330,-760,.8))
CH=[]; _q=random.Random(6)
for i in range(8):
    y=-330+i*96; CH.append(crv([(-150,y)]+[(-150+k*50+_q.uniform(-10,10),y+_q.uniform(-34,34)) for k in range(1,6)]+[(150,y+_q.uniform(-20,20))],50))
def _macro(c):
    c.drawRect(skia.Rect.MakeLTRB(-460,-460,-140,460),skia.Paint(Shader=grad(-460,460,'#6fcdf4','#2f93d1','#1b62a5'))); r=random.Random(8)
    c.drawRect(skia.Rect.MakeLTRB(140,-460,460,460),F('#5a3823')); [shp(c,blob(r.uniform(160,480),r.uniform(-460,460),r.uniform(26,60),8,.2,.85,r),r.choice(['#7d5236','#8f6242','#6a4329','#a57a55','#b9a48d']),6,.25,.12,(-9,-9)) for _ in range(70)]
    shp(c,poly([(-150,-470),(150,-470),(150,470),(-150,470)]),'#d58e60',9,0,tex=T_CLAY); [shp(c,blob(r.uniform(-140,140),r.uniform(-450,450),r.uniform(10,32),7,.25,.8,r),r.choice(['#e3a57a','#c47a4c','#eab78f','#b86d42']),0) for _ in range(90)]
    for P in CH: p=sm([tuple(q) for q in P[::4]],False,1); c.drawPath(p,S(INK,50)); c.drawPath(p,S('#5b2c17',37))
    c.drawLine(-150,-470,-150,470,S(INK,9)); c.drawLine(150,-470,150,470,S(INK,9))
    for P in CH: c.drawCircle(-156,float(P[0][1]),16,F('#2a78b8')); c.drawCircle(152,float(P[-1][1]),16,F('#4a2a18'))
MAC=Spr(920,920,460,460,_macro,1.3)
def lens(c,t,x,y,k,flow):
    c.save(); c.translate(x,y); c.scale(k,k); c.save(); c.rotate(42); shp(c,rr(410,-40,430,80,30),'#a5642c',11,.25,.2,(0,-18),T_WOOD); shp(c,rr(400,-52,60,104,10),'#d9b04a',9,.2); c.restore()
    c.save(); c.clipPath(ell(0,0,418,418),skia.ClipOp.kIntersect,True); MAC.draw(c)
    for i in range(7): u=(t*.22+i*.31)%1; c.drawCircle(-390+((i*67)%220),430-860*u,9+i%3*4,S('#e6f8ff',5,.8))
    for i,P in enumerate(CH):
        p=ribbon(P,24,20,cl(flow*1.5-i*.06)); p and c.drawPath(p,F('#4db9ee')); 
        if flow*1.5-i*.06>1:
            for k in range(2): u=(t*.75+i*.37+k*.5)%1; drop(c,152+u*230,P[-1][1]+u*u*40,20*(.6+.5*u),-90,ss(0,.12,u)*(1-ss(.7,1,u)))
        if flow>.2:
            for k in range(3):
                u=(t*.8+i*.21+k*.33)%1
                if u<flow*1.5-i*.06: q=P[int(u*(len(P)-1))]; c.drawCircle(float(q[0]),float(q[1]),7,F('#e2f7ff',.95))
    c.drawPath(ell(-150,-190,200,120),F('#ffffff',.10)); c.drawPath(sm([(-330,-120),(-270,-230),(-160,-320)]),S('#ffffff',26,.55)); c.restore()
    c.drawCircle(0,0,430,S(INK,52)); c.drawCircle(0,0,430,S('#d9b04a',34)); c.drawPath(sm([(-300,-300),(-120,-408),(80,-418)]),S('#fff0b8',9,.9)); c.restore()
def s1(c,t):
    a=LS[1]; h=w(1,'tiny'); k=back((t-a-.05)/.42,1.4); z=1.25+.12*ss(a,LS[2],t)
    garden(c,t,-60,230,z,[tp(-400,1,dr=.15,ripe=.3,HH=560),tp(410,2,dr=.2,ripe=.25,HH=520)],[dict(lv=.88)],blur=0)
    if k>0: lens(c,t,lerp(300,540,cl(k)),lerp(1150,770,cl(k)),1.03*max(.01,k)*(1+.04*math.sin(math.pi*lin(h,h+.35,t))),ss(h-.1,h+1.5,t))
def s2(c,t):
    a=LS[2]; p=w(2,'pulls'); d=ss(a-.2,p-.3,t); g=ss(p-.1,LS[3]-.2,t)
    garden(c,t,0,lerp(60,120,ss(a,p,t)),lerp(1.0,1.10,ss(a,p,t)),[tp(-420,1,dr=.15+.45*d*(1-g),ripe=.35,HH=560),tp(430,2,dr=.2+.45*d*(1-g),ripe=.3,HH=520)],[dict(lv=.88-.26*g)],dry=d*.95*(1-.45*g),halo=g,rate=ss(p-.15,p+.5,t),sun=(20,-560,1.05*back((t-a)/.35)),over=lambda c:arrows(c,t,g))
def arrows(c,t,g):
    if g<=0: return
    for s in (-1,1):
        for y in (190,330): x=s*(300+18*math.sin(t*7)); c.save(); c.translate(x,y); c.scale(s,1); p=poly([(-40,-16),(24,-16),(24,-42),(82,0),(24,42),(24,16),(-40,16)]); shp(c,p,'#ffd83a',7,.15,0,(-4,-8),a=.95*ss(0,.25,g)*(1-ss(.75,1,g))); c.restore()
def s3(c,t):
    a=LS[3]; sl=w(3,'slows'); st=w(3,'stays'); r=ss(a,a+.35,t); wt=ss(a+.2,sl+.5,t); lv=.62
    def over(c):
        rain(c,t,r,4); k=back((t-st+.1)/.35)
        if k>0: y=488-430*lv; c.save(); c.translate(0,y); c.scale(max(.01,k),1); [c.drawLine(x,0,x+26,0,S('#ffd83a',9)) for x in range(-262,250,48) if abs(x+13)>0]; c.restore()
    garden(c,t,0,lerp(90,200,ss(a,st,t)),lerp(1.0,1.12,ss(a,st,t)),[tp(-420,1,dr=.1*(1-r),ripe=.4,HH=580),tp(430,2,dr=.1*(1-r),ripe=.35,HH=540)],[dict(lv=lv)],halo=1,wet=wt,rate=lerp(.9,.07,ss(a+.5,sl+.7,t)),mood=('#2c4358',.55*r),over=over,cl_=0,back_=lambda c:[CLD.draw(c,x+40*math.sin(t+x),y-300*(1-r),s,None,0,1,DK) for x,y,s in ((-380,-660,1.25),(60,-720,1.5),(450,-650,1.2))])
DK=skia.ColorFilters.Blend(C('#5d7284'),skia.BlendMode.kMultiply)
def s4(c,t):
    a=LS[4]; r0=w(4,'roots'); e=LS[5]; g=ss(a+.35,e-.5,t)*.98; wk=1+int(3*lin(a+.1,r0+.5,t)*.999+.0)
    garden(c,t,lerp(-190,0,ss(a+.4,e-.6,t)),lerp(120,235,ss(a,r0+.6,t)),lerp(1.28,1.08,ss(r0,e,t)),[tp(-400,1,g=.86+.14*g,ripe=.3+.7*g,HH=640),tp(400,2,g=.84+.16*g,ripe=.25+.7*g,HH=600)],[dict(lv=.8)],rg=g,halo=.9,rate=.45,sun=(200,-740,.7))
    k=back((t-a-.05)/.3)*(1-ss(r0+1.0,r0+1.3,t)); 
    if k>.02: pill(c,f'WEEK {wk}',540,250,74,k=k*(1+.1*max(0,math.sin(math.pi*((lin(a+.1,r0+.5,t)*3)%1*3))) if t<r0+.5 else k))
def olla_shape(o=0): return sm([(-86-o,-250),(-80-o,-205),(-150-o,-150),(-236-o,-20),(-210-o,130),(-110-o,220+o),(110+o,220+o),(210+o,130),(236+o,-20),(150+o,-150),(80+o,-205),(86+o,-250)],True,1)
def olla(c,cut=0,lv=.8,t=0):
    p=olla_shape(); shp(c,p,clay(x=236) if not cut else '#eab58d',8,.0,tex=T_CLAY)
    if cut:
        i=sm([(-52,-250),(-50,-190),(-118,-130),(-200,-16),(-178,116),(-92,188),(92,188),(178,116),(200,-16),(118,-130),(50,-190),(52,-250)],True,1); shp(c,i,grad(-200,200,'#5d2f1c','#9c5836','#54291a',h=True),5,0); c.save(); c.clipPath(i,skia.ClipOp.kIntersect,True); y=188-330*lv; top=[(q,y+math.sin(q*.03+t*4)*4) for q in range(-230,231,20)]; c.drawPath(poly(top+[(230,240),(-230,240)]),skia.Paint(AntiAlias=True,Shader=grad(y,200,'#62c4ee','#2272b6'))); c.drawPath(sm(top),S('#eafaff',7)); c.restore()
    else:
        c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True); [c.drawPath(sm([(-260,y),(0,y+44),(260,y)]),S(q,wd)) for y,q,wd in ((-60,'#7a3b22',12),(-26,'#f0d3a4',20),(8,'#7a3b22',12))]; c.drawPath(sm([(-170,-90),(-196,0),(-160,120)]),S('#fff0d8',20,.45)); c.restore(); c.drawPath(p,S(INK,8))
    shp(c,ell(0,-252,104,24),clay(x=104),8,0); shp(c,ell(0,-254,76,14),'#3a1c10',5,0)
OL=Spr(560,560,280,310,olla,1.5)
def s5(c,t):
    a=LS[5]; o=w(5,'olla'); k=back((t-a-.02)/.36); garden(c,t,0,40,1.12,[tp(-440,1,ripe=1,HH=620),tp(450,2,ripe=1,HH=600)],blur=1)
    c.save(); c.translate(540,830); c.rotate(t*14); [c.drawPath(poly([(0,0),(math.cos(i*math.pi/9-.09)*1500,math.sin(i*math.pi/9-.09)*1500),(math.cos(i*math.pi/9+.09)*1500,math.sin(i*math.pi/9+.09)*1500)]),F('#ffe27a',.42)) for i in range(18)]; c.restore()
    c.drawOval(skia.Rect.MakeLTRB(300,1035,780,1105),F('#1a0b05',.35)); OL.draw(c,540,830+8*math.sin(t*3),1.18*max(.01,k),None,4*math.sin(t*4)); q=back((t-o+.08)/.3)
    if q>0: c.save(); c.translate(540,360); c.scale(q,q); c.rotate(-3); text(c,'OLLA',0,70,270,'#ffd83a','luckiest-guy',out=46,ink=INK); c.restore(); pill(c,'say “OH-yah”',540,520,50,k=q)
UK=skia.FontMgr().matchFamilyStyle('AR PL UKai TW',skia.FontStyle()) or skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/arphic/ukai.ttc',2)
def _china(c):
    c.drawRect(skia.Rect.MakeLTRB(-1000,-1400,1000,60),skia.Paint(Shader=grad(-1100,0,'#f4dfae','#f6d79a','#efc27e'))); r=random.Random(2); shp(c,ell(-250,-690,120,120),'#f08a4a',7,0,ink='#a8552a')
    for y,col,am,k in ((-430,'#b9c7a6',150,.0042),(-330,'#93ad84',120,.006),(-210,'#73955f',70,.008)): shp(c,sm([(-1000,60)]+[(x,y-am*math.sin(x*k+y)-am*.5*math.sin(x*k*2.3+y*2)) for x in range(-1000,1001,70)]+[(1000,60)],False,1),col,7,.10,.15,(-10,-26))
    for i in range(5): c.drawPath(sm([(-1000,-130+i*34),(-300,-150+i*34+8*math.sin(i)),(300,-120+i*34),(1000,-140+i*34)]),S('#587a45',6,.7))
CHN=Spr(2000,1480,1000,1400,_china,1.0,1.2)
def farmer(c,t):
    a=6*math.sin(t*3); shp(c,sm([(-70,-8),(-84,-190),(-54,-330),(54,-330),(88,-190),(74,-8)],True,.7),'#5b7f95',8,.22,.12,(-22,0)); shp(c,rr(-72,-214,146,26,8),'#c9a15c',6,.15); [shp(c,rr(x,-14,54,20,8),'#3a2a20',6,0) for x in (-62,10)]
    c.save(); c.translate(-46,-292); c.rotate(28+a*.5); shp(c,rr(-150,-24,160,46,22),'#6b90a6',8,.2,.1,(0,-12)); shp(c,ell(-158,0,20,18),'#d9a273',6,0); c.save(); c.translate(-166,8); c.rotate(-40+a); shp(c,sm([(-70,-26),(0,-30),(22,-10),(16,30),(-54,34),(-78,8)],True,1),'#b98a55',7,.2,.15,(-6,-8),T_WOOD); c.restore(); c.restore()
    shp(c,ell(0,-352,40,42),'#d9a273',7,.15); shp(c,sm([(-128,-352),(-60,-396),(0,-452),(60,-396),(128,-352),(0,-330)],True,.6),'#e6c578',8,.18,.15,(-14,-16)); [c.drawLine(0,-446,x,-342,S('#a8833c',4,.7)) for x in (-90,-46,0,46,90)]
def melon(c,x,y,k):
    c.save(); c.translate(x,y); c.scale(k,k); p=ell(0,0,62,50); shp(c,p,'#6da544',6,.2,.2,(-12,-12)); c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True); [c.drawPath(sm([(q*1.0,-52),(q*1.5,0),(q,52)]),S('#3d7a2c',8)) for q in (-38,-14,12,36)]; c.restore(); c.drawPath(p,S(INK,6)); c.restore()
def scroll(c,t,t0):
    u=cl((t-t0)/.5); 
    if u<=0: return
    n=9; wd=66; k=back(u,1.1); c.save(); c.translate(540,345); c.scale(1.0,1.0); c.rotate(-2)
    for i in range(n): x=(i-(n-1)/2)*wd*k; shp(c,rr(x-31,-190,62,380,6),mix('#e2bd77','#d3a95f',(i%3)/2),6,.14,.15,(-6,0),T_WOOD)
    for y in (-130,130): c.drawLine(-(n/2)*wd*k,y,(n/2)*wd*k,y,S(INK,12)); c.drawLine(-(n/2)*wd*k,y,(n/2)*wd*k,y,S('#b5452f',6))
    f=skia.Font(UK,72); f.setEmbolden(True)
    for j,ch in enumerate('氾勝之書'): a=ss(.55+.10*j,.7+.10*j,(t-t0)/1.0); c.drawTextBlob(skia.TextBlob(ch,f),3.0*wd*k-36,-64+j*78-28,F('#2a1610',a))
    a=ss(.4,.9,(t-t0)); c.save(); c.translate(-70,10); c.scale(.42,.42); b=S('#2a1610',17,a); c.drawPath(olla_shape(),b); c.drawLine(-440,-190,-120,-190,b); c.drawLine(120,-190,440,-190,b); [c.drawPath(sm([(s*330,-190),(s*350,-290),(s*(290),-360)]),b) or c.drawPath(sm([(s*350,-290),(s*420,-330)]),b) for s in (-1,1)]; c.drawPath(sm([(-190,0),(-60,-14),(60,12),(190,0)]),b); c.restore(); c.restore()
def s6(c,t):
    a=LS[6]; wr=w(6,'wrote'); c.save(); cam(c,lerp(-50,30,lin(a,LS[7],t)),lerp(-10,-55,ss(a,wr,t)),1.04); CHN.draw(c); c.save(); c.translate(408,8); c.scale(.94,.94); farmer(c,t); c.restore()
    for x in (-500,-40): [SQL.draw(c,x+dx+4*math.sin(t*2+dx),dy,k,None,an) for dx,dy,k,an in ((-60,-60,.62,-20),(60,-66,.66,16),(0,-120,.6,4))]
    SO.draw(c,cf=WARM); 
    for x in (-290,205): c.save(); c.translate(x,184); c.scale(.72,.72); HALO.draw(c,0,-210,.9,.75,0,.5); olla(c,1,.62+.25*lin(a,LS[7],t)*(x>0),t); c.restore()
    for x,k in ((-560,.9),(-440,.75),(20,.85),(-90,.7)): melon(c,x,-26,k)
    for i in range(5): u=(t*1.5+i*.2)%1; drop(c,206+(1-u)*32,-235+u*250,11,14,1 if u<.93 else 0)
    for s,x in ((1,-290),(-1,-290),(1,205),(-1,205)):
        for i in range(4): u=(t*.4+i*.27+x)%1; y=150+i*42; drop(c,x+s*(164+u*90-abs(i-1.5)*8),y+u*20,9,-90*s,ss(0,.15,u)*(1-ss(.65,1,u)))
    c.restore(); scroll(c,t,wr-.12)
WARM=skia.ColorFilters.Blend(C('#ffdca6'),skia.BlendMode.kMultiply)
def shower(c,t,X,Y,wind,a):
    # water from a watering can: some of it drifts off as mist when the wind blows
    if a<=0: return
    r=random.Random(4)
    for i in range(110):
        o=r.random(); u=(t*1.25+o)%1; vx=r.uniform(-330,60); y0=r.uniform(-26,26); x=X+vx*u+r.uniform(-14,14); y=Y+y0+(-Y+20)*u*u*.86+(-Y)*.14*u; lost=r.random()<.45; sz=r.uniform(8,14)
        if lost and wind>0 and u>.25: q=(u-.25)/.75*wind; x+=520*q*q; y-=230*q*q; c.drawCircle(x,y,9+30*q,F('#f1fbff',.62*(1-q)*a)); (q<.35) and drop(c,x,y,sz*(1-q),-60*q,a)
        elif y<4: drop(c,x,y,sz,-vx*.05*(1-u),a)
        else: q=(y-4)/22; c.drawOval(skia.Rect.MakeXYWH(x-12-14*q,-4,24+28*q,8),F('#d8f3ff',.6*(1-min(1,q))*a))
def s7(c,t):
    a=LS[7]; s=w(7,'sun'); wi=w(7,'wind'); q=ss(wi-.1,wi+.3,t); h=ss(s-.1,s+.35,t); tl=ss(a+.12,a+.42,t); po=ss(a+.34,a+.55,t)
    def over(c):
        for i in range(9):
            u=(t*.55+i*.37)%1; x=-520+i*128+26*math.sin(i*2.1)+q*260*u; y=-6-330*u; al=.85*h*math.sin(math.pi*u); (al>.02) and c.drawPath(sm([(x+math.sin(k*1.5+t*4+i)*13,y-k*24) for k in range(5)]),S('#ffffff',10,al))
        dx,dy,ro=385+520*(1-ss(a-.05,a+.22,t)),-452,-34*tl; an=math.radians(ro); sx,sy=-325*.86,-190*.86; shower(c,t,dx+sx*math.cos(an)-sy*math.sin(an),dy+sx*math.sin(an)+sy*math.cos(an),q,po); CAN.draw(c,dx,dy+5*math.sin(t*3),.86,None,ro)
        for i in range(6):
            u=(t*.9+i*.19)%1; x=-700+u*1500; y=-600+i*74+14*math.sin(t*3+i); (q>0) and c.drawPath(sm([(x,y),(x+90,y-14),(x+190,y+6),(x+260,y-6)]),S('#ffffff',9,.8*q*math.sin(math.pi*u)))
    garden(c,t,0,40,1.05,[tp(-430,1,dr=.55,ripe=.3,HH=520),tp(440,2,dr=.6,ripe=.3,HH=360,stake=False)],dry=.8,wet=0,over=over,sun=(-180,-640,1.2+.35*back((t-s+.05)/.3) if t>s-.05 else 1.2),mood=('#ffb54a',.16))
def tank(c,x,lv,t,lab,col):
    c.save(); c.translate(x,1010); p=sm([(-170,-560),(-176,-40),(-150,0),(150,0),(176,-40),(170,-560)],False,.5); g=rr(-172,-570,344,580,44); c.drawPath(g,F('#e8f7fd',.42)); c.save(); c.clipPath(g,skia.ClipOp.kIntersect,True); y=4-548*lv; top=[(q,y+math.sin(q*.035+t*5+x)*7) for q in range(-190,191,19)]; c.drawPath(poly(top+[(190,20),(-190,20)]),skia.Paint(AntiAlias=True,Shader=grad(y,10,'#62c4ee','#2f93d1','#1b62a5'))); c.drawPath(sm(top),S('#eafaff',9)); [c.drawCircle(-110+k*44,10-((t*.4+k*.23)%1)*540*lv,6+k%3*3,S('#e2f8ff',4,.8)) for k in range(6)]; c.restore()
    c.drawPath(g,S(INK,13)); [c.drawLine(110,-k*110-20,160,-k*110-20,S(INK,7)) for k in range(1,5)]; c.drawPath(sm([(-138,-500),(-142,-300),(-138,-150)]),S('#ffffff',18,.7)); shp(c,rr(-196,-600,392,56,20),col,10,.2,.2,(0,-12)); c.restore(); pill(c,lab,x,1110,46)
def s8(c,t):
    a=LS[8]; n=w(8,'70%'); garden(c,t,0,60,1.1,[tp(-440,1,ripe=1,HH=620),tp(450,2,ripe=1,HH=600)],blur=1); c.drawRect(skia.Rect.MakeWH(W,H),F('#0f2a3a',.35)); k=back((t-a)/.35); d=ss(n-.5,n+.75,t)
    c.save(); c.translate(0,1500*(1-min(1,k)) if k<1 else 0); c.translate(0,44); tank(c,290,.95,t,'WATERING CAN','#4f9d6b'); tank(c,790,lerp(.95,.285,d),t,'OLLA','#c97b4c'); c.restore(); q=back((t-n+.05)/.3)
    if q>0: c.save(); c.translate(540,270); c.scale(q,q); c.rotate(-2); text(c,'UP TO 70% LESS',0,44,122,'#ffd83a','luckiest-guy',out=34,ink=INK); c.restore(); pill(c,'than a watering can',540,388,44,k=q)
def table(c):
    [shp(c,rr(-700,240+i*150,1400,150,0),mix('#8f5e37','#825331',i%2),7,.14,.10,(0,-12),T_WOOD) for i in range(6)]; shp(c,poly([(-700,0),(700,0),(700,190),(-700,190)]),'#d2a06a',0,0,tex=T_WOOD); [c.drawLine(x*560/(560),0,x*1.28,190,S(INK,5,.7)) for x in (-560,-330,-110,110,330,560)]; c.drawLine(-700,0,700,0,S(INK,7)); shp(c,rr(-720,188,1440,62,4),'#b57d4b',8,.2,.25,(0,-14),T_WOOD)
TB=Spr(1400,1100,700,10,table,1.0)
def updown(c,cork):
    shp(c,poly([(-122,-250),(122,-250),(178,170),(-178,170)]),clay(x=178),8,0,tex=T_CLAY); p=skia.Path(); p.moveTo(-204,160); p.quadTo(0,196,204,160); p.lineTo(212,250); p.quadTo(0,292,-212,250); p.close(); shp(c,p,clay(x=212),8,0,tex=T_CLAY); shp(c,ell(0,-250,123,34),'#e2a077',8,.12,0,(-8,-8),T_CLAY); shp(c,ell(0,-250,34,12),'#2a120a',6,0)
def corkd(c): shp(c,poly([(-40,-54),(40,-54),(30,44),(-30,44)]),'#d9ae74',7,.2,.2,(-9,0),T_CLAY); shp(c,ell(0,-54,40,11),'#ecc890',6,0); [c.drawCircle(x,y,4,F('#8f6534')) for x,y in ((-14,-20),(12,4),(-6,24),(20,-30))]
def s9(c,t):
    a=LS[9]; pl=w(9,'Plug'); ho=w(9,'hole'); bu=w(9,'bury'); ri=w(9,'rim'); on=w(9,'one')
    if t<bu-.12:
        c.save(); cam(c,0,-160,1.0); BGB.draw(c,0,140); TB.draw(c,0,150); c.restore(); X=540; Y=965
        if t<pl:
            v=ss(on+.12,on+.42,t); k=back((t-a+.05)/.25); c.save(); c.translate(540+1300*v*v,985-120*v); c.rotate(50*v); OL.draw(c,0,0,1.05*k); shp(c,poly([(150,-170),(330,-230),(372,-110),(192,-50)]),'#fff4d6',8,.1); c.drawLine(80,-235,168,-130,S(INK,6)); c.save(); c.translate(262,-140); c.rotate(-18); text(c,'$$$',0,30,86,'#2f8f45','luckiest-guy'); c.restore(); c.restore(); q=back((t-on+.1)/.22)
            if q>0 and v<.7: xmark(c,540,965,210*q,1-v)
        if t>pl-.3:
            k=(t-pl+.3)/.3; y=Y-900*(1-ein(k)) if k<1 else Y; b=1-.10*math.sin(math.pi*lin(pl,pl+.25,t)); f=lin(ho-.02,ho+.20,t); z=1+.12*ss(pl,ho,t); c.save(); c.translate(X,y+250); c.scale(1.18*z*(2-b),1.18*z*b); c.drawOval(skia.Rect.MakeLTRB(-235,-22,235,34),F('#1a0b05',.35)); c.translate(0,-250); updown(c,0)
            if t<ho+.15 and t>pl+.05: r_=1+.12*math.sin(t*16); c.drawPath(ell(0,-250,78*r_,40*r_),skia.Paint(AntiAlias=True,Color=C('#ffd83a'),Style=skia.Paint.kStroke_Style,StrokeWidth=10,PathEffect=skia.DashPathEffect.Make([26,18],t*60)))
            if t>pl+.1: cy=lerp(-760,-274,f*f); c.save(); c.clipRect(skia.Rect.MakeLTRB(-300,-1200,300,-248 if f>=1 else 400)); c.translate(0,cy+math.sin(t*9)*8*(1-f)); corkd(c); c.restore()
            stars(c,t,ho+.18,0,-270); c.restore()
    else:
        l=bu+.30; y,q=fall(t,bu-.1,760,.40); dx,dy=shake(t,l,14); k=back((t-ri+.12)/.3)
        def over(c):
            dust(c,t,l,0,-10,20)
            if k>0:
                for s in (-1,1): c.save(); c.translate(s*(290+16*math.sin(t*8)),-26); c.scale(-s*k,k); shp(c,poly([(-70,-20),(10,-20),(10,-50),(70,0),(10,50),(10,20),(-70,20)]),'#ffd83a',8,.15,0,(-4,-8)); c.restore()
        garden(c,t,dx,lerp(150,40,ss(l,ri+.3,t))+dy,lerp(1,1.35,ss(l,ri+.3,t)),[tp(-430,1,ripe=.6,HH=560),tp(440,2,ripe=.6,HH=540)],[dict(y=y,s=2-q,sy=q,cut=0)],hole=1-ss(l,l+.3,t),over=over)
def s10(c,t):
    a=LS[10]; co=w(10,'Cover'); mo=w(10,'mosquitoes'); mv=w(10,'move'); l=co+.42; y,q=fall(t,l-.3,700,.3); dx,dy=shake(t,l,14); r=random.Random(5)
    def over(c):
        for i in range(7):
            ph=r.random()*6; R0=r.uniform(90,230); sp=r.uniform(3,5)*r.choice((-1,1)); x=math.cos(t*sp+ph)*R0*1.35; yy=-250+math.sin(t*sp*1.3+ph)*90-i*16
            if t<l: yy+=60*math.sin(t*4+i); 
            hit=mo+.10+i*.09
            if t>l: yy-=110*ss(l,l+.2,t); x*=1.25
            if hit-.16<t<=hit: u=(t-hit+.16)/.16; x=lerp(x,(-150+i*50),u); yy=lerp(yy,-150,u*u)
            rot=0
            if t>hit: u=t-hit; sx=(-1 if i<3.5 else 1); x=(-150+i*50)+sx*u*700; yy=-150-760*u+1250*u*u; rot=u*640*sx
            mosq(c,x,yy,.82,t+i,1 if math.sin(t*sp+ph)*sp>0 else -1,rot)
            if t>hit: stars(c,t,hit,(-150+i*50),-150,n=5,R0=70)
        dust(c,t,l,0,PT,10,.5,('#d8a07a','#fff0d8','#c97b4c'))
    garden(c,t,dx,-60+dy,1.42+.06*lin(a,LS[11],t),[tp(-420,1,ripe=.7,HH=560),tp(430,2,ripe=.7,HH=540)],[dict(lv=.9)],lid=(0,y,0 if t>l else 14*math.sin(t*9)),halo=.8,rate=.35,over=over,mood=('#25305c',.30))
def s11(c,t):
    a=LS[11]; g=w(11,'glazed'); ca=w(11,"can't"); k=back((t-g+.05)/.28); y,q=fall(t,a-.05,700,.32)
    def over(c):
        for i in range(16):
            s=1 if i%2 else -1; yy=130+(i//2)*44; u=(t*1.3+i*.171)%1; m=abs(2*u-1); X=wx(yy,-52)-70*m
            if t>ca-.5: drop(c,s*X,yy,12,-90*s,.95*ss(ca-.5,ca-.2,t))
            if t>ca-.3 and u>.44 and u<.6: c.drawLine(s*(wx(yy,-28)),yy-20,s*(wx(yy,-28)),yy+20,S('#ffffff',9,.9))
        if k>0: xmark(c,0,-330+0,120*k)
    garden(c,t,0,150,1.0+.07*lin(a,LS[12],t),[tp(-410,1,dr=.35+.65*ss(ca-.4,LS[12]-.1,t),ripe=.4,HH=560),tp(420,2,dr=.35+.65*ss(ca-.5,LS[12]-.2,t),ripe=.4,HH=540)],[dict(y=y,s=2-q,sy=q,lv=.86,g=GL)],dry=.85,over=over,sun=(320,-700,.9))
def s12(c,t):
    a=LS[12]; T1=w(12,'tomatoes'); P1=w(12,'peppers'); S1=w(12,'squash'); b=lambda x:max(0,back((t-x+.08)/.38,2.2))
    def over(c): [dust(c,t,x,X,0,9,.7) for x,X in ((T1,-430),(P1,420),(S1,-640),(S1+.05,660))]
    k=b(T1)
    garden(c,t,0,0,.70+.04*lin(a,LS[13],t),[tp(-395,1,g=min(1.1,b(T1)),ripe=1,HH=690),(pepper_plant,405,dict(g=min(1.12,b(P1)),s=1.12)),(squash_plant,-640,dict(g=b(S1),s=.72)),(squash_plant,660,dict(g=b(S1+.05),s=.72))],[dict(lv=.85)],lid=(0,0,0),halo=1,rate=.6,rg=.75*ss(T1,LS[13],t),over=over,sun=(280,-860,.9))
def ice(c,a):
    r=random.Random(3)
    for i in range(16): x=r.uniform(-560,560); y=r.uniform(60,560); c.save(); c.translate(x,y); [ (c.rotate(60),c.drawLine(0,0,0,-24,S('#e6f7ff',5,.55*a)),c.drawLine(0,-14,8,-22,S('#e6f7ff',4,.5*a)),c.drawLine(0,-14,-8,-22,S('#e6f7ff',4,.5*a))) for _ in range(6)]; c.restore()
CR=[[(-20,60),(14,130),(-26,190),(22,270),(-10,350),(26,430),(0,515)],[(14,130),(70,170),(96,240),(140,280)],[(-26,190),(-84,240),(-70,310),(-128,360)],[(22,270),(70,330),(60,400),(104,450)],[(-10,350),(-60,400),(-88,470)]]
def snowf(c,t,a):
    for i in range(110): u=(t*.33*(1+.4*(i%3))+i*.618)%1; c.drawCircle(-800+((i*173)%1600)+30*math.sin(t*2+i),-1000+u*1010,5+i%4*2.5,F('#ffffff',.95*a))
def s13(c,t):
    a=LS[13]; lo=w(13,'low'); dg=w(13,'dig'); hd=w(13,'hard'); cr=w(13,'crack')
    if t<dg-.08:
        lv=lerp(.26,.14,lin(a,a+.4,t))+.74*ss(a+.45,dg-.3,t); f=ss(a+.05,a+.35,t); o=1-ss(dg-.35,dg-.1,t)
        def over(c): pour(c,30,-405,488-430*lv-8,t,ss(a+.3,a+.45,t)*(1-ss(dg-.45,dg-.35,t))); CAN.draw(c,330+700*(1-f*o),-430,.82,None,-34*ss(a+.2,a+.35,t)*o)
        L=ss(a-.05,a+.3,t); garden(c,t,0,140,1.04,[tp(-410,1,ripe=1,HH=600),tp(420,2,ripe=1,HH=580)],[dict(lv=lv)],lid=(-450*L,42*L-300*math.sin(math.pi*L),-30*math.sin(math.pi*L)),rg=.95,halo=.9,rate=.5,over=over)
    elif t<cr-.62:
        e=cr-.62; sn=ss(dg-.1,dg+.7,t); up=back((t-dg-.18)/.55,1.2) if t>dg+.18 else 0; up=min(1.04,up)
        def shov(c):
            v=ss(dg-.08,dg+.12,t); u2=ss(dg+.18,dg+.6,t); c.save(); c.translate(330-40*v+60*u2,-120+330*v-300*u2); c.rotate(20-26*u2); shp(c,rr(-15,-640,30,470,8),'#c9965b',7,.2,.15,(-8,0),T_WOOD); shp(c,rr(-66,-672,132,40,18),'#c9965b',7,.2); shp(c,sm([(-84,-190),(84,-190),(80,-40),(0,70),(-80,-40)],True,.6),'#9fb0bb',8,.22,.3,(-18,-10)); c.restore()
        def over(c): shov(c); dust(c,t,dg+.2,60,0,20,1); snowf(c,t,sn)
        garden(c,t,0,60,1.0,[tp(-430,1,dr=.5+.5*sn,ripe=1,HH=520,fruit=0),tp(440,2,dr=.5+.5*sn,ripe=1,HH=500,fruit=0)],[dict(y=-560*up,rot=7*up,cut=0)],hole=1,snow=sn,mood=('#b9d3e6',.62*sn),over=over,cl_=0)
    else:
        k=lin(cr-.02,cr+.14,t); dx,dy=shake(t,cr,24,.5); e=1+.035*ss(cr-.5,cr,t)
        def over(c):
            ice(c,1)
            if k>0:
                for P in CR: p=ribbon(P,20,6,k); p and (c.drawPath(p,S('#fff',0)) if 0 else c.drawPath(p,F('#1a0b06')))
                r=random.Random(11); u=(t-cr)
                for i in range(9): s=r.choice((-1,1)); yy=r.uniform(80,480); k_=r.uniform(.55,1.1); X=s*(wx(yy)-10+u*r.uniform(120,420)); c.save(); c.translate(X,yy-200*u+900*u*u*.5); c.rotate(u*r.uniform(-500,500)); c.scale(k_,k_); shp(c,poly([(-26,-6),(-4,-24),(30,-10),(12,20),(-14,10)]),'#d58e60',5,.2); c.restore()
                fl=1-lin(cr,cr+.16,t); fl>0 and c.drawRect(skia.Rect.MakeLTRB(-1500,-1500,1500,1500),F('#ffffff',.55*fl))
            snowf(c,t,1)
        garden(c,t,dx,190+dy,1.22,[],[dict(lv=.92,fz=1,amp=0,s=e,sy=1+.02*(e-1))],snow=1,mood=('#b9d3e6',.62),over=over,cl_=0)
def s14(c,t):
    a=LS[14]; L=w(14,'lid'); g=w(14,'garden'); y,q=fall(t,a-.10,700,.34); ly,lq=fall(t,L-.26,760,.28); gr=back((t-g+.15)/.7,1.3) if t>g-.15 else 0; b=.32+.68*max(0,gr); dx,dy=shake(t,a+.24,12); z=lerp(1.02,.72,ss(g-.2,g+1.2,t)); hx=ss(g,g+1.4,t)
    def over(c): dust(c,t,a+.24,0,-10,16); dust(c,t,L+.02,0,PT,8,.5,('#d8a07a','#fff0d8','#c97b4c'))
    garden(c,t,dx,lerp(130,0,ss(g-.2,g+1.2,t))+dy,z,[tp(-395,1,g=min(1.05,b),ripe=ss(g+.2,g+1.3,t),HH=690),(pepper_plant,405,dict(g=min(1.05,b),s=1.12)),(squash_plant,-640,dict(g=max(0,gr),s=.72)),(squash_plant,660,dict(g=max(0,gr),s=.72))],[dict(y=y,s=2-q,sy=q,cut=ss(a+.3,L+.1,t),lv=.88*ss(a+.35,L+.3,t))],lid=(0,ly,0),halo=ss(L,g+.5,t),rate=ss(L+.1,g+.6,t)*.8,rg=.98*ss(g-.3,g+1.5,t),hole=1-ss(a+.24,a+.5,t),over=over,sun=(300,-860,.9+.25*back((t-g)/.4) if t>g else .9))
    k=back((t-w(14,'itself')-.25)/.35); k>0 and pill(c,'SAVE THIS FOR PLANTING SEASON',540,330,42,'#ffd83a',k=k)
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
def caption(c,t):
    for a,b,ws in CAPS:
        if a<=t<b:
            k=lerp(.72,1,back(lin(a,a+.13,t),2.4)) if t<a+.13 else 1; f=skia.Font(FONT['anton'],148); s=' '.join(ws).upper(); wd=f.measureText(s); k*=min(1,940/wd); c.save(); c.translate(540,1430); c.scale(k,k); x=-wd/2; sp=f.measureText(' ')
            c.drawTextBlob(skia.TextBlob(s,f),x+5,62,S('#000000',34)); 
            for q in ws: c.drawTextBlob(skia.TextBlob(q.upper(),f),x,54,F('#ffffff' if q.lower()=='glazed' and t<LS[11] else HL.get(q.lower(),'#ffffff'))); x+=f.measureText(q.upper())+sp
            c.restore(); return
VG=skia.Paint(Shader=skia.GradientShader.MakeRadial(center=(540,900),radius=1250,colors=[C('#000',0) if 0 else C('#000000',0),C('#000000',0),C('#000000',.32)],positions=[0,.62,1]))
def frame(c,t):
    i=max(k for k in range(len(SC)) if LS[k]<=t+1e-6); u=(t-LS[i]); c.save()
    if i and u<.16: z=1+.10*(1-eout(u/.16)); c.translate(540,900); c.scale(z,z); c.translate(-540,-900)
    SC[i](c,t); c.restore()
    if i and u<.07: c.drawRect(skia.Rect.MakeWH(W,H),F('#ffffff',.35*(1-u/.07)))
    c.drawRect(skia.Rect.MakeWH(W,H),VG); caption(c,t)
if __name__=='__main__':
    import sys,subprocess
    m=sys.argv[1]
    if m=='st': # stills: st out t1 t2 ...
        from PIL import Image; ts=[float(x) for x in sys.argv[3:]]; o=Image.new('RGB',(432*len(ts),768))
        for k,t in enumerate(ts): q=skia.Surface(W,H); frame(q.getCanvas(),t); o.paste(Image.fromarray(q.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).convert('RGB').resize((432,768)),(432*k,0))
        o.save(sys.argv[2])
    else:
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgba -s {W}x{H} -r 30 -i - -c:v libx264 -preset veryfast -crf 14 -pix_fmt yuv420p -threads 1 {out}'.split(),stdin=subprocess.PIPE); q=skia.Surface(W,H); c=q.getCanvas()
        for f in range(a,b): c.save(); frame(c,f/30); c.restore(); p.stdin.write(q.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
        p.stdin.close(); sys.exit(p.wait())
