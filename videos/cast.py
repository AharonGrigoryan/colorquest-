from art import *
P0=lambda **k:{**dict(tor=0,hd=0,na=8,na2=8,fa=-8,fa2=-8,nl=4,nl2=0,fl=-6,fl2=0,hip=None),**k}
KID=dict(skin='#f2be98',hair='#6b3a22',top='#38a89d',bot='#2c7f86',tl=118,ua=62,fa=58,th=66,sh=66,hr=76,aw=30,lw=36,ht='kid',foot='#f4f1e8',star=1)
MOM=dict(skin='#e9b48c',hair='#4a2a1c',top='#8f5fb0',bot='#6f4591',tl=168,ua=88,fa=82,th=112,sh=112,hr=68,aw=32,lw=42,ht='mom',foot='#f3d9e6',star=0)
DAD=dict(skin='#e5aa80',hair='#3a261b',top='#d9793b',bot='#4d6278',tl=178,ua=92,fa=86,th=116,sh=116,hr=68,aw=36,lw=46,ht='dad',foot='#d9dee4',star=0)
FFR=dict(skin='#d99b6e',hair='#2b1d15',top='#d8a640',bot='#d8a640',tl=182,ua=94,fa=86,th=114,sh=112,hr=66,aw=42,lw=52,ht='ff',foot='#2f2a2a',star=0)
vec=lambda a,L:(math.sin(math.radians(a))*L,math.cos(math.radians(a))*L)
def limb(c,pts,w,col,out=6):
    p=poly(pts,False)
    if out<0: q=S(col,w); q.setStrokeCap(skia.Paint.kButt_Cap); c.drawPath(p,q); return
    c.drawPath(p,S(INK,w+out*2)); c.drawPath(p,S(col,w))
def head(c,st,face,t):
    r=st['hr']; h=st['ht']; bl=0 if (t*.37+r)%1>.045 else 1
    if h=='mom': shp(c,sm([(-r*1.12,-r*.2),(-r*.5,-r*1.18),(r*.5,-r*1.12),(r*.7,-r*.4),(-r*.1,r*.2),(-r*.35,r*1.45),(-r*1.25,r*1.35),(-r*1.3,r*.5)],True),st['hair'],6,.2,.1,(-8,-10))
    if h=='kid': shp(c,sm([(-r*1.12,r*.25),(-r*1.16,-r*.35),(-r*.7,-r*1.1),(r*.1,-r*1.28),(r*.75,-r*.95),(r*.9,-r*.35),(0,r*.1),(-r*.6,r*.5)],True),st['hair'],6,.2,.12,(-9,-10))
    shp(c,ell(0,0,r,r*.95),st['skin'],6,.16,.1,(-r*.16,-r*.10)); shp(c,ell(-r*.72,r*.10,r*.19,r*.24),st['skin'],5,.12,0,(-4,-3))
    if h in('kid','mom'): shp(c,sm([(-r*1.0,-r*.10),(-r*.95,-r*.6),(-r*.45,-r*1.08),(r*.2,-r*1.14),(r*.82,-r*.72),(r*.9,-r*.42),(r*.45,-r*.62),(r*.2,-r*.40),(-r*.1,-r*.66),(-r*.42,-r*.30),(-r*.62,-r*.42),(-r*.78,-r*.02)],True),st['hair'],6,.18,.14,(-6,-10))
    if h in('dad','man'): shp(c,sm([(-r*.98,0),(-r*1.02,-r*.6),(-r*.4,-r*1.12),(r*.4,-r*1.12),(r*.9,-r*.62),(r*.62,-r*.55),(-r*.2,-r*.62),(-r*.6,-r*.36),(-r*.7,-r*.02)],True),st['hair'],6,.18,.14,(-6,-10)); h=='dad' and shp(c,sm([(-r*.62,r*.30),(-r*.30,r*.86),(r*.25,r*1.08),(r*.78,r*.66),(r*.80,r*.34),(r*.3,r*.30),(0,r*.34)],True),st['hair'],5,.15)
    if h=='ff': shp(c,sm([(-r*1.42,-r*.12),(-r*1.02,-r*.42),(-r*.8,-r*1.12),(0,-r*1.42),(r*.78,-r*1.12),(r*1.0,-r*.42),(r*1.3,-r*.30),(r*.4,-r*.28)],True),'#d23a2c',7,.2,.2,(-8,-12)); shp(c,poly([(r*.30,-r*1.02),(r*.86,-r*1.02),(r*.80,-r*.52),(r*.58,-r*.38),(r*.36,-r*.52)]),'#ffd23f',5,.12); c.drawPath(sm([(-r*.7,r*.1),(-r*.4,r*.9),(r*.2,r*.98)]),S('#2f2a2a',9))
    ex=(r*.20,r*.66); ey=-r*.02
    for x in ex:
        if bl: c.drawPath(sm([(x-10,ey),(x,ey+5),(x+10,ey)]),S(INK,5)); continue
        k=1.18 if face in('o','worry','yell') else 1; c.drawOval(skia.Rect.MakeLTRB(x-9*k,ey-14*k,x+9*k,ey+14*k),F(INK)); c.drawCircle(x+3,ey-6,4.2,F('#fff' if 0 else '#ffffff'))
    by=ey-r*.36
    for x,s in zip(ex,(1,-1)): d_=dict(worry=8,o=3,yell=4).get(face,2)*s; c.drawLine(x-13,by+d_,x+13,by-d_,S(st['hair'],7))
    for x in (ex[0]-r*.16,ex[1]+r*.10): c.drawOval(skia.Rect.MakeLTRB(x-11,ey+r*.24,x+11,ey+r*.40),F('#f07a62',.45))
    mx,my=r*.44,r*.48 if h!='dad' else r*.55
    if face in('smile','happy'):
        if face=='happy': p=skia.Path(); p.moveTo(mx-22,my-6); p.quadTo(mx,my+34,mx+22,my-6); p.close(); shp(c,p,'#8f2a26',5,0)
        else: c.drawPath(sm([(mx-18,my-2),(mx,my+9),(mx+18,my-2)]),S(INK,6))
    elif face in('o','yell'): q=1.3 if face=='yell' else 1; shp(c,ell(mx,my+2,11*q,14*q),'#8f2a26',5,0)
    elif face=='worry': c.drawPath(sm([(mx-16,my+8),(mx,my-2),(mx+16,my+8)]),S(INK,6))
    else: c.drawLine(mx-13,my+2,mx+13,my+2,S(INK,6))
def man(c,x,y,P,st=KID,s=1,fl=1,t=0,face='smile',hold=None,back=None,a=1):
    P=P0(**P); c.save(); c.translate(x,y); c.scale(s*fl,s*(1+.007*math.sin(t*4+st['tl']))); leg=lambda a1,a2:(vec(a1,st['th']),vec(a2,st['sh'])); L=[leg(P['nl'],P['nl2']),leg(P['fl'],P['fl2'])]
    hip=P['hip'] if P['hip'] is not None else max(l[0][1]+l[1][1] for l in L)+14; c.translate(0,-hip); tx,ty=vec(P['tor'],st['tl']); sh=(tx*.90,-ty*.90); q=math.radians(P['tor']); 
    def arm(a1,a2,d,col):
        o=(sh[0]+d*math.cos(q)*8,sh[1]+d*math.sin(q)*8+8); u=vec(a1,st['ua']); v=vec(a2,st['fa']); e=(o[0]+u[0],o[1]+u[1]); h=(e[0]+v[0],e[1]+v[1]); limb(c,[o,e,(e[0]+v[0]*.72,e[1]+v[1]*.72)],st['aw'],col); (st['ht']=='ff') and limb(c,[(e[0]+v[0]*.45,e[1]+v[1]*.45),(e[0]+v[0]*.55,e[1]+v[1]*.55)],st['aw'],'#f7f3c0',-99); shp(c,ell(h[0],h[1],st['aw']*.60,st['aw']*.60),st['skin'] if st['ht']!='ff' else '#3a3533',6,.12,0,(-4,-4)); return h
    def lg(l,o,col):
        k=(l[0][0]+o,l[0][1]); an=(k[0]+l[1][0],k[1]+l[1][1]); limb(c,[(o,0),k,(k[0]+l[1][0]*.86,k[1]+l[1][1]*.86)],st['lw'],col); (st['ht']=='ff') and limb(c,[(k[0]+l[1][0]*.45,k[1]+l[1][1]*.45),(k[0]+l[1][0]*.58,k[1]+l[1][1]*.58)],st['lw'],'#f7f3c0',-99); c.save(); c.translate(*an); c.rotate(-math.degrees(math.atan2(l[1][0],l[1][1]))); shp(c,sm([(-st['lw']*.56,-6),(st['lw']*.5,-8),(st['lw']*1.15,8),(st['lw']*1.12,18),(-st['lw']*.56,18)],True),st['foot'],6,.15,0,(-4,-6)); c.restore()
    dk=lambda h:mix(h,'#1a1030',.25)
    fh=arm(P['fa'],P['fa2'],1,dk(st['top'])); lg(L[1],-6,dk(st['bot'])); back and back(c,fh)
    lg(L[0],6,st['bot']); c.save(); c.rotate(P['tor']); wd=st['lw']*1.15; T_=st['tl']; p=sm([(-wd,10),(-wd*1.02,-T_*.4),(-wd*.86,-T_*.96),(0,-T_*1.06),(wd*.86,-T_*.96),(wd*1.04,-T_*.4),(wd,10),(0,22)],True); shp(c,p,st['top'],6,.2,.1,(-11,-6))
    if st['star']==2: c.save(); c.translate(10,-T_*.62); shp(c,rr(-26,-17,54,34,5),'#ffffff',4,0); c.drawRect(skia.Rect.MakeLTRB(-23,-14,25,-3),F('#3f7fd0')); c.drawLine(-15,8,17,8,S(INK,4)); c.restore()
    if st['star']==1: shp(c,poly([(math.cos(-math.pi/2+i*math.pi/5)*(19 if i%2==0 else 8)+8,math.sin(-math.pi/2+i*math.pi/5)*(19 if i%2==0 else 8)-T_*.55) for i in range(10)]),'#ffd83a',4,0)
    if st['ht']=='ff': c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect.MakeLTRB(-90,-T_*.42,90,-T_*.28),F('#f7f3c0')); c.drawRect(skia.Rect.MakeLTRB(-90,-T_*.05,90,8),F('#f7f3c0')); c.drawLine(0,-T_,0,20,S(INK,5)); c.restore(); c.drawPath(p,S(INK,6))
    c.restore(); q2=math.radians(P['tor']); hx=tx+math.sin(q2*.55)*st['hr']*.78; hy=-ty-math.cos(q2*.55)*st['hr']*.78; c.save(); c.translate(hx,hy); c.rotate(P['hd']); head(c,st,face,t); c.restore()
    nh=arm(P['na'],P['na2'],-1,st['top']); hold and hold(c,nh); c.restore()
def crawl(t,sp=7,k=1): a=math.sin(t*sp)*k; b=math.sin(t*sp+math.pi)*k; return dict(tor=68,hd=0,na=34+22*a,na2=-14+22*a,fa=34+22*b,fa2=-14+22*b,nl=6+20*b,nl2=-84,fl=6+20*a,fl2=-84,hip=84)
def walk(t,sp=9,k=1): a=math.sin(t*sp)*k; return dict(tor=6*k,na=-30*a,na2=-30*a+30*k,fa=30*a,fa2=30*a+30*k,nl=28*a,nl2=28*a-34*max(0,-math.cos(t*sp))*k,fl=-28*a,fl2=-28*a-34*max(0,math.cos(t*sp))*k)
def beep(c,x,y,s,t,talk=0,alarm=0,look=0):
    c.save(); c.translate(x,y); c.scale(s,s); j=alarm*math.sin(t*60)*5
    if alarm>0:
        for sd in (-1,1):
            for k in range(3): u=(t*2.2+k/3)%1; r=150+u*130; c.drawArc(skia.Rect.MakeLTRB(-r,60-r,r,60+r),(180 if sd<0 else 0)-26,52,False,S('#ff5a3c',15,(1-u)*alarm))
    c.translate(j,0); c.rotate(j*.5); shp(c,rr(-132,-8,264,30,12),'#d9dee2',7,.15,.2,(0,-8)); p=skia.Path(); p.moveTo(-122,20); p.lineTo(122,20); p.cubicTo(126,120,70,158,0,158); p.cubicTo(-70,158,-126,120,-122,20); p.close(); shp(c,p,'#fbfaf5',7,.13,0,(-12,-14)); [c.drawLine(x_,30,x_*.97,42,S('#9aa3aa',6)) for x_ in range(-84,85,24)]
    shp(c,ell(0,134,13,10),'#ff3b2f' if (alarm and math.sin(t*22)>0) or not alarm else '#8f1f18',4,0)
    for q in (-42,42):
        shp(c,ell(q,72,24,28),'#ffffff',5,0); c.drawOval(skia.Rect.MakeLTRB(q-11+look*8,58,q+11+look*8,90),F(INK)); c.drawCircle(q+4+look*8,67,5,F('#ffffff')); c.drawLine(q-20,(33 if q<0 else 41) if alarm else (36 if q<0 else 27),q+20,(41 if q<0 else 33) if alarm else (27 if q<0 else 36),S(INK,7))
    m=3+talk*22; p=skia.Path(); p.addOval(skia.Rect.MakeLTRB(-22-talk*4,112-m*.55,22+talk*4,112+m*.55)); shp(c,p,'#8f2a26',5,0); c.restore()
def flame(c,x,y,s,t,seed=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    for k,(col,q) in enumerate((('#ef4e2b',1),('#ff9a2e',.70),('#ffe574',.40))):
        w_=lambda a,b:math.sin(t*a+b+seed)*9*q; p=sm([(-52*q,-10),(-66*q,-58*q),(-34*q+w_(11,1),-104*q),(-38*q+w_(13,2),-150*q),(-8*q+w_(9,0),-122*q),(6*q+w_(12,3),-208*q),(34*q+w_(10,1),-128*q),(52*q+w_(14,2),-140*q),(66*q,-58*q),(50*q,-8),(0,4)],True); c.drawPath(p,F(col)); k==0 and c.drawPath(p,S('#7a1f12',7/s if s<1 else 7))
    c.restore()
SMC=(('#2f2e36',0),('#4b4a54',26),('#686773',56))
def smoke(c,x0,x1,top,lev,t,a=1):
    if lev<=6: return
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x0,top,x1,top+2000))
    for k,(col,off) in enumerate(SMC):
        y=top+lev-off; 
        if y<top-60: continue
        q=[(x0-60+i*78+20*math.sin(t*.7+i+k),y-46+16*math.sin(t*1.3+i*1.7+k*2),52+13*math.sin(i*2.3+k)) for i in range(int((x1-x0)/78)+3)]; e=S('#17161c',13,a)
        if k==0 or 1: [c.drawCircle(X,Y,R_,S('#17161c',12 if k==0 else 7,a*(1 if k==0 else .45))) for X,Y,R_ in q]
        [c.drawCircle(X,Y,R_,F(col,a)) for X,Y,R_ in q]; c.drawRect(skia.Rect.MakeLTRB(x0,top-10,x1,max(top-10,y-40)),F(col,a))
    c.restore()
def puffs(c,x,y,t,n=9,s=1,h=420,dx=60,a=.95):
    q=[]
    for i in range(n*2): u=(t*.30+i/(n*2))%1; q.append((u,x+dx*u+(10+30*u)*math.sin(i*2.4+t*1.6),y-h*u,(20+78*u**.8)*s))
    q.sort(key=lambda p:-p[0]); f=lambda u:min(1,(1-u)*2.6)*min(1,u*12)
    [c.drawCircle(X,Y,r,S('#17161c',13*max(.6,s),a*f(u))) for u,X,Y,r in q if u<.8]; [c.drawCircle(X,Y,r,F(mix('#3f3e48','#7d7c88',u),a*f(u))) for u,X,Y,r in q]; [c.drawCircle(X-r*.22,Y-r*.25,r*.6,F(mix('#55545f','#94939e',u),.55*f(u))) for u,X,Y,r in q]
def cat(c,x,y,s,t,face=1):
    c.save(); c.translate(x,y); c.scale(s,s); limb(c,[(-52,-20),(-92,-40),(-98,-86+8*math.sin(t*4))],14,'#e89a4a',5); shp(c,sm([(-60,0),(-56,-56),(0,-70),(44,-50),(50,0)],True),'#e89a4a',6,.2,.12,(-8,-8)); shp(c,poly([(18,-104),(26,-146),(50,-116)]),'#e89a4a',6,.1); shp(c,poly([(66,-116),(92,-142),(94,-100)]),'#e89a4a',6,.1); shp(c,ell(56,-86,44,38),'#e89a4a',6,.16,.1,(-7,-6)); [c.drawOval(skia.Rect.MakeLTRB(x_-5,-98,x_+5,-80),F(INK)) for x_ in (46,76)]; c.drawPath(sm([(52,-70),(61,-64),(70,-70)]),S(INK,4)); [c.drawLine(80,-72+k*6,108,-76+k*9,S(INK,3)) for k in (0,1)]; c.restore()
def teddy(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s); [shp(c,ell(a,b,r1,r2),'#a86f3e',6,.18,.1,(-5,-5)) for a,b,r1,r2 in ((-40,-6,22,18),(40,-6,22,18),(0,-44,46,46),(-46,-60,18,26),(46,-60,18,26),(-34,-150,18,18),(34,-150,18,18),(0,-116,46,42))]; shp(c,ell(0,-104,22,17),'#e6c79a',4,0); shp(c,ell(0,-111,8,6),INK,0,0); [c.drawCircle(q,-126,5.5,F(INK)) for q in (-17,17)]; shp(c,ell(0,-40,24,26),'#e6c79a',4,0); c.restore()
