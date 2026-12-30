# «One call. Two moms.»՝ Լեո 16, սև ֆիգուրներ՝ փայլող եզրագծով, առանց դիկտորի
from cine import *
import sys,subprocess
DUR=16.0; PW,PH=1000,640; FY=560; Y1,Y2=300,980; BK='#08070f'; NOW=[0]; LN='#cdc6f2'; GOLD='#ffc85a'; S1,S2,S3=2.7,6.9,10.5; TT2=12.6
def ff(z): q=skia.Font(FONT['montserrat'],z); q.setEdging(skia.Font.Edging.kAntiAlias); return q
def part(P,w): return P,w
def ol(c,p,col,w=3.2,fill=BK): c.drawPath(p,F(fill)); c.drawPath(p,S(col,w))
def capl(c,pts,w,col): # վերջույթ՝ մեկ եզրագծով
    p=sm(pts,k=.25) if len(pts)>2 else poly(pts,False); c.drawPath(p,S(col,w+6)); c.drawPath(p,S(BK,w))
def eyes(c,x,y,f,bl,u=0):
    W_='#ffffff'
    for i,e in enumerate((-13,15)):
        X=x+e
        if bl and f not in('happy',): c.drawLine(X-8,y,X+8,y,S(W_,4)); continue
        if f=='happy': c.drawPath(sm([(X-9,y+4),(X,y-6),(X+9,y+4)]),S(W_,4.5))
        elif f=='angry': c.drawPath(poly([(X-9,y-8+(0 if i else 0)),(X+9,y-8),(X+8,y+4),(X-8,y+4)]) if 0 else poly([(X-10,y-(9 if i==0 else 1)),(X+10,y-(1 if i==0 else 9)),(X+8,y+6),(X-8,y+6)]),F(W_)); c.drawCircle(X+2,y+2,2.8,F(BK))
        elif f=='worry': c.drawPath(ell(X,y+1,8,9),F(W_)); c.drawCircle(X+2,y+2,3.6,F(BK)); c.drawLine(X-9,y-(11 if i==0 else 19),X+9,y-(19 if i==0 else 11),S(W_,3.4))
        else: c.drawPath(sm([(X-9,y-2),(X+9,y-2),(X+6,y+6),(X-6,y+6)],True,.4),F(W_)); c.drawCircle(X+2,y+1,3,F(BK))
def mouth(c,x,y,f,o):
    if o>.05: c.drawPath(ell(x,y+2,8+3*o,3+9*o),F('#ffffff')); return
    c.drawPath(sm({'happy':[(x-10,y-2),(x,y+6),(x+10,y-2)],'worry':[(x-9,y+5),(x,y-1),(x+9,y+5)],'angry':[(x-10,y+5),(x,y-1),(x+10,y+5)]}.get(f,[(x-8,y+1),(x+8,y+1)])),S('#ffffff',4))
sn_=lambda a:math.sin(math.radians(a)); cs_=lambda a:math.cos(math.radians(a))
def stick(c,x,who,P,f='calm',fl=1,y=FY,s=1,talk=0,bl=0,held=None,a=1,dx=0):
    kid=who!='mom'; col=GOLD if who=='leo' else LN; T,A,E,TR,R=80,58,56,(98 if kid else 104),(41 if kid else 43); w=dict(leg=23,arm=17)
    G=lambda n,d=0:P.get(n,d); leg=[]
    for h,k in ((G('fh',-6),G('fk',0)),(G('nh',6),G('nk',0))): kx,ky=T*sn_(h),T*cs_(h); leg.append(((kx,ky),(kx+T*sn_(h-k),ky+T*cs_(h-k))))
    hip=max(l[1][1] for l in leg)+11; ln=G('lean',2)+1.3*math.sin(NOW[0]*2.6+x*.01); sh_=(TR*sn_(ln),-TR*cs_(ln)); hd=(sh_[0]+(R+8)*sn_(ln+G('hd',0)*.6),sh_[1]-(R+6)*cs_(ln+G('hd',0)*.6))
    def arm(u,v): e=(sh_[0]+A*sn_(u),sh_[1]+14+A*cs_(u)); return [(sh_[0],sh_[1]+14),e,(e[0]+E*sn_(u+v),e[1]+E*cs_(u+v))]
    br=2.5*math.sin(NOW[0]*2.6+x*.01+1); fa,na=arm(G('fa',-8)+br,G('fe',14)),arm(G('na',8)+br,G('ne',14))
    def body(c):
        capl(c,fa,w['arm'],col); ol(c,ell(*fa[2],12,12),col)
        for l in leg: capl(c,[(0,0),l[0],l[1]],w['leg'],col); ol(c,ell(l[1][0]+8,l[1][1]+3,17,9),col)
        for l in leg: c.drawLine(0,0,l[0][0]*.4,l[0][1]*.4,S(BK,w['leg']))
        n=(sn_(ln+90),-cs_(ln+90)); b=sm([(sh_[0]-15*n[0],sh_[1]-15*n[1]),(sh_[0]+15*n[0],sh_[1]+15*n[1]),(19*n[0]+0,19*n[1]+4),(0,14),(-19*n[0],-19*n[1]+4)],True,.35); ol(c,b,col)
        if who=='leo': c.drawPath(sm([(sh_[0]-24,sh_[1]+2),(sh_[0]-10,sh_[1]+16),(sh_[0]+14,sh_[1]+13),(sh_[0]+22,sh_[1]-2)]),S(GOLD,7))
        c.save(); c.translate(*hd); c.rotate(G('hd',0)+ln*.5)
        if who=='mom': ol(c,sm([(12,-R-7),(-34,-R+4),(-R-12,4),(-R-14,52),(-R+6,66),(-10,40)],True,.45),col)
        if who=='leo': ol(c,poly([(-36,-18),(-52,-36),(-30,-36),(-30,-62),(-10,-45),(2,-70),(15,-46),(36,-58),(32,-30),(38,-14)]),col)
        if who=='pal': ol(c,poly([(-41,-10),(-34,-44),(6,-56),(38,-40),(42,-14),(74,-10),(72,-2),(-41,-4)]),col)
        c.drawPath(ell(0,0,R,R),skia.Paint(AntiAlias=True,Shader=radial(-10,-14,R*1.2,'#1f1c30',BK))); c.drawPath(ell(0,0,R,R),S(col,3.2))
        if who=='mom': ol(c,sm([(R-6,-22),(12,-34),(-14,-20),(-28,12),(-R-4,14),(-R+2,-22),(-8,-R-6),(24,-R+2)],True,.42),col,2.6)
        if who=='pal': c.drawLine(-41,-9,72,-6,S(col,6))
        eyes(c,9,0 if who!='pal' else 5,f,bl); mouth(c,12,20 if who!='pal' else 24,f,talk); c.restore(); capl(c,na,w['arm'],col); ol(c,ell(*na[2],12,12),col); held and held(c,na[2])
    c.save(); c.translate(x,y); c.scale(s*fl,s); c.translate(0,-hip)
    if a<1: c.saveLayerAlpha(None,int(255*a))
    gl=S(col,20,.34); gl.setMaskFilter(blur(11)); [c.drawPath(sm(q,k=.25),gl) for q in (fa,na,[(0,0),*leg[0]],[(0,0),*leg[1]])]; c.drawLine(*sh_,0,0,gl); c.drawCircle(*hd,R+3,gl); body(c)
    if a<1: c.restore()
    c.restore()
def mixp(a,b,k): return {n:lerp(a.get(n,0),b.get(n,0),k) for n in set(a)|set(b)}
ST_=dict(nh=6,fh=-7,na=6,ne=12,fa=-10,fe=16,lean=1); CALL=dict(nh=6,fh=-7,na=42,ne=122,fa=-12,fe=22,lean=2); SIT=dict(nh=88,nk=88,fh=80,fk=84,lean=3)
def walk(t,b=ST_,k=1,sp=9): m=math.sin(t*sp); return {**b,'nh':26*m*k,'fh':-26*m*k,'nk':30*k*max(0,-math.cos(t*sp)),'fk':30*k*max(0,math.cos(t*sp)),'lean':5}
def talkm(u,d): return .25+.75*abs(math.sin(u*13)) if 0<u<d else 0
bk=lambda t,s=0:(t+s)%2.7<.12
def phone(c,p): c.save(); c.translate(p[0]+2,p[1]-6); c.rotate(-8); glow(c,0,0,60,.55,'#7fb4ff'); c.drawPath(rr(-9,-20,18,36,4),F('#bfe0ff')); c.restore()
# ---------- bubbles
def bub(c,L,x,y,tip,u,d=99,z=48,fg='#17132b',edge=('#7d6ff0','#4f8bf5'),bg='#f4f1ff'):
    if u<0 or u>d: return
    k=back(u/.24,1.6) if u<.28 else 1-ein((u-d+.14)/.14) if u>d-.14 else 1
    if k<=.03: return
    f=ff(z); w_=max(f.measureText(s) for s in L)+z*1.1; h=len(L)*z*1.12+z*.66; p=rr(x-w_/2,y-h/2,w_,h,min(h/2,28)); dx,dy=tip[0]-x,tip[1]-y; q=math.hypot(dx,dy); nx,ny=-dy/q*17,dx/q*17; bx=x+max(-w_/2+44,min(w_/2-44,dx*.8)); by=y+max(-h/2+24,min(h/2-24,dy*.5)); p=skia.Op(p,poly([(bx+nx,by+ny),tip,(bx-nx,by-ny)]),skia.PathOp.kUnion_PathOp)
    c.save(); c.translate(*tip); c.scale(k,k); c.translate(-tip[0],-tip[1]); g=S(edge[0],16,.5); g.setMaskFilter(blur(10)); c.drawPath(p,g); c.drawPath(p,F(bg)); e=S(edge[0],5); e.setShader(grad(x-w_/2,x+w_/2,*edge,h=True)); c.drawPath(p,e); [c.drawTextBlob(skia.TextBlob(s,f),x-f.measureText(s)/2,y-h/2+z*(1.12*i+1.14),F(fg)) for i,s in enumerate(L)]; c.restore()
RE=('#ff4a5e','#ff7a4a')
# ---------- places
def lamp(c,x,warm,a=1,x0=None,x1=None):
    col='#ffcf8a' if warm else '#b7b2d8'; c.drawPath(poly([(x-26,74),(x+26,74),(x+250,FY+30),(x-250,FY+30)]),skia.Paint(AntiAlias=True,Shader=grad(70,FY+30,(col,(.40 if warm else .22)*a),(col,.05*a)),MaskFilter=blur(5))); c.drawPath(ell(x,FY+26,250,22),F(col,.09*a)); c.drawLine(x,0,x,44,S('#3c3560',4)); c.drawPath(poly([(x-22,40),(x+22,40),(x+40,78),(x-40,78)]),F('#4a4270')); c.drawPath(ell(x,78,26,7),F('#fff6dc',a)); glow(c,x,80,90,.55*a,'#ffe9bd')
def win(c,x,y,w,h,fl=0,t=0):
    c.drawPath(rr(x,y,w,h,3),skia.Paint(AntiAlias=True,Shader=grad(y,y+h,'#2a2468','#1b1848')))
    if fl: q=(math.sin(t*9)+1)/2; c.drawPath(rr(x,y,w,h,3),F(mix('#2f5bff','#ff2f4a',ss(.3,.7,q)),.75*fl)); glow(c,x+w/2,y+h/2,330,.32*fl,mix('#2f5bff','#ff2f4a',ss(.3,.7,q)))
    else: c.drawCircle(x+w*.74,y+h*.22,13,F('#d8d3f2'))
    c.drawLine(x+w/2,y,x+w/2,y+h,S('#3a3478',5)); c.drawLine(x,y+h/2,x+w,y+h/2,S('#3a3478',5)); c.drawPath(rr(x,y,w,h,3),S('#3a3478',6))
def wallf(c,warm): c.drawRect(skia.Rect.MakeWH(PW,PH),skia.Paint(Shader=grad(0,PH,'#0d0a1e','#1b1533' if not warm else '#221836','#120d24'))); c.drawRect(skia.Rect.MakeLTRB(0,FY+12,PW,PH),F('#0b0819')); c.drawLine(0,FY+12,PW,FY+12,S('#3d3563',3))
def table(c,x0,x1): c.drawRect(skia.Rect.MakeLTRB(x0+16,FY-130,x0+30,FY+10),F('#4a3428')); c.drawRect(skia.Rect.MakeLTRB(x1-30,FY-130,x1-16,FY+10),F('#4a3428')); c.drawPath(rr(x0,FY-146,x1-x0,17,4),skia.Paint(AntiAlias=True,Shader=grad(FY-146,FY-129,'#a87a4c','#6e4c30')))
def chair(c,x,fl=1): [c.drawPath(rr(min(a,b),y,abs(b-a),h,3),F('#372c5c')) for a,b,y,h in ((x-fl*42,x-fl*30,FY-230,240),(x-fl*42,x+fl*34,FY-94,13),(x+fl*22,x+fl*34,FY-90,100))]
def mug(c,x,t): c.drawPath(rr(x,FY-184,32,38,4),F('#ded7f5')); c.drawPath(ell(x+35,FY-166,9,11),S('#ded7f5',5)); [c.drawPath(sm([(x+10+12*i+5*math.sin(t*2.4+j+i),FY-192-j*13) for j in range(4)]),S('#ffffff',4,.22)) for i in (0,1)]
def clock(c,x,y,h,m): c.drawCircle(x,y,40,F('#15112b')); c.drawCircle(x,y,40,S('#5a4f92',5)); [c.drawLine(x,y,x+L*sn_(a),y-L*cs_(a),S('#ded7f5',w_)) for a,L,w_ in ((h*30+m*.5,18,6),(m*6,28,4))]
def _street(c):
    c.drawRect(skia.Rect.MakeWH(PW,PH),skia.Paint(Shader=grad(0,PH,'#0b0a24','#1f1a4a','#2a2358'))); r=random.Random(6); [c.drawCircle(r.uniform(0,PW),r.uniform(0,260),r.uniform(1.2,3),F('#e4deff',.7)) for _ in range(40)]; c.drawCircle(905,92,30,F('#d8d3f2'))
    for x,w_,h in ((-40,220,230),(200,170,160),(390,230,210),(640,190,150),(850,200,220)):
        y=FY-h; c.drawPath(poly([(x,FY+12),(x,y),(x+w_/2,y-58),(x+w_,y),(x+w_,FY+12)]),F('#100d26')); [c.drawPath(rr(x+w_*(.2+.36*i),y+34+q*66,30,38,3),F('#ffc85a',.75 if (i+q+int(x))%3==0 else .10)) for i in (0,1) for q in (0,1)]
    c.drawRect(skia.Rect.MakeLTRB(0,FY+12,PW,PH),F('#0b0819')); c.drawLine(0,FY+12,PW,FY+12,S('#4a4180',3))
STR=surf(PW,PH,_street)
def car(c,x,fl,drv,f,t,v=0,talk=0,gold=0,two=0):
    col=LN; b=2.2*abs(math.sin(t*22))*v; c.save(); c.translate(x,FY+10); c.scale(1.12,1.12)
    hx=fl*225; c.drawPath(poly([(hx,-86),(hx+fl*330,-150),(hx+fl*330,16),(hx,-66)]),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear(points=[skia.Point(hx,0),skia.Point(hx+fl*330,0)],colors=[C('#fff0b8',.5),C('#fff0b8',0)]),MaskFilter=blur(6)))
    c.scale(fl,1); c.translate(0,-b); p=sm([(-232,-48),(-230,-118),(-160,-134),(-104,-232),(70,-234),(142,-136),(214,-116),(234,-84),(232,-48)],True,.18); g=S(col,18,.35); g.setMaskFilter(blur(11)); c.drawPath(p,g); ol(c,p,col,3.6)
    for i,w_ in enumerate((poly([(-136,-138),(-88,-214),(-14,-214),(-14,-138)]),poly([(2,-138),(2,-214),(62,-214),(118,-138)]))):
        c.drawPath(w_,F('#2a2468')); c.save(); c.clipPath(w_,skia.ClipOp.kIntersect,True)
        if i==1 or two: c.translate(44 if i else -58,-54); stick(c,0,drv if i else 'leo',dict(na=60,ne=20),f if i else ('worry' if f!='happy' else 'happy'),y=0,s=.80,talk=talk if i else 0) if 0 else (c.scale(.78,.78),c.translate(0,-0),stick(c,0,drv if i else 'leo',dict(nh=88,nk=88,fh=88,fk=88,na=70,ne=10,fa=66,fe=10),f if i else ('worry' if drv=='pal' else 'happy'),y=17,s=.78,talk=talk if i else 0))
        c.restore(); c.drawPath(w_,S(col,3))
    c.drawLine(-6,-134,-6,-56,S(col,2.4)); c.drawLine(18,-112,44,-112,S(col,4)); c.drawPath(ell(222,-94,11,14),F('#fff0b8')); c.drawPath(rr(-236,-112,12,26,3),F('#ff4a5e'))
    c.translate(0,b)
    for q in (-136,140): ol(c,ell(q,-36,41,41),col,3.4); ol(c,ell(q,-36,17,17),col,2.6); an=x/46*fl; [c.drawLine(q+17*math.cos(an+k*2.09),-36+17*math.sin(an+k*2.09),q+30*math.cos(an+k*2.09),-36+30*math.sin(an+k*2.09),S(col,2.6)) for k in range(3)]
    c.restore()
def heart(c,x,y,s,a):
    p=skia.Path(); p.moveTo(0,24); p.cubicTo(-46,-8,-26,-40,0,-14); p.cubicTo(26,-40,46,-8,0,24); c.save(); c.translate(x,y); c.scale(max(.01,s),max(.01,s)); g=F('#ff8fb0',.6*a); g.setMaskFilter(blur(10)); c.drawPath(p,g); c.drawPath(p,F('#ffb3c9',a)); c.restore()
def hearts(c,x,y,u,n=4):
    for i in range(n):
        v=(u-.35*i)
        if 0<v<1.9: heart(c,x+(-28,26,0,-12)[i]+9*math.sin(v*4+i),y-90*eout(v/1.9),back(min(1,v/.3))*(.7,.55,.85,.5)[i],min(1,(1.9-v)*2.5))
# ---------- scenes
def street(c): c.drawImage(STR,0,0); 
def intro(c,t): street(c); car(c,655,-1,'pal','happy',t,.25,talkm(t,1.5)); stick(c,235,'leo',mixp(ST_,dict(nh=6,fh=-7,na=30,ne=70,fa=-10,fe=16,lean=-3,hd=-4),ss(1.2,1.7,t)),'calm' if t<.5 else 'worry',bl=bk(t),held=phone if t>1.5 else None)
def intro_b(c,t): bub(c,('I only had 2 beers.','Get in!'),560,112,(610,262),t+.3,z=52)
def call(c,t,A):
    u=t-S1; wallf(c,not A); c.save(); c.clipRect(skia.Rect.MakeWH(520,PH)); win(c,40,150,120,180); lamp(c,250,not A); c.restore()
    c.save(); c.clipPath(poly([(545,0),(PW,0),(PW,PH),(485,PH)]),skia.ClipOp.kIntersect,True); c.save(); c.translate(120,0); street(c); c.restore(); stick(c,790,'leo',CALL,('worry' if A or u<2.6 else 'happy'),fl=-1,talk=talkm(u-.35,1.1),bl=bk(t),held=phone); c.restore(); g=S('#8f82ff',14,.5); g.setMaskFilter(blur(9)); c.drawLine(545,0,485,PH,g); c.drawLine(545,0,485,PH,S(LN,4))
    up=ss(1.0,1.25,u); r0=1.7 if A else 2.2
    if A: sk=4*math.sin(t*55)*(1 if r0<u<r0+.6 else 0); stick(c,250+sk,'mom',mixp(CALL,dict(CALL,fa=-60,fe=112,lean=9,hd=5),ss(r0-.1,r0+.15,u)),'angry' if u>r0-.1 else 'calm',talk=talkm(u-r0,1.7),bl=bk(t,.6),held=phone)
    else: k=ss(r0,r0+.4,u); stick(c,250,'mom',mixp(CALL,dict(CALL,fa=58,fe=36,lean=5),k),'worry' if .8<u<r0+.5 else 'calm' if u<1 else 'happy',talk=talkm(u-r0,1.4),bl=bk(t,.6),held=phone)
    bub(c,('Mom… can you','come get me?'),770,92,(772,186),u-.3,1.75 if A else 1.95,z=44)
    if A: bub(c,('Do you know what','TIME it is?!'),500,92,(292,190),u-r0-.35+.35,z=48,fg='#e0243c',edge=RE)
    else: bub(c,('Stay there.','I’m coming.'),470,92,(292,190),u-r0,z=50)
def st2(c,t,A):
    u=t-S2; street(c)
    if A:
        q=ss(1.0,1.9,u); inn=u>1.95; dr=ein(max(0,u-2.35)/1.5)*1300; car(c,655-dr,-1,'pal','happy',t,1 if u>2.3 else .25,two=inn)
        if not inn: stick(c,lerp(235,560,q),'leo',walk(t) if 1.0<u<1.9 else dict(ST_,hd=14,lean=5),'worry',bl=bk(t),a=1-ss(1.7,1.95,u),talk=talkm(u-.25,.6))
        bub(c,('…Never mind.',),330,130,(262,196),u-.2,1.3,z=50)
    else:
        e=eout((u-.25)/.95); car(c,lerp(-420,330,e),1,'mom','happy',t,1-e+.2,talkm(u-1.35,1.0),two=u>3.0); q=ss(2.3,3.0,u)
        if u<3.0: stick(c,lerp(790,560,q),'leo',walk(t) if 2.3<u else mixp(ST_,dict(ST_,na=64,ne=60),ss(.7,1,u)*(1-ss(1.6,1.9,u))),'happy' if u>.8 else 'worry',fl=-1,bl=0,a=1-ss(2.8,3.0,u))
        bub(c,('Hop in, kiddo.',),470,118,(392,268),u-1.3,z=50)
def home(c,t,A):
    u=t-S3; wallf(c,not A); fl=ss(1.9,2.3,u) if A else 0; win(c,55,130,150,200,fl,t); clock(c,860,190,2,0); lamp(c,500,not A,1-.35*fl)
    if A:
        chair(c,325); chair(c,690,-1); stick(c,325,'mom',dict(SIT,na=36,ne=74,fa=32,fe=70,hd=8 if u<2 else -14),'worry',bl=bk(t),held=phone,fl=1 if u<2 else -1); table(c,390,640)
        bub(c,('Where are you??',),560,150,(400,262),u-.45,z=48)
    else:
        chair(c,325); chair(c,690,-1); lf=ss(1.0,1.5,u); stick(c,690,'leo',dict(SIT,na=40,ne=62,fa=36,fe=60),'happy',fl=-1,talk=0); stick(c,325,'mom',dict(SIT,na=lerp(40,66,lf),ne=lerp(62,24,lf),fa=36,fe=60,lean=lerp(3,9,lf)),'happy',talk=talkm(u-.75,1.5)); table(c,390,640); mug(c,440,t); mug(c,555,t+1)
        bub(c,('Thank you','for calling me.'),555,118,(398,232),u-.7,z=50); hearts(c,512,345,u-1.5)
SC=[(S1,call,'1:04 AM'),(S2,st2,'1:20 AM'),(S3,home,'2:00 AM')]
# ---------- page
def _pg(c): c.drawPaint(skia.Paint(Shader=grad(0,H,'#06050f','#0d0a20','#06050f'))); c.drawCircle(540,960,760,skia.Paint(Shader=radial(540,960,760,('#3a2f7a',.35),('#3a2f7a',0))))
PAGE=surf(W,H,_pg)
def ttl(c,s,col,a=1,k=1):
    f=ff(66); f=ff(66*min(1,940/f.measureText(s))); w_=f.measureText(s); b=skia.TextBlob(s,f); c.save(); c.translate(540,220); c.scale(k,k); c.drawTextBlob(b,-w_/2,20,FB(col,.45*a,16)); c.drawTextBlob(b,-w_/2,20,F(col,a)); c.restore()
def title(c,t):
    o=1-ss(TT2-.2,TT2,t); o>0 and ttl(c,'ONE CALL. TWO MOMS.','#f2efff',o)
    if t>TT2: ttl(c,'BE THE ONE THEY CALL.',GOLD,1,back((t-TT2)/.35,1.8))
def box(c,x,y,w,h,z,fn,tag=None,warm=0):
    c.save(); c.translate(x,y); p=rr(0,0,w,h,26); c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True); c.scale(z,z); c.translate(-(500-w/2/z) if z>1 else 0,-(PH-h/z)); fn(c); c.restore()
    c.drawPath(p,S(GOLD if warm else '#5a4f92',3,.7))
    if tag: text(c,tag,32,58,36,GOLD if warm else '#d9d3f7','montserrat',al='l')
    c.restore()
def pill(c,s,u):
    k=back(u/.3) if u<.35 else 1
    if k>.02: c.save(); c.translate(540,Y2-20); c.scale(k,k); p=rr(-122,-34,244,68,34); c.drawPath(p,F('#120e28')); e=S('#7d6ff0',5); e.setShader(grad(-122,122,'#8f6ff0','#4f8bf5',h=True)); c.drawPath(p,e); text(c,s,0,14,40,'#ffffff','montserrat'); c.restore()
def frame(c,t):
    NOW[0]=t
    c.drawImage(PAGE,0,0)
    if t<S1: z=1.3+.03*t/S1; box(c,40,430,PW,840,z,lambda c:(intro(c,t))); c.save(); c.translate(40,430); intro_b(c,t); c.restore()
    else:
        n=max(i for i,s in enumerate(SC) if s[0]<=t); t0,fn,lab=SC[n]; u=t-t0; e=eout(u/.38)
        if n==0: ya,yb,h=lerp(430,Y1,e),lerp(430,Y2,e),lerp(840,PH,e); box(c,40,ya,PW,h,h/PH if h>PH else 1,lambda c:fn(c,t,1),'MOM A' if e>.9 else None); box(c,40,yb,PW,h,h/PH if h>PH else 1,lambda c:fn(c,t,0),'MOM B' if e>.9 else None,1)
        else:
            for y,A in ((Y1,1),(Y2,0)):
                nm='MOM A' if A else 'MOM B'
                if u<.38: box(c,40,y,PW,PH,1,lambda c:SC[n-1][1](c,t0-.01,A),nm,not A); c.saveLayerAlpha(None,int(255*ss(0,.34,u))); box(c,40,y,PW,PH,1,lambda c:fn(c,t,A),nm,not A); c.restore()
                else: box(c,40,y,PW,PH,1,lambda c:fn(c,t,A),nm,not A)
        pill(c,lab,u-.12 if n==0 else u-.02)
    title(c,t)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='st':
        from PIL import Image; ts=[float(x) for x in sys.argv[3:]]; o=Image.new('RGB',(432*len(ts),768))
        for k,t in enumerate(ts): q=skia.Surface(W,H); frame(q.getCanvas(),t); o.paste(Image.fromarray(q.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).convert('RGB').resize((432,768),Image.LANCZOS),(432*k,0))
        o.save(sys.argv[2])
    else:
        a_,b_,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgba -s {W}x{H} -r 30 -i - -c:v libx264 -preset fast -crf 19 -maxrate 10M -bufsize 16M -pix_fmt yuv420p -profile:v high -threads 1 {out}'.split(),stdin=subprocess.PIPE); q=skia.Surface(W,H); c=q.getCanvas()
        for f in range(a_,b_): c.save(); c.clear(0xFF000000); frame(c,f/30); c.restore(); p.stdin.write(q.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
        p.stdin.close(); sys.exit(p.wait())
