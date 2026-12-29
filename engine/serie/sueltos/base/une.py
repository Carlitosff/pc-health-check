# python3 ../base/une.py original.npz mini.npz salida.npz j=j2 b=b : cambia frases sueltas por tomas de un mini guion
import sys,json,numpy as np
o,m,s,*c=sys.argv[1:];z=dict(np.load(o));y=np.load(m)
for q in c:
    a,b=q.split("=");z["k_"+a]=y["k_"+b]
np.savez(s,**z)
