import json,re,numpy as np
from scipy.io import wavfile
exec(open('../base/sfx.py').read())
C,EQ,GI1,REV,GI2,REV2,AG,S2,S4=[E[k] for k in('cuts','EQ','GI1','REV','GI2','REV2','AG','S2','S4')];TL=J['tl'];END=J['total']
for c in C[1:]:add(fx,c-.18,whoosh(.36),.07)
def cruj(t0,v=.07):add(fx,t0,bp(sl(500,420,.35,1.2)+.4*sl(760,640,.35,1.2),300,1500),v)
def tecla(f=1300):
    t=T(.05);return np.sin(2*np.pi*f*t)*np.exp(-t*70)+bp(noise(.05),1500,6000)*np.exp(-t*120)*.5
def mel(t0,ms,st=.09,v=.11):
    for i,m in enumerate(ms):add(mu,t0+i*st,bell(hz(m),1.0),v)
mel(.03,(72,76,79,84));cruj(.5);cruj(1.1)
t=T(C[2]-C[1]);add(fx,C[1],bp(noise(C[2]-C[1]),90,420)*(np.sin(2*np.pi*24*t)>0),.3);cruj(C[1]+.2,.1)
for a,n in((TL['b'][0]+.1,4),(S2+.1,3),(TL['c'][0]+.1,3),(S4+.05,4),(TL['g'][0]+1.4,4)):
    for i in range(n):add(fx,a+i*.13,tecla(1100+130*(i%4)),.22)
for i,e in enumerate(EQ):
    for j in(0,4,7):add(fx,e+j*.012,bell(hz(76+i*2+j),.6),.10)
for a,b in((GI1,REV),(GI2,REV2)):
    t=T(b-a);add(mu,a,bp(noise(b-a),150,900)*(t/t[-1])*(.6+.4*np.sin(2*np.pi*22*t)),.25);add(fx,a,whoosh(b-a),.14)
add(fx,REV,boom(80,.6),.6);mel(REV,(72,76,79,84,88,91),.05,.13)
for i in range(6):add(fx,C[5]+.1+i*.2,sl(700,1200,.09,4),.05)
add(fx,C[5]+.15,sl(300,600,.6,.8),.07)
# frenazo de disco y otra calculadora
t=T(.4);add(fx,C[6]-.05,bp(np.sin(2*np.pi*np.cumsum(1500*np.exp(-t*5)+200*np.sin(t*90))/SR)+.5*noise(.4),400,4000)*np.exp(-t*4),.22);add(fx,C[6]+.35,sl(350,850,.2,2),.13)
add(fx,REV2,boom(70,.6),.75)
for i,(f) in enumerate((392,370,349,330)):
    t=T(.34 if i==3 else .2);add(mu,REV2+.12+i*.17,np.tanh(2*np.sin(2*np.pi*f*t+.4*np.sin(2*np.pi*6*t)))*np.exp(-t*3)*np.minimum(1,t/.02),.11)
add(fx,AG,bp(noise(1.3),350,5200)*np.minimum(1,T(1.3)/.06)*np.exp(-T(1.3)*2),.6);add(fx,AG+.12,boom(120,.3),.55);add(fx,AG+.8,bp(noise(.7),350,4200)*np.exp(-T(.7)*4),.5);add(fx,AG+.8,boom(100,.3),.45)
q=C[10]
while q<END-.1:add(fx,q,sl(900+500*rg.random(),1500+400*rg.random(),.05,6),.045);q+=.13+.1*rg.random()
add(fx,C[10]+.35,sl(1200,1700,.1,2),.10);add(fx,C[10]+.55,sl(1500,520,.95,.4),.08);mel(C[10]+1.55,(72,76,79,84,88),.08,.12)
music(118,[(0,C[4]+.4),(C[5],C[6]-.05),(C[10]+1.55,END)],[0,7,4,7,12,7,4,7],[48,53,50,55],.75)
music(104,[(C[6]+.4,GI2)],[0,3,7,3,8,7,3,2],[45,44,45,43],.75)
finish()
