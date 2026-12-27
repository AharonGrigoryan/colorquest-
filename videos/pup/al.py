import subprocess,numpy as np,pocketsphinx as ps,sys,re,glob
U='pup/voice_in/'
N=["Would your daughter go?","He isn't scary.","He's sad.","And Mia loves dogs.","That's the trick.","He's not using fear.","He's using her kindness.","But Mia knows one rule.","Grown-ups ask grown-ups for help.","Not kids.","She steps back.","She says no.","And she runs to her mom.","Tonight, ask your daughter: would you help him?"]
S=["Can you help me find my puppy?","Please.","He's so little."]
for f,L in ((glob.glob(U+'narrator*')[0],N),(glob.glob(U+'stranger*')[0],S)):
    r=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16)
    r=np.clip(r*1.6,-32000,32000).astype('<i2'); r=np.r_[np.zeros(1600,'<i2'),r,np.zeros(3200,'<i2')]
    al=ps.Decoder(samprate=16000,loglevel='FATAL')
    for w,p in (('puppy','P AH P IY'),('grownups','G R OW N AH P S'),('mia','M IY AH')): al.lookup_word(w) is None and al.add_word(w,p,True)
    d=ps.Decoder(samprate=16000,loglevel='FATAL'); d.start_utt(); d.process_raw(r.tobytes(),full_utt=True); d.end_utt(); print('HEARD:',d.hyp().hypstr if d.hyp() else None)
    t=' '.join(re.sub(r"[^\w' ]",'',x.replace('-','')).lower() for x in L); [print('MISS',z) for z in t.split() if al.lookup_word(z) is None]
    al.set_align_text(t); al.start_utt(); al.process_raw(r.tobytes(),full_utt=True); al.end_utt()
    print(' '.join(f"{x.word}@{x.start_frame/100-.1:.2f}-{x.end_frame/100-.09:.2f}" for x in al.seg() if x.word[0] not in '<['))
