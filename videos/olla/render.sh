cd "$(dirname "$0")"; N=$1; rm -f seg*.mp4 render.ok; P=()
Q=$((N/4)); for i in 0 1 2 3; do a=$((i*Q)); b=$(( i==3 ? N : (i+1)*Q )); python3 scenes.py vid $a $b seg$i.mp4 2>seg$i.log & P+=($!); done
for p in ${P[@]}; do wait $p || { echo FAIL; tail -3 seg*.log; exit 1; }; done
printf "file 'seg%d.mp4'\n" 0 1 2 3 > list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -i audio.wav -c:v libx264 -preset fast -crf 19 -maxrate 12M -bufsize 20M -pix_fmt yuv420p -profile:v high -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -movflags +faststart -shortest olla.mp4 && touch render.ok
