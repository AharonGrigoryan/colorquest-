# usage: stills.sh ep  -> ep/a0..3.png (3 frames per scene)
cd "$(dirname "$0")"; export EP=$1; python3 - <<'P'
from ktiming import *; n=len(ROW); T=[LS[i]+(LS[i+1]-LS[i])*f for i in range(n) for f in (.22,.6,.93)]+[DUR-.25]; q=-(-len(T)//4)
for k in range(4): open(f'{EP}/p{k}','w').write(' '.join('%.2f'%x for x in T[k*q:(k+1)*q]))
P
for n in 0 1 2 3; do (python3 $EP.py st $EP/a$n.png $(cat $EP/p$n) 2>&1 | grep -vi fontconfig | tail -4) & done; wait; true
