import json,os,re
LINES=["Bury a clay pot in your garden, fill it with water, and walk away.","The clay isn't glazed, so it's full of tiny holes you can't even see.","When the soil dries out, it pulls water through the wall.","When it rains, the pulling slows down, and the water stays in the pot.","Give it a few weeks, and roots grow straight to it and wrap around it.","It's called an olla.","Farmers in China wrote about this 2,000 years ago.","A watering can loses water to sun and wind.","This can use up to 70% less.","Don't buy one. Plug the hole in a plain terracotta pot, and bury it almost to the rim.","Cover the top, or mosquitoes move in.","And never use a glazed pot. The water can't get out.","Plant tomatoes, peppers, and squash close around it.","Refill it when it runs low, and dig it up before a hard freeze, or it'll crack.","One pot, one lid, and your garden almost waters itself."]
WORDS=[l.split() for l in LINES]
if os.path.exists('timing.json'): J=json.load(open('timing.json')); T=J['t']; END=J['end']
else:
    cost=lambda w:len(w)+1.6+(5 if w[-1] in '.' else 3 if w[-1]==',' else 0); k=54.0/sum(cost(w) for l in WORDS for w in l); t=.05; T=[]
    for l in WORDS:
        r=[]
        for w in l: r.append([t,t+(len(w)+1.2)*k]); t+=cost(w)*k
        T.append(r)
    END=54.36
TAIL=1.1; DUR=END+TAIL
def w(i,word,n=0):
    c=[j for j,x in enumerate(WORDS[i]) if re.sub(r"[^\w%']",'',x).lower()==word.lower()]; return T[i][c[n]][0]
LS=[max(0,T[i][0][0]-.06) if i else 0 for i in range(len(T))]+[DUR]
HL={'clay':'#ffb37a','water':'#6fd3ff','tiny':'#ffd83a','holes':'#ffd83a','olla':'#ffd83a','2,000':'#ffd83a','years':'#ffd83a','70%':'#ffd83a','less':'#ffd83a','roots':'#ffe9b0','never':'#ff5a4a','glazed':'#ff5a4a','mosquitoes':'#ffd83a','crack':'#ff5a4a','lid':'#ffd83a','itself':'#6fd3ff'}
CAPS=[]
for i,l in enumerate(WORDS):
    j=0
    while j<len(l):
        k=j+1
        while k<len(l) and k-j<3 and l[k-1][-1] not in '.,' and len(' '.join(l[j:k+1]))<=(11 if k-j==1 else 9): k+=1
        nx=T[i][k][0] if k<len(l) else (T[i+1][0][0] if i+1<len(T) else END+.5); CAPS.append((T[i][j][0]-.03,min(nx-.03,T[i][k-1][1]+.45),[x.strip('.,') for x in l[j:k]])); j=k
