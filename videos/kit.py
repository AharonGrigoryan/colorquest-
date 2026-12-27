import os
from world import *; from ktiming import *; import wave,soundfile as sf
_v,_sr=sf.read(EP+'/voice.wav') if os.path.exists(EP+'/voice.wav') else (np.zeros(48000),48000); _h=_sr//30; ENV=np.array([np.sqrt((_v[i:i+_h]**2).mean()) if i<len(_v) else 0 for i in range(0,int(DUR*_sr)+_sr,_h)]); ENV=np.clip(ENV/.13,0,1)
def talk(t): i=int(t*30); return float(ENV[min(i,len(ENV)-1)])
def cam(c,cx,cy,z): c.translate(540,960); c.scale(z,z); c.translate(-cx,-cy)
def pill(c,s,x,y,size,bg='#fff4d6',fg='#23150e',a=1,k=1):
    if k<=.02: return
    f=skia.Font(FONT['montserrat'],size); w_=f.measureText(s); c.save(); c.translate(x,y); c.scale(k,k); shp(c,rr(-w_/2-size*.7,-size*.95,w_+size*1.4,size*1.75,size*.5),bg,7,.10,0,(0,-8),a=a); text(c,s,0,size*.30,size,fg,'montserrat',a=a); c.restore()
def xmark(c,x,y,s,a=1):
    if s<2: return
    for q,wd in ((INK,s*.44),('#e63a2e',s*.28)): c.drawLine(x-s,y-s,x+s,y+s,S(q,wd,a)); c.drawLine(x+s,y-s,x-s,y+s,S(q,wd,a))
def check(c,x,y,s):
    if s<2: return
    shp(c,ell(x,y,s,s),'#3fae4f',max(3,s*.1),.15,.15,(-s*.1,-s*.1)); c.drawPath(poly([(x-s*.45,y+s*.02),(x-s*.1,y+s*.38),(x+s*.5,y-s*.36)],False),S('#ffffff',s*.24))
def arrow(c,P,g,col='#46c35a',w_=40):
    P=crv(P,60); n=max(2,int(len(P)*cl(g))); 
    if g<=.03: return
    q=[tuple(map(float,p)) for p in P[:n]]; dx,dy=q[-1][0]-q[max(0,n-5)][0],q[-1][1]-q[max(0,n-5)][1]; a=math.degrees(math.atan2(dy,dx)); body_=poly(q,False); h=poly([(-w_*.2,-w_*1.25),(w_*1.7,0),(-w_*.2,w_*1.25)])
    c.drawPath(body_,S(INK,w_+16)); c.save(); c.translate(*q[-1]); c.rotate(a); c.drawPath(h,S(INK,16)); c.restore(); c.drawPath(body_,S(col,w_)); c.save(); c.translate(*q[-1]); c.rotate(a); c.drawPath(h,F(col)); c.restore()
def glow(c,x,y,r,a,col='#ff8a2a'): c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,Shader=radial(x,y,r,(col,a),(col,a*.4),(col,0)),BlendMode=skia.BlendMode.kPlus))
def pop_(t,t0,d=.32,k=1.9): return max(0,back((t-t0)/d,k)) if t>t0 else 0
G={}
def caption(c,t):
    for a,b,ws,sp_ in CAPS:
        if a<=t<b:
            k=lerp(.72,1,back(lin(a,a+.13,t),2.4)) if t<a+.13 else 1; f=skia.Font(FONT['anton'],148); s=' '.join(ws).upper(); wd=f.measureText(s); k*=min(1,940/wd); c.save(); c.translate(540,1430); c.scale(k,k); x=-wd/2; sp=f.measureText(' '); c.drawTextBlob(skia.TextBlob(s,f),x+5,62,S('#000000',34)); base='#ffffff' if sp_=='H' else '#ffe27a'
            for q in ws: c.drawTextBlob(skia.TextBlob(q.upper(),f),x,54,F(HL.get(norm(q),base))); x+=f.measureText(q.upper())+sp
            c.restore(); return
VG=skia.Paint(Shader=skia.GradientShader.MakeRadial(center=(540,900),radius=1250,colors=[C('#000000',0),C('#000000',0),C('#000000',.30)],positions=[0,.62,1]))
def frame(c,t):
    SC=G['SC']; CUT=G['CUT']; i=max(k for k in range(len(SC)) if LS[k]<=t+1e-6); u=min([t-x for x in [LS[i]]+CUT if t>=x]); c.save()
    if t>.3 and u<.16: z=1+.10*(1-eout(u/.16)); c.translate(540,900); c.scale(z,z); c.translate(-540,-900)
    z=1+.011*min(u,5); c.translate(540,1000); c.scale(z,z); c.translate(-540,-1000); SC[i](c,t); c.restore()
    if t>.3 and u<.07: c.drawRect(skia.Rect.MakeWH(W,H),F('#ffffff',.30*(1-u/.07)))
    c.drawRect(skia.Rect.MakeWH(W,H),VG); caption(c,t)
def run(SC,CUT=()):
    G['SC']=SC; G['CUT']=list(CUT)
    import sys,subprocess
    m=sys.argv[1]
    if m=='st':
        from PIL import Image; ts=[float(x) for x in sys.argv[3:]]; o=Image.new('RGB',(432*len(ts),768))
        for k,t in enumerate(ts): q=skia.Surface(W,H); frame(q.getCanvas(),t); o.paste(Image.fromarray(q.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).convert('RGB').resize((432,768)),(432*k,0))
        o.save(sys.argv[2])
    else:
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgba -s {W}x{H} -r 30 -i - -c:v libx264 -preset fast -crf 19 -maxrate 12M -bufsize 20M -pix_fmt yuv420p -profile:v high -threads 1 {out}'.split(),stdin=subprocess.PIPE); q=skia.Surface(W,H); c=q.getCanvas()
        for f in range(a,b): c.save(); frame(c,f/30); c.restore(); p.stdin.write(q.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
        p.stdin.close(); sys.exit(p.wait())
