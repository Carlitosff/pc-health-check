import json,re,numpy as np
from scipy.io import wavfile
exec(open('../base/sfx.py').read())
C,TO,GO,HI,FLY,SPL,CAE=[E[k] for k in('cuts','TOUCH','GO','HITS','FLY','SPL','CAE')]
for c in C[1:]:add(fx,c-.18,whoosh(.36),.08)
def beep(f=1000,d=.13):
    t=T(d);return np.sin(2*np.pi*f*t)*np.minimum(1,t/.005)*np.minimum(1,(d-t)/.01)
q=.1
while q<TO-.1:add(fx,q,beep(),.05);q+=.42
def motor(d,f0,f1):
    t=T(d);f=f0+(f1-f0)*t/d;p=np.cumsum(f)/SR;return bp((2*(p%1)-1)+.4*noise(d),60,900)*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.05)
add(fx,.0,motor(TO,42,55),.10)
add(fx,TO,boom(130,.35),.9);add(fx,TO+.01,bell(620,.4),.2)
for i in range(5):add(fx,TO+.1+i*.07,bell(900+170*((i*3)%5),.18),.06)
for i in range(3):add(fx,C[2]+.15+i*.35,sl(300,520,.16,3),.10)
add(fx,C[3],motor(GO-C[3],70,210),.22);add(fx,C[3]+.12,skid(GO-C[3]-.12),.10)
add(fx,GO,boom(75,.6),1.0)
for i,h in enumerate(HI):add(fx,h,boom(140-12*i,.3),.8);add(fx,h+.02,bell(500+130*i,.35),.16)
add(fx,FLY,sl(350,1500,.55,.8),.13);add(fx,FLY+.5,sl(1500,300,.5,.5),.12);add(fx,FLY,horn(.5),.07)
w=T(1.1);add(fx,SPL,bp(noise(1.1),250,5200)*np.exp(-w*3.6),.85);add(fx,SPL,boom(60,.7),.9)
for i in range(9):add(fx,SPL+.35+i*.09,sl(500+90*((i*5)%7),900,.07,4),.05)
for i in(0,.17):add(fx,SPL+.62+i,bp(sl(520,380,.12,2),300,3000),.28)   # cuac
for i,m in enumerate((72,76,79,84)):add(mu,C[6]+.1+i*.07,bell(hz(m),.8),.08)
q=C[7]+.1
while q<C[9]:add(fx,q,sl(700,1100,.06,5),.06);q+=.3
add(fx,C[8]+.12,sl(900,160,.5,1),.10);add(fx,C[8]+.78,boom(240,.15),.4)
for i,m in enumerate((67,66,65,64)):
    t=T(.24 if i<3 else .7);w=2*((hz(m-12)*t+(.012*np.sin(12*np.pi*t) if i==3 else 0))%1)-1;add(mu,T_G+.0+i*.24 if 0 else J['tl']['g'][1]-.15+i*.22,bp(w,150,1500)*np.minimum(1,t/.03)*np.minimum(1,(t[-1]-t)/.08),.12)
add(fx,C[9]+.3,motor(J['total']-C[9]-.3,48,62),.07)
q=C[10]
while q<J['total']-.1:add(fx,q,beep(),.05);q+=.42
music(138,[(0,TO),(C[2]+.2,C[3]),(C[6],C[7]),(C[9]+.3,J['total'])],[0,7,4,7,9,7,4,2],[48,53,55,48],.8)
finish()
