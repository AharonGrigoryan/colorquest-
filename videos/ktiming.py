import os; EP=os.environ['EP']
import json,re
J=json.load(open(EP+'/timing.json')); ROW=J['T']; END=J['end']; DUR=END+(1.5 if EP in('g4','leo') else .95 if EP=='pup' else 2.1)
norm=lambda x: re.sub(r"[^\w']",'',x).lower()
def w(i,word,n=0,e=0): return [x for x in ROW[i]['w'] if norm(x[0])==word.lower()][n][1+e]
LS=[max(0,r['w'][0][1]-.12) if i else 0 for i,r in enumerate(ROW)]+[DUR]
HL={'smoke':'#c9d2dc','low':'#7fe08a','out':'#7fe08a','hot':'#ff6a4a',"don't":'#ff6a4a','hide':'#ff6a4a','cool':'#6fd3ff','911':'#ff6a4a','stop':'#ff6a4a','two':'#7fe08a','never':'#ff6a4a','window':'#6fd3ff','firefighter':'#ffd83a','tree':'#7fe08a'}
CAPS=[]
for i,r in enumerate(ROW):
    l=r['w']; j=0
    while j<len(l):
        k=j+1
        while k<len(l) and k-j<3 and l[k-1][0][-1] not in '.,!?:' and len(' '.join(x[0] for x in l[j:k+1]))<=(12 if k-j==1 else 9): k+=1
        nx=l[k][1] if k<len(l) else (ROW[i+1]['w'][0][1] if i+1<len(ROW) else END+.4); CAPS.append((l[j][1]-.03,min(nx-.03,l[k-1][2]+.5),[re.sub(r'[.,!:]','',x[0]) for x in l[j:k]],r['s'])); j=k
CAPS[0]=(0,)+tuple(CAPS[0][1:])
