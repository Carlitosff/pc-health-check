import sys,json,numpy as np
sys.path[:0]=["/home/claude/tts2","/home/claude/tiktok"]
import voice as VO, supertonic_tts as S
from scipy.io import wavfile
# id, texto, pausa detrás
L=[("a","Paco está haciendo de puente.",.05),
("b","Y viene un autobús sin frenos.",.55),
("c","Paco aguanta el golpe.",.30),
("d","El autobús frena en la nieve.",.40),
("e","Y no se cae ni una croqueta.",.30),
("f","Todos llegan bien a la cena.",.08),
("g","Paco monta una noria enorme.",.10),
("h","Pero le sobra un tornillo.",.75),
("i","Y la noria se va, con la abuela dentro.",.15),
("j","Paco le pone una valla.",.45),
("k","Así que se mete dentro, y corre al revés.",.35),
("l","¡Y la frena! Pero la abuela le ofrece una croqueta.",.65),
("m","Y se acaba la calle.",.75),
("n","Sígueme, y mándale un tornillo a Paco.",.12),
("o","Mañana, el aterrizaje.",.55)]
sr=VO.VSR;t=.10;TL={};out=[]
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
