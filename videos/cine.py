from art import *
from ktiming import *
sn=lambda a:math.sin(math.radians(a)); cs=lambda a:math.cos(math.radians(a)); DK='#0b1a24'; ATOP=skia.BlendMode.kSrcATop; PLUS=skia.BlendMode.kPlus
BL={}
def blur(s):
    if s not in BL: BL[s]=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,s)
    return BL[s]
def FB(col,a,s): p=F(col,a); p.setMaskFilter(blur(s)); return p
def glow(c,x,y,r,a,col='#bfe6ee'): c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,Shader=radial(x,y,r,(col,a),(col,a*.35),(col,0)),BlendMode=PLUS))
def limb(c,a,b,ra,rb,col):
    L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1e-6; n=(-(b[1]-a[1])/L,(b[0]-a[0])/L); q=F(col)
    c.drawPath(poly([(a[0]+n[0]*ra,a[1]+n[1]*ra),(b[0]+n[0]*rb,b[1]+n[1]*rb),(b[0]-n[0]*rb,b[1]-n[1]*rb),(a[0]-n[0]*ra,a[1]-n[1]*ra)]),q); c.drawCircle(*a,ra,q); c.drawCircle(*b,rb,q)
# ---------- heads, unit radius 100
LINE='#2a1712'
def eye(c,x,y,op,lx,ly,w=17,iris='#5a3320'):
    if op<.12: c.drawPath(sm([(x-w,y+2),(x,y+7),(x+w,y+2)]),S(LINE,5.5)); return
    h=16*op; e=sm([(x-w,y+2),(x-w*.5,y-h*.85),(x+w*.35,y-h*.9),(x+w,y+1),(x+w*.45,y+h*.72),(x-w*.5,y+h*.72)],True,.55); c.drawPath(e,F('#f7f1ea')); c.save(); c.clipPath(e,skia.ClipOp.kIntersect,True); ix,iy=x+lx*6,y-1+ly*5
    c.drawCircle(ix,iy,11.5,F(iris)); c.drawCircle(ix,iy,6,F('#120a08')); c.drawCircle(ix-4,iy-5,3.6,F('#ffffff')); c.drawCircle(ix+4,iy+4,1.9,F('#ffffff',.7)); c.drawRect(skia.Rect.MakeLTRB(x-30,y-30,x+30,y-h*.5),F('#3a1c14',.22)); c.restore(); c.drawPath(sm([(x-w-1,y+2),(x-w*.5,y-h*.9),(x+w*.35,y-h*.95),(x+w+2,y)],k=.55),S(LINE,5.5))
EX=dict(calm=(0,0,.92,3,0),worry=(9,4,1.05,-7,0),scared=(12,9,1.18,-6,.35),think=(4,3,.9,-2,0),talk=(3,5,1,2,.6),happy=(0,6,.8,13,.0),joy=(0,8,.0,15,.7),talkw=(8,4,1,-1,.6))
def tail_(c,g,hr,hd,sp):
    c.drawPath(sm([(g*80,-66),(g*122,-60),(g*150,-12),(g*152,52),(g*132,112),(g*120,132),(g*112,104),(g*100,56),(g*100,0),(g*84,-34)],True,.5),F(mix(hr,'#000000',.10))); [c.drawPath(sm([(g*x,-40),(g*(x+20),20),(g*(x+10),92)]),S(hd,5,.5)) for x in (104,118)]; c.drawPath(ell(g*98,-56,17,15),F(sp.get('tie','#f7b93c')))
HP={}
def hrec(c,k,x,y,M0): q=c.getTotalMatrix().mapXY(float(x),float(y)); I=skia.Matrix(); M0.invert(I); p=I.mapXY(q.x(),q.y()); HP[k]=(p.x(),p.y())
def head(c,sp,v,ex='calm',lx=0,ly=0,bl=0,op_=None,big=0):
    sk,hr,hs=sp['skin'],sp['hair'],sp.get('hs','short'); sd=mix(sk,'#5a2430',.30); hd=mix(hr,'#0a0608',.35); hl=mix(hr,'#ffcf9a',.22); wi,br,op,mc,mo=EX[ex]; op=0 if bl else op; mo=mo if op_ is None else op_
    if v=='b':
        if hs in('long','bob'): c.drawPath(sm([(0,-112),(76,-84),(104,-10),(112,90 if hs=='long' else 60),(60,150 if hs=='long' else 84),(0,156 if hs=='long' else 88),(-60,150 if hs=='long' else 84),(-112,90 if hs=='long' else 60),(-104,-10),(-76,-84)],True),F(hr)); [c.drawPath(sm([(x,-90),(x*1.5,0),(x*1.6,120 if hs=='long' else 62)]),S(hd,5,.6)) for x in (-45,-12,28,56)]; return
        hs=='tails' and [tail_(c,g,hr,hd,sp) for g in (-1,1)]
        [c.drawPath(ell(x,10,15,25),F(sd)) for x in (-96,96)]; c.drawPath(sm([(0,-104),(76,-74),(98,0),(78,70),(36,102),(-36,102),(-78,70),(-98,0),(-76,-74)],True),F(sk if hs=='bald' else hr))
        if hs!='bald':
            c.drawPath(sm([(-60,84),(-30,72),(0,82),(30,72),(60,84),(30,110),(-30,110)],True),F(sk)); [c.drawPath(sm([(x*.4,-70),(x,-10),(x*.9,56)]),S(hd,6,.55)) for x in (-62,-30,6,38,66)]
            if hs=='messy': [c.drawPath(poly([(x-20,-88+abs(x)*.25),(x+dx,-122+abs(x)*.3),(x+22,-86+abs(x)*.25)]),F(hr)) for x,dx in ((-52,-18),(-18,6),(20,16),(54,30))]
        if hs=='bun': c.drawPath(ell(0,-96,44,38),F(hr)); c.drawPath(sm([(-28,-90),(0,-74),(28,-90)]),S(hd,6,.6))
        if hs=='cap': c.drawPath(sm([(-100,-8),(-84,-80),(0,-116),(84,-80),(100,-8),(0,14)],True),F(sp['top'])); 
        return
    if v=='s':
        if hs=='long': c.drawPath(sm([(20,-108),(-64,-92),(-108,-10),(-112,80),(-86,150),(-34,146),(-16,60),(10,-20)],True),F(hr))
        if hs=='bob': c.drawPath(sm([(20,-108),(-64,-92),(-106,-10),(-100,62),(-50,86),(-14,60),(10,-20)],True),F(hr))
        if hs=='bun': c.drawPath(ell(-86,-66,40,38),F(hr))
        if hs=='tails': c.save(); c.translate(-10,-6); c.rotate(6); tail_(c,-1,hr,hd,sp); c.restore()
        face=sm([(8,-104),(62,-78),(82,-28),(88,2),(112,30),(94,42),(96,58),(90,72),(82,98),(38,108),(-30,92),(-84,50),(-100,-10),(-70,-78)],True,.42); c.drawPath(face,F(sk)); c.save(); c.clipPath(face,skia.ClipOp.kIntersect,True); c.drawPath(sm([(-110,-100),(-10,-60),(6,60),(60,112),(-20,140),(-130,80)],True),F(sd,.35)); c.drawCircle(56,46,24,FB('#e0604f',.28,9)); c.restore()
        if hs!='bald':
            c.drawPath(sm([(70,-62),(40,-60),(8,-34),(-4,-4),(-22,8),(-34,50),(-74,66),(-104,0),(-78,-84),(0,-114),(56,-96)],True,.45),F(hr)); c.drawPath(sm([(44,-82),(-10,-70),(-50,-20)]),S(hl,7,.55)); c.drawPath(sm([(20,-96),(-50,-70),(-84,-6)]),S(hd,6,.5))
        if hs=='messy': c.drawPath(sm([(83,-52),(64,-60),(44,-50),(36,-62),(12,-52),(-10,-112),(40,-120),(76,-88)],True,.4),F(hr)); c.drawPath(poly([(-40,-96),(-58,-128),(-6,-108)]),F(hr)); c.drawPath(poly([(-84,-60),(-118,-80),(-92,-26)]),F(hr))
        if hs=='cap': c.drawPath(sm([(-98,-14),(-80,-84),(0,-118),(66,-88),(80,-40),(0,-30)],True),F(sp['top'])); c.drawPath(sm([(60,-52),(130,-36),(126,-24),(56,-34)],True),F(mix(sp['top'],'#000000',.3)))
        c.drawPath(ell(-10,14,15,24),F(sk)); c.drawPath(sm([(-14,2),(-4,12),(-12,26)]),S(sd,5)); 
        if hs in('long','bob'): c.drawPath(sm([(30,-90),(0,-50),(-10,10),(-24,60),(-50,20),(-30,-60)],True),F(hr))
        y=2
        if op<.12: c.drawPath(sm([(52,y+2),(64,y+7),(76,y+1)]),S(LINE,6))
        else: q=ell(65,y,11,15*op); c.drawPath(q,F('#f7f1ea')); c.save(); c.clipPath(q,skia.ClipOp.kIntersect,True); c.drawCircle(69+lx*3,y+ly*4,9.5,F('#3a2015')); c.drawCircle(66+lx*3,y-4+ly*4,3,F('#ffffff')); c.restore(); c.drawPath(sm([(51,y-3*op),(56,y-12*op),(64,y-16*op),(72,y-13*op),(78,y-4*op)]),S(LINE,5.5))
        if sp.get('glass'): c.drawPath(ell(66,2,20,27),S('#3a2a22',5.5)); c.drawLine(47,0,-8,0,S('#3a2a22',5))
        c.drawPath(sm([(45,-28-br+wi*.25),(53,-34-br),(62,-37-br-wi*.3),(72,-35-br-wi*.6),(81,-29-br-wi*.9)]),S(mix(hr,'#000000',.2),8)); 
        if mo>.08: c.drawPath(sm([(70,58),(97,54),(92,64+22*mo),(76,62+16*mo)],True),F('#5a1a1a'))
        else: c.drawPath(sm([(66,64-mc*.5),(80,64+mc*.15),(94,62)]),S(mix(sk,'#5a1418',.62),5.5))
        return
    # front, lx shifts features for three-quarter look
    o=lx*16; oy=ly*9
    if hs=='long': c.drawPath(sm([(0,-112),(80,-86),(110,0),(120,96),(104,158),(60,150),(0,120),(-60,150),(-104,158),(-120,96),(-110,0),(-80,-86)],True),F(mix(hr,'#000000',.22))); c.drawPath(rr(-40,60,80,98,18),F(mix(sk,'#0a141c',.28)))
    if hs=='bob': c.drawPath(sm([(0,-112),(80,-86),(108,0),(104,62),(70,88),(-70,88),(-104,62),(-108,0),(-80,-86)],True),F(mix(hr,'#000000',.22))); c.drawPath(rr(-40,60,80,96,18),F(mix(sk,'#0a141c',.28)))
    if hs=='bun': c.drawPath(ell(0,-122,42,36),F(hr))
    if hs=='tails': [tail_(c,g,hr,hd,sp) for g in (-1,1)]
    for x in (-97,97): c.drawPath(ell(x-o*.35,12,15,26),F(sk)); c.drawPath(sm([(x-o*.35-5,-2),(x-o*.35+4,10),(x-o*.35-2,26)]),S(sd,5,.8))
    face=sm([(0,-106),(74,-80),(97,-6),(86,56),(46,102),(0,115),(-46,102),(-86,56),(-97,-6),(-74,-80)],True); c.drawPath(face,F(sk)); c.save(); c.clipPath(face,skia.ClipOp.kIntersect,True)
    c.drawPath(sm([(-120,-120),(-62,-70),(-66,30),(-26,100),(-20,140),(-140,130)],True),FB(sd,.42,9)); c.drawPath(sm([(-100,-60),(0,-34),(100,-60),(100,-120),(-100,-120)],True),FB(sd,.5,10)); [c.drawCircle(x+o,44+oy,23,FB('#e0604f',.26,9)) for x in (-56,56)]
    if hs=='messy': [c.drawCircle(x+o,y+oy,2.7,F(mix(sk,'#7a3018',.5),.7)) for x,y in ((-60,36),(-48,42),(-54,50),(50,40),(60,36),(56,49),(-38,37),(40,35))]
    if sp.get('beard'): c.drawPath(sm([(-96,10),(-70,40),(-34,52),(0,46),(34,52),(70,40),(96,10),(90,80),(0,130),(-90,80)],True),F(hr))
    c.restore()
    for g in (-1,1):
        x=g*38+o; eye(c,x,8+oy,op,lx,ly); q=[(x-g*18,-27-br+oy-wi),(x+g*2,-34-br+oy-wi*.15),(x+g*24,-25-br+oy+wi*.75)]; c.drawPath(sm(q),S(mix(hr,'#000000',.25),9))
    if sp.get('glass'): [(c.drawCircle(g*38+o,8+oy,31,F('#ffffff',.10)),c.drawCircle(g*38+o,8+oy,31,S('#3a2a22',5.5)),c.drawLine(g*(69)+o,4+oy,g*98-o*.35,2,S('#3a2a22',5))) for g in (-1,1)]; c.drawLine(-8+o,5+oy,8+o,5+oy,S('#3a2a22',5.5))
    c.drawPath(sm([(o*1.3+3,26+oy),(o*1.3+11,40+oy),(o*1.3-1,45+oy),(o*1.3-9,41+oy)]),S(mix(sk,'#8a3a28',.55),5.2)); mx,my=o*1.15,70+oy; mc_=mix(sk,'#5a1418',.68)
    if mo>.3 and mc>14:
        q=sm([(mx-29,my-9),(mx-14,my-3),(mx,my-1),(mx+14,my-3),(mx+29,my-9),(mx+20,my+13),(mx,my+22),(mx-20,my+13)],True,.45); c.drawPath(q,F('#5a1a1a')); c.save(); c.clipPath(q,skia.ClipOp.kIntersect,True); c.drawPath(ell(mx,my+24,17,11),F('#d9605c')); c.drawPath(sm([(mx-34,my-14),(mx+34,my-14),(mx+26,my+1),(mx,my+8),(mx-26,my+1)],True,.4),F('#fbf4ec')); c.restore()
    elif mo>.08:
        w_=24-4*mo; q=sm([(mx-w_,my-mc*.3),(mx,my-3),(mx+w_,my-mc*.3),(mx+w_*.6,my+20*mo),(mx,my+27*mo),(mx-w_*.6,my+20*mo)],True); c.drawPath(q,F('#5a1a1a')); c.save(); c.clipPath(q,skia.ClipOp.kIntersect,True); c.drawPath(ell(mx,my+30*mo,16,11),F('#d9605c')); c.drawRect(skia.Rect.MakeLTRB(mx-w_,my-9,mx+w_,my+4),F('#fbf4ec')); c.restore()
    else: c.drawPath(sm([(mx-21,my-mc*.55),(mx,my+mc*.45),(mx+21,my-mc*.55)]),S(mc_,6)); c.drawPath(sm([(mx-9,my+17),(mx,my+20),(mx+9,my+17)]),S(sd,4,.6))
    if hs in('short','bun','bob','long'): c.drawPath(sm([(0,-112),(74,-88),(103,-14),(94,16),(82,-26),(42,-62),(-8,-66),(-58,-48),(-86,-14),(-95,16),(-103,-14),(-74,-88)],True,.42),F(hr)); c.drawPath(sm([(-60,-76),(0,-92),(60,-72)]),S(hl,7,.5))
    if hs in('long','bob'): [c.drawPath(sm([(g*64,-78),(g*106,-6),(g*108,60 if hs=='bob' else 110),(g*84,72 if hs=='bob' else 130),(g*88,0)],True),F(hr)) for g in (-1,1)]
    if hs=='tails':
        c.drawPath(sm([(0,-118),(74,-94),(105,-14),(97,20),(89,-20),(74,-52),(46,-50),(20,-56),(-6,-50),(-32,-56),(-58,-50),(-76,-52),(-89,-18),(-97,20),(-105,-14),(-74,-94)],True,.42),F(hr)); c.drawPath(sm([(6,-117),(2,-96),(8,-76)]),S(hd,5,.6)); [c.drawPath(sm(p),S(hl,6,.55)) for p in ([(-62,-88),(-54,-74),(-56,-60)],[(-26,-100),(-24,-82),(-28,-64)],[(46,-96),(52,-78),(48,-62)])]; [c.drawPath(sm(p),S(hd,4.5,.5)) for p in ([(-42,-94),(-40,-78),(-44,-60)],[(26,-100),(28,-82),(22,-64)],[(66,-84),(72,-70),(70,-58)])]
        for g in (-1,1):
            x=g*38+o; [c.drawLine(x+g*a_,y1+oy,x+g*b_,y2+oy,S(LINE,4)) for a_,y1,b_,y2 in ((15,-1,23,-7),(11,-7,17,-15))] if op>=.12 else None
    if hs=='messy':
        c.drawPath(sm([(4,-120),(70,-96),(104,-20),(97,8),(87,-28),(72,-50),(58,-32),(44,-56),(22,-34),(8,-58),(-16,-34),(-32,-60),(-52,-34),(-66,-52),(-86,-22),(-97,8),(-104,-22),(-72,-94)],True,.34),F(hr)); [c.drawPath(poly(p),F(hr)) for p in ([(-50,-100),(-64,-136),(-14,-112)],[(-8,-112),(8,-146),(38,-108)],[(40,-106),(78,-126),(74,-84)])]
        [c.drawPath(sm(p),S(hl,6,.6)) for p in ([(-58,-82),(-46,-60),(-50,-40)],[(-8,-96),(-2,-70),(-12,-44)],[(40,-92),(48,-66),(42,-44)])]; [c.drawPath(sm(p),S(hd,5,.55)) for p in ([(-26,-98),(-28,-72),(-34,-50)],[(20,-98),(22,-70),(20,-40)],[(66,-80),(74,-58),(74,-42)])]
    if hs=='cap': c.drawPath(sm([(-100,-24),(-84,-90),(0,-120),(84,-90),(100,-24),(0,-46)],True),F(sp['top'])); c.drawPath(sm([(-84,-34),(0,-56),(84,-34),(0,-22)],True),F(mix(sp['top'],'#000000',.3)))
# ---------- figures, centimetres, feet at 0
def fig(c,x,y,s,sp,v='f',ph=0,wk=1,k=0,fog=0,fl=1,P=None,ex='calm',lx=0,ly=0,bl=0,mo=None,rim=.5,sh=1,tilt=0,fogc='#9cc6cf',a=1,warm=0):
    P=P or {}; RW=P.get('rw',1); H=sp['H']; r=sp['r']; q=H/170; ch=sp.get('child',0); hip=H*(.47 if ch else .51); shd=H-r*2.12-(3 if ch else 6); T=hip*.5; Sh=hip*.5-5*q; ft=5.5*q; top,leg,sk=sp['top'],sp['leg'],sp['skin']; dk=lambda q_,m=.34:mix(q_,'#0a141c',m); coat=sp.get('coat',8)*q; tw=1.18 if ch else 1
    if sh: c.save(); c.translate(x,y); c.scale(s,s); c.drawPath(ell(0,1,30*q*tw,5.2*q),FB('#02080c',.55*sh*a,5*q)); c.restore()
    M0=c.getTotalMatrix(); c.save(); c.translate(x,y); c.scale(s*fl,s); 
    if tilt: c.rotate(tilt)
    R=skia.Rect.MakeLTRB(-105*q-8,-H-40,105*q+8,16); c.saveLayer(R,skia.Paint(Alphaf=a)) 
    lw=(8.2*q*tw,6.2*q*tw,4.3*q*tw); aw=(6*q*tw,4.9*q*tw,3.7*q*tw); A1,A2=H*.165,H*.15
    if v=='s':
        L=[]
        for i,p0 in enumerate((ph+math.pi,ph)):
            hh=P.get(('fh','nh')[i],27*math.sin(p0)*wk); kk=P.get(('fk','nk')[i],(7+52*max(0,math.cos(p0))**1.4)*wk+2); kx,ky=T*sn(hh),-hip+T*cs(hh); sa=hh-kk; ax,ay=kx+Sh*sn(sa),ky+Sh*cs(sa); L.append((kx,ky,ax,ay,sa))
        dy=-max(max(l[1]+lw[1]*.9,l[3]+ft) for l in L); c.translate(P.get('dx',0),dy)
        def arm(i,col):
            p0=ph+(math.pi if i else 0); a1=P.get(('fa','na')[i],-24*math.sin(p0+math.pi*(0 if i else 0))*wk*(1)); a2=P.get(('fe','ne')[i],16+10*wk); sx,sy=0,-shd+5*q; ex_,ey=sx+A1*sn(a1),sy+A1*cs(a1); hx,hy=ex_+A2*sn(a1+a2),ey+A2*cs(a1+a2); hrec(c,'fn'[i],hx+2.5*q*sn(a1+a2),hy+2.5*q*cs(a1+a2),M0); c.drawCircle(hx+2.5*q*sn(a1+a2),hy+2.5*q*cs(a1+a2),4.3*q*tw,F(sk if i else dk(sk))); limb(c,(sx,sy),(ex_,ey),aw[0],aw[1],col); limb(c,(ex_,ey),(hx,hy),aw[1],aw[2],col); return hx,hy
        ln=P.get('lean',2*wk); c.save(); c.translate(0,-hip); c.rotate(ln); c.translate(0,hip); arm(0,dk(sp.get('slv',top),.42)); c.restore()
        for i in (0,1):
            kx,ky,ax,ay,sa=L[i]; col=dk(leg,.42) if i==0 else leg; limb(c,(0,-hip),(kx,ky),lw[0],lw[1],col); limb(c,(kx,ky),(ax,ay),lw[1],lw[2],col); c.save(); c.translate(ax,ay); c.rotate(P.get(('ff','nf')[i],cl(-sa*.75,-10,70))); sh_=sp['shoe'] if i else dk(sp['shoe']); c.drawPath(sm([(-6*q*tw,-3*q),(2*q,-5*q),(9*q*tw,-1*q),(15*q*tw,2.2*q),(15.5*q*tw,ft),(-6.5*q*tw,ft)],True,.35),F(sh_)); c.drawRect(skia.Rect.MakeLTRB(-6.5*q*tw,ft-1.7*q,15.2*q*tw,ft),F(sp.get('sole','#e9eef0' if i else '#8a979d'))); c.restore()
        c.save(); c.translate(0,-hip); c.rotate(ln); c.translate(0,hip)
        b=[(-4*q*tw,-shd-4*q),(-10.5*q*tw,-shd+9*q),(-10*q*tw,-hip-14*q),(-11.5*q*tw,-hip+coat*.5),(-12*q*tw,-hip+coat),(11.5*q*tw,-hip+coat),(10.5*q*tw,-hip-10*q),(11.5*q*tw,-shd+14*q),(5*q*tw,-shd-4*q)]
        limb(c,(0,-shd),(r*.10,-shd-r*.8),5*q*tw,4.6*q*tw,dk(sk,.22)); c.drawPath(sm(b,True,.4),F(top))
        if sp.get('hood'): c.drawPath(sm([(-3*q,-shd-7*q),(-15*q,-shd-6*q),(-17*q,-shd+6*q),(-7*q,-shd+9*q),(4*q,-shd-1*q)],True),F(dk(top,.18)))
        if sp.get('vest'): c.drawPath(sm([(-10*q,-shd+4*q),(-10*q,-hip),(-11*q,-hip+coat),(11*q,-hip+coat),(11*q,-hip-10*q),(10*q,-shd+10*q),(3*q,-shd)],True,.35),F(sp['vest'])); c.drawPath(rr(4*q,-shd+15*q,6.5*q,5*q,1),F('#ffffff'))
        if sp.get('bag'): c.drawPath(sm([(4*q,-shd-4*q),(1*q,-shd+4*q),(-8*q,-hip-10*q)]),S(sp['bag'],2.4*q)); c.drawPath(rr(-19*q,-hip-14*q,20*q,20*q,4*q),F(sp['bag']))
        c.save(); c.translate(r*.18+P.get('hx',0),-H+r*1.06); c.rotate(P.get('hd',0)); c.scale(r/100,r/100); head(c,sp,'s',ex,lx,ly,bl,mo); c.restore(); HND=arm(1,sp.get('slv',top) if not sp.get('vest') else sp.get('slv',top)); c.restore()
    else:
        fr=v=='f'; bob=abs(math.sin(ph))*1.6*q*wk; sw=math.sin(ph)*1.6*wk; w_=(20 if ch else 19)*q*sp.get('wd',1)
        for i,g in enumerate((-1,1)):
            p0=ph+(0 if i else math.pi); li=max(0,math.sin(p0))*wk; fo=math.cos(p0)*wk*(1 if fr else -1); hx0,hy0=g*6.4*q*tw,-hip; fx,fy=g*7.4*q*tw,-ft-li*11*q+max(0,fo)*2.5*q; kx,ky=g*7.6*q*tw,(hy0+fy)/2-li*2*q; col=mix(leg,'#0a141c',.10+.25*(li>.05 and not fr))
            limb(c,(hx0,hy0),(kx,ky),lw[0]*1.02,lw[1],col); limb(c,(kx,ky),(fx,fy),lw[1],lw[2],col); c.drawPath(sm([(fx-5.2*q*tw,fy-1*q),(fx,fy-4*q),(fx+5.2*q*tw,fy-1*q),(fx+6.2*q*tw,fy+ft),(fx-6.2*q*tw,fy+ft)],True,.35),F(sp['shoe'])); c.drawRect(skia.Rect.MakeLTRB(fx-6.2*q*tw,fy+ft-1.8*q,fx+6.2*q*tw,fy+ft),F(sp.get('sole','#e9eef0')))
        c.translate(sw*.5,-bob)
        def arm(g):
            i=0 if g<0 else 1; a1=P.get(('la','ra')[i],7+2*math.sin(ph+(0 if i else math.pi))*wk); a2=P.get(('le','re')[i],-4); sx,sy=g*(w_-3*q),-shd+6*q; e=(sx+g*A1*sn(a1),sy+A1*cs(a1)); f=max(.55,1-.22*max(0,math.sin(ph+(math.pi if i else 0)))*wk); h=(e[0]+g*A2*f*sn(a1+a2),e[1]+A2*f*cs(a1+a2)); col=sp.get('slv',top); hrec(c,g,h[0]+g*2*q*sn(a1+a2),h[1]+2.5*q*cs(a1+a2),M0); c.drawCircle(h[0]+g*2*q*sn(a1+a2),h[1]+2.5*q*cs(a1+a2),4.2*q*tw,F(sk)); limb(c,(sx,sy),e,aw[0],aw[1],mix(col,'#0a141c',.12)); limb(c,e,h,aw[1],aw[2],mix(col,'#0a141c',.12))
        front=P.get('af',0)
        if not front: arm(-1); arm(1)
        limb(c,(0,-shd),(0,-shd-r*.7),5.4*q*tw,5*q*tw,dk(sk,.25))
        b=sm([(-5*q*tw,-shd-5*q),(-w_+1*q,-shd+1*q),(-w_,-shd+10*q),(-w_*.80,-hip-12*q),(-w_*.86,-hip+coat),(w_*.86,-hip+coat),(w_*.80,-hip-12*q),(w_,-shd+10*q),(w_-1*q,-shd+1*q),(5*q*tw,-shd-5*q)],True,.38); c.drawPath(b,F(top)); c.save(); c.clipPath(b,skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect.MakeLTRB(-w_*1.1,-shd-10,-w_*.45,-hip+coat+4),FB('#0a141c',.35,4*q))
        if fr and not sp.get('vest'): c.drawPath(poly([(0,-shd-5*q),(0,-hip+coat)],False),S(dk(top,.45),1.1*q)); 
        if sp.get('vest'): c.drawPath(sm([(-w_*.98,-shd),(-w_,-hip+coat+4),(w_,-hip+coat+4),(w_*.98,-shd),(5*q,-shd-6*q),(0,-shd+16*q) if fr else (0,-shd-6*q),(-5*q,-shd-6*q)],True,.2),F(sp['vest'])); fr and c.drawPath(poly([(0,-shd+14*q),(0,-hip+coat)],False),S(dk(sp['vest'],.5),1*q)); fr and c.drawPath(rr(4.5*q,-shd+14*q,9*q,6*q,1.2*q),F('#ffffff')); fr and c.drawRect(skia.Rect.MakeXYWH(4.5*q,-shd+14*q,9*q,2*q),F('#f2b33d'))
        if sp.get('hood') and fr: c.drawPath(sm([(-3*q,-shd+4*q),(-4*q,-shd+18*q)]),S('#fff4dc',1*q)); c.drawPath(sm([(3*q,-shd+4*q),(4*q,-shd+16*q)]),S('#fff4dc',1*q)); c.drawPath(poly([(-14*q,-hip-4*q),(-7*q,-hip-13*q)],False),S(dk(top,.4),1.2*q)); c.drawPath(poly([(14*q,-hip-4*q),(7*q,-hip-13*q)],False),S(dk(top,.4),1.2*q))
        c.restore()
        if sp.get('hood'): c.drawPath(sm([(-13*q,-shd-6*q),(0,-shd+(5 if fr else 14)*q),(13*q,-shd-6*q),(9*q,-shd-10*q),(-9*q,-shd-10*q)] if fr else [(-15*q,-shd-7*q),(-13*q,-shd+8*q),(0,-shd+17*q),(13*q,-shd+8*q),(15*q,-shd-7*q),(0,-shd-12*q)],True),F(dk(top,.2)))
        if sp.get('scarf'): c.drawPath(rr(-9*q,-shd-8*q,18*q,9*q,4*q),F(sp['scarf']))
        if sp.get('bag'): c.drawPath(sm([(-w_*.7,-shd),(w_*.8,-hip)]),S(sp['bag'],2.6*q)); c.drawPath(rr(w_*.55,-hip-6*q,15*q,20*q,4*q),F(sp['bag']))
        c.save(); c.translate(0,-H+r*1.06); c.rotate(P.get('hd',0)); c.scale(r/100,r/100); head(c,sp,P.get('hv',v),ex,lx,ly,bl,mo); c.restore()
        if front: arm(-1); arm(1)
    c.resetMatrix() if False else None
    # light, silhouette tint, fog
    g=skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[skia.Point(-26*q*RW,0),skia.Point(26*q*RW,0)],colors=[C('#06121a',.42),C('#06121a',.05),C('#dff6ff',.0),C('#e8fbff',.30*rim)],positions=[0,.45,.7,1]),BlendMode=ATOP); c.drawPaint(g)
    if warm: c.drawPaint(skia.Paint(Color=C('#ff9a3c',.20*warm),BlendMode=ATOP))
    if k>0: c.drawPaint(skia.Paint(Color=C(DK,k),BlendMode=ATOP)); c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[skia.Point(-24*q*RW,0),skia.Point(24*q*RW,0)],colors=[C('#8fc4d2',.34*k*rim),C('#8fc4d2',0),C('#8fc4d2',0),C('#8fc4d2',.34*k*rim)],positions=[0,.22,.78,1]),BlendMode=ATOP))
    if fog>0: c.drawPaint(skia.Paint(Color=C(fogc,fog),BlendMode=ATOP))
    c.restore(); c.restore()
LEO=dict(H=126,r=15.5,child=1,skin='#eab792',hair='#4b2b1b',hs='messy',top='#f0ad33',leg='#34506f',shoe='#d9493c',hood=1,coat=6)
MIA=dict(H=112,r=15.2,child=1,skin='#eab792',hair='#5a3320',hs='tails',top='#9d6ff0',leg='#3b4c78',shoe='#f4f1ea',hood=1,coat=8,tie='#f7b93c',sole='#cfd6da')
MOM=dict(H=167,r=13,skin='#e6b08b',hair='#3a2018',hs='long',top='#e0544a',leg='#2c3f55',shoe='#3a2a26',coat=26,bag='#7a4a2c',sole='#1d1512')
ANN=dict(H=166,r=13,skin='#b97a54',hair='#1f1413',hs='bun',top='#f1f4f2',slv='#f1f4f2',vest='#2aa17c',leg='#27343f',shoe='#1d2429',coat=10,sole='#0f1417')
MO2=dict(H=168,r=13,skin='#8d5637',hair='#1a1010',hs='bob',top='#4f86d9',leg='#2a3550',shoe='#e8e4da',coat=14)
K1=dict(H=108,r=14.5,child=1,skin='#8d5637',hair='#1a1010',hs='bun',top='#e86f8f',leg='#6a54a8',shoe='#f2f2f2',coat=12)
K2=dict(H=92,r=14,child=1,skin='#8d5637',hair='#1a1010',hs='short',top='#6cc070',leg='#34506f',shoe='#f2f2f2',coat=5)
ST=[dict(H=182,r=13,skin='#caa58a',hair='#2a2a2a',hs='short',top='#3f5866',leg='#2a3a46',shoe='#1a2026',coat=36,sole='#10161a',wd=1.08),dict(H=169,r=13,skin='#caa58a',hair='#3a3030',hs='long',top='#52606b',leg='#2f3b46',shoe='#1a2026',coat=20,bag='#2a343c',sole='#10161a'),dict(H=176,r=13.4,skin='#caa58a',hair='#3a3a3a',hs='cap',top='#46545f',leg='#2f3b46',shoe='#1a2026',coat=9,sole='#10161a',wd=1.15),dict(H=164,r=13,skin='#caa58a',hair='#7a7a7a',hs='bob',top='#5a5563',leg='#33363f',shoe='#1a2026',coat=44,scarf='#6a7078',sole='#10161a'),dict(H=187,r=13,skin='#caa58a',hair='#1f1f1f',hs='bald',beard=1,top='#3a4a50',leg='#26323a',shoe='#1a2026',coat=8,sole='#10161a',wd=1.2)]
# ---------- store in one-point perspective, metres
rn=random.Random(5)
def surf(w,h,fn): q=skia.Surface(w,h); fn(q.getCanvas()); return q.makeImageSnapshot().withDefaultMipmaps()
PC=['#c0563f','#d79a3a','#4f8f7a','#3f77a8','#8a5a9a','#c9bda0','#a8483a','#5f8a4a','#d0c2b0','#3c5f86']
def shelf_(seed,mu=.50):
    def fn(c):
        r=random.Random(seed); c.clear(C('#0d1f29')); 
        for j in range(5):
            y1=(j+1)*176+6; c.drawRect(skia.Rect.MakeXYWH(0,y1-172,1000,172),skia.Paint(Shader=grad(y1-172,y1,'#081720','#14303c'))); x=6
            while x<985:
                kd=r.random(); w_=r.randint(34,78); h_=r.randint(78,148); n=r.randint(2,5); col=mix(r.choice(PC),'#16323e',mu+r.uniform(-.08,.12))
                for _ in range(n):
                    if x+w_>994: break
                    if kd<.55: c.drawPath(rr(x,y1-14-h_,w_-4,h_,3),F(col)); c.drawRect(skia.Rect.MakeXYWH(x+w_*.12,y1-14-h_*.62,w_*.68,h_*.26),F(mix(col,'#f2ead8',.45))); c.drawRect(skia.Rect.MakeXYWH(x,y1-14-h_,6,h_),F('#ffffff',.10))
                    elif kd<.8: c.drawPath(rr(x+w_*.14,y1-14-h_*.74,w_*.64,h_*.74,9),F(col)); c.drawPath(rr(x+w_*.32,y1-14-h_,w_*.28,h_*.3,4),F(mix(col,'#f2ead8',.35))); c.drawRect(skia.Rect.MakeXYWH(x+w_*.14,y1-14-h_*.48,w_*.64,h_*.22),F(mix(col,'#f2ead8',.5)))
                    else: c.drawPath(ell(x+w_*.46,y1-14-w_*.42,w_*.42,w_*.42),F(col)); c.drawPath(ell(x+w_*.36,y1-14-w_*.56,w_*.10,w_*.08),F('#ffffff',.25))
                    x+=w_+1
                x+=r.randint(4,20)
            c.drawRect(skia.Rect.MakeXYWH(0,y1-14,1000,14),F('#5d8591')); c.drawRect(skia.Rect.MakeXYWH(0,y1-14,1000,3),F('#a9d2da')); [c.drawRect(skia.Rect.MakeXYWH(q,y1-12,44,9),F('#dfeef0' if r.random()<.8 else '#f0ad33')) for q in range(20+r.randint(0,60),960,150)]
        c.drawRect(skia.Rect.MakeXYWH(0,0,1000,16),F('#5d8591')); c.drawRect(skia.Rect.MakeXYWH(0,0,12,900),F('#2c4c58')); c.drawRect(skia.Rect.MakeXYWH(988,0,12,900),F('#2c4c58')); c.drawRect(skia.Rect.MakeXYWH(0,886,1000,14),F('#071219'))
    return surf(1000,900,fn)
SHF=[shelf_(i) for i in range(4)]
def _fl(c):
    r=random.Random(2); c.clear(C('#2a4650'))
    for i in range(10):
        for j in range(4): c.drawRect(skia.Rect.MakeXYWH(i*100+1.5,j*100+1.5,97,97),F(mix('#3a5c67','#2f4f5a',r.random())))
FLO=surf(1000,400,_fl)
class Cam:
    def __init__(s,x=0,y=1.0,z=0,f=1000,hy=780,cx=540): s.x,s.y,s.z,s.f,s.hy,s.cx=x,y,z,f,hy,cx
    def p(s,X,Y,Z): d=max(.05,Z-s.z); return (s.cx+s.f*(X-s.x)/d,s.hy-s.f*(Y-s.y)/d)
    def sc(s,Z): return s.f/max(.05,Z-s.z)/100
def quad(c,im,src,dst,paint=None):
    m=skia.Matrix(); l,t,r,b=src
    if not m.setPolyToPoly([skia.Point(l,t),skia.Point(r,t),skia.Point(r,b),skia.Point(l,b)],[skia.Point(*map(float,p)) for p in dst]): return
    c.save(); c.concat(m); R=skia.Rect.MakeLTRB(l,t,r,b); c.drawImageRect(im,R,R,SAMP,paint or skia.Paint(AntiAlias=True)); c.restore()
FOG='#a9d3da'; SG=2.5
def aisle(c,K,n=14,gaps=(),hw=1.6,end='wall',ez=None,open_=0,lights=1,t=0,fogk=1,i0=0):
    vx,vy=K.p(K.x,K.y,K.z+500); c.drawPaint(skia.Paint(Shader=grad(0,vy+60,'#060f15','#0d212b','#2b4f5b'))); NEAR=K.z+.28; ez=ez or (i0+n)*SG
    a,b=K.p(-9,0,ez),K.p(9,0,ez); c.drawRect(skia.Rect.MakeLTRB(0,vy-2,1080,1920),F('#24404b'))
    for i in range(i0+n-1,i0-1,-1):
        z0,z1=i*SG,(i+1)*SG
        if z1<=NEAR: continue
        zz=max(z0,NEAR); u=(zz-z0)/SG
        for sx in (0,1):  # floor in two halves
            xa,xb=(-5,0) if sx==0 else (0,5); quad(c,FLO,(0,400*u,1000,400),[K.p(xa,0,zz),K.p(xb,0,zz),K.p(xb,0,z1+.02),K.p(xa,0,z1+.02)])
    c.save(); fy=K.p(0,0,ez)[1]; c.clipRect(skia.Rect.MakeLTRB(0,fy,1080,1920))
    if lights:
        for i in range(i0+n-1,i0-1,-1):
            z0=i*SG+.5
            if z0<NEAR: continue
            c.drawPath(poly([K.p(-.45,-3.4,z0),K.p(.45,-3.4,z0),K.p(.45,-3.4,z0+1.4),K.p(-.45,-3.4,z0+1.4)]),FB('#d8f4f8',.16,14))
    c.restore(); c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[skia.Point(0,fy),skia.Point(0,1920)],colors=[C(FOG,.34*fogk),C('#0b1c26',.05),C('#040c12',.72)],positions=[0,.35,1])) ) if False else c.drawRect(skia.Rect.MakeLTRB(0,fy,1080,1920),skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[skia.Point(0,fy),skia.Point(0,1920)],colors=[C(FOG,.34*fogk),C('#0b1c26',.05),C('#040c12',.72)],positions=[0,.35,1])))
    if end=='wall':
        for x0 in range(-4,4): quad(c,SHF[x0%4],(0,0,1000,900),[K.p(x0*2.5,2.2,ez),K.p(x0*2.5+2.52,2.2,ez),K.p(x0*2.5+2.52,0,ez),K.p(x0*2.5,0,ez)])
    if end=='exit':
        s=K.sc(ez); X,Y=K.p(0,0,ez); c.save(); c.translate(X,Y); c.scale(s,s); exit_(c,open_,t); c.restore()
    for i in range(i0+n-1,i0-1,-1):
        z0,z1=i*SG,(i+1)*SG
        if z1<=NEAR or i in gaps: continue
        zz=max(z0,NEAR); u=(zz-z0)/SG
        for g in (-1,1):
            X=g*hw
            if i-1 in gaps and z0>NEAR: quad(c,SHF[(i+1)%4],(0,0,480,900),[K.p(X,2.2,z0) if g>0 else K.p(X-1.2,2.2,z0),K.p(X+1.2,2.2,z0) if g>0 else K.p(X,2.2,z0),K.p(X+1.2,0,z0) if g>0 else K.p(X,0,z0),K.p(X,0,z0) if g>0 else K.p(X-1.2,0,z0)])
            quad(c,SHF[(i*2+(g>0))%4],(1000*u,0,1000,900),[K.p(X,2.2,zz),K.p(X,2.2,z1+.01),K.p(X,0,z1+.01),K.p(X,0,zz)]); d=lin(3,ez,(z0+z1)/2-K.z); c.drawPath(poly([K.p(X,2.21,zz),K.p(X,2.21,z1),K.p(X,0,z1),K.p(X,0,zz)]),F(mix('#061018',FOG,min(1,d*1.3)),.16+.30*d*fogk))
    if lights:
        for i in range(i0+n-1,i0-1,-1):
            z0=i*SG+.5
            if z0<NEAR: continue
            q=poly([K.p(-.45,3.4,z0),K.p(.45,3.4,z0),K.p(.45,3.4,z0+1.4),K.p(-.45,3.4,z0+1.4)]); c.drawPath(q,FB('#bfeaf2',.55,22)); c.drawPath(q,F('#f2fcff'))
    glow(c,vx,vy,620,.36*fogk,'#8fc6d0')
def exit_(c,op,t): # centimetres, centred, floor at 0
    c.drawRect(skia.Rect.MakeLTRB(-700,-400,700,0),F('#1b3540')); c.drawRect(skia.Rect.MakeLTRB(-175,-262,175,0),skia.Paint(Shader=grad(-262,0,'#f0a868','#f6cf9a','#8a9fb0'))); c.drawPath(ell(60,-128,34,34),FB('#fff3d0',.9,10)); c.drawRect(skia.Rect.MakeLTRB(-175,-92,175,0),skia.Paint(Shader=grad(-92,0,'#5a6a78','#39444f')))
    for x in (-120,-30,70,140): c.drawPath(rr(x-22,-104,48,20,7),F('#27323b')); c.drawPath(rr(x-12,-114,28,14,6),F('#27323b')); c.drawCircle(x-20,-95,3.5,FB('#fff0c0',.95,3))
    d=88*op
    for g in (-1,1):
        x0=g*88+g*d-88; c.drawRect(skia.Rect.MakeXYWH(x0,-262,176,262),F('#cfeef4',.10)); c.drawRect(skia.Rect.MakeXYWH(x0+3,-259,170,256),S('#4a6a76',7)); c.drawPath(poly([(x0+30,-40),(x0+110,-240)],False),S('#ffffff',9,.10)); c.drawRect(skia.Rect.MakeXYWH(x0,-130,176,8),F('#4a6a76'))
    c.drawRect(skia.Rect.MakeLTRB(-375,-400,-175,0),F('#17303a')); c.drawRect(skia.Rect.MakeLTRB(175,-400,375,0),F('#17303a')); c.drawRect(skia.Rect.MakeLTRB(-190,-280,190,-258),F('#456470')); c.drawPath(rr(-62,-336,124,46,8),FB('#3fe08a',.5,12)); c.drawPath(rr(-62,-336,124,46,8),F('#1f9e5c')); text(c,'EXIT',0,-301,36,'#f2fff6','montserrat')
def at(c,K,X,Z,sp,**k): x,y=K.p(X,0,Z); d=Z-K.z; fog=k.pop('fog',min(.75,max(0,(d-3)/16))); fig(c,x,y,K.sc(Z),sp,fog=fog,**k)
# ---------- overlay: grain, vignette, timer, captions
_g=np.random.default_rng(1); GR=[skia.Image.fromarray(np.dstack([n,n,n,np.full_like(n,255)]).copy(),skia.kRGBA_8888_ColorType) for n in [np.clip(_g.normal(128,34,(960,540)),0,255).astype(np.uint8) for _ in range(4)]]
def post(c,t,v=1,g=.055):
    c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=skia.GradientShader.MakeRadial(center=(540,860),radius=1300,colors=[C('#02070b',0),C('#02070b',0),C('#02070b',.72*v)],positions=[0,.50,1])))
    c.save(); c.scale(2,2); c.drawImage(GR[int(t*15)%4],0,0,skia.SamplingOptions(),skia.Paint(BlendMode=skia.BlendMode.kSoftLight,Alphaf=g*2)); c.restore()
def timer(c,sec,a=1,found=0,k=1):
    if a<=.01: return
    s=f'{int(sec)//60}:{int(sec)%60:02d}'; lab='FOUND' if found else 'LOST'; col='#4fd88a' if found else '#ff5a47'; f=skia.Font(FONT['montserrat'],64); f2=skia.Font(FONT['montserrat'],40); w1,w2=f2.measureText(lab),f.measureText('0:00'); wd=w1+w2+130; c.save(); c.translate(540,300); c.scale(k,k); c.saveLayer(None,skia.Paint(Alphaf=a)); c.drawPath(rr(-wd/2,-54,wd,108,54),F('#050d12',.74)); c.drawPath(rr(-wd/2,-54,wd,108,54),S(col,4,.9)); x=-wd/2+46; c.drawCircle(x,0,11*(1 if found or (sec%1)<.5 else .7),F(col)); c.drawTextBlob(skia.TextBlob(lab,f2),x+26,15,F(col)); c.drawTextBlob(skia.TextBlob(s,f),x+44+w1,23,F('#ffffff')); c.restore(); c.restore()
KEY={}
def chunks():
    O=[]; from itertools import combinations
    for i,r in enumerate(ROW):
        S_=[]; cur=[]
        for x in r['w']:
            cur.append(x)
            if x[0][-1] in '.,!?:': S_.append(cur); cur=[]
        if cur: S_.append(cur)
        for l in S_:
            n=len(l); best=None
            for k in range(1,n+1):
                for cut in combinations(range(1,n),k-1):
                    q=[0,*cut,n]; L=[len(' '.join(x[0] for x in l[a:b])) for a,b in zip(q,q[1:])]
                    if max(L)<=20: sc=sum(v*v for v in L); best=min(best,(sc,q)) if best else (sc,q)
                if best: break
            q=best[1]; O+=[[l[a:b],i] for a,b in zip(q,q[1:])]
    A=[o[0][0][1] for o in O]+[END+.4]; return [(o[0][0][1]-.04,min(A[k+1]-.04,o[0][-1][2]+.45),o[0],o[1]) for k,o in enumerate(O)]
CH=chunks(); CH[0]=(0,)+tuple(CH[0][1:])
def subs(c,t,skip=()):
    for a,b,ws,i in CH:
        if a<=t<b and i not in skip:
            f=skia.Font(FONT['montserrat'],86); f.setEdging(skia.Font.Edging.kAntiAlias); T=[re.sub(r'[.,:]','',x[0]) for x in ws]; sp=30; wd=sum(f.measureText(q) for q in T)+sp*(len(T)-1); k=min(1,930/wd)*(lerp(.90,1,eout((t-a)/.14)) if a>0 else 1); c.save(); c.translate(540,1440); c.scale(k,k); x=-wd/2; q=skia.TextBlob(' ',f)
            for s,(wd_,wa,wb) in zip(T,ws):
                w1=f.measureText(s); on=t>=wa-.05 or a==0; ky=(i,norm(wd_)) in KEY; bl=skia.TextBlob(s,f)
                if ky and on: z=1 if a==0 else eout((t-wa+.05)/.16); c.drawPath(rr(x-13,-78,(w1+26)*z,108,16),FB('#000000',.45,14)); c.drawPath(rr(x-13,-78,(w1+26)*z,108,16),F(KEY[(i,norm(wd_))])); c.drawTextBlob(bl,x,8,F('#10202a',z))
                else: c.drawTextBlob(bl,x,12,FB('#000000',.85,12)); c.drawTextBlob(bl,x,8,S('#04090d',9,.55)); c.drawTextBlob(bl,x,8,F('#ffffff' if on else '#a9bcc4'))
                x+=w1+sp
            c.restore(); return
