import sys,json,numpy as np
sys.path[:0]=["/home/claude/tts2","/home/claude/tiktok"]
import voice as VO, ritmo as R
from scipy.io import wavfile
# 28/12: ritmo constante con ritmo.say (5 tomas por frase, Whisper elige). VOZ es lo único que hay que tocar para cambiar de voz.
VOZ="supertonicR:5"  # alternativas castellanas: "piper:es_ES-davefx-medium:0", "piper:es_ES-sharvard-medium:0"
def main(voz=VOZ,wav="voz.wav",tlj="tl.json"):
    L=json.load(open("guion.json"));sr=VO.VSR;t=.08;TL={};out=[];inf=[]
    for k,s,p in L:
        try:
            a,r,i=R.say(s,voz);inf+=i
            a=VO._resample(VO._polish(a/(np.abs(a).max()+1e-9)*.9,r),r,sr).astype("float32")
        except Exception as e:
            print("AVISO: ritmo.say falló, uso la voz anterior:",repr(e),s);VO.FALLBACK_USED.append(s)
            a=VO._synth_cached(s,"supertonicR:5",1.15).astype("float32")
        TL[k]=[round(t,3),round(t+len(a)/sr,3)];out.append((t,a));t+=len(a)/sr+p
    n=int(t*sr);x=np.zeros(n,"float32")
    for s,a in out:
        i=int(s*sr);x[i:i+len(a)]+=a[:n-i]
    wavfile.write(wav,sr,x);json.dump(dict(tl=TL,total=round(t,3),text={k:s for k,s,_ in L}),open(tlj,"w"),ensure_ascii=False)
    print(sr,t,TL,VO.FALLBACK_USED)
    v=[q[2] for q in inf]
    if v:print("RITMO sílabas/s: min %.1f max %.1f sd %.2f"%(min(v),max(v),np.std(v)))
    for q in inf:
        if q[3]<.8 or (abs(q[2]/R.TARGET-1)>.12 and R.syllables(q[0])>3):print("REVISAR (reescribe la frase y repite):",q)
if __name__=="__main__":main()
