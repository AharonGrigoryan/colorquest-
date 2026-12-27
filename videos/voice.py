import os, numpy as np, soundfile as sf, json, re, wave, pocketsphinx as ps
from kokoro_onnx import Kokoro
EP=os.environ['EP']; from lines import *; L=LN[EP]; import zlib
GS={0:[.10,.25],len(L)-1:[.30,.30]}; LG=.36; SR=24000
if EP=='g4': GS={0:[.20],1:[.28],2:[.26],3:[.16],4:[.14],5:[.20,.08]}; LG=.30
if EP=='leo': GS={0:[.12],1:[.18],2:[.18],3:[.12,.06],4:[.18,.0],5:[.22,.10],6:[.14],7:[.06],8:[.06,.04],11:[.14,.0]}; LG=.26
if __name__=='__main__':
    k=Kokoro('kokoro.onnx','voices.bin'); out=[np.zeros(int(.12*SR),np.float32)]; n=len(out[0]); T=[]; al=ps.Decoder(samprate=16000,loglevel='FATAL')
    for w,p in (('beep','B IY P'),('crosswalk','K R AO S W AO K'),('headphones','HH EH D F OW N Z'),('curb','K ER B'),('puppy','P AH P IY'),("mom's",'M AA M Z'),("grown-up's",'G R OW N AH P S'),('grownups','G R OW N AH P S'),('grownup','G R OW N AH P'),('cashier','K AE SH IH R'),('cashiers','K AE SH IH R Z')): al.lookup_word(w) is None and al.add_word(w,p,True)
    for i,(s,ss) in enumerate(L):
        row=[]
        for j,t in enumerate(ss):
            sp=t; vv,vs,vp=VO[EP][s]; cf=f'{EP}/c_{zlib.crc32((t+vv+str(vs)).encode())}.npy'; q=2**(vp/12)
            if os.path.exists(cf): a=np.load(cf)
            else: a,_=k.create(sp,voice=vv,speed=vs,lang='en-us'); np.save(cf,a)
            a=a/np.sqrt((a[np.abs(a)>.02]**2).mean())*.11; b=np.interp(np.arange(0,len(a),1.5),np.arange(len(a)),a); b=np.r_[np.zeros(1600),b,np.zeros(3200)]; raw=(np.clip(b,-1,1)*32000).astype('<i2').tobytes()
            c0=a; a=np.interp(np.arange(0,len(a),q),np.arange(len(a)),a) if q>1 else a
            words=t.split(); tk=[]; ow=[]
            for m,w in enumerate(words):
                z=re.sub(r"[^\w']",'',w).lower().replace("grownup's","grown-up's")
                for q_ in (['nine','one','one'] if z=='911' else [z]): tk.append(q_); ow.append(m)
            for z in tk: al.lookup_word(z) is None and print('MISSING',z)
            al.set_align_text(' '.join(tk)); al.start_utt(); al.process_raw(raw,full_utt=True); al.end_utt(); S=[x for x in al.seg() if x.word[0] not in '<[']; W=[None]*len(words)
            for x,m in zip(S,ow): u=[(x.start_frame/100-.1)/q+n/SR,((x.end_frame+1)/100-.1)/q+n/SR]; W[m]=u if W[m] is None else [W[m][0],u[1]]
            if None in W:
                print('ESTIMATED:',t); e_=np.where(np.abs(a)>.02)[0]; a0,a1=e_[0]/SR,e_[-1]/SR; cs=np.cumsum([0]+[len(x)+1 for x in words])/sum(len(x)+1 for x in words); W=[[n/SR+a0+(a1-a0)*cs[m],n/SR+a0+(a1-a0)*cs[m+1]] for m in range(len(words))]
            row+=[[w,round(u[0],3),round(u[1],3)] for w,u in zip(words,W)]; out.append(a.astype(np.float32)); n+=len(a)
            g=(GS.get(i,[.24]*9)[j] if j<len(ss)-1 else LG); out.append(np.zeros(int(g*SR),np.float32)); n+=int(g*SR)
        T.append(dict(s=s,w=row))
    if EP=='g4':
        r=T[5]['w']; i=[x[0] for x in r].index('hundred'); r[i-1:i+3]=[['101',r[i-1][1],r[i+2][2]]]
    o=np.concatenate(out); sf.write(EP+'/voice.wav',o,SR); json.dump(dict(T=T,end=n/SR-LG),open(EP+'/timing.json','w'))
    for r in T: print(r['s'],' '.join(f"{w}@{a:.2f}" for w,a,b in r['w']))
    d=ps.Decoder(samprate=16000,loglevel='FATAL'); print('len',n/SR,'peak',np.abs(o).max())
    for nm,sel in ((EP,lambda r:1),):
        for r_ in T:
            if sel(r_): x=o[int((r_['w'][0][1]-.1)*SR):int((r_['w'][-1][2]+.15)*SR)]; b=np.interp(np.arange(0,len(x),1.5),np.arange(len(x)),x); d.start_utt(); d.process_raw((np.clip(b*1.5,-1,1)*32000).astype('<i2').tobytes(),full_utt=True); d.end_utt(); print(nm,':',d.hyp().hypstr if d.hyp() else None)
