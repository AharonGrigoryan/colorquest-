from pup import *
from PIL import Image
q=skia.Surface(1080,1920); c=q.getCanvas(); park(c,Cam(0,1.15,1.0,1000,830),11.0,1); c.drawRect(skia.Rect.MakeWH(1080,1920),skia.Paint(Shader=grad(0,1920,('#03090d',.45),('#03090d',.05),('#03090d',.35))))
glow(c,830,900,520,.35,'#8fc6d0'); fig(c,862,1490,4.35,MAN,v='f',wk=0,k=.985,sh=0,rim=1.6,P=dict(la=10,ra=6,re=8,rw=1.7)); HM=HP[1]
f=skia.Font(FONT['anton'],300); f.setEdging(skia.Font.Edging.kAntiAlias); s='TRICKED?'; f.setSize(300*1010/f.measureText(s)); wd=f.measureText(s); b=skia.TextBlob(s,f); x,y=540-wd/2,690; print('size',f.getSize())
c.drawTextBlob(b,x,y+12,FB('#000000',.9,26)); c.drawTextBlob(b,x+7,y+10,F('#3a1f78')); c.drawTextBlob(b,x,y,skia.Paint(AntiAlias=True,Shader=grad(y-340,y,'#d9c2ff','#a274ff')))
glow(c,430,1040,560,.42,'#c9a8ff'); s_=11.4; fig(c,430,hm(MIA,s_,1010),s_,MIA,v='f',wk=0,ex='worry',lx=.75,ly=-.05,sh=0,rim=1,P=dict(hd=3)); h=(872,1075); X,Y=430,1330
c.drawRect(skia.Rect.MakeLTRB(0,1150,1080,1920),skia.Paint(Shader=grad(1150,1920,('#03090d',0),('#03090d',.80),('#03090d',.96))))
leash(c,HM,170,5,9,s=.95)
def line(s,y,size,col,box=None):
    f=skia.Font(FONT['montserrat'],size); f.setEdging(skia.Font.Edging.kAntiAlias); w_=f.measureText(s); b=skia.TextBlob(s,f)
    if box: c.drawPath(rr(540-w_/2-34,y-size*.90,w_+68,size*1.24,22),FB('#000000',.6,18)); c.drawPath(rr(540-w_/2-34,y-size*.90,w_+68,size*1.24,22),F(box))
    else: c.drawTextBlob(b,540-w_/2,y+4,FB('#000000',.95,14))
    c.drawTextBlob(b,540-w_/2,y,F(col))
line('Would your',1400,100,'#ffffff'); line('daughter go?',1530,112,'#10202a','#f7b93c')
post(c,0,v=.8,g=.03); im=Image.fromarray(q.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).convert('RGB'); im.save('pup/cover.png')
o=Image.new('RGB',(1300,960),'white'); o.paste(im.resize((540,960),Image.LANCZOS),(0,0)); g=im.crop((0,240,1080,1680)); o.paste(g.resize((405,540),Image.LANCZOS),(570,0)); o.paste(g.resize((180,240),Image.LANCZOS),(1000,0)); o.paste(im.crop((0,420,1080,1500)).resize((180,180),Image.LANCZOS),(1000,270)); o.save('pup/cp.png')
