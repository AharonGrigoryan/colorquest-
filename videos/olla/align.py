import wave,re,json,os,numpy as np,pocketsphinx as ps
from timing import WORDS
w=wave.open('v16.wav'); raw=w.readframes(w.getnframes()); dur=w.getnframes()/16000
SP={"2,000":["two","thousand"],"70%":["seventy","percent"],"olla":["ohyah"]}
d=ps.Decoder(samprate=16000,loglevel='FATAL'); d.add_word('ohyah','OW Y AH',True); (d.lookup_word('glazed') is None) and d.add_word('glazed','G L EY Z D',True); toks=[]; own=[]
for i,l in enumerate(WORDS):
    for j,x in enumerate(l):
        k=re.sub(r"[^\w,%']",'',x).strip(',').lower()
        for q in SP.get(k,[k]): toks.append(q); own.append((i,j)); (d.lookup_word(q) is None) and print('missing',q)
d.set_align_text(' '.join(toks)); d.start_utt(); d.process_raw(raw,full_utt=True); d.end_utt()
S=[s for s in d.seg() if not s.word.startswith('<') and not s.word.startswith('[') ]; print(len(S),len(toks))
T=[[None]*len(l) for l in WORDS]
for s,(i,j) in zip(S,own):
    a,b=s.start_frame/100,(s.end_frame+1)/100; T[i][j]=[a,b] if T[i][j] is None else [T[i][j][0],b]
a=np.frombuffer(raw,np.int16)/32768; e=np.sqrt(np.convolve(a**2,np.ones(320)/320,'same')); last=np.where(e>.01)[0][-1]/16000
json.dump(dict(t=T,end=float(last)+.05),open('timing.json','w')); print('dur',dur,'last',last)
for l,t in zip(WORDS,T): print(' '.join(f'{x}@{q[0]:.2f}' for x,q in zip(l,t)))
# free recognition as an independent check of what is said
d2=ps.Decoder(samprate=16000,loglevel='FATAL'); d2.start_utt(); d2.process_raw(raw,full_utt=True); d2.end_utt(); print('HEARD:',d2.hyp().hypstr)
g=[]; q=e>.012; i0=None
for i in range(0,len(q),160):
    if not q[i:i+160].any(): i0=i if i0 is None else i0
    elif i0 is not None: (i-i0>4000) and g.append((round(i0/16000,2),round(i/16000,2))); i0=None
print('pauses',g)
