import skia, numpy as np, math, random
W,H=1080,1920; INK='#23150e'
def C(h,a=1.0):
    h=h.lstrip('#'); return skia.Color(int(h[:2],16),int(h[2:4],16),int(h[4:6],16),int(max(0,min(1,a))*255))
def mix(a,b,t):
    t=max(0,min(1,t)); a=a.lstrip('#'); b=b.lstrip('#'); return '#'+''.join('%02x'%int(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t) for i in (0,2,4))
cl=lambda x,a=0.,b=1.: max(a,min(b,x)); lerp=lambda a,b,t:a+(b-a)*t
def ss(a,b,x): x=cl((x-a)/(b-a) if b!=a else float(x>=a)); return x*x*(3-2*x)
def lin(a,b,x): return cl((x-a)/(b-a))
def back(x,k=1.9): x=cl(x)-1; return 1+(k+1)*x**3+k*x*x
def eout(x): return 1-(1-cl(x))**3
def ein(x): return cl(x)**2.4
def bounce(x):
    x=cl(x); n,d=7.5625,2.75
    if x<1/d: return n*x*x
    if x<2/d: x-=1.5/d; return n*x*x+.75
    if x<2.5/d: x-=2.25/d; return n*x*x+.9375
    x-=2.625/d; return n*x*x+.984375
def F(color,a=1): return skia.Paint(AntiAlias=True,Color=C(color,a))
def S(color,w,a=1): return skia.Paint(AntiAlias=True,Color=C(color,a),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
def poly(pts,close=True):
    p=skia.Path(); p.moveTo(*map(float,pts[0])); [p.lineTo(float(x),float(y)) for x,y in pts[1:]]
    if close: p.close()
    return p
def sm(pts,close=False,k=.5):
    n=len(pts); p=skia.Path(); p.moveTo(*map(float,pts[0])); g=(lambda i:pts[i%n]) if close else (lambda i:pts[max(0,min(n-1,i))])
    for i in range(n if close else n-1):
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2); q=min(k,.56)/3
        p.cubicTo(float(b[0]+(c[0]-a[0])*q),float(b[1]+(c[1]-a[1])*q),float(c[0]-(d[0]-b[0])*q),float(c[1]-(d[1]-b[1])*q),float(c[0]),float(c[1]))
    if close: p.close()
    return p
def ell(x,y,rx,ry): p=skia.Path(); p.addOval(skia.Rect.MakeLTRB(x-rx,y-ry,x+rx,y+ry)); return p
def rr(x,y,w,h,r=0): p=skia.Path(); p.addRoundRect(skia.Rect.MakeXYWH(x,y,w,h),r,r); return p
def grad(y0,y1,*cs,h=False):
    pts=[skia.Point(y0,0),skia.Point(y1,0)] if h else [skia.Point(0,y0),skia.Point(0,y1)]
    n=len(cs); cols=[C(*c) if isinstance(c,tuple) else C(c) for c in cs]; return skia.GradientShader.MakeLinear(points=pts,colors=cols,positions=[i/(n-1) for i in range(n)])
def radial(x,y,r,*cs): return skia.GradientShader.MakeRadial(center=(x,y),radius=r,colors=[C(*c) if isinstance(c,tuple) else C(c) for c in cs])
def shp(c,p,fill,w=6,sh=.22,hi=.0,d=(-14,-9),tex=None,ink=INK,a=1):
    q=skia.Paint(AntiAlias=True)
    if isinstance(fill,str): q.setColor(C(fill,a))
    else: q.setShader(fill); q.setAlphaf(a)
    c.drawPath(p,q)
    if tex or sh or hi:
        c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True)
        if tex: c.drawPaint(skia.Paint(Shader=tex,BlendMode=skia.BlendMode.kMultiply))
        if sh: c.save(); r=skia.Path(p); r.offset(*d); c.clipPath(r,skia.ClipOp.kDifference,True); c.drawPaint(F('#1a0b1e',sh*a)); c.restore()
        if hi: c.save(); r=skia.Path(p); r.offset(-d[0]*.7,-d[1]*.7); c.clipPath(r,skia.ClipOp.kDifference,True); c.drawPaint(F('#fff6d8',hi*a)); c.restore()
        c.restore()
    if w: c.drawPath(p,S(ink,w,a))
SAMP=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
class Spr:
    def __init__(s,w,h,ox,oy,fn,k=1.4,blur=0):
        s.k,s.ox,s.oy=k,ox,oy; q=skia.Surface(int(w*k),int(h*k)); c=q.getCanvas(); c.clear(0); c.scale(k,k); c.translate(ox,oy); fn(c); im=q.makeImageSnapshot()
        if blur:
            q2=skia.Surface(int(w*k),int(h*k)); q2.getCanvas().drawImage(im,0,0,SAMP,skia.Paint(ImageFilter=skia.ImageFilters.Blur(blur*k,blur*k))); im=q2.makeImageSnapshot()
        s.im=im.withDefaultMipmaps()
    def draw(s,c,x=0,y=0,sx=1,sy=None,rot=0,a=1,cf=None):
        if a<=.003: return
        sy=sx if sy is None else sy; c.save(); c.translate(x,y)
        if rot: c.rotate(rot)
        c.scale(sx/s.k,sy/s.k); q=skia.Paint(AntiAlias=True); q.setAlphaf(cl(a))
        if cf: q.setColorFilter(cf)
        c.drawImage(s.im,-s.ox*s.k,-s.oy*s.k,SAMP,q); c.restore()
# ---------- noise textures
def fbm(n,beta,seed,lo=1,hi=1e9):
    g=np.random.default_rng(seed); f=np.fft.fftfreq(n)*n; r=np.hypot(*np.meshgrid(f,f)); r[0,0]=1; a=r**-beta*((r>=lo)&(r<=hi)); x=np.fft.ifft2(np.fft.fft2(g.standard_normal((n,n)))*a).real; x-=x.mean(); return x/x.std()
def texsh(arr,scale=1.0,tint=(1,1,1)):
    v=np.clip(arr,0,1)[...,None]; t=np.array(tint); rgb=(255*(1-(1-v)*t)).clip(0,255).astype(np.uint8); im=skia.Image.fromarray(np.dstack([rgb,np.full(arr.shape,255,np.uint8)]).copy(),colorType=skia.kRGBA_8888_ColorType)
    return im.makeShader(skia.TileMode.kRepeat,skia.TileMode.kRepeat,SAMP,skia.Matrix.Scale(scale,scale))
n1=fbm(512,1.5,1,2); n2=fbm(512,.4,2,30); n3=fbm(512,1.0,3,6)
T_SOIL=texsh(.86+.09*n1+.07*n2-.22*(n3>1.9),1.6,(1,1.05,1.1)); T_CLAY=texsh(.95+.035*n1+.03*n2-.10*(fbm(512,.6,5,20)>2.6),1.0,(1,1,1))
T_WOOD=texsh(.90+.07*np.sin(np.arange(512)[None,:]*.35+n1*1.6)+.04*n2,1.0); T_LEAF=texsh(.95+.05*n3,.6)
import os
FONT={k:skia.Typeface.MakeFromFile(os.path.join(os.path.dirname(os.path.abspath(__file__)),'font',k+'.ttf')) for k in ('anton','luckiest-guy','montserrat')}
def text(c,s,x,y,size,fill='#ffffff',font='anton',out=0,ink='#000000',al='c',a=1,sp=0):
    f=skia.Font(FONT[font],size); f.setEdging(skia.Font.Edging.kAntiAlias); w=f.measureText(s); X=x-(w/2 if al=='c' else w if al=='r' else 0); b=skia.TextBlob(s,f)
    if out: c.drawTextBlob(b,X,y,S(ink,out,a))
    c.drawTextBlob(b,X,y,F(fill,a)); return w
R=random.Random(7)
def blob(x,y,r,n=9,j=.25,sq=1,rnd=R):
    a0=rnd.random()*6; return sm([(x+math.cos(a0+i*2*math.pi/n)*r*(1+rnd.uniform(-j,j)),y+math.sin(a0+i*2*math.pi/n)*r*sq*(1+rnd.uniform(-j,j))) for i in range(n)],True,1)
def ribbon(P,w0,w1,g=1.0):
    P=np.asarray(P,float); d=np.hypot(*np.diff(P,axis=0).T); s=np.r_[0,np.cumsum(d)]; L=s[-1]*cl(g)
    if L<3: return None
    m=max(4,int(L/14)); u=np.linspace(0,L,m); X=np.c_[np.interp(u,s,P[:,0]),np.interp(u,s,P[:,1])]; t=np.gradient(X,axis=0); t/=np.hypot(*t.T)[:,None]+1e-9; nn=np.c_[-t[:,1],t[:,0]]
    w=(w1+(w0*(1-.55*u/s[-1])-w1)*(1-(u/L)**3))[:,None]/2; return sm([tuple(q) for q in np.r_[X+nn*w,(X-nn*w)[::-1]]],True,1)
def crv(pts,n=60):
    p=np.asarray(pts,float); q=np.r_[[2*p[0]-p[1]],p,[2*p[-1]-p[-2]]]; o=[]
    for i in range(1,len(q)-2):
        t=np.linspace(0,1,n//(len(p)-1)+2)[:-1,None]; a,b,c_,d=q[i-1:i+3]; o.append(.5*((2*b)+(c_-a)*t+(2*a-5*b+4*c_-d)*t*t+(3*b-a-3*c_+d)*t**3))
    return np.r_[np.vstack(o),[p[-1]]]
# ---------- backdrop
def blade(c,x,y,h,lean,w,col,ink=2.2): p=skia.Path(); p.moveTo(x-w/2,y); p.quadTo(x-w*.3+lean*.3,y-h*.6,x+lean,y-h); p.quadTo(x+w*.5+lean*.3,y-h*.5,x+w/2,y); p.close(); c.drawPath(p,F(col)); (ink and c.drawPath(p,S('#1d3b14',ink)))
def tuft(c,x,y,s,r,cols):
    for i in range(r.randint(5,8)): blade(c,x+r.uniform(-20,20)*s,y+r.uniform(-3,3),r.uniform(38,85)*s,r.uniform(-34,34)*s,r.uniform(8,13)*s,r.choice(cols))
BX=1500
def backdrop(c):
    r=random.Random(3); c.drawRect(skia.Rect.MakeLTRB(-BX,-1700,BX,60),skia.Paint(Shader=grad(-1500,-250,'#58b4e6','#a9dcf1','#e6f5ee')))
    for i in range(26): x=-BX+i*122+r.uniform(-30,30); shp(c,blob(x,-560+r.uniform(-40,40),r.uniform(110,175),11,.14,.95,r),r.choice(['#3f7d3a','#4b8c3f','#356f38']),5,.25,.10,(-26,-22))
    for i in range(27):
        x=-BX+i*114; h=r.uniform(-8,8); col=mix('#2f8f93','#3ea6a4',r.random()); p=poly([(x,-180),(x,-560+h),(x+54,-592+h),(x+108,-560+h),(x+108,-180)]); shp(c,p,col,5,.18,.12,(-9,0),T_WOOD); [c.drawCircle(x+54,yy,4.5,F('#18474a')) for yy in (-480,-270)]
    for yy in (-500,-290): pass
    c.save(); c.translate(-700,0); shp(c,rr(-150,-820,560,650,4),'#e7dcc6',6,.18,0,(-30,0),T_WOOD); shp(c,poly([(-210,-800),(130,-1010),(470,-800)]),'#b9503a',7,.25,.15,(-10,-20),T_WOOD); shp(c,rr(40,-640,200,190,4),'#8fd3e8',8,.0); c.drawLine(140,-640,140,-450,S(INK,7)); c.drawLine(40,-545,240,-545,S(INK,7)); c.restore()
    c.drawRect(skia.Rect.MakeLTRB(-BX,-235,BX,60),skia.Paint(Shader=grad(-235,40,'#5d9b3b','#76b545','#8cc752')))
    for k in range(520): y=-228+218*(k/520)**.9; s=.35+.75*(k/520); tuft(c,r.uniform(-BX,BX),y,s,r,[mix('#5b9a38','#8ecb4e',r.random()),'#7dbb48','#4f8c33'])
    for k in range(34): x,y=r.uniform(-BX,BX),r.uniform(-150,-40); col=r.choice(['#ffffff','#ffd23f','#f27aa5']); c.drawLine(x,y,x+3,y+34,S('#3f7a2b',5)); [shp(c,ell(x+math.cos(a)*9,y+math.sin(a)*9,8,8),col,2,0) for a in np.arange(6)*1.047]; shp(c,ell(x,y,6,6),'#f0a02c',2,0)
def cloud(c): p=skia.Path(); [p.addOval(skia.Rect.MakeLTRB(x-q,y-q*.8,x+q,y+q*.8)) for x,y,q in ((-120,10,62),(-50,-30,88),(50,-20,80),(125,14,58),(0,24,86))]; u=skia.Simplify(p) if hasattr(skia,'Simplify') else p; shp(c,u,'#ffffff',5,.10,0,(-8,-22),ink='#5c8fa8')
def soil(c,deep='#4a2c1b',seed=5,dry=0):
    r=random.Random(seed); g=grad(0,1500,mix('#7d5136','#b08a5e',dry),mix('#6f4529','#9c7549',dry),mix('#5c3823','#7e5a3a',dry),deep)
    top=[(-BX,14)]+[(-BX+i*34,r.uniform(-9,9)) for i in range(1,int(2*BX/34)+1)]+[(BX,1600),(-BX,1600)]; p=poly(top); c.drawPath(p,skia.Paint(AntiAlias=True,Shader=g)); c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True); c.drawPaint(skia.Paint(Shader=T_SOIL,BlendMode=skia.BlendMode.kMultiply))
    c.drawPath(poly(top[1:-2],False),S(mix('#3b2316','#7c5a38',dry),46,.55))
    for i in range(260): x,y,q=r.uniform(-BX,BX),r.uniform(20,1560),r.uniform(10,34); c.drawPath(blob(x,y,q,8,.25,.7,r),F('#2c1a10' if r.random()<.6 else '#a87a52',.20))
    for i in range(210): x,y,q=r.uniform(-BX,BX),r.uniform(36,1560),r.choice([6,7,8,9,11,13,17,22]); shp(c,blob(x,y,q,8,.18,r.uniform(.6,.85),r),r.choice(['#cdbfae','#b3a596','#e2d6c4','#9d8f84','#c4a98a']),3,.25,.2,(-3,-4))
    c.restore(); c.drawPath(poly(top[1:-2],False),S(INK,7))
def edge(c):
    r=random.Random(9)
    for k in range(120): tuft(c,r.uniform(-BX,BX),8,r.uniform(.45,.85),r,['#6fb041','#86c74c','#5a9a37'])
# ---------- clay pot (buried coordinates: soil line y=0)
PT,PB=-52,520
def wx(y,off=0): return 190+(130-190)*(y-36)/(PB-36)+off
def body(o=0,y0=30,y1=PB): return sm_poly([(-wx(y0,o),y0),(-wx(y1,o)-0,y1-16),(-wx(y1,o)+16,y1+o),(wx(y1,o)-16,y1+o),(wx(y1,o),y1-16),(wx(y0,o),y0)])
def sm_poly(p): return poly(p)
INN=poly([(-wx(36,-34),36),(-wx(486,-34),478),(-wx(486,-50),488),(wx(486,-50),488),(wx(486,-34),478),(wx(36,-34),36)])
def clay(l='#e8a576',m='#c97b4c',d='#8f4a2b',x=190): return grad(-x,x,d,m,l,m,mix(m,d,.6),d,h=True)
GL=dict(l='#7fd0f2',m='#2a72c4',d='#143a7c')
def pot_front(c,g=None):
    g=g or {}; tex=None if g else T_CLAY; shp(c,body(),clay(**g),7,0,0,tex=tex)
    if g:
        c.save(); c.clipPath(body(),skia.ClipOp.kIntersect,True); c.drawPath(poly([(-130,20),(-86,20),(-70,520),(-100,520)]),F('#ffffff',.55)); c.drawPath(poly([(-66,20),(-52,20),(-44,520),(-54,520)]),F('#ffffff',.35)); c.restore()
def pot_rim(c,g=None,open_=True):
    k=g or {}; tex=None if g else T_CLAY
    p=skia.Path(); p.moveTo(-214,PT); p.lineTo(-206,40); p.quadTo(0,66,206,40); p.lineTo(214,PT); p.quadTo(0,PT+34,-214,PT); p.close()
    if open_: shp(c,ell(0,PT,214,27),clay(**{**dict(x=214),**k}),7,0,0,tex=tex); shp(c,ell(0,PT+2,184,19),'#3a1c10' if not g else '#0d2450',5,0)
    shp(c,p,clay(**{**dict(x=214),**k}),7,0,0,tex=tex); c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True); c.drawPath(sm([(-210,44),(0,70),(210,44)]),S('#3a1a10',20,.32)); c.drawPath(sm([(-214,PT+10),(0,PT+38),(214,PT+10)]),S('#ffe2bf',7,.55)); c.restore()
def pot_cut_back(c,g=None):
    k=g or {}; shp(c,body(),'#eab58d' if not g else '#cfd6dd',7,0,tex=T_CLAY)
    if g: c.drawPath(body(-4),S('#2a72c4',14)); c.drawPath(body(),S(INK,7))
    shp(c,INN,grad(-150,150,'#5d2f1c','#8a4a2d','#9c5836','#7d4329','#54291a',h=True) if not g else grad(-150,150,'#0f2c61','#2360a8','#3a83c9','#1f569a','#0d2856',h=True),5,0,tex=None if g else T_CLAY); c.save(); c.clipPath(INN,skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect.MakeLTRB(-200,36,200,110),skia.Paint(Shader=grad(36,110,('#000000',.45),('#000000',0)))); c.restore()
def water(c,lv,t,a=.80,frozen=0,amp=1):
    if lv<=.01: return
    y=488-430*lv; x=wx(y,-36); c.save(); c.clipPath(INN,skia.ClipOp.kIntersect,True); w1,w2,w3=('#62c4ee','#2f93d1','#1b62a5') if not frozen else ('#d8f3fb','#a8dcee','#79bcd9')
    top=[(-200,y+math.sin(-200*.03+t*5)*3*amp)]+[(q,y+(math.sin(q*.030+t*5)*4+math.sin(q*.017-t*3.1)*3)*amp) for q in range(-190,201,16)]
    p=poly(top+[(200,500),(-200,500)]); c.drawPath(p,skia.Paint(AntiAlias=True,Shader=grad(y,488,(w1,a),(w2,a+.05),(w3,a+.1))))
    if not frozen:
        for i in range(4): yy=y+50+i*92; c.drawPath(sm([(q,yy+math.sin(q*.03+t*1.7+i*2)*9) for q in range(-150,151,50)]),S('#c8f1ff',5,.22))
        for i in range(9): u=(t*.35+i*.37)%1; c.drawCircle(-100+((i*73)%200)+math.sin(t*3+i)*5,488-u*(488-y)+0,3+i%3*2,S('#e2f8ff',2.5,.75*(1-u)*(1 if u<.95 else 0)))
    else: [c.drawLine(-150+i*70,y+20,-190+i*74,480,S('#ffffff',5,.45)) for i in range(5)]
    c.drawPath(sm(top),S('#eafaff',7,.95)); c.restore()
def lid_draw(c):
    p=skia.Path(); p.moveTo(-236,0); p.lineTo(-222,-30); p.quadTo(0,-66,222,-30); p.lineTo(236,0); p.quadTo(0,30,-236,0); p.close(); shp(c,p,clay(x=236),7,0,.0,tex=T_CLAY); c.drawPath(sm([(-226,-12),(0,14),(226,-12)]),S('#ffe2bf',6,.45)); shp(c,blob(0,-66,46,9,.12,.72,random.Random(4)),'#a9a39b',6,.25,.25,(-10,-12))
# ---------- droplets, can, boots
def drop(c,x,y,r,rot=0,a=1,col='#46b2e6'):
    c.save(); c.translate(x,y); c.rotate(rot); p=skia.Path(); p.moveTo(0,-r*1.75); p.cubicTo(r*.5,-r*.8,r,-r*.3,r,r*.1); p.cubicTo(r,r*.75,r*.5,r,0,r); p.cubicTo(-r*.5,r,-r,r*.75,-r,r*.1); p.cubicTo(-r,-r*.3,-r*.5,-r*.8,0,-r*1.75); p.close(); c.drawPath(p,F(col,a)); c.drawPath(p,S('#0f3c5e',max(2,r*.22),a)); c.drawOval(skia.Rect.MakeLTRB(-r*.55,-r*.35,-r*.12,r*.3),F('#ffffff',.85*a)); c.restore()
def can(c):
    shp(c,poly([(-150,-20),(-330,-190),(-300,-212),(-140,-92)]),'#4f9d6b',7,.2,.2); shp(c,poly([(-372,-170),(-318,-240),(-282,-208),(-336,-140)]),'#6fbf87',7,.2,.2)
    c.drawPath(sm([(90,-190),(250,-170),(250,20),(120,70)],False,1),S(INK,36)); c.drawPath(sm([(90,-190),(250,-170),(250,20),(120,70)],False,1),S('#3f8457',22))
    p=poly([(-150,-180),(130,-180),(150,110),(-165,110)]); shp(c,p,grad(-165,150,'#3f8457','#63b57d','#8ed3a2','#5aa873','#37754c',h=True),8,.0); [c.drawPath(sm([(-158,y),(0,y+12),(143,y)]),S('#2e6241',7,.7)) for y in (-120,60)]; shp(c,ell(-10,-180,141,24),'#2b5a3c',7,0)
    c.drawPath(sm([(-120,-176),(-90,-300),(70,-300),(104,-176)],False,1),S(INK,34)); c.drawPath(sm([(-120,-176),(-90,-300),(70,-300),(104,-176)],False,1),S('#3f8457',20))
def leg(c,ang,lift):
    c.save(); c.translate(0,-520); c.rotate(ang); shp(c,poly([(-62,-420),(66,-420),(54,330),(-50,330)]),'#3f66a5',7,.25,.1,(-18,0),T_WOOD); p=skia.Path(); p.moveTo(-64,240); p.lineTo(62,240); p.lineTo(58,430); p.quadTo(150,440,158,500); p.lineTo(158,522); p.lineTo(-66,522); p.close(); shp(c,p,'#e0b02e',8,.22,.25,(-18,-6)); shp(c,rr(-72,504,236,24,8),'#6b4a1c',6,0); shp(c,rr(-70,232,138,32,8),'#f3cc55',6,.15); c.restore()
# ---------- plants
def leaf1(c,L,w,col,vein,jag=.0,ink=4):
    n=7; pts=[(0,0)]; r=random.Random(int(L*7+w))
    for sgn in (1,-1):
        e=[(L*(i/n),sgn*w*math.sin(math.pi*(i/n)**.75)*(1+(jag if i%2 else -jag))) for i in range(1,n)]; pts+= e+[(L,0)] if sgn>0 else e[::-1]
    p=sm(pts,True,.8); shp(c,p,col,ink,.18,.14,(0,-w*.35),T_LEAF,ink='#17330f'); c.drawLine(4,0,L*.86,0,S(vein,ink*.75)); [c.drawLine(L*q,0,L*(q+.13),s*w*.55,S(vein,ink*.5)) for q in (.25,.45,.62) for s in (1,-1)]
def mk_leaf(a,b,v):
    def f(c):
        c.drawPath(sm([(0,0),(80,-8),(190,0)]),S('#17330f',12)); c.drawPath(sm([(0,0),(80,-8),(190,0)]),S(mix(a,'#c9dd7a',.35),6))
        for x,ang,L in ((55,-62,72),(60,58,72),(112,-52,88),(116,50,88),(176,-34,86),(178,34,86),(186,0,104)): c.save(); c.translate(x,-6 if x<150 else 0); c.rotate(ang); leaf1(c,L,24,mix(a,b,abs(ang)/70),v,.18); c.restore()
    return Spr(330,300,20,150,f,1.2)
LEAF=mk_leaf('#4f9a35','#6fbb45','#c4e58a'); LEAFD=mk_leaf('#a99a3c','#8f8a3a','#dccf86')
def mk_simple(a,v,L=150,w=44,jag=0): return Spr(L+30,2*w+40,10,w+20,lambda c:leaf1(c,L,w,a,v,jag),1.2)
PLEAF=[mk_simple('#3f8f3d','#a8d684'),mk_simple('#57a748','#c0e697')]
def sqleaf(c):
    pts=[]; 
    for i in range(20): a=-math.pi/2+i*2*math.pi/20; r=120*(1+(.10 if i%4==0 else -.07 if i%4==2 else 0))*(.55 if i==10 else 1); pts.append((math.cos(a)*r,math.sin(a)*r*.86))
    p=sm(pts,True,.9); shp(c,p,'#58a544',6,.2,.16,(-14,-22),T_LEAF,ink='#17330f'); [c.drawLine(0,60,math.cos(a)*92,math.sin(a)*78,S('#bfe08e',5)) for a in (-2.7,-2.1,-1.57,-1.0,-.4,.3,2.84)]
SQL=Spr(290,260,145,130,sqleaf,1.2)
def tomato(c,r,ripe):
    shp(c,ell(0,0,r,r*.92),mix(mix('#8fbf45','#f08a2c',cl(ripe*2)),'#dd2f22',cl(ripe*2-1)),max(3,r*.12),.22,.0,(-r*.25,-r*.22)); c.drawOval(skia.Rect.MakeLTRB(-r*.55,-r*.6,-r*.15,-r*.2),F('#ffffff',.75))
    for a in range(5): q=-90+a*72; c.save(); c.translate(0,-r*.78); c.rotate(q); c.drawPath(poly([(0,-r*.12),(r*.55,0),(0,r*.12)]),F('#3f8f35')); c.drawPath(poly([(0,-r*.12),(r*.55,0),(0,r*.12)]),S('#17330f',max(2,r*.06))); c.restore()
def stem(c,P,w,col='#5d9a3b'): c.drawPath(sm(P,False,1),S('#17330f',w+8)); c.drawPath(sm(P,False,1),S(col,w))
def tomato_plant(c,x,g=1,dr=0,ripe=1,t=0,seed=0,HH=600,stake=True,s=1,y=0,fruit=1):
    if g<=.02: return
    r=random.Random(seed); c.save(); c.translate(x,y); c.scale(s,s); sw=math.sin(t*1.6+seed)*7
    if stake: shp(c,rr(-34,-HH*min(1,g*1.4)-30,18,HH*min(1,g*1.4)+30,4),'#b98a55',5,.2,.1,(-6,0),T_WOOD)
    top=HH*g*(1-.16*dr); lx=lambda q:(math.sin(q*3+seed)*20+q*q*(sw+dr*120*(1 if seed%2 else -1))); P=[(lx(q),-top*q+dr*60*q**6) for q in (0,.2,.4,.6,.8,1)]; stem(c,P,14*(.5+.5*g),mix('#5d9a3b','#9a9440',dr)); N=9
    for i in range(N,0,-1):
        q=.12+.88*i/N; i0=min(4,int(q*5)); f=q*5-i0; X=lerp(P[i0][0],P[i0+1][0],f); Y=lerp(P[i0][1],P[i0+1][1],f); sd=1 if i%2 else -1; gg=cl(g*1.5-q*.5); L=(.98-.42*q+r.uniform(-.08,.08))*gg; an=(-34+r.uniform(-14,14)+math.sin(t*2+i)*2.5)+dr*(88+r.uniform(-12,16))
        for sp,a in ((LEAF,1),(LEAFD,dr)):
            c.save(); c.translate(X,Y); c.scale(sd,1); sp.draw(c,0,0,L,L,an,a); c.restore()
        if fruit and i in (2,4,5,7) and g>.6: k=cl((g-.6)*3)*fruit; c.save(); c.translate(X+sd*(46+10*(i%3)),Y+48+math.sin(t*2+i)*2); c.drawPath(sm([(-sd*40,-46),(-sd*10,-44),(0,-24*k)]),S('#17330f',8)); c.drawPath(sm([(-sd*40,-46),(-sd*10,-44),(0,-24*k)]),S('#5d9a3b',4)); tomato(c,33*k,cl(ripe*1.3-(i%3)*.12)); c.restore()
    c.restore()
def pepper(c,k,col):
    c.save(); c.scale(k,k); p=sm([(-20,-6),(0,-14),(24,-6),(32,30),(24,74),(6,98),(-8,96),(-24,68),(-32,28)],True,1); shp(c,p,col,5,.24,0,(-9,-6)); c.drawPath(sm([(-14,14),(-15,40),(-9,62)]),S('#ffffff',7,.65)); shp(c,sm([(-18,-4),(0,-16),(20,-4),(0,4)],True,1),'#4f9a35',4,0); c.drawLine(0,-12,4,-34,S('#17330f',12)); c.drawLine(0,-12,4,-34,S('#5d9a3b',6)); c.restore()
def pepper_plant(c,x,g=1,t=0,s=1,y=0):
    if g<=.02: return
    r=random.Random(12); c.save(); c.translate(x,y); c.scale(s,s); hh=400*g; sw=math.sin(t*1.7)*6; stem(c,[(0,0),(4,-hh*.4),(sw,-hh*.75)],14); br=[]
    for ax,ay in ((-130,-.86),(-60,-1.02),(70,-1.0),(140,-.84),(-150,-.55),(150,-.52)): e=(ax*g+sw,hh*ay); stem(c,[(4,-hh*.4),(ax*.5*g,hh*ay*.8),e],8); br.append(e)
    for k,(ex,ey) in enumerate(br):
        for j in range(5): a=r.uniform(-175,-5)+math.sin(t*2+k+j)*3; PLEAF[(k+j)%2].draw(c,ex*(.65+.08*j),ey*(.75+.06*j),.82*g,None,a if j<4 else r.uniform(10,170))
    for (px,py,cc) in ((-112,-250,'#e0302a'),(-20,-215,'#f2b320'),(84,-262,'#e0302a'),(140,-150,'#5aa53d'),(-60,-130,'#e0302a')):
        if g>.6: c.save(); c.translate(px*g+sw*.6,py*g); c.rotate(math.sin(t*2+px)*3); pepper(c,.82*cl((g-.6)*3),cc); c.restore()
    c.restore()
def squash_plant(c,x,g=1,t=0,s=1,y=0):
    if g<=.02: return
    c.save(); c.translate(x,y); c.scale(s,s)
    for i,(ax,ay,k,a) in enumerate(((-190,-180,.95,-14),(170,-200,1.0,12),(-70,-290,1.05,-6),(80,-320,.9,8),(-10,-150,.9,0))): ex,ey=ax*g+math.sin(t*1.5+i)*5,ay*g; stem(c,[(0,0),(ex*.4,ey*.6),(ex,ey+20)],10,'#7fb351'); SQL.draw(c,ex,ey,k*g,None,a+math.sin(t*1.7+i)*2)
    k=cl((g-.55)*3)
    if k>0:
        for fx,fy,an,col in ((-120,-34,14,'#f4c22f'),(118,-32,-160,'#f4c22f')):
            c.save(); c.translate(fx,fy); c.rotate(an); c.scale(k,k); shp(c,sm([(-86,0),(-70,-34),(-20,-40),(30,-20),(76,-13),(92,0),(76,13),(30,24),(-20,40),(-70,32)],True,1),col,6,.2,.2,(-6,-14)); c.drawLine(90,0,116,-6,S('#17330f',18)); c.drawLine(90,0,116,-6,S('#5d9a3b',9)); [c.drawPath(sm([(-78,yy*.6),(-10,yy),(70,yy*.3)]),S('#c98d15',4,.6)) for yy in (-18,14)]; c.restore()
        c.save(); c.translate(20,-90); c.scale(k,k); [shp(c,poly([(0,0),(math.cos(a-.3)*34,math.sin(a-.3)*34),(math.cos(a)*62,math.sin(a)*62),(math.cos(a+.3)*34,math.sin(a+.3)*34)]),'#ffb52b',4,.0) for a in np.arange(5)*1.2566]; shp(c,ell(0,0,13,13),'#f08a1c',4,0); c.restore()
    c.restore()
# ---------- roots
def roots(side,seed,x0=390):
    r=random.Random(seed); out=[]; j=lambda q:r.uniform(-q,q)
    def wall(y,o=16): return side*wx(y,o)
    ends=[(60,300,1),(130,430,.9),(210,500,.8),(300,540,.75),(20,180,.8)]
    for y0,y1,w in ends:
        P=[(side*x0,-4),(side*(x0-20+j(30)),40+y0*.35),(side*(x0-100+j(18)),y0*.72+44),(wall(y0+40,34),y0+34),(wall(y0+90),y0+92),(wall(min(y1,505)),min(y1,505))]
        if y1>=500: P+=[(side*(120+j(8)),548+j(6)),(side*(20+j(30)),556+j(8)),(-side*70,550+j(6))]
        out.append((crv(P,120),16*w,r.uniform(0,.12)))
        for k in range(3): q=out[-1-k][0]; fr=r.uniform(.15,.6); d0=out[-1-k][2]; m=q[int(len(q)*fr)]; out.append((crv([tuple(m),(m[0]+side*r.uniform(-10,60),m[1]+r.uniform(50,90)),(m[0]+side*r.uniform(-20,110),m[1]+r.uniform(120,190))],30),7*w,d0+(1-d0)*fr+.03))
    for k in range(4): out.append((crv([(side*x0,-4),(side*(x0+60*k-40),110+30*k),(side*(x0+90*k-70),260+j(50)+50*k)],40),10,.05*k))
    return out
FRONTR=[crv([(s*(wx(y)+14),y-30),(s*wx(y)*.6,y+18),(s*20,y-6),(-s*wx(y)*.55,y+24),(-s*(wx(y)+12),y-4)],70) for s,y in ((1,250),(-1,350),(1,440))]
def draw_roots(c,R_,g,front=0):
    for P,w,d in R_:
        p=ribbon(P,w,3,cl((g-d)/(1-d)))
        if p: c.drawPath(p,S('#3a2414',6)); c.drawPath(p,F('#ecd9ae'))
def draw_front(c,g):
    for i,P in enumerate(FRONTR):
        p=ribbon(P,11,3,cl(g*1.5-i*.2))
        if p: c.drawPath(p,S('#3a2414',6)); c.drawPath(p,F('#f3e4c0'))
