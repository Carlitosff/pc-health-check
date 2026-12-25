import sys,json,numpy as np
sys.path[:0]=["/home/claude/tts2","/home/claude/tiktok"]
import voice as VO
from scipy.io import wavfile
L=json.load(open("guion.json"));sr=VO.VSR;t=.08;TL={};out=[]
for k,s,p in L:
    a=VO._synth_cached(s,"supertonicR:5",1.15).astype("float32")
    TL[k]=[round(t,3),round(t+len(a)/sr,3)];out.append((t,a));t+=len(a)/sr+p
n=int(t*sr);x=np.zeros(n,"float32")
for s,a in out:
    i=int(s*sr);x[i:i+len(a)]+=a[:n-i]
wavfile.write("voz.wav",sr,x);json.dump(dict(tl=TL,total=round(t,3),text={k:s for k,s,_ in L}),open("tl.json","w"),ensure_ascii=False)
print(sr,t,TL,VO.FALLBACK_USED)
import check_voice
print(check_voice.check([dict(say=s) for _,s,_ in L],1.15,"supertonicR:5"))
