from shopart import *
HL.clear(); HL.update({'stop':'#ff6a4a',"won't":'#ff6a4a','inside':'#7fe08a','worker':'#7fe08a','name':'#ffd83a','tag':'#ffd83a','mom':'#7fe08a','kids':'#7fe08a','full':'#ffd83a','phone':'#6fd3ff','number':'#6fd3ff','101':'#ffd83a','guide':'#ffd83a','link':'#7fe08a','one':'#ffd83a','two':'#ffd83a','three':'#ffd83a','know':'#ffd83a'})
SZ=[[4,3,1,3],[2,2,2,2,3],[2,2,1,1,2,1,2],[1,3,4,3,2],[1,2,2,2,2],[3,2,1,1,2,2,2]]; CAPS.clear()
for i,(r,z) in enumerate(zip(ROW,SZ)):
    l=r['w']; assert sum(z)==len(l),(i,len(l)); j=0
    for n in z:
        k=j+n; nx=l[k][1] if k<len(l) else (ROW[i+1]['w'][0][1] if i+1<len(ROW) else END+.4); (i or j) and CAPS.append((l[j][1]-.03,min(nx-.03,l[k-1][2]+.5),[re.sub(r'[.,!:]','',x[0]) for x in l[j:k]],r['s'])); j=k
KG={**KID,'hair':'#22181a','top':'#e97fa5','bot':'#7a5fc0','skin':'#b87a52','star':0,'foot':'#ffffff','ht':'kid'}; KB={**KG,'hair':'#22181a','top':'#ffd23f','bot':'#3f7a5a'}
TEAL='#1f8f8a'
def store2(c):
    c.drawRect(skia.Rect.MakeLTRB(-2300,-1900,2700,0),F('#edf1e6')); c.drawRect(skia.Rect.MakeLTRB(-2300,-1900,2700,-1330),F('#b9c8cc')); [c.drawLine(x,-1900,x,-1330,S('#a5b5ba',5)) for x in range(-2300,2700,240)]; [c.drawLine(-2300,y,2700,y,S('#a5b5ba',5)) for y in (-1720,-1540)]
    c.drawRect(skia.Rect.MakeLTRB(-2300,-1330,2700,-1306),F('#7f9196')); [shp(c,rr(x,-1470,300,54,8),'#fffbe0',7,0) for x in range(-2200,2600,520)]
    c.drawRect(skia.Rect.MakeLTRB(-2300,-980,2700,-900),F(TEAL)); c.drawRect(skia.Rect.MakeLTRB(-2300,-892,2700,-880),F('#ffd23f')); c.drawRect(skia.Rect.MakeLTRB(-2300,-1306,2700,0),skia.Paint(Shader=grad(-1306,0,('#000000',.10),('#000000',0),('#000000',.07))))
    for x,sd,k,nm,bg in ((-2180,1,('box','bot'),'SNACKS','#f08a3c'),(-1360,2,('bear','ball','box'),'TOYS','#7a5fc0'),(-540,3,('fruit','fruit','can'),'FRUIT','#3fa35a')):
        c.save(); c.translate(x,0); c.scale(1.36,1.36); shelf(c,0,540,sd,k); c.restore(); m=x+367; [c.drawLine(m+q,-1306,m+q,-1190,S(INK,9)) for q in (-130,130)]; shp(c,rr(m-215,-1190,430,140,18),bg,9,.12,.1,(0,-14)); text(c,nm,m,-1092,88,'#ffffff','montserrat')
    [c.drawLine(840+q,-1306,840+q,-1190,S(INK,9)) for q in (-130,130)]; shp(c,rr(600,-1190,480,140,18),'#4b8fd0',9,.12,.1,(0,-14)); text(c,'CHECKOUT',840,-1096,74,'#ffffff','montserrat')
    shp(c,rr(520,-760,200,260,8),'#fff4d6',7,.08); teddy(c,620,-560,.8)
    # exit door with the parking lot behind it
    c.save(); c.clipRect(skia.Rect.MakeLTRB(1360,-840,1940,0)); c.drawRect(skia.Rect.MakeLTRB(1360,-840,1940,0),skia.Paint(Shader=grad(-840,-150,'#6cc0ea','#d6f0f4'))); r=R_.Random(4); [shp(c,blob(1330+i*90,-250+r.uniform(-20,20),r.uniform(80,110),11,.14,.9,r),r.choice(['#4b8c3f','#3f7d3a']),5,.2) for i in range(8)]; c.drawRect(skia.Rect.MakeLTRB(1360,-160,1940,0),F('#6d747d')); [c.drawLine(1400+k*150,-150,1370+k*150,0,S('#ffffff',9)) for k in range(5)]; car(c,1700,-60,.95,'#ffd23f'); c.restore()
    for x in (1360,1640,1916): shp(c,rr(x,-850,28,850,2),'#8a949c',7,.15)
    shp(c,rr(1344,-880,612,40,4),'#8a949c',7,.15); shp(c,rr(1620,-1090,260,120,14),'#2f9e4f',9,.12); text(c,'EXIT',1750,-1000,88,'#ffffff','montserrat'); [c.drawLine(q,-440,q,-340,S(INK,18)) for q in (1622,1692)]
ST2=Spr(5000,1960,2300,1900,store2,.95)
YS=[0,34,80,142,226,340,494,702,983,1362,1900]
def floor(c,cx):
    c.drawRect(skia.Rect.MakeLTRB(cx-3000,0,cx+3000,1900),skia.Paint(Shader=grad(0,1300,'#cfc7b4','#efe7d6','#d8cfbc'))); f=lambda x,y:cx+(x-cx)*(1+y/560); i0=int((cx-900)//170)
    for r in range(len(YS)-1):
        a,b=YS[r],YS[r+1]; [c.drawPath(poly([(f(i*170,a),a),(f(i*170+170,a),a),(f(i*170+170,b),b),(f(i*170,b),b)]),F('#b9c9c4',.55)) for i in range(i0,i0+12) if (i+r)%2==0]
    c.drawRect(skia.Rect.MakeLTRB(cx-3000,0,cx+3000,26),F('#8f8672')); c.drawLine(cx-3000,26,cx+3000,26,S(INK,5)); c.drawLine(cx-3000,0,cx+3000,0,S(INK,6))
def shd(c,x,y=34,s=1): c.drawOval(skia.Rect.MakeLTRB(x-96*s,y-16*s,x+96*s,y+16*s),F('#2a1c30',.26))
G0=54   # characters stand a little in front of the wall
def shop2(c,t,cx,cy,z,chars,top_=None,over=None,cnt=0,fg=None):
    c.save(); cam(c,cx,cy+95,z); floor(c,cx); ST2.draw(c); c.translate(0,G0); cnt and (c.save(),c.scale(1.12,1.12),c.translate(-70,-4),cnt(c),counter(c),c.restore()); chars(c); top_ and top_(c)
    if fg:
        p=skia.Paint(ImageFilter=skia.ImageFilters.Blur(5,5),ColorFilter=skia.ColorFilters.Blend(C('#8d86a0'),skia.BlendMode.kModulate)); c.saveLayer(None,p); fg(c); c.restore()
    c.restore(); over and over(c)
def boy(c,x,P,t,face,fl=1,s=1.12): shd(c,x,0,s); man(c,x,0,P,DAYK,s,t=t,face=face,fl=fl)
def title(c,L,y,size,t,cols,k=1):
    c.save(); c.translate(540,y); c.scale(k,k); c.rotate(-2)
    for i,(s,q) in enumerate(zip(L,cols)): text(c,s,6,i*size*.98+8,size,'#000000','luckiest-guy',out=46,ink='#000000'); text(c,s,0,i*size*.98,size,q,'luckiest-guy',out=34,ink=INK)
    c.restore()
def steps3(c,n,t,t0):
    for i in range(3):
        x=540+(i-1)*150; on=i+1==n; done=i+1<n; k=1.25*lerp(.7,1,pop_(t,t0)) if on else .85
        c.save(); c.translate(x,265); c.scale(k,k); shp(c,ell(0,0,54,54),'#ffd83a' if on else '#3fae4f' if done else '#ffffff',9,.10,0,(-5,-6)); text(c,str(i+1),0,28,78,INK if on else '#ffffff' if done else '#a79f92','montserrat'); c.restore()
def rays_(c,t,a,b,y=760):
    c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=grad(0,H,a,b)))
    for i in range(16): c.save(); c.translate(540,y); c.rotate(i*22.5+t*8); c.drawPath(poly([(0,0),(-120,-1900),(120,-1900)]),F('#ffffff',.13)); c.restore()
def qm(c,x,y,k,s=170): k>0 and (c.save(),c.translate(x,y),c.scale(k,k),text(c,'?',0,s*.33,s,'#ffd83a','luckiest-guy',out=34,ink=INK),c.restore())
def octo(c,x,y,k,t):
    if k<=.02: return
    oc=lambda r:poly([(math.cos(math.pi/8+i*math.pi/4)*r,math.sin(math.pi/8+i*math.pi/4)*r) for i in range(8)]); c.save(); c.translate(x,y); c.scale(k,k); c.rotate(3*math.sin(t*7)); shp(c,oc(150),'#ffffff',10,0); c.drawPath(oc(132),F('#e0372b')); text(c,'STOP',0,28,78,'#ffffff','montserrat'); c.restore()
def tagi(c):
    shp(c,rr(-70,-46,140,96,10),'#ffffff',6,.06,0,(0,-5)); c.drawRect(skia.Rect.MakeLTRB(-66,-42,66,-14),F('#3f7fd0')); text(c,'HELLO',0,-19,22,'#ffffff','montserrat'); text(c,'SAM',0,34,42,INK,'montserrat')
def phonei(c,s=1): c.save(); c.scale(s,s); shp(c,rr(-38,-68,76,136,14),'#2f3a48',7,.1); c.drawRect(skia.Rect.MakeLTRB(-28,-50,28,40),F('#8fe0f0')); c.drawCircle(0,54,6,F('#ffffff')); c.restore()
# 0 hook
def g0(c,t):
    b=w(0,'would'); kn=w(0,'know'); v=ss(b-.25,b+.45,t); X=lerp(-1130,-960,eout(lin(-.5,.75,t))); d=1 if t<1.0 or math.sin((t-1)*6.5)<0 else -1
    def fg(c):
        x1=-655+t*1500; man(c,x1,430,walk(t,11),L4,2.2,t=t+1,face='flat')
    shop2(c,t,lerp(-985,-950,v),lerp(-420,-300,v),lerp(1.12,1.72,v),lambda c:([(shd(c,x,-6,1.1),man(c,x,-10,walk(t+i,13-i*4),st_,1.12,t=t+i,face='flat',fl=f)) for i,(x,st_,f) in enumerate(((-440-t*640,MANN,-1),(-1960+t*170,L3,1)))],boy(c,X,walk(t,9) if t<.72 else dict(na=20,na2=60,fa=-14,fa2=10),t+1,'worry' if t<kn else 'o',d)),lambda c:[qm(c,-950+q,-400+y,pop_(t,kn-.05+i*.13)*(1+.05*math.sin(t*7+i)),z) for i,(q,y,z) in enumerate(((-185,0,165),(190,-20,185)))],lambda c:title(c,['LOST AT','THE STORE?'],330,178,t,('#ffffff','#ffd83a'),(1+.05*math.sin(t*5))*(1-.0*v)),fg=fg if t<b+.2 else None)
# 1 the old rule, and why it fails
def g1a(c,t):
    wn=w(1,"won't"); k=pop_(t,wn-.03); q=1 if t>wn else 0; j=16*math.exp(-9*(t-wn))*math.sin(t*70) if q else 0; rays_(c,t,'#7fd3d0','#2c8f97',820); c.save(); c.translate(j,0); c.drawRect(skia.Rect.MakeLTRB(-40,1290,1120,1960),F('#256f77')); c.drawLine(-40,1290,1120,1290,S(INK,8))
    man(c,300,1300,dict(tor=5,na=74,na2=158+14*math.sin(t*13)) if not q else dict(tor=-2,na=20,na2=60),MOM,1.24,t=t+1.3,face='o' if talk(t)>.3 and not q else 'flat'); man(c,770,1300,dict(na=20,na2=30,fa=-20,fa2=-10) if not q else dict(tor=-3,na=52,na2=128,fa=-52,fa2=-128),DAYK,1.27,t=t,face='flat' if not q else 'worry',fl=-1)
    bubble(c,540,440,'',min(1,pop_(t,LS[1]+.02)+.0),104,lines=["Don't talk","to strangers!"],tail=(-120,84)); xmark(c,540,440,165*k); c.restore()
C1=w(1,'he')-.12
def g1(c,t):
    if t<C1: return g1a(c,t)
    a=w(1,'ask'); so=w(1,'someone'); d=1 if math.sin((t-C1)*8)>0 else -1
    def chars(c):
        for i,(x,st,f) in enumerate(((-1330,L2,1),(-650,MANN,-1),(-1540,L3,1),(-440,L4,-1))): shd(c,x,0,1.1); man(c,x,0,IDLE,st,1.12,t=t+i,face='smile',fl=f)
        boy(c,-985,dict(tor=-4,na=70,na2=130,fa=30,fa2=70),t,'worry',d)
    shop2(c,t,-985,-420,lerp(1.18,1.26,lin(C1,LS[2],t)),chars,lambda c:[qm(c,x,-735,pop_(t,a-.1+i*.09),180) for i,x in enumerate((-1300,-670))],lambda c:title(c,['BUT WHO?'],345,190,t,('#ffd83a',),pop_(t,so+.12)))
# 2 three steps, then step one
C2=w(2,'one')-.14
def g2(c,t):
    if t<C2:
        rays_(c,t,'#ffcf6b','#ff9f5a',760)
        for i,(s,bg) in enumerate((('STOP. STAY INSIDE.','#ffe1da'),('FIND A HELPER','#dff5d8'),('NAME + NUMBER','#d9ecfb'))):
            k=pop_(t,LS[2]+.10+i*.30,.30,1.5)
            if k<=0: continue
            c.save(); c.translate(540,390+i*330); c.scale(k,k); c.rotate((-1.5,1.2,-1)[i]); shp(c,rr(-440,-140,880,280,44),bg,11,.07,0,(0,-16)); shp(c,ell(-318,0,86,86),'#ffd83a',9,.10,0,(-6,-8)); text(c,str(i+1),-318,46,130,INK,'montserrat')
            c.save(); c.translate(-120,0)
            if i==0: octo(c,0,0,.62,t)
            elif i==1: c.scale(1.15,1.15); tagi(c)
            else: phonei(c,1.25)
            c.restore(); L=s.split('. ') if i==0 else (['FIND A','HELPER'] if i==1 else ['NAME +','NUMBER']); [text(c,q.rstrip('.'),195,-16+j*80,62 if i==0 else 72,INK,'montserrat') for j,q in enumerate(L)]; c.restore()
        return
    st=w(2,'stop'); n=w(2,'inside'); v=ss(n-.28,n+.22,t); k=pop_(t,n+.02)
    def top_(c): octo(c,1010,-628,pop_(t,st-.06)*.92,t); xmark(c,1650,-420,150*k); 
    shop2(c,t,lerp(1010,1330,v),lerp(-380,-440,v),lerp(1.42,.98,v),lambda c:(spot(c,1010,t,1.15*pop_(t,st)),boy(c,lerp(900,1010,eout(lin(C2,st,t))),walk(t,12) if t<st-.02 else dict(na=24,na2=8,fa=-24,fa2=-8),t,'worry' if t<st else 'flat')),top_,lambda c:steps3(c,1,t,C2))
# 3 who to ask
C3=w(3,'or')-.12
def g3(c,t):
    a=LS[3]; wk=w(3,'worker'); nm=w(3,'name'); u=ss(a+.05,wk,t)
    if t<C3:
        def tag(c): c.drawPaint(F('#3fa35a')); c.save(); c.scale(2.1,2.1); c.rotate(-3); tagi(c); c.restore()
        k=pop_(t,nm-.1); shop2(c,t,700,-390,1.13,lambda c:boy(c,lerp(260,500,u),walk(t,12) if u<.98 else dict(na=80,na2=120),t,'worry' if t<wk else 'smile'),lambda c:check(c,865,-738,80*pop_(t,wk)),lambda c:(lens2(c,318,560,186,k,tag,'#3fa35a'),steps3(c,2,t,a)),cnt=lambda c:man(c,840,0,dict(na=40,na2=80,fa=30,fa2=80),STAFF,1.08,t=t,face='smile',fl=-1)); return
    m=w(3,'mom'); kd=w(3,'kids')
    def chars(c):
        for x in (-560,-120): shd(c,x,0,1.1)
        man(c,-340,0,dict(na=26,na2=14,fa=-26,fa2=-14),L3,1.16,t=t,face='happy',fl=-1); man(c,-560,0,dict(na=-34,na2=-30,fa=40,fa2=90+14*math.sin(t*10)),KG,.92,t=t,face='happy',fl=-1); man(c,-120,0,dict(na=40,na2=34),KB,.78,t=t+.4,face='smile',fl=-1); boy(c,lerp(-1010,-850,eout(lin(C3,m+.1,t))),walk(t,12) if t<m+.05 else dict(na=70,na2=110+10*math.sin(t*9)),t,'smile')
    shop2(c,t,-480,-390,1.02,chars,lambda c:check(c,-340,-712,80*pop_(t,m)),lambda c:steps3(c,2,t,a))
# 4 what to say
def g4(c,t):
    a=LS[4]; f=w(4,'full'); p=w(4,'phone'); v=ss(a,a+1.2,t); dg='555-0142'
    def top_(c):
        if t<p-.10: bubble(c,610,-772,'',pop_(t,f-.12),72,tail=(-62,205),lines=['My name is','Leo Carter.'])
        else:
            k=pop_(t,p-.10); bubble(c,610,-772,'            ',k,96,'#e3f5ff',tail=(-62,205),lines=['555-0142'] if 0 else ['                 '])
            for i,ch in enumerate(dg):
                q=max(0,min(1,(t-p+.02)/.075-i)); q>0 and text(c,ch,610-238+i*68,-737-22*math.sin(q*math.pi),104*q+.1,['#e0533a','#f08a3c','#3fa35a','#4b8fd0','#7a5fc0'][i%5],'montserrat')
        if t>p+.55: [c.drawArc(skia.Rect.MakeLTRB(722-r,-551-r,722+r,-551+r),125,110,False,S('#f08a3c',13,1-((t*1.6+i/3)%1))) for i in range(3) for r in [58+70*((t*1.6+i/3)%1)]]
    shop2(c,t,690,-430,lerp(1.16,1.24,v),lambda c:boy(c,500,dict(tor=-3,na=60+10*math.sin(t*9),na2=110+14*math.sin(t*9)),t,'o' if talk(t)>.25 else 'smile'),top_,lambda c:steps3(c,3,t,a),cnt=lambda c:man(c,840,0,dict(na=40,na2=80,fa=30,fa2=80) if t<p+.45 else dict(na=70,na2=150,fa=30,fa2=80),STAFF,1.08,t=t,face='smile' if t<p+.45 else 'happy',fl=-1,hold=(lambda c,h:(c.save(),c.translate(h[0],h[1]-26),c.rotate(12),phonei(c,.55),c.restore())) if t>p+.45 else None))
# 5 the book and the comment
C5=w(5,'comment')-.14
def book(c,t,x,y,s,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); shp(c,poly([(-262,-360),(300,-344),(300,376),(-262,372)]),'#f6efe0',9,.15,0,(-14,-6)); [c.drawLine(-250,372-k*4,298,376-k*4,S('#cdbfa4',2)) for k in range(1,5)]; shp(c,rr(-286,-372,560,736,14),'#1d5c8f',11,.12,.12,(-12,-12)); c.drawRect(skia.Rect.MakeLTRB(-280,-366,-244,358),F('#123f66')); c.drawRoundRect(skia.Rect.MakeLTRB(-222,-346,252,340),18,18,S('#ffd83a',7))
    text(c,'101',15,-172,206,'#ffd83a','luckiest-guy',out=24,ink=INK); text(c,'ESSENTIAL',15,-104,62,'#ffffff','montserrat'); text(c,'LIFE SKILLS',15,-40,62,'#ffffff','montserrat'); shp(c,rr(-150,-14,330,74,20),'#e8553f',7,.1); text(c,'FOR BOYS',15,42,54,'#ffffff','montserrat')
    c.save(); c.clipRect(skia.Rect.MakeLTRB(-218,66,248,336)); shp(c,ell(15,420,330,190),'#7dbb48',7,.12); man(c,15,322,dict(na=48,na2=-52,fa=-48,fa2=52,nl=12,nl2=6,fl=-14,fl2=-6),DAYK,.60,t=0,face='happy'); c.restore(); c.drawPath(poly([(-222,340),(252,340)],False),S('#ffd83a',7)); c.restore()
def g5(c,t):
    a=LS[5]; sk=w(5,'101')
    if t<C5:
        rays_(c,t,'#7fd3d0','#2c8f97',700); c.drawRect(skia.Rect.MakeLTRB(-40,1300,1120,1960),F('#256f77')); c.drawLine(-40,1300,1120,1300,S(INK,8)); k=pop_(t,a-.05,.34,1.6); 
        for i in range(18): z=lin(sk,sk+.7,t); an=i*2.4; r=300+520*eout(z); z>0 and shp(c,rr(540+math.cos(an)*r-13,660+math.sin(an)*r*1.0+240*z*z-13,26,26,5),['#ffd83a','#ff6a4a','#7fe08a','#ffffff'][i%4],4,0,a=1-z**3)
        book(c,t,540,660+60*(1-min(1,k)),1.18*k,-4+2*math.sin(t*2.6)); man(c,150,1310,dict(tor=4,na=120,na2=150+14*math.sin(t*9)),MOM,1.12,t=t,face='happy'); man(c,935,1310,dict(na=66,na2=104+8*math.sin(t*10),fa=-10,fa2=20),DAYK,1.12,t=t,face='happy',fl=-1); return
    g=w(5,'guide'); s=w(5,'send'); ln=w(5,'link'); rays_(c,t,'#ffcf6b','#ff9f5a',760); book(c,t,540,480,.72,-5+2*math.sin(t*2.6)); kb=pop_(t,C5+.02,.3,1.4)
    c.save(); c.translate(540,960); c.scale(kb,kb); shp(c,rr(-460,-110,920,220,60),'#ffffff',11,.06,0,(0,-14)); c.save(); c.translate(-352,14); c.scale(.92,.92); c.clipPath(ell(0,-6,88,88)); c.drawPaint(F('#8f5fb0')); c.translate(0,6); c.scale(.9,.9); head(c,MOM,'happy',t); c.restore(); c.drawCircle(-352,8,81,S(INK,8))
    n=int(cl((t-g+.02)/.42)*5+.001); T='GUIDE'[:n]; f=skia.Font(FONT['montserrat'],120); 
    if n==0: text(c,'Comment...',-230,34,76,'#a79f92','montserrat',al='l')
    else: text(c,T,-230,46,120,INK,'montserrat',al='l')
    (int(t*3)%2==0 or t<g+.45) and c.drawLine(-218+(f.measureText(T) if n else -20),-52,-218+(f.measureText(T) if n else -20),58,S('#1f8f8a',9)); pr=1-.16*math.sin(math.pi*lin(g+.5,g+.75,t)); c.save(); c.translate(372,0); c.scale(pr,pr); shp(c,ell(0,0,66,66),'#1f8f8a' if t<g+.6 else '#3fae4f',8,.12); c.drawPath(poly([(-26,-30),(38,0),(-26,30),(-12,0)]),F('#ffffff')); c.restore(); c.restore()
    kr=pop_(t,s-.05,.3,1.6)
    if kr>0:
        c.save(); c.translate(560,1226); c.scale(kr,kr); shp(c,rr(-380,-82,760,164,56),'#d6f7cd',10,.07,0,(0,-12)); chain(c,-285,0); text(c,"Here's the link!",62,22,64,INK,'montserrat'); c.restore()
    e=END+.42
    if t>e: k=pop_(t,e,.26)*(1+.035*math.sin((t-e)*9)); c.save(); c.translate(540,1430); c.scale(k,k); text(c,'COMMENT "GUIDE"',5,62,138,'#ffd83a','anton',out=34); c.restore()
def chain(c,x,y):
    for o in (-20,20):
        c.save(); c.translate(x+o,y-o*.7); c.rotate(-35); q=skia.Rect.MakeLTRB(-36,-17,36,17); c.drawRoundRect(q,17,17,S(INK,22)); c.drawRoundRect(q,17,17,S('#4b8fd0',11)); c.restore()
CC=sorted(LS[1:6]+[C1,C2,C3,C5])
for i_,(a_,b_,*z_) in enumerate(CAPS): CAPS[i_]=(a_,min([b_]+[q for q in CC if a_+.1<q<b_]),*z_)
if __name__=='__main__': run([g0,g1,g2,g3,g4,g5],[C1,C2,C3,C5])
