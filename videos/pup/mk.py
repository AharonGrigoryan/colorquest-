import subprocess,glob,numpy as np,soundfile as sf,json
U='pup/voice_in/'; SR=48000
rd=lambda p: np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',glob.glob(U+p)[0],'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
N,S=rd('narrator*'),rd('stranger*')
act=lambda a: np.sqrt((a[np.abs(a)>.02]**2).mean()); N*=.12/act(N); S*=.125/act(S)
W=lambda s:[(x.rsplit('@',1)[0],*map(float,x.rsplit('@',1)[1].split('-'))) for x in s.split()]
n=W("Would@0.08-0.28 your@0.28-0.44 daughter@0.44-0.83 go?@0.83-1.32 He@1.70-1.89 isn't@1.89-2.20 scary.@2.20-2.99 He's@3.23-3.41 sad.@3.41-4.10 And@4.50-4.67 Mia@4.67-5.01 loves@5.01-5.63 dogs.@5.63-6.21 That's@6.77-7.13 the@7.13-7.25 trick.@7.25-7.77 He's@8.15-8.36 not@8.36-8.62 using@8.62-9.09 fear.@9.09-9.74 He's@10.05-10.33 using@10.33-10.69 her@10.69-10.85 kindness.@10.85-11.64 But@12.23-12.39 Mia@12.39-12.75 knows@12.75-13.15 one@13.15-13.47 rule.@13.47-14.06 Grown-ups@14.46-15.11 ask@15.11-15.73 grown-ups@15.73-16.28 for@16.28-16.44 help.@16.44-16.87 Not@17.12-17.41 kids.@17.41-17.97 She@18.48-18.65 steps@18.65-19.08 back.@19.08-19.54 She@19.76-19.90 says@19.90-20.22 no.@20.22-20.74 And@21.02-21.20 she@21.20-21.35 runs@21.35-21.82 to@21.82-21.97 her@21.97-22.09 mom.@22.09-22.59 Tonight,@23.10-23.87 ask@23.87-24.21 your@24.21-24.35 daughter:@24.35-24.88 would@25.35-25.49 you@25.49-25.66 help@25.66-25.93 him?@25.93-26.21")
s=W("Can@0.08-0.25 you@0.25-0.37 help@0.37-0.57 me@0.57-0.68 find@0.68-0.96 my@0.96-1.09 puppy?@1.09-1.61 Please.@2.03-2.76 He's@2.92-3.11 so@3.11-3.39 little.@3.39-4.00")
# rows: speaker, list of (first word, last word), gaps after each piece
R=[('S',[(0,6)],[.26]),('N',[(0,3)],[.24]),('N',[(4,6),(7,8)],[.16,.10]),('S',[(7,7),(8,10)],[.10,.20]),('N',[(9,12)],[.85]),('N',[(13,15)],[.50]),('N',[(16,19),(20,23)],[.28,.46]),('N',[(24,28)],[.30]),('N',[(29,33),(34,35)],[.24,.42]),('N',[(36,38),(39,41)],[.26,.52]),('N',[(42,47)],[.95]),('N',[(48,51),(52,55)],[.34,0])]
o=np.zeros(int(60*SR),np.float32); t=.04; T=[]
for sp,ps_,g in R:
    A,L=(N,n) if sp=='N' else (S,s); row=[]
    for (i,j),gp in zip(ps_,g):
        a=max(0,L[i][1]-(.07 if i else .08)); nx=L[j+1][1] if j+1<len(L) else len(A)/SR; b=min(L[j][2]+.16,nx-.03,len(A)/SR); x=A[int(a*SR):int(b*SR)].copy(); f=int(.012*SR); x[:f]*=np.linspace(0,1,f); f=int(.06*SR); x[-f:]*=np.linspace(1,0,f)**1.5
        k=int(t*SR); o[k:k+len(x)]+=x; row+=[[w,round(p-a+t,3),round(q-a+t,3)] for w,p,q in L[i:j+1]]; t+=L[j][2]-a+gp
    T.append(dict(s=sp,w=row))
end=T[-1]['w'][-1][2]; o=o[:int((end+.5)*SR)]; sf.write('pup/voice.wav',o,SR); json.dump(dict(T=T,end=end),open('pup/timing.json','w')); print('END',end,'peak',abs(o).max())
for r in T: print(r['s'],' '.join(f"{w}@{a:.2f}" for w,a,b in r['w']))
