cd "$(dirname "$0")"; export EP=$1; N=$(python3 -c "from ktiming import *; print(round(DUR*30))"); rm -f $EP/seg*.mp4 $EP/ok; P=()
Q=$((N/4)); for i in 0 1 2 3; do a=$((i*Q)); b=$(( i==3 ? N : (i+1)*Q )); python3 $EP.py vid $a $b $EP/seg$i.mp4 2>$EP/seg$i.log & P+=($!); done
for p in ${P[@]}; do wait $p || { echo FAIL; tail -3 $EP/seg*.log; exit 1; }; done
printf "file 'seg%d.mp4'\n" 0 1 2 3 > $EP/list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i $EP/list.txt -i $EP/audio.wav -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,alimiter=limit=0.79:level=disabled -ar 48000 -c:a aac -b:a 192k -movflags +faststart -shortest $EP/video.mp4 && echo $N > $EP/ok
