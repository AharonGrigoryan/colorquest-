from cine import *
# m: 0 warm evening, 1 cold and dark
PL_=[dict(sky=('#33406b','#b5656a','#f3a560','#ffdf9a'),fog='#ffc27a',g1='#8a7a35',g2='#5c5a2a',path='#c79a6b',pd='#8e6844',lv=('#7a3f1c','#c9692a','#f0a23c','#ffd070'),tr='#3b2418',far='#8a4a3c',sh='#2a1420'),
     dict(sky=('#03080c','#0a1a22','#17323c','#2f5661'),fog='#6fa3ae',g1='#1d3a3c',g2='#0f2429',path='#35535c',pd='#1f3840',lv=('#0a1a20','#142d35','#1f424c','#356470'),tr='#071318',far='#12272f',sh='#010406')]
def _tree(P,seed):
    def fn(c):
        r=random.Random(seed); c.drawPath(sm([(-26,4),(-16,-120),(-20,-300),(20,-300),(16,-120),(30,4)],True,.4),F(P['tr'])); [c.drawPath(sm([(0,-210),(g*50,-300),(g*110,-390)]),S(P['tr'],16)) for g in (-1,1)]
        B=[(r.uniform(-175,175),-430+r.uniform(-150,150),r.uniform(70,125)) for _ in range(20)]; B=[b for b in B if (b[0]/200)**2+((b[1]+430)/200)**2<1.05]
        for j,(dx,dy,q,al) in enumerate(((0,18,1,1),(4,-6,.88,1),(14,-26,.58,.75),(24,-40,.28,.55))):
            for x,y,R in B:
                for _ in range(5): c.drawCircle(x+dx+r.uniform(-.45,.45)*R,y+dy+r.uniform(-.45,.45)*R,R*q*r.uniform(.42,.62),F(P['lv'][j],al))
            if j: 
                for x,y,R in B:
                    for _ in range(26): X=x+dx+r.uniform(-.78,.78)*R; Y=y+dy+r.uniform(-.78,.70)*R; a_=r.uniform(3.5,7.5); c.drawPath(ell(X,Y,a_*1.35,a_*.75),F(P['lv'][min(3,j+(r.random()<.25))],al*.9))
    return fn
def _lamp(P,on):
    def fn(c): c.drawRect(skia.Rect.MakeLTRB(-5,-330,5,0),F(P['tr'])); c.drawPath(rr(-11,-26,22,28,4),F(P['tr'])); c.drawPath(poly([(-20,-376),(20,-376),(13,-326),(-13,-326)]),F('#fff0c0' if on else '#ffe0a0')); c.drawPath(poly([(-26,-374),(26,-374),(0,-398)]),F(P['tr']))
    return fn
def _bench(P):
    def fn(c):
        w='#8a5530' if P is PL_[0] else '#24424c'
        for x in (-78,78): c.drawRect(skia.Rect.MakeLTRB(x-5,-88,x+5,0),F(P['tr']))
        for y in (-88,-70,-46): c.drawPath(rr(-96,y,192,13 if y<-50 else 11,3),F(w)); c.drawRect(skia.Rect.MakeLTRB(-96,y,96,y+3),F(mix(w,'#ffffff',.3)))
    return fn
def _swing(P):
    def fn(c):
        q=S(P['tr'],11); a='#c2543c' if P is PL_[0] else '#1c3742'
        [c.drawLine(*p,S(a,12)) for p in ((-210,0,-160,-270),(-110,0,-160,-270),(210,0,160,-270),(110,0,160,-270),(-165,-270,165,-270))]
        for x in (-70,60): [c.drawLine(x+g*20,-268,x+g*20,-62,S(P['tr'],3)) for g in (-1,1)]; c.drawPath(rr(x-27,-66,54,8,3),F(P['tr']))
        pass
    return fn
def _tex(P,kind):
    def fn(c):
        r=random.Random(7+kind)
        if kind==0:
            c.clear(C(P['g2']))
            for _ in range(2600): x,y=r.uniform(0,1000),r.uniform(0,500); c.drawLine(x,y,x+r.uniform(-5,5),y-r.uniform(5,17),S(mix(mix(P['g2'],P['g1'],r.random()*1.3 if r.random()<.8 else 1),P['lv'][2],.12*r.random()),r.uniform(1.5,3.4)))
            for _ in range(130): c.drawPath(ell(r.uniform(0,1000),r.uniform(0,500),r.uniform(5,9),r.uniform(3,5)),F(P['lv'][r.randint(1,3)],.85))
        else:
            c.clear(C(P['pd']))
            for j in range(20):
                for i in range(17): o=31*(j%2); c.drawPath(rr(i*62.5+1.5-o,j*25+1.2,59.5,22.6,3),F(mix(P['path'],P['pd'],r.uniform(.05,.5))))
            for _ in range(46): c.drawPath(ell(r.uniform(0,1000),r.uniform(0,500),r.uniform(7,12),r.uniform(4,7)),F(P['lv'][r.randint(1,3)],.8))
    return fn
TR=[[Spr(620,780,310,740,_tree(P,s),1.1) for s in (3,8,14)] for P in PL_]; LM=[Spr(80,420,40,405,_lamp(P,i),1.6) for i,P in enumerate(PL_)]; BN=[Spr(220,110,110,100,_bench(P),1.6) for P in PL_]; SW=[Spr(880,340,230,325,_swing(P),1.0) for P in PL_]
TX=[[surf(1000,500,_tex(P,k)) for k in (0,1)] for P in PL_]
OBJ=[]; _r=random.Random(21)
for _i in range(40):
    _z=2.2+_i*2.4
    for _g in (-1,1): OBJ.append((_z+_r.uniform(-.7,.7),_g*_r.uniform(3.7,4.7),'t',_r.randrange(3),_r.uniform(.88,1.15))); _i%2==0 and OBJ.append((_z+1.1,_g*_r.uniform(6.8,10),'t',_r.randrange(3),_r.uniform(1,1.25)))
    if _i%4==1: OBJ.append((_z+.4,-2.25,'l',0,1)); OBJ.append((_z+5,2.25,'l',0,1))
    if _i%5==2: OBJ.append((_z+.2,2.65,'b',0,1))
OBJ.sort(key=lambda o:-o[0])
def ground(c,K,n,md,hw=1.55,cold=0):
    P=PL_[md]; vx,vy=K.p(K.x,K.y,K.z+400); far=K.z+38; NEAR=K.z+.30; Y=K.p(0,0,far)[1]; c.drawRect(skia.Rect.MakeLTRB(-20,vy-2,1100,1940),F(P['g1'])); i0=int(NEAR//5)
    for i in range(i0+7,i0-1,-1):
        z0,z1=i*5,(i+1)*5
        if z1<=NEAR: continue
        zz=max(z0,NEAR); u=(zz-z0)/5
        for x0 in range(-4,4):
            if abs(x0*5+2.5-K.x)>(z1-K.z)*.9+5: continue
            quad(c,TX[md][0],(0,500*u,1000,500),[K.p(x0*5,0,zz),K.p(x0*5+5.02,0,zz),K.p(x0*5+5.02,0,z1+.02),K.p(x0*5,0,z1+.02)])
        quad(c,TX[md][1],(0,500*u,1000,500),[K.p(-hw,0,zz),K.p(hw,0,zz),K.p(hw,0,z1+.02),K.p(-hw,0,z1+.02)])
        [c.drawPath(poly([K.p(g*hw,0,zz),K.p(g*(hw+.09),0,zz),K.p(g*(hw+.09),0,z1),K.p(g*hw,0,z1)]),F(mix(P['path'],P['tr'],.45))) for g in (-1,1)]
    c.drawRect(skia.Rect.MakeLTRB(-20,vy-2,1100,1940),skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[skia.Point(0,vy),skia.Point(0,1920)],colors=[C(P['fog'],.80 if not md else .55),C(P['fog'],.16),C(P['sh'],.10),C(P['sh'],.66)],positions=[0,.16,.45,1])))
def park_(c,K,t,md,sun=(.0,0),objs=1,skip=()):
    P=PL_[md]; vx,vy=K.p(K.x,K.y,K.z+400); c.drawPaint(skia.Paint(Shader=grad(vy-1000,vy+20,*P['sky']))); sx=vx+sun[0]*K.f*.3
    if md==0: glow(c,sx,vy-90,900,.55,'#ffb45a'); glow(c,sx,vy-90,330,.75,'#fff0c0'); c.drawCircle(sx,vy-90,56,FB('#fffbe8',.95,10))
    else: glow(c,sx,vy-60,760,.34,'#8fc6d0')
    r=random.Random(5); px=-K.x*14
    for j,(h,al) in enumerate(((96,.45),(58,.75))): c.drawPath(sm([(-60,vy+10)]+[(x+px*(j+1)%60-30,vy-h*r.uniform(.55,1.25)) for x in range(-60,1200,70)]+[(1200,vy+10)],True,.5),FB(mix(P['far'],P['fog'],.45-.3*j),al,5))
    ground(c,K,0,md); 
    x,y=K.p(-6.2,0,K.z*0+21); s=K.sc(21); 21-K.z>3 and 'swing' not in skip and SW[md].draw(c,x,y,s)
    NEAR=K.z+.9; 
    for z,X,k,v,q in OBJ:
        d=z-K.z
        if d<.9 or d>36 or k in skip: continue
        x,y=K.p(X,0,z); s=K.sc(z)*q
        if x<-420*s or x>1080+420*s: continue
        if md==0 or 1: # shadow comes toward the viewer, away from the light
            L=(4.2 if k=='t' else 2.2)*q; z2=max(K.z+.35,z-L); x2,y2=K.p(X+(X-K.x)*.10*L,0,z2); w1=(26 if k=='t' else 7 if k=='l' else 90)*s; w2=(120 if k=='t' else 8 if k=='l' else 95)*K.sc(z2)*q; c.drawPath(poly([(x-w1,y),(x+w1,y),(x2+w2,y2),(x2-w2,y2)]),FB(P['sh'],.42 if md==0 else .5,max(1,7*s)))
        fog=min(.80,max(0,(d-4)/24)); cf=skia.ColorFilters.Blend(C(P['fog'],fog),ATOP); a=cl((d-.9)/.5); {'t':TR[md][v],'l':LM[md],'b':BN[md]}[k].draw(c,x,y,s*(1 if (v+int(z))%2 else -1) if k=='t' else s,s,a=a,cf=cf)
        if k=='l': md and glow(c,x,y-350*s,210*s,.55*(1-fog*.6),'#ffd890')
    glow(c,sx,vy-40,780,.34 if md==0 else .20,'#ffb868' if md==0 else '#7fb4c0')
    if md==0:
        c.save(); c.translate(sx,vy-90)
        for i in range(9): an=20+i*17.5+3*math.sin(t*.25+i); c.drawPath(poly([(0,0),(1700*cs(an-2.2-(i%3)),1700*sn(an-2.2-(i%3))),(1700*cs(an+2.2),1700*sn(an+2.2))]),skia.Paint(AntiAlias=True,Shader=radial(0,0,1500,('#ffdf9a',.17),('#ffdf9a',0)),BlendMode=PLUS,MaskFilter=blur(10)))
        c.restore()
def park(c,K,t,m=0,**k):
    if m<.999: park_(c,K,t,0,**k)
    if m>.001:
        if m<.999: c.saveLayer(None,skia.Paint(Alphaf=m))
        park_(c,K,t,1,**k)
        if m<.999: c.restore()
LF=[(random.Random(i).uniform(0,1),random.Random(i+50).uniform(0,1),random.Random(i+90).uniform(.6,1.5),random.Random(i+9).uniform(0,6)) for i in range(26)]
def leaves(c,t,m=0,n=14,a=1):
    for i,(x,y,s,o) in enumerate(LF[:n]): X=(x*1300-60*t*s+60*math.sin(t*1.3+o))%1300-110; Y=(y*2100+150*t*s)%2100-90; c.save(); c.translate(X,Y); c.rotate(t*90*s+o*60); c.scale(1,.35+.65*abs(math.sin(t*2.4+o))); c.drawPath(sm([(-15*s,0),(0,-8*s),(17*s,0),(0,8*s)],True),FB(mix(('#ffc25a','#e8803a','#ffd98a')[i%3],'#5f93a0',m),.85*a,1+1.6*(s-.6))); c.restore()
MAN=dict(H=181,r=13.4,skin='#e6b08b',hair='#6a4630',hs='short',top='#4f9bd6',leg='#6a5340',shoe='#5a3a26',coat=9,glass=1,sole='#2a1c12',wd=1.02)
import cine; cine.EX.update(smile=(6,7,1.02,17,0),grin=(6,8,1.02,17,.62),sad=(3,10,.92,-10,0),sadt=(3,11,.95,-4,.5),plead=(6,11,1.02,5,0),brave=(-3,-6,.96,6,0),shout=(-6,-9,1.05,2,1),wonder=(10,4,1.16,6,0))
def leash(c,h,L,sw,w=8,col='#e2483c',s=1,collar=1,sag=0):
    e=(h[0]+L*sn(sw),h[1]+L*cs(sw)); mid=((h[0]+e[0])/2+sag,(h[1]+e[1])/2); p=sm([h,mid,e],False,.9); c.drawPath(p,FB('#000000',.25,6) if 0 else S('#000000',w+5,.18)); c.drawPath(p,S(col,w)); c.drawPath(p,S('#ffffff',w*.25,.35)); c.drawPath(ell(h[0],h[1]+14*s,16*s,20*s),S(col,w*.9))
    if collar: c.save(); c.translate(*e); c.rotate(-sw*.6); c.drawCircle(0,6*s,8*s,S('#e9e2cf',4.5*s)); c.drawPath(ell(0,48*s,46*s,34*s),S(mix(col,'#000000',.35),15*s)); c.drawPath(sm([(-46*s,46*s),(-30*s,72*s),(0,82*s),(30*s,72*s),(46*s,46*s)]),S(col,17*s)); c.drawPath(sm([(-40*s,58*s),(-22*s,72*s),(4*s,78*s)]),S('#ffffff',4*s,.4)); c.drawCircle(0,104*s,17*s,F('#ffcf4a')); c.drawCircle(0,104*s,17*s,S('#b07a1c',3*s)); c.restore()
if __name__=='__main__':
    from PIL import Image; import time
    def im(q): return Image.fromarray(q.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).convert('RGB').resize((432,768),Image.LANCZOS)
    o=Image.new('RGB',(432*4,768)); t0=time.time()
    for k,m in enumerate((0,1,.5,0)):
        q=skia.Surface(W,H); c=q.getCanvas(); K=Cam(0,1.15,1.0,1000,800) if k<3 else Cam(.3,.8,3,1000,900); park(c,K,1,m); at(c,K,-.55,K.z+3.6,MAN,v='s',wk=0,k=.97*(k==1),ex='sad',fog=0,warm=.4*(k!=1),P=dict(nh=88,nk=88,fh=2,fk=92,ff=176,na=48,ne=30)); h=HP['n']; leash(c,h,150,6,s=.8); at(c,K,.45,K.z+3.6,MIA,v='s',fl=-1,wk=0,fog=0,ex='wonder',warm=.4*(k!=1)); leaves(c,1,m); post(c,1); o.paste(im(q),(432*k,0))
    print('s/frame',(time.time()-t0)/4); o.save('pup/p0.png')
