cd "$(dirname "$0")"; export EP=$1; V=$EP/video.mp4; N=$(cat $EP/ok)
(ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration -show_entries format=duration,size -of compact $V > $EP/k1.txt) &
(ffmpeg -hide_banner -i $V -vf scale=270:-2,blackdetect=d=0.05:pix_th=0.06,freezedetect=n=-62dB:d=0.7 -an -f null - 2>&1 | grep -E "black_start|freeze_|frame=" | grep -vE 'frame=' | tail -12 > $EP/k2.txt) &
(ffmpeg -hide_banner -i $V -vn -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E "I:|LRA:|Peak:" > $EP/k3.txt) &
(ffmpeg -y -loglevel error -i $V -vf "fps=30/38,scale=180:-2,tile=14x3" -frames:v 1 $EP/sheet.png; python3 - > $EP/k4.txt <<'P'
import os,subprocess,numpy as np
N=int(open(os.environ['EP']+'/ok').read())
b=subprocess.run('ffmpeg -loglevel error -i X/video.mp4 -vf scale=180:320,format=gray -f rawvideo -'.replace('X',os.environ['EP']).split(),capture_output=True).stdout; a=np.frombuffer(b,np.uint8).reshape(-1,320,180).astype(float); d=np.abs(np.diff(a,axis=0)).mean((1,2))
print('frames',len(a),'joins',[(j,round(d[j-1],2),'neighbours',round(np.median(d[j-6:j+5]),2)) for j in (N//4,N//4*2,N//4*3)]); print('biggest jumps at s',[round((i+1)/30,2) for i in np.sort(np.argsort(d)[-15:])])
P
) &
(python3 - > $EP/k5.txt <<'P'
import os,subprocess,numpy as np,pocketsphinx as ps,json,re
T=json.load(open(os.environ['EP']+'/timing.json'))['T']; r=np.frombuffer(subprocess.run('ffmpeg -loglevel error -i X/video.mp4 -vn -ac 1 -ar 16000 -f s16le -'.replace('X',os.environ['EP']).split(),capture_output=True).stdout,np.int16)
d=ps.Decoder(samprate=16000,loglevel='FATAL')
for x in T:
    a,b=x['w'][0][1]-.12,x['w'][-1][2]+.2; d.start_utt(); d.process_raw(r[int(a*16000):int(b*16000)].tobytes(),full_utt=True); d.end_utt(); print(x['s'],' '.join(w[0] for w in x['w']),' => ',d.hyp().hypstr if d.hyp() else None)
P
) &
wait; cat $EP/k1.txt $EP/k2.txt $EP/k3.txt $EP/k4.txt $EP/k5.txt
