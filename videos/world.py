from cast import *
CE=-900; HX=1540
def stars_(c,x0,x1,y0,y1,n,seed=1,col='#fff6cf'):
    r=random.Random(seed); [c.drawCircle(r.uniform(x0,x1),r.uniform(y0,y1),r.uniform(2,5.5),F(col,r.uniform(.5,1))) for _ in range(n)]
def frame_win(c,x,y,w,h,night=1):
    shp(c,rr(x-w/2-18,y-18,w+36,h+36,6),'#f6efe0',7,.12,0,(-6,-8)); g=rr(x-w/2,y,w,h,2); shp(c,g,grad(y,y+h,'#16234f','#33508a') if night else grad(y,y+h,'#7cc8ee','#d6f0f7'),6,0); c.save(); c.clipPath(g,skia.ClipOp.kIntersect,True)
    if night: stars_(c,x-w/2,x+w/2,y,y+h,16,3); c.drawCircle(x+w*.2,y+h*.26,34,F('#fff2c2')); c.drawCircle(x+w*.2-14,y+h*.26-8,30,F('#1b2a5a'))
    else: c.drawPath(sm([(x-w,y+h),(x-w*.3,y+h*.62),(x+w*.2,y+h*.75),(x+w,y+h*.55),(x+w,y+h)],False),F('#6fb04a'))
    c.restore(); c.drawLine(x,y,x,y+h,S('#f6efe0',14)); c.drawLine(x,y+h*.5,x+0,y+h*.5,S(INK,1)); c.drawLine(x-w/2,y+h*.48,x+w/2,y+h*.48,S('#f6efe0',14)); c.drawPath(g,S(INK,6)); shp(c,rr(x-w/2-34,y+h+14,w+68,24,6),'#f6efe0',6,.15,0,(0,-8))
def curtains(c,x,y,w,h,col):
    c.drawLine(x-w/2-80,y-46,x+w/2+80,y-46,S(INK,18)); c.drawLine(x-w/2-80,y-46,x+w/2+80,y-46,S('#c99a5b',9))
    for s in (-1,1): shp(c,sm([(x+s*(w/2+74),y-46),(x+s*(w/2-30),y-46),(x+s*(w/2-4),y+h*.4),(x+s*(w/2+18),y+h+70),(x+s*(w/2+80),y+h+70),(x+s*(w/2+84),y+h*.3)],True),col,7,.18,.1,(-10,0)); [c.drawPath(sm([(x+s*(w/2+q),y-36),(x+s*(w/2+q+6),y+h*.5),(x+s*(w/2+q+8),y+h+60)]),S(mix(col,'#000000',.25),4)) for q in (24,50)]
def wood(y0,y1): return grad(y0,y1,'#c58d55','#a87040')
def house(c,night=1):
    # roof + attic
    c.save(); shp(c,poly([(-HX-150,CE-60),(0,CE-860),(HX+150,CE-60)]),'#a3432f',9,.0,tex=T_WOOD); shp(c,poly([(-HX+70,CE-66),(0,CE-740),(HX-70,CE-66)]),'#6b4a33',7,0,tex=T_WOOD)
    for x in range(-1300,1301,260): c.drawLine(x,CE-66,x,CE-66-min(640,(HX-90-abs(x))*.46),S(INK,34)); c.drawLine(x,CE-66,x,CE-66-min(640,(HX-90-abs(x))*.46),S('#b98552',22))
    shp(c,sm([(-1420,CE-60)]+[(x,CE-128-10*math.sin(x*.05)) for x in range(-1340,1341,90)]+[(1420,CE-60)],True),'#f2b7bd',6,.1)
    for x,w_,h_,q in ((-420,170,130,'#c79a62'),(-230,120,90,'#b98850'),(330,190,150,'#c79a62')): shp(c,rr(x,CE-128-h_,w_,h_,4),q,7,.18,.1); c.drawLine(x+w_/2,CE-128-h_,x+w_/2,CE-128,S('#8f6738',9))
    c.restore()
    # rooms
    for x0,x1,col,kind in ((-1500,-520,'#86b4dc','star'),(-480,480,'#ecd09c','stripe'),(520,1500,'#a9d3b4','tile')):
        c.save(); R0=skia.Rect.MakeLTRB(x0,CE,x1,0); c.clipRect(R0); c.drawRect(R0,F(col)); r=random.Random(int(x0))
        if kind=='stripe': [c.drawRect(skia.Rect.MakeLTRB(x,CE,x+38,0),F('#e3c186')) for x in range(int(x0),int(x1),96)]
        if kind=='star':
            for i in range(11):
                for j in range(8): X=x0+50+i*98+(j%2)*48; Y=CE+70+j*105; c.drawPath(poly([(X+math.cos(-math.pi/2+k*math.pi/5)*(13 if k%2==0 else 5.5),Y+math.sin(-math.pi/2+k*math.pi/5)*(13 if k%2==0 else 5.5)) for k in range(10)]),F('#a9cdea'))
        if kind=='tile': [c.drawLine(x,CE+0,x,0,S('#93c2a1',4)) for x in range(int(x0),int(x1),98)]; [c.drawLine(x0,y,x1,y,S('#93c2a1',4)) for y in range(CE,0,98)]
        c.drawRect(R0,skia.Paint(Shader=grad(CE,0,('#000000',.16),('#000000',0),('#000000',.05)))); c.restore(); shp(c,rr(x0,-46,x1-x0,46,0),'#f3ecdc',6,.12,0,(0,-10)); shp(c,rr(x0,CE,x1-x0,24,0),'#f3ecdc',6,.12,0,(0,-8))
    [c.drawRect(skia.Rect.MakeLTRB(x,CE,x+40,0),F('#b79f78')) for x in (-520,480)]
    # bedroom
    curtains(c,-850,-660,250,330,'#f0a03c'); frame_win(c,-850,-660,250,330,night)
    shp(c,rr(-1476,-330,42,330,10),'#b97b45',7,.2,.1,(-8,0),T_WOOD); shp(c,rr(-1130,-210,36,210,10),'#b97b45',7,.2,.1,(-8,0),T_WOOD); shp(c,rr(-1450,-140,340,62,8),'#a86b39',7,.2,0,(0,-12),T_WOOD); shp(c,rr(-1440,-196,328,72,22),'#fbf6ea',7,.10,0,(0,-12)); shp(c,rr(-1436,-246,110,64,26),'#ffffff',6,.12,0,(-6,-10))
    shp(c,rr(-1440,-810,190,140,6),'#f7e7b8',7,.08); shp(c,poly([(-1410,-700),(-1370,-770),(-1330,-700)]),'#e0533a',5,0); shp(c,ell(-1295,-745,20,20),'#ffd23f',5,0); shp(c,ell(-880,8,230,15),'#e98a7a',6,.1)
    shp(c,rr(-1070,-92,130,92,8),'#e0533a',7,.2,.15,(-8,-8)); shp(c,ell(-1036,-108,26,26),'#ffd23f',6,.2); shp(c,poly([(-1004,-92),(-1004,-140),(-956,-140),(-956,-92)]),'#4b9bd8',6,.18)
    # hall
    shp(c,rr(-30,-650,300,650,6),'#f6efe0',7,.1); 
    for x,y,w_,h_,q in ((-330,-640,130,160,'#7fb2c9'),(-180,-600,100,120,'#e39a62')): shp(c,rr(x,y,w_,h_,4),'#8a5a34',6,.15); shp(c,rr(x+14,y+14,w_-28,h_-28,2),q,4,0); c.drawPath(sm([(x+16,y+h_-22),(x+w_*.4,y+h_*.5),(x+w_*.6,y+h_*.66),(x+w_-16,y+h_*.42)]),S('#ffffff',5,.8))
    shp(c,rr(-370,-190,190,20,5),'#a86b39',7,.15,0,(0,-6),T_WOOD); [shp(c,rr(q,-170,18,170,3),'#a86b39',6,.15) for q in (-356,-212)]; shp(c,poly([(-310,-190),(-320,-250),(-250,-250),(-260,-190)]),'#5f8fc4',6,.18); [SQL.draw(c,-285+a,-290+b,.38,None,an) for a,b,an in ((-34,0,-24),(34,-4,22),(0,-36,0))]
    [c.drawLine(q,-560,q,-520,S(INK,12)) for q in (340,400,460)]; shp(c,sm([(316,-520),(360,-524),(384,-380),(376,-300),(304,-300),(298,-380)],True),'#c94f43',6,.2); shp(c,sm([(400,-520),(440,-524),(458,-400),(450,-350),(392,-350),(386,-400)],True),'#4b7f5c',6,.2); shp(c,ell(120,8,190,13),'#7d9c54',6,.1)
    # kitchen
    [shp(c,rr(x,CE+90,176,200,6),'#f4f1ea',7,.10,0,(-8,-8)) or c.drawCircle(x+150,CE+250,7,F(INK)) for x in (560,742)]; shp(c,poly([(930,CE+60),(1190,CE+60),(1160,CE+210),(1220,CE+290),(900,CE+290),(960,CE+210)]),'#b9c4cb',7,.18,.15)
    [shp(c,rr(x,-262,176,262,4),'#f4f1ea',7,.10,0,(-8,-8)) or c.drawCircle(x+150,-200,7,F(INK)) for x in (560,742)]; shp(c,rr(540,-284,392,28,5),'#8d6b4b',7,.15); shp(c,rr(940,-270,240,270,8),'#dfe5e9',7,.15,.1); shp(c,rr(966,-190,188,130,8),'#3b434a',6,.1); [shp(c,ell(975+k*56,-232,14,14),'#3b434a',4,0) for k in range(4)]; shp(c,rr(936,-284,248,18,4),'#4a5258',6,0); shp(c,rr(1240,-600,220,600,16),'#d7e6ec',8,.14,.2,(-14,-8)); c.drawLine(1242,-380,1458,-380,S(INK,7)); c.drawLine(1266,-440,1266,-520,S(INK,12)); c.drawLine(1266,-340,1266,-240,S(INK,12))
    shp(c,poly([(990,-318),(1130,-318),(1118,-286),(1002,-286)]),'#4a4f55',6,.15); c.drawLine(1130,-306,1204,-318,S(INK,16))
    if not night: shp(c,sm([(1000,-318),(1040,-340),(1090,-338),(1120,-318)],True),'#ffd87a',5,.1)
    # slabs and walls
    shp(c,rr(-HX,0,2*HX,40,0),'#c58d55',8,.15,.15,(0,-10),T_WOOD); shp(c,rr(-HX,40,2*HX,84,0),'#d9cdb8',8,.0); [shp(c,rr(x,44,40,78,2),'#b98552',5,.15,0,(-6,0),T_WOOD) for x in range(-HX+20,HX-30,154)]
    shp(c,rr(-HX,CE-66,2*HX,66,0),'#efe3cd',8,.08); 
    for x in (-HX,HX-40): shp(c,rr(x,CE-60,40,CE*-1+100,0),'#d98d63',8,.12,0,(-8,0),T_CLAY)
    for x in (-520,480): shp(c,rr(x,CE,40,280,0),'#efdcc0',8,.10,0,(-8,0))
    for x in (-HX+30,-520,480,HX-150): shp(c,rr(x,124,120,120,2),'#a9a49a',7,.15,0,(-8,-8),T_CLAY)
HN=Spr(3560,2300,1780,1960,lambda c:house(c,1),1.0); HD=Spr(3560,2300,1780,1960,lambda c:house(c,0),1.0)
SO=Spr(3000,1640,1500,40,soil,1.0); BGD=Spr(3000,1760,1500,1700,backdrop,.8,3); ED=Spr(3000,120,1500,90,edge,1.0); CLD=Spr(500,300,250,150,cloud)
def nightyard(c):
    c.drawRect(skia.Rect.MakeLTRB(-1800,-3200,1800,60),skia.Paint(Shader=grad(-2600,-200,'#0d1640','#1d2f6b','#3d5796'))); stars_(c,-1800,1800,-3100,-900,240,5); r=random.Random(3)
    for i in range(30): x=-1800+i*126; shp(c,blob(x,-420+r.uniform(-60,40),r.uniform(130,200),11,.14,.95,r),r.choice(['#1d3f47','#234a50','#1a3840']),6,.2,.05,(-26,-22),ink='#0a1424')
    c.drawRect(skia.Rect.MakeLTRB(-1800,-260,1800,60),skia.Paint(Shader=grad(-260,40,'#2b5a45','#3a7350')))
    for k in range(420): y=-250+240*(k/420)**.9; tuft(c,r.uniform(-1800,1800),y,.4+.7*k/420,r,['#3b7a50','#4a8d58','#2d6344'])
NY=Spr(3600,3260,1800,3200,nightyard,.6); 
def moon(c): c.drawCircle(0,0,190,F('#fff2c2',.10)); c.drawCircle(0,0,140,F('#fff2c2',.14)); shp(c,ell(0,0,96,96),'#fff2c2',6,.10,0,(-16,-12),ink='#b9a566'); [c.drawOval(skia.Rect.MakeLTRB(x-r_,y-r_*.8,x+r_,y+r_*.8),F('#e6d397')) for x,y,r_ in ((-30,-24,18),(28,18,24),(-20,40,12),(40,-38,10))]
MOON=Spr(400,400,200,200,moon); EDN=skia.ColorFilters.Blend(C('#6f86b8'),skia.BlendMode.kModulate)
def facade(c):
    shp(c,poly([(-700,-640),(-560,-1030),(560,-1030),(700,-640)]),'#a3432f',9,.15,.05,(-10,-30),T_WOOD); [c.drawLine(-690+j*16,-650-j*48,690-j*16,-650-j*48,S('#6e2a1c',5,.7)) for j in range(1,8)]; shp(c,rr(300,-1180,120,220,4),'#9a5a45',8,.2,0,(-14,0),T_CLAY)
    shp(c,rr(-620,-640,1240,640,0),'#e9dcc3',9,.10,0,(0,-16)); [c.drawLine(-616,y,616,y,S('#cbbb9b',4)) for y in range(-600,0,42)]
    for x in (-390,390): shp(c,rr(x-118,-500,236,276,6),'#f8f3e6',8,.12); shp(c,rr(x-98,-480,196,236,2),grad(-480,-244,'#5a3b33','#c9692f','#ffb347'),6,0); c.drawLine(x,-480,x,-244,S('#f8f3e6',12)); shp(c,rr(x-134,-226,268,26,5),'#f8f3e6',7,.15)
    shp(c,rr(-130,-560,260,560,6),'#f8f3e6',8,.12); shp(c,rr(-104,-536,208,536,2),grad(-536,0,'#38323a','#7a4a34','#d9803a'),7,0); shp(c,rr(-190,-26,380,40,6),'#b7b0a4',8,.2,0,(0,-12),T_CLAY)
FC=Spr(1500,1260,750,1210,facade,1.15)
def tree(c):
    shp(c,sm([(-70,10),(-46,-160),(-60,-420),(-170,-560),(-110,-590),(-30,-500),(20,-620),(70,-600),(50,-470),(150,-560),(180,-520),(64,-380),(58,-160),(92,10)],True),'#8a5a34',9,.22,.1,(-22,0),T_WOOD); r=random.Random(8); q=[(-230,-640,170),(-90,-800,200),(120,-810,200),(260,-650,170),(20,-640,190),(-10,-930,150)]
    [c.drawCircle(x,y,R_,S(INK,18)) for x,y,R_ in q]; [c.drawCircle(x,y,R_,F('#4c9a48')) for x,y,R_ in q]; [c.drawCircle(x-26,y-30,R_*.72,F('#62b356')) for x,y,R_ in q]
    for _ in range(46): x,y,R_=r.choice(q); a=r.random()*6.28; d=R_*r.uniform(0,.8); c.drawArc(skia.Rect.MakeLTRB(x+math.cos(a)*d-20,y+math.sin(a)*d-14,x+math.cos(a)*d+20,y+math.sin(a)*d+14),20,140,False,S('#2f6e34',6))
TREE=Spr(960,1160,480,1120,tree,1.1)
def mailbox(c): shp(c,rr(-13,-240,26,250,3),'#b98552',7,.2,0,(-6,0),T_WOOD); p=skia.Path(); p.moveTo(-92,-232); p.lineTo(-92,-292); p.cubicTo(-92,-352,-30,-352,-30,-352); p.lineTo(92,-352); p.lineTo(92,-232); p.close(); shp(c,p,'#4b8fd0',8,.18,.15,(-10,-10)); c.drawLine(62,-300,62,-392,S(INK,14)); c.drawLine(62,-300,62,-392,S('#e0402f',8)); shp(c,rr(62,-396,42,28,3),'#e0402f',6,0)
