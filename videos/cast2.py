from kit import *
DAYK={**KID,'bot':'#3f5f9e','foot':'#d2483a'}; STAFF={**MOM,'hair':'#d9a441','top':'#3fa35a','bot':'#4a4f63','star':2,'foot':'#f4f1e8','skin':'#f2be98'}; STAFM={**DAD,'ht':'man','hair':'#2b1d15','top':'#3fa35a','bot':'#4a4f63','star':2,'skin':'#c98a5e'}
L2={**MOM,'hair':'#c2562e','top':'#e8a13a','bot':'#7a5a3a','skin':'#f4cba6'}; L3={**MOM,'hair':'#22181a','top':'#4b8fd0','bot':'#2f4d78','skin':'#b87a52'}; L4={**MOM,'hair':'#b9b4b0','top':'#d2698a','bot':'#8a4660','skin':'#f0c4a0'}
MANN={**DAD,'ht':'man','hair':'#b98a4a','top':'#4a78b8','bot':'#8a7a5e','skin':'#f2c39c'}
def eyes(c,x,y,s,look=0,mood=0,talk_=0,my=48,gap=34,brow=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    for q in (-gap,gap): shp(c,ell(q,0,24,28),'#ffffff',5,0); c.drawOval(skia.Rect.MakeLTRB(q-11+look*8,-14,q+11+look*8,18),F(INK)); c.drawCircle(q+4+look*8,-5,5,F('#ffffff')); u=-1 if q<0 else 1; brow and c.drawLine(q-20,-38+u*mood*7,q+20,-38-u*mood*7,S(INK,7))
    m=3+talk_*20
    if talk_<.08: c.drawPath(sm([(-18,my-3),(0,my+9),(18,my-3)]),S(INK,6))
    else: shp(c,ell(0,my+4,20+talk_*4,m*.62+3),'#8f2a26',5,0)
    c.restore()
def carty(c,x,y,s,t,talk_=0,look=0,mood=0,fl=1,arm=0):
    c.save(); c.translate(x,y+4*math.sin(t*5)*s*.5); c.scale(s*fl,s)
    for q in (-84,84): c.drawLine(q*.8,-70,q,-26,S(INK,22)); c.drawLine(q*.8,-70,q,-26,S('#9aa7b0',11)); shp(c,ell(q,-18,20,20),'#3b434a',6,.1); shp(c,ell(q,-18,7,7),'#c9d2d8',3,0)
    shp(c,rr(-104,-86,208,20,8),'#9aa7b0',6,.15); p=sm([(-150,-300),(150,-300),(112,-92),(-112,-92)],True); p=poly([(-156,-300),(156,-300),(116,-88),(-116,-88)]); shp(c,p,'#e8553f',8,.14,.15,(-12,-10)); c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True)
    [c.drawLine(k*34,-300,k*26,-88,S('#b93a2e',5)) for k in range(-5,6)]; [c.drawLine(-160,k,160,k,S('#b93a2e',5)) for k in (-262,-222,-182,-142,-108)]; c.restore(); shp(c,rr(-168,-318,336,26,12),'#c9d2d8',7,.15,.2,(0,-7)); c.drawLine(-150,-306,-206,-352,S(INK,26)); c.drawLine(-150,-306,-206,-352,S('#3b434a',14)); shp(c,rr(-104,-280,208,150,40),'#ffe9b8',7,.10,0,(-8,-10)); eyes(c,0,-222,.95,look*fl,mood,talk_,46)
    c.restore()
def bubble(c,x,y,s,k=1,size=64,bg='#ffffff',fg=INK,tail=(-60,90),lines=None):
    if k<=.02: return
    L=lines or [s]; f=skia.Font(FONT['montserrat'],size); w_=max(f.measureText(q) for q in L)+size*1.3; h_=size*(1.18*len(L)+.85); c.save(); c.translate(x,y); c.scale(k,k); tx,ty=tail; sg=1 if ty>0 else -1; P=skia.Path(); P.addRoundRect(skia.Rect.MakeLTRB(-w_/2,-h_/2,w_/2,h_/2),44,44); q=max(-w_/2+60,min(w_/2-60,tx*.5)); T=poly([(q-26,sg*(h_/2-14)),(tx,sg*(h_/2)+ty),(q+26,sg*(h_/2-14))]); P=skia.Op(P,T,skia.PathOp.kUnion_PathOp); shp(c,P,bg,9,.07,0,(0,-8))
    for i,q in enumerate(L): text(c,q,0,-h_/2+size*(1.28+1.18*i),size,fg,'montserrat')
    c.restore()
def lens2(c,x,y,r,k,fn,bg='#9ec3e6'):
    if k<=.02: return
    c.save(); c.translate(x,y); c.scale(k,k); c.drawCircle(0,0,r,S(INK,40)); c.save(); c.clipPath(ell(0,0,r-4,r-4),skia.ClipOp.kIntersect,True); c.drawPaint(F(bg)); fn(c); c.restore(); c.drawCircle(0,0,r,S('#ffffff',22)); c.restore()
def car(c,x,y,s,col,t=0,fl=1,v=0,driver=None,a=1,drv=None):
    c.save(); c.translate(x,y); c.scale(s*fl,s); b=2*math.sin(t*30)*(1 if v else 0)
    if a<1: c.saveLayerAlpha(None,int(255*a))
    c.drawOval(skia.Rect.MakeLTRB(-240,-10,240,14),F('#000000',.22)); c.save(); c.translate(0,b)
    body_=sm([(-228,-40),(-236,-104),(-200,-132),(-150,-140),(-96,-214),(-10,-228),(70,-214),(128,-142),(206,-124),(236,-96),(232,-40)],True); body_=poly([(-232,-38),(-236,-112),(-216,-136),(-150,-144),(-104,-212),(-80,-226),(52,-226),(80,-214),(138,-144),(214,-126),(236,-100),(234,-38)]); shp(c,body_,col,9,.18,.18,(-10,-16))
    shp(c,poly([(-128,-146),(-90,-204),(-22,-204),(-22,-146)]),'#bfe6f5',6,.12); shp(c,poly([(0,-146),(0,-204),(52,-204),(68,-196),(110,-146)]),'#bfe6f5',6,.12)
    if drv: c.save(); c.clipPath(poly([(0,-146),(0,-204),(52,-204),(68,-196),(110,-146)]),skia.ClipOp.kIntersect,True); c.translate(42,-160); c.scale(.42,.42); head(c,drv[0],drv[1],t); c.restore()
    c.drawLine(-11,-140,-11,-48,S(mix(col,'#000000',.35),5)); c.drawLine(12,-112,40,-112,S(INK,8)); shp(c,ell(222,-98,12,16),'#fff3b0',5,0); shp(c,rr(-240,-112,14,30,4),'#d2281e',5,0); shp(c,rr(-244,-52,488,18,8),mix(col,'#000000',.35),6,0); c.restore()
    for q in (-138,142): shp(c,ell(q,-36,42,42),'#33363c',7,.12); shp(c,ell(q,-36,20,20),'#d6dce0',5,.1); an=x/42/s*fl; [c.drawLine(q,-36,q+math.cos(an+k*2.09)*17,-36+math.sin(an+k*2.09)*17,S('#6d757c',5)) for k in range(3)]
    if a<1: c.restore()
    c.restore()
def notes(c,x,y,t,n=3,col='#ffffff'):
    for i in range(n): u=(t*.6+i/n)%1; X=x+40*math.sin(u*6+i*2)+i*30; Y=y-u*220; a=math.sin(math.pi*u); c.drawLine(X+13,Y,X+13,Y-52,S(INK,11,a)); c.drawLine(X+13,Y-52,X+34,Y-42,S(INK,13,a)); c.drawOval(skia.Rect.MakeLTRB(X-17,Y-12,X+17,Y+12),F(col,a)); c.drawOval(skia.Rect.MakeLTRB(X-17,Y-12,X+17,Y+12),S(INK,5,a)); c.drawLine(X+13,Y,X+13,Y-52,S(col,5,a))
def heart(c,x,y,s,a=1,col='#ff5a6a'):
    if s<=.02: return
    c.save(); c.translate(x,y); c.scale(s,s); p=skia.Path(); p.moveTo(0,36); p.cubicTo(-70,-10,-44,-58,0,-24); p.cubicTo(44,-58,70,-10,0,36); shp(c,p,col,8,.15,.1,(-6,-6),a=a); c.restore()
def soilg(c): SO.draw(c,0,26,1.22,1.22)
