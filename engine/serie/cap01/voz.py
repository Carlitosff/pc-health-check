import sys,json,numpy as np
sys.path[:0]=["/home/claude/tts2","/home/claude/tiktok"]
import voice as VO, supertonic_tts as S
from scipy.io import wavfile
# id, texto, pausa detrás
L=[("a","Este autobús se ha quedado sin frenos.",.05),
("b","Y al puente le falta un trozo.",.12),
("c","Dentro va la abuela Carmen, con la cena de Nochebuena.",.15),
("d","Paco tiene diez segundos para arreglarlo.",.10),
("e","Pone un tablón, pone otro, y se queda sin tablones.",.12),
("f","Así que pone el sofá.",.35),
("g","Y el árbol de Navidad.",.45),
("h","Pero falta una pieza. Solo una.",.25),
("i","Y entonces, Paco hace una locura.",2.6),
("j","¿Aguantará? Sígueme, y mándale un tablón a Paco.",.12),
("k","Mañana, el final.",.9)]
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
