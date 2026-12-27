from cast2 import *
import random as R_
def shelf(c,x,wd,seed,kind):
    r=R_.Random(seed); shp(c,rr(x,-560,wd,560,6),'#c9b18a',8,.10,0,(-10,0)); shp(c,rr(x+14,-546,wd-28,520,2),'#a88f66',5,.0); pal=['#e0533a','#ffd23f','#4b9bd8','#7a5fc0','#3fa35a','#f08a3c','#f4f1ea','#e97fa5']
    for y in (-420,-290,-160,-30):
        X=x+30
        while X<x+wd-66:
            q=r.choice(pal); k=r.choice(kind); h_=r.uniform(56,96); w_=r.uniform(44,74)
            if X+w_>x+wd-24: break
            if k=='box': shp(c,rr(X,y-h_,w_,h_,4),q,5,.16,.12,(-6,-6)); c.drawRect(skia.Rect.MakeLTRB(X+8,y-h_*.62,X+w_-8,y-h_*.34),F('#ffffff',.85))
            elif k=='bot': shp(c,sm([(X+4,y),(X+4,y-h_*.55),(X+w_*.32,y-h_*.78),(X+w_*.32,y-h_),(X+w_*.68,y-h_),(X+w_*.68,y-h_*.78),(X+w_-4,y-h_*.55),(X+w_-4,y)],True),q,5,.18,.15,(-6,-4)); shp(c,rr(X+w_*.28,y-h_-10,w_*.44,14,3),'#f4f1ea',4,0)
            elif k=='can': shp(c,rr(X,y-62,46,62,8),q,5,.18,.15,(-6,-4)); c.drawRect(skia.Rect.MakeLTRB(X+3,y-44,X+43,y-22),F('#ffffff',.85)); w_=46
            elif k=='fruit': [shp(c,ell(X+18+i*30,y-17-(24 if i==1 else 0),18,18),r.choice(['#e0533a','#f08a3c','#7dbb42','#ffd23f']),4,.2,.15,(-4,-4)) for i in (0,2,1)]; w_=84
            elif k=='ball': shp(c,ell(X+30,y-30,30,30),q,5,.2,.15,(-6,-6)); c.drawPath(sm([(X+4,y-38),(X+30,y-22),(X+56,y-38)]),S('#ffffff',7)); w_=62
            elif k=='bear': teddy(c,X+34,y-2,.52); w_=68
            X+=w_+r.uniform(6,16)
        shp(c,rr(x+4,y,wd-8,16,3),'#dcc7a0',5,.12,0,(0,-5))
def counter(c,ph=0):
    shp(c,rr(620,-176,440,176,8),'#4b8fd0',8,.15,.12,(-10,-12)); shp(c,rr(600,-200,480,30,6),'#3b434a',7,.1); shp(c,rr(900,-300,130,100,8),'#d6dce0',7,.15,.15); shp(c,rr(916,-286,98,50,4),'#7fe08a',5,0); [shp(c,rr(660+k*66,-246,50,46,5),q,5,.15) for k,q in enumerate(('#ffd23f','#e0533a','#7a5fc0'))]; c.drawLine(1000,-300,1000,-470,S(INK,20)); c.drawLine(1000,-300,1000,-470,S('#8a949c',10)); shp(c,rr(956,-556,88,88,14),'#ffd23f',7,.12); text(c,'1',1000,-490,64,INK,'montserrat')
IDLE=dict(na=10,na2=24,fa=-8,fa2=10)
def spot(c,x,t,k=1): u=.5+.5*math.sin(t*7); c.drawOval(skia.Rect.MakeLTRB(x-120*k,-20*k,x+120*k,20*k),S(INK,20)); c.drawOval(skia.Rect.MakeLTRB(x-120*k,-20*k,x+120*k,20*k),S(mix('#ffd83a','#fff6c0',u),11))
