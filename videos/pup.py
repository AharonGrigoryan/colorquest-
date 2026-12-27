import os
from park import *
import sys,subprocess,soundfile as sf
Y_,G_,R_,V_='#f7b93c','#5fe3a1','#ff7a66','#c9a8ff'
KEY.update({(0,'puppy'):Y_,(1,'daughter'):V_,(1,'go'):Y_,(2,'scary'):R_,(2,'sad'):Y_,(3,'little'):Y_,(4,'loves'):V_,(4,'dogs'):V_,(5,'trick'):R_,(6,'fear'):R_,(6,'kindness'):V_,(7,'one'):G_,(7,'rule'):G_,(8,'grownups'):G_,(8,'not'):R_,(8,'kids'):R_,(9,'back'):Y_,(9,'no'):R_,(10,'mom'):G_,(11,'ask'):Y_,(11,'daughter'):Y_})
cine.norm=norm
exec(open('pup_t.py').read())
KEYS=['ask']+list(T); ST0=[0]+list(T.values()); EDGE=ST0+[DUR]
for _i,(_a,_b,_w,_l) in enumerate(cine.CH): _q=[x for x in ST0 if x>_a+.2 and x>=_w[-1][2]-.18 and x<_b]; cine.CH[_i]=(_a,_q[0] if _q else _b,_w,_l)
def bgspr(fn,b,k=.5): return Spr(W+240,H+200,120,100,fn,k,b)
BGS=[bgspr(lambda c,m=m:park_(c,Cam(0,1.15,1.0,1000,800),1.0,m),13) for m in (0,1)]
def bg(c,m,x=0,y=0,z=1.12): c.save(); c.translate(540+x,960+y); c.scale(z,z); c.translate(-540,-960); m<.999 and BGS[0].draw(c); m>.001 and BGS[1].draw(c,a=m); c.restore()
_v,_sr=sf.read(EP+'/voice.wav') if os.path.exists(EP+'/voice.wav') else (np.zeros(48000),48000); _h=_sr//30; ENV=np.array([np.sqrt((_v[i:i+_h]**2).mean()) if i<len(_v) else 0 for i in range(0,int(DUR*_sr)+_sr,_h)]); ENV=np.clip(ENV/.13,0,1); talk_=lambda t:float(ENV[min(int(t*30),len(ENV)-1)])
def pop1(u,t0,d=.24): return max(0,back((u-t0)/d,2.2)) if u>t0 else 0
def heart_(s): return sm([(0,.95*s),(-.62*s,.38*s),(-1.0*s,-.18*s),(-.86*s,-.72*s),(-.42*s,-.86*s),(0,-.42*s),(.42*s,-.86*s),(.86*s,-.72*s),(1.0*s,-.18*s),(.62*s,.38*s)],True,.42)
def heartg(c,x,y,s,a=1,col='#ff8fc0',g=1): glow(c,x,y,s*4.2,.55*a*g,'#ff9ad0'); c.save(); c.translate(x,y); c.drawPath(heart_(s),FB(col,.8*a,s*.35)); c.drawPath(heart_(s*.92),F(col,a)); c.drawPath(ell(-.42*s,-.42*s,.18*s,.13*s),F('#ffffff',.8*a)); c.restore()
def paw(c,x,y,s,col,a=1,rot=0): c.save(); c.translate(x,y); c.rotate(rot); c.drawPath(sm([(0,-.12*s),(.46*s,.28*s),(.34*s,.62*s),(0,.52*s),(-.34*s,.62*s),(-.46*s,.28*s)],True),F(col,a)); [(c.save(),c.translate(px*s,py*s),c.rotate(rr_),c.drawPath(ell(0,0,.17*s,.24*s),F(col,a)),c.restore()) for px,py,rr_ in ((-.58,-.10,-28),(-.22,-.46,-8),(.22,-.46,8),(.58,-.10,28))]; c.restore()
hm=lambda sp,s,y: y+(sp['H']-sp['r']*1.06)*s   # feet line for a wanted head centre
def ask(c,t,u,d):
    z=1.06+.06*u/d; bg(c,0,-12*u,0,1.14+.03*u); leaves(c,t,0,10); c.save(); c.translate(560,760); c.scale(z,z); c.translate(-560,-760); s=8.9; hy=690
    fig(c,575,hm(MAN,s,hy),s,MAN,v='f',wk=0,ex='plead',lx=-.75,ly=.45,mo=max(.25*(t<.1),.05+.62*talk_(t)),sh=0,rim=1,warm=.35,bl=.92<t<1.0,P=dict(hd=-6+2*math.sin(t*3),ra=17,re=140+4*math.sin(t*4),la=26,le=34+8*math.sin(t*4.4))); h=HP[1]; leash(c,(h[0]+6,h[1]),215,9*math.sin(t*3.1+.4),13,s=1.15)
    c.restore(); s=14.6; fig(c,205,hm(MIA,s,1205-6*u),s,MIA,v='b',wk=0,sh=0,rim=.2,warm=.30,P=dict(hd=7+1.5*math.sin(t*2),la=5,ra=5))
def go(c,t,u,d):
    k=w(1,'go')-LS[1]; bg(c,0,26-14*u,10,1.2); x,y,s=925,985,2.6; fig(c,x,y,s,MOM,v='s',fl=-1,wk=0,sh=0,warm=.5,fog=.12,fogc='#ffc27a',P=dict(na=30,ne=80,hd=16)); c.drawPath(ell(x-20,y-250,130,220),FB('#ffc27a',.16,30)); leaves(c,t,0,9)
    lx=-.95 if u<.45 else (.15 if u<k else 0); s=16.2*(1+.05*u); fig(c,425,hm(MIA,s,800),s,MIA,v='f',wk=0,ex='wonder' if u<k else 'think',lx=lx+.03*math.sin(t*8),ly=-.35 if u<.45 else 0,bl=.40<u<.48 or k-.10<u<k-.02,sh=0,rim=.9,warm=.30,P=dict(hd=lx*3+2.5*math.sin(t*1.7)))
def pair(c,t,K,z,m,k,man={},mia={},gap=.62,ex='wonder',exm='sad',mo=None,lsh=1,sw=0,L=62,dx=0):
    P=dict(nh=88,nk=88,fh=2,fk=92,ff=176,na=58,ne=26,fa=18,fe=30,lean=3,rw=2.6); P.update(man); s=K.sc(z)/3.6; at(c,K,-gap+dx,z,MAN,v='s',wk=0,k=k,ex=exm,mo=mo,fog=0,warm=.35*(1-m),rim=1+.6*m,P=P); h=HP['n']; lsh and leash(c,h,L*s,sw,7*s,s=.62*s); Q=dict(na=10,ne=20,fa=-4,fe=12); Q.update(mia); mx=Q.pop('mx',0); at(c,K,gap*.98+mx+dx,z,MIA,v='s',fl=-1,wk=Q.pop('wk',0),ph=Q.pop('ph',1.2),fog=0,ex=ex,warm=.35*(1-m),rim=1,P=Q); return h
def two(c,t,u,d):
    z=6.0; K=Cam(.04,.98,z-3.0+.24*u,1250,850); park(c,K,t,0); leaves(c,t,0,14); pair(c,t,K,z,0,0,man=dict(hd=6+2*math.sin(t*2.2)),mia=dict(hd=-5),exm='smile' if u<.5 else 'plead',sw=5*math.sin(t*2.6),gap=.60)
def sad(c,t,u,d):
    bg(c,0,-20,20,1.22); leaves(c,t,0,6); s=17.4*(1+.045*u); g=ss(.15,.45,u); fig(c,555,hm(MAN,s,830),s,MAN,v='f',wk=0,ex='sad',lx=-.5*(1-g),ly=.75-.6*g,bl=.10<u<.18,sh=0,rim=1,warm=.35,P=dict(hd=-5+3*g)); r=17.4*(1+.045*u)*.134
    q=lin(.30,1.0,u); x=555-30*r+2*r; y=830+(26+34*q)*r; q>0 and (c.drawPath(sm([(x,y-13*r*.6),(x+5*r,y+2*r),(x,y+7*r),(x-5*r,y+2*r)],True),F('#cdefff',.95)),c.drawCircle(x-1.6*r,y+1*r,1.6*r,F('#ffffff')))
def puppy(c,t,s,ex=0):
    A,B_,D='#e9b26b','#fff1dc','#b97836'; c.save(); c.scale(s,s); wg=16*math.sin(t*14); c.save(); c.translate(96,118); c.rotate(wg); c.drawPath(sm([(0,18),(46,-10),(66,-54),(48,-66),(26,-34),(-8,-8)],True),F(A)); c.restore()
    c.drawPath(sm([(-84,60),(-104,150),(-92,206),(92,206),(104,150),(84,60)],True),F(A)); c.drawPath(sm([(-44,84),(-56,160),(0,196),(56,160),(44,84)],True),F(B_)); [c.drawPath(ell(g*58,200,38,22),F(B_)) for g in (-1,1)]; [c.drawLine(g*58+q,196,g*58+q,212,S(D,4)) for g in (-1,1) for q in (-9,9)]
    c.save(); c.rotate(5*math.sin(t*2.6)); c.drawPath(sm([(0,-112),(88,-92),(122,-10),(98,66),(46,96),(0,102),(-46,96),(-98,66),(-122,-10),(-88,-92)],True),F(A)); c.drawPath(sm([(0,-110),(20,-60),(26,0),(76,34),(62,84),(0,102),(-62,84),(-76,34),(-26,0),(-20,-60)],True),F(B_))
    for g in (-1,1): f=4*math.sin(t*5+g); c.drawPath(sm([(g*70,-94),(g*122,-74),(g*(158+f),20),(g*(140+f),76),(g*110,58),(g*96,-14)],True),F(D)); c.drawPath(sm([(g*82,-80),(g*120,-50),(g*132,20)]),S('#d9a05c',6,.6))
    bl=1.25<(t%2.1)<1.36
    for g in (-1,1):
        if bl: c.drawPath(sm([(g*48-20,0),(g*48,8),(g*48+20,0)]),S('#2a1712',8))
        else: c.drawPath(ell(g*48,-2,25,28),F('#2a1712')); c.drawPath(ell(g*48,8,18,14),F('#7a4a26',.8)); c.drawCircle(g*48-8,-13,9.5,F('#ffffff')); c.drawCircle(g*48+9,8,4.5,F('#ffffff',.9))
        c.drawPath(sm([(g*30,-46),(g*48,-56-3*math.sin(t*3)),(g*64,-44)]),S(D,8)); c.drawCircle(g*80,42,16,FB('#ff8a70',.5,6))
    c.drawPath(sm([(-24,26),(0,20),(24,26),(14,46),(0,52),(-14,46)],True),F('#2a1712')); c.drawPath(ell(-7,29,7,4),F('#ffffff',.7)); c.drawPath(sm([(0,50),(0,62),(-18,72),(-34,64)]),S('#2a1712',5)); c.drawPath(sm([(0,62),(18,72),(34,64)]),S('#2a1712',5)); c.drawPath(sm([(-13,70),(13,70),(15,90+3*math.sin(t*12)),(0,101+3*math.sin(t*12)),(-15,90+3*math.sin(t*12))],True),F('#ff8f8a')); c.drawLine(0,72,0,88,S('#d9605c',3)); c.restore()
    c.drawPath(sm([(-66,84),(0,112),(66,84)]),S('#e2483c',17)); c.drawCircle(0,122,16,F('#ffcf4a')); c.restore()
def photo(c,t,u,d):
    k=w(3,'little')-LS[3]; bg(c,0,-30+14*u,-40,1.3); leaves(c,t,0,7); z=(.86+.05*eout(u/.3))*(1+.02*u)*(1+.05*ss(k-.1,k+.25,u)); c.save(); c.translate(540,892+70*(1-eout(u/.3))); c.rotate(-5+1.4*math.sin(t*1.7)); c.scale(z,z)
    sl=MAN['top']; sk=MAN['skin']; dk=mix(sk,'#5a2a18',.30); limb(c,(250,1250),(150,640),150,118,mix(sl,'#0a141c',.18)); limb(c,(160,690),(128,560),124,120,mix(sl,'#0a141c',.05)); c.drawPath(sm([(20,600),(40,380),(150,300),(262,380),(250,600)],True),F(dk))
    c.drawPath(rr(-292,-500,584,1000,66),FB('#1a0a08',.55,30)); c.drawPath(rr(-292,-516,584,1000,66),F('#15181c')); c.drawPath(rr(-292,-516,584,1000,66),S('#4a5058',6)); sc=rr(-264,-488,528,944,46); c.save(); c.clipPath(sc,skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect.MakeLTRB(-300,-500,300,500),skia.Paint(Shader=grad(-488,456,'#8fd0e8','#cfeaf0','#9ccf6a','#5fa348'))); [c.drawCircle(x,y,q,FB('#ffffff',.4,12)) for x,y,q in ((-170,-330,60),(-110,-350,76),(150,-250,50),(200,-262,64))]; r=random.Random(4); [c.drawLine(x,y,x+r.uniform(-9,9),y-r.uniform(20,46),S(mix('#4f8f3c','#a8d870',r.random()),6)) for x,y in [(r.uniform(-280,280),r.uniform(230,470)) for _ in range(110)]]
    c.save(); c.translate(0,40); puppy(c,t,1.62); c.restore(); [c.drawLine(x,470,x+r.uniform(-9,9),470-r.uniform(24,64),S(mix('#4f8f3c','#b8e47c',r.random()),7)) for x in [r.uniform(-280,280) for _ in range(46)]]
    c.drawRect(skia.Rect.MakeLTRB(-300,-500,300,-392),skia.Paint(Shader=grad(-500,-392,('#000000',.5),('#000000',0)))); text(c,'My puppy',0,-416,44,'#ffffff','montserrat'); x=lerp(-700,900,lin(.3,1.2,u)); c.drawPath(poly([(x,-520),(x+150,-520),(x-150,500),(x-300,500)]),F('#ffffff',.13)); c.restore()
    for y in (120,216,308,396): limb(c,(-330,y+6),(-262,y),33,30,mix(sk,'#5a2a18',.06)); c.drawPath(ell(-250,y-3,18,15),F(mix(sk,'#ffffff',.35)))
    limb(c,(300,470),(292,250),52,42,sk); limb(c,(292,250),(238,120),42,36,sk); c.drawPath(ell(226,96,22,27),F(mix(sk,'#ffffff',.35))); c.restore()
def love(c,t,u,d):
    k=w(4,'loves')-LS[4]; bg(c,0,16,10,1.2+.03*u); s=15.6*(1+.05*u); bob=10*abs(math.sin((u-k)*7.5)) if u>k else 0; r=random.Random(3)
    fig(c,540,hm(MIA,s,830)-bob,s,MIA,v='f',wk=0,ex='wonder' if u<k-.05 else 'grin',lx=-.35,ly=-.1,sh=0,rim=.9,warm=.30,bl=k-.12<u<k-.05,P=dict(hd=-4+4*math.sin(t*5)))
    for i in range(12):
        q=(u-k+.05-i*.05)/1.1
        if 0<q<1: x=540+(-1 if i%2 else 1)*r.uniform(230,480)+30*math.sin(t*3+i); y=1000-620*q-r.uniform(0,220); a=min(1,q*7)*(1-ss(.65,1,q)); z=r.uniform(30,58)*min(1,q*6); (heartg(c,x,y,z,a,g=.5) if i%3 else paw(c,x,y,z*1.5,'#fff1d6',a,rot=r.uniform(-25,25)))
def hand(c,x,y,rot,s,sk,slv,big=1,curl=0,flip=1,pal=1):
    # wrist at 0,0, fingers to +x, thumb on -y side
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s*flip); d1=mix(sk,'#7a3a22',.30); d2=mix(sk,'#7a3a22',.14); hi=mix(sk,'#ffffff',.25)
    limb(c,(-900,40),(-70,4),150 if big else 118,78 if big else 74,slv); c.drawPath(rr(-96,-84,44,172,18),F(mix(slv,'#0a141c',.22)))
    F4=[(70,54,150,58,11),(104,24,190,28,7),(110,-8,202,-14,3),(100,-38,186,-54,-2)]
    for i,(x0,y0,x1,y1,a_) in enumerate(F4):
        q=(x0+(x1-x0)*.58,y0+(y1-y0)*.58+curl*.35); e=(x1+34-abs(curl)*.35,y1+curl); col=(d1,d2,d2,sk)[i]; limb(c,(x0-30,y0),q,21,19.5,col); limb(c,q,e,19.5,15.5,col); c.drawPath(sm([(q[0]-4,q[1]-10),(q[0]+2,q[1]),(q[0]-3,q[1]+10)]),S(d1,3.4,.7)); 
    c.drawPath(sm([(-66,-52),(10,-70),(88,-62),(122,-18),(118,40),(76,78),(0,76),(-66,56)],True,.45),F(sk)); c.drawPath(sm([(-60,30),(10,66),(80,70)]),S(d1,14,.35)); limb(c,(-6,-48),(52,-104),31,25,sk); limb(c,(52,-104),(104,-124),25,19,sk); c.drawPath(sm([(2,-26),(44,-46),(72,-20)]),S(d1,4,.55)); c.drawPath(sm([(20,40),(66,26),(104,2)]),S(d1,4,.45)); c.drawPath(sm([(20,-92),(60,-122),(104,-136)]),S(hi,7,.5)); c.restore()
def reach(c,t,u,d):
    g=ss(.05,d*.98,u); tr=2.2*math.sin(t*23)*g; bg(c,0,0,-160,1.45+.10*g); leaves(c,t,0,5); z=1+.13*g; c.save(); c.translate(560,900); c.scale(z,z); c.translate(-560,-900); glow(c,565,880,330,.50+.12*math.sin(t*9),'#fff0c0')
    hand(c,330,1005,-7,1.42,MAN['skin'],MAN['top'],1,-16+4*math.sin(t*3)); x=lerp(985,812,g); y=lerp(560,745,g); hand(c,x+tr,y,180-37,1.0,MIA['skin'],MIA['top'],0,14*(1-g)+4,-1); c.restore()
def trick(c,t,u,d):
    k=w(5,'trick')-LS[5]; m=ss(.03,k+.10,u); q=eout(u/d); dd=lerp(2.95,2.35,q); z=6.0; K=Cam(.04,.98-.10*q,z-dd,1250*dd/2.95*lerp(1,1.22,q),850); park(c,K,t if u<.05 else LS[5]+.05,m); leaves(c,LS[5]+.05,m,14)
    x,y=K.p(-.52,0,z); s=K.sc(z); c.drawPath(sm([(x-60*s,y),(x-130*s,y+80*s),(x-150*s,y+330*s),(x+130*s,y+330*s),(x+96*s,y+80*s),(x+58*s,y)],True),FB('#010406',.72*m,24)); glow(c,x+96*s,y-70*s,170*s,.30*m,'#c9a8ff')
    pair(c,t,K,z,m,.985*m,man=dict(hd=6-8*m,na=62,ne=20),mia=dict(na=42,ne=24,hd=-4),ex='smile' if u<k else 'wonder',exm='plead',sw=0,gap=.60)
    if m>.5: a=(m-.5)*2; hx,hy=x+.0,y; c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=radial(560,900,1000,('#02070b',0),('#02070b',0),('#02070b',.55*a))))
def monster(c,x,y,s,a,t,dis):
    if a<=.01: return
    r=random.Random(6); c.save(); c.translate(x,y); c.scale(s,s); c.saveLayer(None,skia.Paint(Alphaf=.96*a)); wv=lambda i:9*math.sin(t*3+i); K_=lambda: FB('#02070a',1,7)
    c.drawPath(sm([(-120,20),(-170,-160),(-215,-330),(-262+wv(1),-440),(-215,-520),(-110,-548),(-104,-640),(-128+wv(2),-716),(-196,-812),(-92,-764),(-44,-778),(0,-770),(44,-778),(92,-764),(196,-812),(128+wv(3),-716),(104,-640),(110,-548),(215,-520),(262+wv(4),-440),(215,-330),(170,-160),(120,20)],True,.36),K_())
    for g in (-1,1):
        w0,w1=(g*(352+wv(5)*.5),-372),(g*(392+wv(6)),-566); [c.drawPath(sm(p,True,.45),K_()) for p in ([(g*150,-510),(g*250,-500),(w0[0]+g*42,w0[1]+10),(w0[0],w0[1]+48),(g*230,-380),(g*140,-380)],[(w0[0]-g*44,w0[1]+20),(w0[0]+g*40,w0[1]+22),(w1[0]+g*46,w1[1]),(w1[0],w1[1]-24),(w1[0]-g*46,w1[1])])]
        for q0,h_ in ((-52,96),(-18,136),(18,140),(52,104)): bx=w1[0]+q0; c.drawPath(sm([(bx-20,w1[1]+10),(bx-15+q0*.35,w1[1]-h_*.55),(bx+q0*.55-g*16,w1[1]-h_),(bx+15+q0*.35,w1[1]-h_*.5),(bx+20,w1[1]+10)],True,.35),K_())
        e=sm([(g*24,-652),(g*50,-690),(g*92,-706),(g*82,-662),(g*52,-642)],True,.35); c.drawPath(e,FB('#ff4a3a',1,12)); c.drawPath(e,F('#ffc0a8'))
    m=poly([(-78,-600),(-52,-568),(-32,-600),(-10,-562),(12,-600),(34,-566),(78,-600),(50,-538),(0,-522),(-50,-538)]); c.drawPath(m,FB('#ff4a3a',.9,10)); c.drawPath(m,F('#ff6a54')); c.restore(); c.restore()
    if dis>0: [c.drawCircle(x+s*r.uniform(-330,330)*(1+.5*dis),y-s*r.uniform(40,760)-260*dis*r.uniform(.4,1),r.uniform(10,46)*(1+dis),FB('#16323c',.5*(1-dis),14)) for _ in range(34)]
def fear(c,t,u,d):
    k=w(6,'fear')-LS[6]; K=Cam(0,1.12,1.4+.10*u,1000,850); park(c,K,t,1); leaves(c,t,1,10); x,y=K.p(0,0,4.9); dis=lin(k+.12,k+.65,u); a=ss(0,.22,u)*(1-ss(k+.06,k+.40,u)); glow(c,x,y-520,760,.42,'#8fc6d0'); monster(c,x,y+10,1.06*(.9+.1*eout(u/.3))*(1+.10*dis),a,t,dis)
    at(c,K,0,4.9,MAN,v='f',wk=0,k=.985,fog=0,rim=1.5,P=dict(la=10,ra=20,re=26,rw=1.7)); leash(c,HP[1],150,4*math.sin(t*2),6,s=.62)
def tug(u,k): return ss(k-.05,k+.12,u)
def kind(c,t,u,d):
    k=w(6,'kindness')-T['kind']; z=6.0; g=eout((u-.05)/max(.1,k-.12)); pull=ss(k+.12,k+.75,u); K=Cam(.10-.10*pull,.92,z-2.45+.10*u,1250,870); park(c,K,t,1); leaves(c,t,1,10); jr=.02*math.sin(t*38)*(k<u<k+.5)
    h=pair(c,t,K,z,1,.985,man=dict(na=66-10*pull,ne=26+24*pull,lean=1-5*pull,fa=2,fe=44),mia=dict(mx=-.20*pull+jr,lean=9*pull,na=-14-16*pull,fa=-20*pull,hd=4*pull,ph=1.25,wk=.45*pull),lsh=0,ex='wonder' if u<k else 'worry',gap=.66); s=K.sc(z); X,Y=K.p(.645-.20*pull+jr,.63,z); X-=(4+6*pull)*s; bt=1+.10*max(0,math.sin(t*11))
    heartg(c,X,Y,12*s*bt*(1+.35*max(0,1-abs(u-k-.05)/.18)),1); e=(lerp(h[0],X,g),lerp(h[1],Y,g)-60*math.sin(math.pi*g)*(1-g)); sag=(1-tug(u,k))*70+(18*math.sin(t*38) if k<u<k+.3 else 0); p=sm([h,((h[0]+e[0])/2,(h[1]+e[1])/2+sag*g),e],False,.9); c.drawPath(p,S('#000000',17,.3)); c.drawPath(p,S('#e2483c',11)); c.drawPath(p,S('#ffb0a0',2.5,.6)); c.drawPath(ell(h[0],h[1]+8,17,20),S('#e2483c',10)); c.drawCircle(*e,9,F('#f2ead0')); c.drawPath(ell(e[0]+13,e[1],16,10),S('#f2ead0',6))
    q=lin(k,k+.35,u); 0<q<1 and c.drawCircle(X,Y,40+260*q,S('#ff9ad0',9*(1-q),(1-q)*.9))
def rule(c,t,u,d):
    k=w(7,'one')-LS[7]; bg(c,1,0,0,1.18+.05*u); bokeh_(c,t,1); s=15.4*(1+.055*eout(u/d)); sn_=u-k; jr=3*math.sin(t*36)*(u<k); fig(c,540+jr,hm(MIA,s,800),s,MIA,v='f',wk=0,ex='worry' if u<k-.25 else 'brave',lx=-.7 if u<k-.35 else 0,ly=.25 if u<k-.35 else 0,bl=k-.36<u<k-.25,sh=0,rim=1.1,P=dict(hd=-5 if u<k-.3 else 0))
    X,Y=540+jr,1258; heartg(c,X,Y,52*(1+.10*max(0,math.sin(t*10)))*(1+.5*max(0,1-abs(sn_)/.2)),1,'#ff8fc0' if u<k else '#ffb0d8',g=.8+.7*ss(k,k+.2,u))
    if sn_<0: p=sm([(-40,1120),(240,1200+8*math.sin(t*40)),(X-40,Y)],False,.9); c.drawPath(p,S('#000000',34,.3)); c.drawPath(p,S('#e2483c',24)); c.drawPath(p,S('#ffb0a0',5,.6)); c.drawPath(ell(X-52,Y,32,20),S('#f2ead0',12))
    elif sn_<.7:
        q=sn_; ex_=X-40-900*q; ey=Y+1500*q*q-240*q; p=sm([(-60,1120),(ex_-170,ey-60+90*math.sin(q*20)),(ex_,ey)],False,.9); c.drawPath(p,S('#e2483c',24)); c.drawPath(ell(ex_+16,ey,32,20),S('#f2ead0',12)); r=random.Random(2); [c.drawCircle(X-40+math.cos(a_)*v*q*2.0,Y+math.sin(a_)*v*q*2.0+500*q*q,10*(1-q/.7),F('#ffe0a0',1-q/.7)) for a_,v in [(r.uniform(0,6.3),r.uniform(200,620)) for _ in range(22)]]; c.drawCircle(X,Y,60+900*q,S('#ffd0ea',14*(1-q/.7),(1-q/.7)*.9))
def bokeh_(c,t,m,n=13,seed=4):
    r=random.Random(seed)
    for i in range(n): x,y,R=r.uniform(0,1080),r.uniform(120,1250),r.uniform(26,74); c.drawCircle(x+18*math.sin(t*.5+i),y,R,FB('#a9dbe4' if m else '#ffd890',.08+.08*math.sin(t*1.1+i*2)**2,3))
RNG=dict(H=184,r=13.2,skin='#8d5637',hair='#1a1010',hs='cap',top='#3f8f5a',leg='#4a4436',shoe='#3a2a20',coat=8,sole='#1d1512',wd=1.1)
def bub(c,x,y,s,a=1,tail=0,col='#ffffff'):
    c.save(); c.translate(x,y); c.scale(s,s); p=rr(-120,-104,240,196,70); q=skia.Path(p); tail and q.addPath(poly([(tail*20,78),(tail*92,70),(tail*104,142)])); c.drawPath(q,FB('#2a1408',.35*a,16)); c.drawPath(q,F(col,a)); paw(c,0,-10,104,'#c96a2a',a); c.restore()
def memo(c,a=.42): c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Color=C('#ffcf8a',.10))); c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=skia.GradientShader.MakeRadial(center=(540,900),radius=1180,colors=[C('#fff1d6',0),C('#fff1d6',0),C('#fff1d6',a)],positions=[0,.52,1])))
def grown(c,t,u,d):
    g2=w(8,'grownups',1)-LS[8]; h_=w(8,'help')-LS[8]; z=6.0; K=Cam(0,1.18,z-2.85+.10*u,1150,890); park(c,K,t,0); leaves(c,t,0,10); mo=.1+.5*abs(math.sin(t*9)); at(c,K,-.66,z,MO2,v='s',wk=0,fog=0,ex='talk' if u<g2 else 'happy',mo=mo if u<g2 else 0,warm=.3,P=dict(na=30,ne=62,hd=-3)); leash(c,HP['n'],90,4*math.sin(t*3),8,s=.72); at(c,K,.66,z,RNG,v='s',fl=-1,wk=0,fog=0,ex='calm' if u<g2 else 'happy',warm=.3,P=dict(na=8+30*ss(g2,g2+.3,u),ne=20+60*ss(g2,g2+.3,u),hd=3+5*math.sin(t*6)*(u>g2)))
    q=ss(g2-.32,g2+.10,u); x=lerp(322,770,q); y=520-100*math.sin(math.pi*q); bub(c,x,y,pop1(u,.10,.25)*(1+.08*math.sin(math.pi*q)),1,(-1 if q<.5 else 1) if q<.02 or q>.98 else 0); k=pop1(u,h_-.03,.22)
    if k>0: c.save(); c.translate(846,438); c.scale(k,k); c.drawCircle(0,4,62,FB('#0a3a22',.4,10)); c.drawCircle(0,0,60,F('#2fb872')); c.drawPath(sm([(-27,2),(-8,22),(29,-20)],False,.05),S('#ffffff',15)); c.restore()
    memo(c); u<.14 and c.drawPaint(F('#fff1d6',1-u/.14))
def kids(c,t,u,d):
    k=w(8,'kids')-T['kids']; bg(c,0,0,40,1.2); bokeh_(c,t,0); s=11.6; fig(c,330,hm(LEO,s,900),s,LEO,v='f',wk=0,ex='worry',lx=.35,ly=-.9,sh=0,rim=.9,warm=.3,P=dict(hd=3)); s=11.3; fig(c,745,hm(MIA,s,985),s,MIA,v='f',wk=0,ex='worry',lx=-.35,ly=-.9,sh=0,rim=.9,warm=.3,P=dict(hd=-3)); y=lerp(180,520,eout(u/max(.12,k))); hit=u>k; bub(c,540+(9*math.sin(t*50)*max(0,1-(u-k)/.25) if hit else 0),y+(-14*ss(k,k+.1,u)),1.30,1,0,mix('#ffffff','#ffd9d2',ss(k,k+.1,u))); q=pop1(u,k-.02,.16)
    if q>0: a=128*q; [c.drawLine(540-a*g,y-22-a,540+a*g,y-22+a,S(cc,ww)) for cc,ww in (('#3a0f0a',62),('#ff4a36',40)) for g in (1,-1)]
    memo(c,.36)
def back_(c,t,u,d):
    k=w(9,'back')-LS[9]; K=Cam(.16+.10*ss(k-.3,k+.1,u),.30,3.85,1900,770); park(c,K,t,1,skip=('b','l')); z=4.85; s=K.sc(z); x,y=K.p(-.15,0,z); c.drawPath(sm([(x-40*s,y-6),(x+10*s,y-5),(x+38*s+20*u,y+14),(x+30*s+30*u,y+40),(x-40*s,y+40)],True),FB('#010406',.7,18)); at(c,K,-.53+.05*ss(0,.5,u),z,MAN,v='s',wk=0,k=.985,fog=0,rim=1.4,P=dict(nh=88,nk=88,fh=2,fk=92,ff=176,rw=2.6)); g=ss(.22,k+.18,u); st=math.sin(math.pi*g); X=lerp(.15,.42,g); at(c,K,X,z,MIA,v='s',fl=-1,wk=1,fog=0,rim=1,ph=0,P=dict(nh=-22*st,nk=26*st+2,fh=20*st*(1-g)+2,fk=6,lean=-3*g)); 
    if g>.9: q=lin(.9,1,g)*(1-lin(k+.18,k+.6,u)); X2,Y2=K.p(X,0,z); [c.drawCircle(X2+q_*60*(1.6-q),Y2-10*abs(q_)-8,15*q,FB('#cfe3e8',.35*q,6)) for q_ in (-1.4,-.7,.8,1.5)]
def no(c,t,u,d):
    k=w(9,'no')-T['no']; hit=u>k-.04; q=pop1(u,k-.05,.20); sh=(9*math.sin(t*61)*max(0,1-(u-k)/.35) if hit else 0); c.save(); c.translate(sh,sh*.6); bg(c,1,0,0,1.2); r2=lin(k,k+.6,u); fig(c,858+60*r2,1390,4.5-.5*r2,MAN,v='f',wk=0,k=.985,sh=0,rim=1.4,P=dict(la=12+26*r2,ra=12+30*r2,re=30*r2,le=26*r2,rw=2))
    if hit: [c.drawCircle(480,900,260+1100*e,S('#ffffff',20*(1-e)+2,(1-e)*.55)) for e in ((u-k)*1.5,(u-k)*1.5-.22) if 0<e<1]
    if q>0: f=skia.Font(FONT['anton'],640); f.setEdging(skia.Font.Edging.kAntiAlias); wd=f.measureText('NO'); b=skia.TextBlob('NO',f); c.save(); c.translate(540,640); c.scale(q,q); c.drawTextBlob(b,-wd/2+10,246,F('#5a120a')); c.drawTextBlob(b,-wd/2,232,skia.Paint(AntiAlias=True,Shader=grad(-230,232,'#ff8068','#f03a26'))); c.restore()
    s=13.4*(1+.07*ss(k-.1,k+.1,u)); fig(c,520,hm(MIA,s,1005),s,MIA,v='f',wk=0,ex='brave' if not hit or u>k+.62 else 'shout',mo=None if not hit or u>k+.62 else 1.0,sh=0,rim=1.2,P=dict(hd=0,la=6,ra=6)); c.restore()
def run_(c,t,u,d):
    m=1-ss(.05,d*.95,u); zm=30; z=lerp(24.2,28.4,(u/d)**1.25); K=Cam(.05*math.sin(t*9),1.12+.02*abs(math.sin(t*11)),z-2.0,1000,810); park(c,K,t,m,skip=('b',)); leaves(c,t*2.2,m,16); x,y=K.p(.0,.9,zm); glow(c,x,y,700,.55,'#ffb27a'); at(c,K,.12,zm,MOM,v='f',wk=0,ex='joy',fog=0,warm=.5,bl=0,P=dict(la=72+4*math.sin(t*8),ra=72+4*math.sin(t*8),le=8,re=8)); at(c,K,-.30,z,MIA,v='b',ph=t*13.5,wk=1.35,fog=0,rim=1,warm=.4*(1-m),P=dict(la=34,ra=34,le=20,re=20))
def hug(c,t,u,d):
    z=1.0+.05*u; c.save(); c.translate(540,900); c.scale(z,z); c.translate(-540,-900); bg(c,0,0,30,1.14); bokeh_(c,t,0,18,8); c.drawRect(skia.Rect.MakeLTRB(-100,1330,1300,2100),skia.Paint(Shader=grad(1330,1900,('#b9824e',.78),('#1a1512',.95)))); glow(c,540,850,760,.36,'#ffb566'); leaves(c,t,0,9)
    a0=lerp(.6,1,eout(u/.4)); x1=lerp(720,672,eout(u/.3)); br=math.sin(t*2.4)*.8
    fig(c,x1,1385,7.9,MIA,v='s',fl=-1,wk=0,ex='happy',bl=1,warm=.6,rim=.9,P=dict(fa=70,fe=62,na=70,ne=62,lean=12,hd=8+br,nh=-6,fh=2)); fig(c,415,1385,7.4,MOM,v='s',wk=0,ex='happy',bl=1,warm=.6,rim=.6,P=dict(nh=80,nk=80,fh=0,fk=92,ff=176,na=lerp(64,48,a0),ne=lerp(20,88,a0),fa=6,fe=6,lean=15,hd=13+br)); c.restore()
STARS=[(random.Random(i).uniform(0,1080),random.Random(i+99).uniform(0,900),random.Random(i+7).uniform(1.2,3.6)) for i in range(90)]
def home2(c,t,u,d):
    q=w(11,'would')-LS[11]; g=ss(q-.35,q+.25,u); c.drawPaint(skia.Paint(Shader=grad(0,1500,'#0a1630','#1d2f56','#3a4a74'))); [c.drawCircle(x,y,r,F('#ffffff',.35+.5*math.sin(t*1.7+i)**2)) for i,(x,y,r) in enumerate(STARS)]; z=1.04+.03*u+.10*g; c.save(); c.translate(540,1130); c.scale(z,z); c.translate(-540,-1130)
    c.drawCircle(880,330,74,F('#f7eccb',1-.85*g)); glow(c,880,330,300,.35*(1-g),'#cfd8ff'); c.drawPath(sm([(-200,1500),(100,1390),(500,1440),(900,1380),(1300,1480),(1300,2200),(-200,2200)],True),F('#101c33')); c.drawPath(poly([(120,2000),(120,900),(540,640),(960,900),(960,2000)]),F('#18243f')); c.drawPath(poly([(60,940),(540,625),(1020,940),(1020,890),(540,570),(60,890)]),F('#0f182c')); c.drawPath(rr(780,640,70,150),F('#0f182c')); glow(c,540,1130,640,.42,'#ffb45a')
    c.save(); c.clipRect(skia.Rect.MakeLTRB(280,900,800,1330),skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect.MakeLTRB(280,900,800,1330),skia.Paint(Shader=grad(900,1330,'#ffd58c','#f7a94a'))); c.drawLine(540,900,540,985,S('#8a5226',7)); c.drawPath(poly([(490,1020),(590,1020),(565,980),(515,980)]),F('#8a5226')); glow(c,540,1040,220,.5,'#fff0c0'); nod=3*math.sin(t*2.6)
    fig(c,404,1530,2.75,MOM,v='s',wk=0,ex='talk',warm=1,rim=.3,sh=0,mo=.1+.5*talk_(t),P=dict(na=52,ne=34,fa=30,fe=40,hd=4)); fig(c,676,1438,2.75,MIA,v='s',fl=-1,wk=0,ex='happy',warm=.7,rim=.3,sh=0,P=dict(na=48,ne=40,hd=nod)); c.drawRect(skia.Rect.MakeLTRB(260,1258,820,1340),F('#7a4522')); c.drawRect(skia.Rect.MakeLTRB(260,1250,820,1264),F('#a8673a')); [c.drawPath(rr(x,1218,34,34,5),F('#f8efe0')) for x in (500,556)]; c.restore()
    c.drawRect(skia.Rect.MakeLTRB(280,900,800,1330),S('#2a3a5e',22)); c.drawLine(540,900,540,1330,S('#2a3a5e',10)); c.drawRect(skia.Rect.MakeLTRB(256,1336,824,1366),F('#33456d')); c.restore()
    if g>0:
        c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=grad(0,1000,('#050b1a',.80*g),('#050b1a',.55*g),('#050b1a',0)))); L=[('Would you',('would','you'),132,'#ffffff'),('help him?',('help','him'),176,'#c9a8ff')]; y=520
        for j,(s,ws,sz,col) in enumerate(L):
            f=skia.Font(FONT['montserrat'],sz); x=540-f.measureText(s)/2
            for wd,tk in zip(s.split(),ws):
                k=eout((u-(w(11,tk)-LS[11]-.05))/.16); w1=f.measureText(wd)
                if k>0: b=skia.TextBlob(wd,f); yy=y+24*(1-k); c.drawTextBlob(b,x,yy+6,FB('#000000',.8*k,12)); c.drawTextBlob(b,x,yy,F(col,k))
                x+=w1+f.measureText(' ')
            y+=184
FN=dict(ask=ask,go=go,two=two,sad=sad,photo=photo,love=love,reach=reach,trick=trick,fear=fear,kind=kind,rule=rule,grown=grown,kids=kids,back=back_,no=no,run=run_,hug=hug,home2=home2)
def feet_(t):
    k=w(6,'kindness')
    if t<T['love']: return 40
    if t<T['trick']: return 40+12*lin(T['love']+.3,T['trick']-.2,t)
    if t<T['back']: return 52+8*lin(k+.1,k+.75,t)
    if t<T['run']: return 60-3*lin(w(9,'steps'),w(9,'back',0,1),t)
    return 57*(1-lin(T['run'],T['hug']+.02,t)**1.15)
def meter(c,t,n):
    if n in('fear','grown','kids','no','home2'): return
    ft=feet_(t); safe=t>=T['hug']; col='#4fd88a' if t>=T['run'] else ('#f7b93c' if ft<43 else '#ff5a47'); f=skia.Font(FONT['montserrat'],58); f2=skia.Font(FONT['montserrat'],42); lab,val=('SAFE','with mom') if safe else ('MOM',f'{int(round(ft))} ft away'); w1=f2.measureText(lab); w2=f.measureText(val if safe else '00 ft away'); wd=w1+w2+138; k=1+.20*max(0,1-abs(t-T['hug']-.10)/.16)+(.05*max(0,math.sin(t*9)) if ft>43 and not t>=T['run'] else 0); c.save(); c.translate(540,300); c.scale(k,k); c.drawPath(rr(-wd/2,-54,wd,108,54),F('#050d12',.78)); c.drawPath(rr(-wd/2,-54,wd,108,54),S(col,4,.9)); x=-wd/2+46; c.drawCircle(x,0,11*(1 if safe or (t%1)<.5 else .7),F(col)); c.drawTextBlob(skia.TextBlob(lab,f2),x+26,15,F(col)); c.drawTextBlob(skia.TextBlob(val,f),x+48+w1,21,F('#ffffff')); c.restore()
def frame(c,t):
    i=max(k for k in range(len(ST0)) if ST0[k]<=t+1e-6); n=KEYS[i]; u=t-ST0[i]; d=EDGE[i+1]-ST0[i]; c.save(); FN[n](c,t,u,d); c.restore(); post(c,t,v=.55 if n in('grown','kids','hug','photo','love') else 1)
    if n=='home2' and u<.22: c.drawPaint(F('#050b1a',1-u/.22))
    meter(c,t,n)
    if not(n=='home2' and t>w(11,'would')-.08): subs(c,t)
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
