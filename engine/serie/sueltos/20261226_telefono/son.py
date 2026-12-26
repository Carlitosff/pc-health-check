import json,re,numpy as np
from scipy.io import wavfile
exec(open('../base/sfx.py').read())
C,EQ,REV,RING=[E[k] for k in('cuts','EQ','REV','RING')];TL=J['tl']
for c in C[1:]:add(fx,c-.18,whoosh(.36),.07)
for i,m in enumerate((72,76,79,84,88)):add(mu,.05+i*.09,bell(hz(m),1.0),.08)
add(fx,TL['b'][0]+.7,sl(300,1100,.25,2),.13);add(fx,TL['b'][0]+.95,bell(1568,.8),.12)
def tecla(f=1300):
    t=T(.05);return np.sin(2*np.pi*f*t)*np.exp(-t*70)+bp(noise(.05),1500,6000)*np.exp(-t*120)*.5
for a,n in((TL['c'][0]+.1,6),(TL['d'][0]+.1,2),(TL['d'][0]+1.05,3),(TL['e'][0]+.15,5),(TL['e'][0]+1.65,4)):
    for i in range(n):add(fx,a+i*.12,tecla(1100+130*(i%4)),.22)
for i,e in enumerate(EQ):
    for j in(0,4,7):add(fx,e+j*.012,bell(hz(76+i*2+j),.6),.10)
add(fx,C[3]+.75,sl(250,700,.2,2),.13);add(fx,C[4]+.7,sl(300,850,.2,2),.13)
t=T(REV-C[5]);add(mu,C[5],bp(noise(REV-C[5]),150,900)*(t/t[-1])*(.6+.4*np.sin(2*np.pi*22*t)),.25)
add(fx,REV,boom(80,.6),.7)
for i,m in enumerate((72,76,79,84,88,91)):add(mu,REV+i*.05,bell(hz(m),1.1),.13)
for i in range(5):add(fx,REV+.55+i*.06,boom(260+40*i,.1),.25)
add(fx,REV+.6,bell(900,.6),.14)
def ring(d=.55):
    t=T(d);return sum(np.sin(2*np.pi*f*t) for f in(1046,1318))*(np.sin(2*np.pi*22*t)>0)*np.minimum(1,(d-t)/.04)
for q in(RING,RING+.75,RING+1.45):add(fx,q,ring(),.055);add(fx,q,bp(noise(.5),90,260)*(np.sin(2*np.pi*26*T(.5))>0),.35)
for i,m in enumerate((67,71,74,79,83)):add(mu,C[7]+.95+i*.08,bell(hz(m+5),1.1),.10)
add(fx,C[7]+.1,sl(400,900,.2,2),.10)
q=C[8]+.2
while q<C[8]+1.0:add(fx,q,boom(70,.16),.35);add(fx,q+.13,boom(62,.14),.25);q+=.42
for i,m in enumerate((72,76,79,84)):add(mu,C[8]+1.1+i*.08,bell(hz(m),1.0),.10)
music(116,[(0,C[1]),(C[2],C[5]),(C[7]+.4,J['total'])],[0,7,4,7,12,7,4,7],[45,50,43,48],.75)
finish()
