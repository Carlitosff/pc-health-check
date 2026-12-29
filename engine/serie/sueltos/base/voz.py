import sys,json,os,subprocess,numpy as np
sys.path[:0]=["/home/claude/tts2","/home/claude/tiktok"]
import voice as VO, ritmo as R
from scipy.io import wavfile
# 28/12: ritmo constante con ritmo.say (5 tomas por frase, Whisper elige). VOZ es lo único que hay que tocar para cambiar de voz.
VOZ="chatterbox:demo"  # voz de chica de la demo oficial de Chatterbox es-ES, elegida por Carlos el 29/12. Locutor CC0: "chatterbox:viva". Respaldo: "supertonicR:5". Más alternativas castellanas: "piper:es_ES-davefx-medium:0", "piper:es_ES-sharvard-medium:0"
def main(voz=VOZ,wav="voz.wav",tlj="tl.json"):
    L=json.load(open("guion.json"));sr=VO.VSR;t=.08;TL={};out=[];inf=[]
    cb={}
    if voz.startswith("chatterbox:"):  # el guion entero con la misma voz: si falla, TODO el vídeo va con el respaldo (nunca mezclar dos voces)
        try:
            if not os.path.exists("/home/claude/cb/ok"):raise RuntimeError("Chatterbox no está instalado")
            npz=os.environ.get("CB_NPZ","/tmp/cb.npz")  # CB_NPZ=voz.npz: monta con tomas ya hechas (base/une.py), sin volver a generar
            if "CB_NPZ" not in os.environ:subprocess.run(["/home/claude/cb/venv/bin/python","/home/claude/cb/locutar.py","guion.json","/tmp/cb.npz",voz.split(":")[1]],check=True,timeout=1500,stderr=subprocess.DEVNULL)
            z=np.load(npz);cb={k:(z["k_"+k],int(z["sr"]),[]) for k,_,_ in L};inf+=[tuple(q) for q in json.loads(str(z["info"]))]
        except Exception as e:
            print("AVISO: Chatterbox falló, vídeo con la voz de respaldo Supertonic:",repr(e)[:300]);VO.FALLBACK_USED.append("CHATTERBOX");cb={};inf=[];voz="supertonicR:5"
    for k,s,p in L:
        try:
            a,r,i=cb[k] if cb else R.say(s,voz);inf+=i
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
