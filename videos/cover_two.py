# cover՝ «Which mom are you?»
from two import *
def half(c,x0,x1,p):
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x0,0,x1,H)); c.drawPaint(F(p[0])); sh(c,sm([(-90,2100),(-90,900),(250,760),(560,880),(860,740),(1200,860),(1200,2100)],True),p[1],18); sh(c,sm([(-90,2100),(-90,1180),(300,1090),(620,1200),(900,1080),(1200,1160),(1200,2100)],True),p[2],18); sh(c,rr(-40,1600,1200,600,2),p[3],14); c.restore()
def big(c,x,y,s,*a,**k): c.save(); c.translate(x,y); c.scale(s,s); c.translate(0,-FY); who(c,0,*a,**k); c.restore()
def cov(c):
    half(c,0,540,PALA[1]); half(c,540,1080,PALB[0])
    sh(c,poly([(531,-20),(549,-20),(549,1940),(531,1940)]),CR,10)
    big(c,215,1610,1.95,MOMP,dict(HIP,na=-38,ne=92,fa=-34,fe=88,lean=13,hd=12),'angry',mo=.7,r=5); big(c,880,1610,1.95,MOMP,dict(na=58,ne=30,fa=44,fe=36,lean=12,hd=12,nh=10,fh=-9),'warm',fl=-1,r=5,seed=1)
    c.save(); c.translate(540-522*1.9,1690-FY*1.9); c.scale(1.9,1.9); shards(c); c.restore(); big(c,540,1612,2.0,kid(6),dict(la=4,ra=4,hd=-6),'sad',v='f',ly=.4,r=6,seed=2)
    def t(c,s,y,z,col): f=ff(z); w_=f.measureText(s); z=min(z,z*900/w_); text(c,s,540,y,z,col,'montserrat')
    rawdrop(c,lambda c:c.drawPath(rr(40,300,1000,190,30),F(CR)),0,10,12,.35); t(c,'WHICH MOM',446,150,NV)
    c.save(); c.translate(540,590); c.rotate(-2); c.translate(-540,-590); rawdrop(c,lambda c:c.drawPath(rr(110,505,860,190,30),F(RED)),0,10,12,.35); t(c,'ARE YOU?',650,140,CR); c.restore()
    grainp(c)
q=skia.Surface(W,H); cov(q.getCanvas()); im=q.makeImageSnapshot(); im.save(sys.argv[1],skia.kPNG)
