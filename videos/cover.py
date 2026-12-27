from leo import *
from PIL import Image
q=skia.Surface(1080,1920); c=q.getCanvas(); K=Cam(0,1.0,8,1000,900); aisle(c,K,12,set(),hw=1.75,i0=i0(K),t=0)
c.drawRect(skia.Rect.MakeWH(1080,1920),skia.Paint(Shader=grad(0,1920,('#03090d',.55),('#03090d',.10),('#03090d',.35))))
for x,dz,s_,v in ((-.55,8.5,1,'b'),(.62,7.2,3,'f'),(-1.15,4.3,0,'f'),(1.18,3.9,4,'f')): at(c,K,x,8+dz,ST[s_],v=v,wk=0,k=.96,rim=1.3,fog=.05)
f=skia.Font(FONT['anton'],560); f.setEdging(skia.Font.Edging.kAntiAlias); s='LOST'; f.setSize(560*1000/f.measureText(s)); print('size',f.getSize()); wd=f.measureText(s); b=skia.TextBlob(s,f); x,y=540-wd/2,830
c.drawTextBlob(b,x,y+14,FB('#000000',.9,30)); c.drawTextBlob(b,x+8,y+12,F('#7a1c12')); p=skia.Paint(AntiAlias=True,Shader=grad(y-430,y,'#ff7a5e','#ff4632')); c.drawTextBlob(b,x,y,p)
glow(c,540,1050,620,.42,'#ffc27a'); S_=11.2; hy=1000; fig(c,540,hy+(LEO['H']-LEO['r']*1.06)*S_,S_,LEO,v='f',wk=0,ex='scared',lx=.75,ly=-.1,mo=0,sh=0,rim=1,P=dict(hd=2))
c.drawRect(skia.Rect.MakeLTRB(0,1150,1080,1920),skia.Paint(Shader=grad(1150,1920,('#03090d',0),('#03090d',.78),('#03090d',.96))))
def line(s,y,size,col,box=None):
    f=skia.Font(FONT['montserrat'],size); f.setEdging(skia.Font.Edging.kAntiAlias); w_=f.measureText(s); b=skia.TextBlob(s,f)
    if box: c.drawPath(rr(540-w_/2-34,y-size*.90,w_+68,size*1.24,22),FB('#000000',.6,18)); c.drawPath(rr(540-w_/2-34,y-size*.90,w_+68,size*1.24,22),F(box))
    else: c.drawTextBlob(b,540-w_/2,y+4,FB('#000000',.95,14))
    c.drawTextBlob(b,540-w_/2,y,F(col))
line('What should he',1375,102,'#ffffff'); line('do first?',1510,124,'#10202a','#f7b93c')
post(c,0,v=.8,g=.03); im=Image.fromarray(q.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).convert('RGB'); im.save('leo/cover.png')
o=Image.new('RGB',(1500,960),'white'); o.paste(im.resize((540,960),Image.LANCZOS),(0,0)); g=im.crop((0,240,1080,1680)); o.paste(g.resize((540,720),Image.LANCZOS),(570,0)); o.paste(g.resize((180,240),Image.LANCZOS),(1140,0)); o.paste(im.crop((0,420,1080,1500)).resize((180,180),Image.LANCZOS),(1140,270)); o.save('leo/cp.png')
