# tl.json aproximado (6,6 sílabas/s) para ensayar la escena mientras se genera la voz. No pisa un voz.wav real.
import json,re,sys
sys.path[:0]=["/home/claude/tts2","/home/claude/tiktok"]
import ritmo as R
L=json.load(open('guion.json'));t=.08;T={}
for k,s,p in L:
    d=R.syllables(s)/6.6+.12;T[k]=[round(t,3),round(t+d,3)];t+=d+p
json.dump(dict(tl=T,total=round(t,3),text={k:s for k,s,_ in L}),open('tl.json','w'),ensure_ascii=False);print(round(t,2),T)
