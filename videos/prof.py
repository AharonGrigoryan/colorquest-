from leo import *
from PIL import Image
import cine; cine.EX.update(smile=(6,7,1.02,17,0),grin=(6,8,1.02,17,.62))
def img(q): return Image.fromarray(q.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).convert('RGB')
def avatar(kind):
    q=skia.Surface(1080,1080); c=q.getCanvas()
    if kind=='dark':
        BGC.draw(c,-80,-420,1.12); c.drawPaint(F('#0b2a36',.45)); glow(c,540,520,620,.55,'#ffb45a'); bokeh(c,2.0,1,14,5)
    else:
        c.drawPaint(skia.Paint(Shader=radial(540,520,760,'#3fc4b4','#1f9aa0','#0f6a7c')))
        for i in range(18): a=i*20; c.drawPath(poly([(540,540),(540+1100*cs(a),540+1100*sn(a)),(540+1100*cs(a+9),540+1100*sn(a+9))]),F('#ffffff',.07))
    for sp,x,y,s,ex,lx,hd,fl in ((MIA,738,590,12.1,'grin',-.35,-5,1),(LEO,372,500,12.6,'smile',.35,4,1)):
        yy=y+(sp['H']-sp['r']*1.06)*s; c.save(); fig(c,x,yy,s,sp,v='f',wk=0,ex=ex,lx=lx,sh=0,rim=.7,P=dict(hd=hd)); c.restore()
    if kind=='dark': c.drawRect(skia.Rect.MakeWH(1080,1080),skia.Paint(Shader=skia.GradientShader.MakeRadial(center=(540,540),radius=620,colors=[C('#02070b',0),C('#02070b',0),C('#02070b',.45)],positions=[0,.72,1])))
    return img(q)
def sheet():
    q=skia.Surface(1600,1000); c=q.getCanvas(); c.drawPaint(skia.Paint(Shader=grad(0,1000,'#17333f','#2b5563','#1a3844'))); c.drawRect(skia.Rect.MakeLTRB(0,800,1600,1000),F('#122a34',.6)); glow(c,400,480,520,.25,'#ffcf8a'); glow(c,1200,480,520,.25,'#c9a8ff')
    for sp,x0,nm,col,sub in ((LEO,400,'Leo, 8','#f7b93c','careful, thinks first'),(MIA,1200,'Mia, 6','#b893ff','brave, asks a lot')):
        fig(c,x0-250,830,4.6,sp,v='s',ph=1.1,ex='happy'); fig(c,x0,845,4.8,sp,v='f',wk=0,ex='smile' if sp is LEO else 'grin',P=dict(ra=14,la=14)); fig(c,x0+245,830,4.6,sp,v='b',wk=0); text(c,nm,x0,108,72,col,'montserrat'); text(c,sub,x0,160,32,'#dbe9ec','montserrat')
    return img(q)
A,B,Sx=avatar('dark'),avatar('light'),sheet(); A.save('leo/av_dark.png'); B.save('leo/av_light.png'); Sx.save('leo/heroes.png')
from PIL import ImageDraw
def circ(im,n):
    im=im.resize((n,n),Image.LANCZOS); m=Image.new('L',(n*4,n*4),0); ImageDraw.Draw(m).ellipse((0,0,n*4,n*4),fill=255); o=Image.new('RGB',(n,n),'white'); o.paste(im,(0,0),m.resize((n,n),Image.LANCZOS)); return o
T_=Image.new('RGB',(1500,1300),'white')
for k,im in enumerate((A,B)): T_.paste(circ(im,520),(20+k*560,20)); T_.paste(circ(im,110),(1160+k*150,60)); T_.paste(circ(im,56),(1186+k*150,220))
T_.paste(Sx.resize((1100,688),Image.LANCZOS),(20,580)); T_.save('leo/pv.png')
